#!/usr/bin/env python3
"""
영상 → 화면 캡처 + 전사 타임라인 생성기  v2 (2026-11-22)

목적:
    심의안건 '방송내용' 초안을 쓰기 위해, 로컬 방송 영상(mp4·wmv 등)에서
    ① 장면 전환 시점과 일정 간격의 프레임을 PNG로 저장하고
    ② Whisper 전사 결과(또는 사용자가 가진 외부 전사본)를 각 프레임 구간에 붙인 timeline.md를 만든다.
    Claude가 프레임 이미지를 보고 화면 자막·장면을 판독하고 <방송화면> 후보를 고른다.

v2 변경(2026-11-22): 긴 영상(1시간 등)용으로 두 가지를 추가했다. 옵션을 주지 않으면 v1과 같게 동작한다.
    --start/--end   영상의 일부 구간만 처리(프레임 추출은 해당 위치로 건너뛰어 읽고, Whisper도 그 구간만 인식)
    --transcript    클로바노트 등 외부 전사본(txt·srt)을 읽어 Whisper를 건너뜀

v3 변경(2026-12-13): 기본 전사 엔진을 Whisper medium에서 Cohere Transcribe 2 2B로 바꿨다(사용자 결정 2026-12-13).
    Cohere는 '80 녹음 전사'의 .venv와 전사 모듈을 cohere_clip.py로 빌려 쓴다. 남은 램이 8GB보다 적으면 Nano로 바뀐다.
    Whisper는 -m medium·-m large-v3로 계속 쓸 수 있다. Cohere의 시각은 약 10초 조각 단위라 Whisper보다 거칠다.

v4 변경(2026-12-14, Astra 사전 검토에서 찾은 결함 수정): ① 외부 전사본 시각의 소수부를 보존하고 SRT는 실제 끝 시각을 쓴다.
    ② 시각이 없어 빠진 줄, 시각 역순, 같은 시작 시각을 경고하고 timeline.md 머리에 적는다.
    ③ timeline.md에 설정 간격과 함께 실제로 고른 프레임 사이의 최대 간격을 적는다. 수정 전 판은 backup\\video_to_draft_v3_20261214.py.

v5 변경(2026-12-14, Astra 제한 도입 작업 4): 처리 구간의 모든 프레임을 인접 프레임과 비교해 화면 변화 후보
    (컷·급변·점진 전환·부분 변화)를 changes.md에 적고, timeline.md의 각 프레임 구간에도 그 구간의 변화 시각을 붙인다.
    프레임 저장 방식과 기존 옵션은 그대로이며, --no-changes를 주면 v4와 같은 출력이 된다. 수정 전 판은 backup\\video_to_draft_v4_20261214.py.

사용법 (이 파일이 있는 폴더에서):
    py -3.12 video_to_draft.py "영상경로.mp4"
    py -3.12 video_to_draft.py "영상경로.mp4" --interval 3 --scene-threshold 20
    py -3.12 video_to_draft.py "영상경로.mp4" --start 00:12:00 --end 00:15:30 --transcript 클로바.txt
    py -3.12 video_to_draft.py "영상경로.mp4" --start 00:12:40 --end 00:13:10 --interval 0.5 --min-gap 0.5 --width 480 --no-transcribe -d 임시폴더

시각은 초(90), 분:초(1:30), 시:분:초(01:02:03) 모두 가능하다.

출력 (기본: output\\<영상이름>\\):
    frames\\fNNN_HH-MM-SS.png   저장 프레임(파일명의 시각은 영상 전체 기준)
    <영상이름>.txt / <영상이름>_문단.txt   video_to_script.py와 같은 형식의 전사본(구간 지정 시 이름에 _구간 표시)
    timeline.md                프레임별 구간 + 해당 구간 전사(+ 그 구간의 화면 변화 시각)
    changes.md                 화면 변화 후보 목록(모든 프레임의 인접 차이 기준, v5)

의존성: faster-whisper(및 그 의존 패키지 av, numpy). ffmpeg 별도 설치 불필요.
주의: av 19.x는 faster-whisper 1.2.1과 맞지 않는다(2026-11-22 확인, 18.1.1 사용).
video_to_script.py는 고치지 않고 함수만 가져다 쓴다.
"""
import argparse
import datetime as dt
import re
import shutil
import struct
import sys
import zlib
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import video_to_script as vts  # noqa: E402

DEFAULT_OUTDIR = SCRIPT_DIR / "output"


def write_png(path: Path, rgb) -> None:
    """numpy RGB 배열(h, w, 3, uint8)을 PNG로 저장(Pillow 없이)."""
    h, w, _ = rgb.shape
    raw = b"".join(b"\x00" + rgb[y].tobytes() for y in range(h))

    def chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 6))
    png += chunk(b"IEND", b"")
    path.write_bytes(png)


def ts_file(sec: float) -> str:
    return vts.fmt_ts(sec).replace(":", "-")


def parse_time(s: str) -> float:
    """'90', '1:30', '01:02:03', '00:12:00.5', '00:00:01,750' → 초. 형식이 틀리면 ValueError."""
    parts = s.strip().replace(",", ".").split(":")
    if not 1 <= len(parts) <= 3:
        raise ValueError(s)
    vals = [float(x) for x in parts]
    sec = 0.0
    for v in vals:
        sec = sec * 60 + v
    return sec


_TIME = r"(\d{1,3}(?::\d{2}){1,2}(?:[.,]\d+)?)"   # 소수부(밀리초)까지 잡는다(2026-12-14, 예전에는 버렸음)
_RE_SPK = re.compile(rf"^\s*(\S.*?)\s+{_TIME}\s*$")            # 클로바노트: '참석자 1 00:03'
_RE_LEAD = re.compile(rf"^\s*[\[(]?{_TIME}[\])]?\s+(\S.*)$")   # '[00:00:03] 본문' (video_to_script 전사본도 읽힘)
_RE_SRT = re.compile(r"^(\d{2}:\d{2}:\d{2}[,.]\d+)\s*-->\s*(\d{2}:\d{2}:\d{2}[,.]\d+)")


def parse_external_transcript(path: Path):
    """클로바노트 등 외부 전사본(txt·srt)을 (start, end, text) 목록으로 읽는다. 반환: (segments, 설명).
    지원 형식: ① '화자 시:분:초' 줄 다음에 본문 ② '[시:분:초] 본문' ③ SRT. 시각이 없으면 SystemExit.
    v4(2026-12-14): 소수부를 보존하고, SRT는 실제 끝 시각을 쓴다. 해석하지 못한 줄·역순·같은 시각은
    경고로 출력하고 설명에도 적는다(timeline.md 머리에 남도록)."""
    raw = path.read_bytes()
    for enc in ("utf-8-sig", "cp949"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        sys.exit(f"전사본의 문자 인코딩을 읽을 수 없습니다(UTF-8·CP949 아님): {path}")
    lines = text.splitlines()
    items = []    # (start, end 또는 None, text)
    skipped = []  # (행 번호, 내용): 시각을 찾지 못해 버린 줄
    if any(_RE_SRT.match(l.strip()) for l in lines):
        cur, buf = None, []
        for no, l in enumerate(lines + [""], 1):
            s = l.strip()
            m = _RE_SRT.match(s)
            if m:
                cur, buf = (parse_time(m.group(1)), parse_time(m.group(2))), []
            elif s == "":
                if cur is not None and buf:
                    items.append((cur[0], cur[1], " ".join(buf)))
                cur, buf = None, []
            elif cur is not None:
                buf.append(s)
            elif not s.isdigit():  # 번호 줄은 정상
                skipped.append((no, s))
        kind = "SRT"
    else:
        spk_hits = 0
        i, prev_blank = 0, True
        while i < len(lines):
            l = lines[i]
            m = _RE_SPK.match(l) if prev_blank else None
            if m and not _RE_LEAD.match(l):
                spk, t = m.group(1), parse_time(m.group(2))
                body = []
                i += 1
                while i < len(lines) and lines[i].strip():
                    body.append(lines[i].strip())
                    i += 1
                if body:
                    items.append((t, None, f"{spk}: " + " ".join(body)))
                    spk_hits += 1
                prev_blank = True
                continue
            m = _RE_LEAD.match(l)
            if m:
                items.append((parse_time(m.group(1)), None, m.group(2).strip()))
            elif l.strip():
                skipped.append((i + 1, l.strip()))
            prev_blank = not l.strip()
            i += 1
        kind = "화자·시각 줄 형식" if spk_hits else "[시각] 본문 형식"
    if not items:
        sys.exit("외부 전사본에서 시각이 붙은 발화를 찾지 못했습니다. 시각(00:03 또는 00:00:03)이 있는 형식으로 내보내 주세요. "
                 f"({path})")
    starts = [x[0] for x in items]
    backward = sum(1 for a, b in zip(starts, starts[1:]) if b < a)
    same = len(starts) - len(set(starts))
    items.sort(key=lambda x: x[0])
    segs = []
    for k, (t, e, tx) in enumerate(items):
        if e is None or e < t:  # 끝 시각이 없으면 시작이 더 늦은 다음 발화와 15초 중 짧은 쪽으로 추정
            nxt = next((x[0] for x in items[k + 1:] if x[0] > t), None)
            e = min(nxt, t + 15.0) if nxt is not None else t + 10.0
        segs.append((t, e, tx))
    notes = [("끝 시각은 SRT 값" if kind == "SRT" else "끝 시각은 다음 발화 시작(최대 15초)으로 추정한 값")]
    if skipped:
        ex = ", ".join(f"{n}행 '{s[:20]}'" for n, s in skipped[:3])
        notes.append(f"[경고] 시각이 없어 빠진 줄 {len(skipped)}개(예: {ex}). 원본 전사본에서 확인 필요")
    if backward:
        notes.append(f"[경고] 시각이 앞으로 돌아간 곳 {backward}곳(시각순으로 다시 정렬함)")
    if same:
        notes.append(f"[경고] 시작 시각이 같은 발화 {same}개(동시 발화 또는 중복 확인 필요)")
    for n in notes[1:]:
        print("  " + n)
    return segs, (f"외부 전사본 {path.name} ({kind}, 발화 {len(segs)}개). 화자 표기와 시각은 해당 서비스 값이다. "
                  + ". ".join(notes))


def transcribe_range(path: str, model_size: str, language, start: float, end):
    """구간만 Whisper로 인식한다. 반환: (segments, 설명). 시각은 영상 전체 기준.
    (faster-whisper의 clip_timestamps는 vad_filter와 함께 쓰면 구간이 무시되어, 오디오를 잘라 넘기고 시각에 start를 더한다.)"""
    from faster_whisper import WhisperModel
    from faster_whisper.audio import decode_audio

    print(f"[Whisper:{model_size}] 구간 {vts.fmt_ts(start)}~{vts.fmt_ts(end) if end else '끝'} 음성 인식 중...")
    sr = 16000
    audio = decode_audio(path, sampling_rate=sr)
    # 짧은 조각(약 30초 미만)은 첫 문장 뒤를 잘라 먹는 경우가 있어(2026-11-22 시험), 앞뒤 5초 여유를 두고 최소 30초로 인식한 뒤 구간 안만 남긴다.
    total = len(audio) / sr
    lo = max(0.0, start - 5.0)
    hi = min(total, (end + 5.0) if end else total)
    if hi - lo < 30.0:
        hi = min(total, lo + 30.0)
    audio = audio[int(lo * sr): int(hi * sr)]

    def run(model):
        segs, info = model.transcribe(audio, language=language, vad_filter=True, condition_on_previous_text=False)
        keep = [(s.start + lo, s.end + lo, s.text) for s in segs]
        return [x for x in keep if x[0] >= start - 2.0 and (not end or x[0] <= end)], info

    try:
        model = WhisperModel(model_size, device="auto", compute_type="auto")
        segs, info = run(model)
    except Exception as e:
        print(f"[GPU 사용 실패 → CPU로 재시도] {type(e).__name__}: {e}")
        model = WhisperModel(model_size, device="cpu", compute_type="int8")
        segs, info = run(model)
    out = []
    for s0, s1, tx in segs:
        tx = tx.strip()
        if tx:
            out.append((s0, s1, tx))
            print(f"  [{vts.fmt_ts(s0)}] {tx}")
    return out, f"Whisper {model_size} 구간 음성 인식 (언어 {info.language}, 확률 {info.language_probability:.2f})"


REC_PY = Path(r"J:\AI 작업\80 녹음 전사\.venv\Scripts\python.exe")  # Cohere 실행 환경(80 녹음 전사)
COHERE_MODELS = ("cohere-2b", "cohere-nano")


def transcribe_cohere(path: Path, model: str, start: float, end, work: Path):
    """Cohere Transcribe 2로 구간을 전사한다(cohere_clip.py를 80 녹음 전사의 .venv로 실행). 반환: (segments, 설명).
    2B는 남은 램이 8GB보다 적으면 Nano로 자동 전환된다. 시각은 약 10초 조각 단위다."""
    import json
    import subprocess
    if not REC_PY.is_file():
        sys.exit(f"Cohere 실행 환경이 없습니다: {REC_PY}\n  Whisper로 하려면 -m medium 또는 -m large-v3를 붙이세요.")
    out = work / "_cohere.json"
    cmd = [str(REC_PY), "-B", str(SCRIPT_DIR / "cohere_clip.py"), str(path), "--out", str(out),
           "--model", model, "--start", str(start)]
    if end:
        cmd += ["--end", str(end)]
    print(f"[Cohere:{model}] 음성 인식 중... (2B는 영상 길이의 약 0.5배, Nano는 약 0.15배 걸림)")
    r = subprocess.run(cmd)
    if r.returncode != 0 or not out.is_file():
        sys.exit("Cohere 전사에 실패했습니다. 위 메시지를 확인하고, 급하면 -m medium(Whisper)으로 다시 실행하세요.")
    data = json.loads(out.read_text(encoding="utf-8"))
    out.unlink()
    segs = [tuple(s) for s in data["segments"]]
    desc = f"Cohere Transcribe 2 {data['used']} 음성 인식(약 {data['piece']:.0f}초 조각, 시각은 조각 시작 기준)"
    if data.get("fallback"):
        desc += f". {data['fallback']}"
    return segs, desc


class ChangeDetector:
    """모든 프레임의 인접 차이(64x36 회색조)로 화면 변화 후보를 찾는다(v5, 2026-12-14).
    프레임을 시간순으로 feed()하고 finish()로 목록을 받는다. 영상을 한 번 읽으며 처리하므로 긴 영상도 메모리를 적게 쓴다.
    G = 화면 전체 평균 차이(0~255), B = 화면을 6x8 칸으로 나눈 칸별 평균 차이의 최댓값(자막처럼 일부만 바뀔 때 커짐).
    종류:
      컷        한 프레임에서 G가 cut_th 이상이고, 앞 5프레임·뒤 5프레임 중앙값의 ratio배 이상
      급변      앞은 조용하다가 크게 바뀌고 뒤에도 큰 움직임이 이어짐(충돌·흔들림 등). 1초 안에 이어진 변화는 한 묶음
      점진 전환 여러 프레임(0.1초 이상)에 걸쳐 화면 전체가 바뀜(디졸브·확대 등). 구간 전후 G가 grad_th 이상
      부분 변화 화면 일부가 바뀜(자막 교체·그래픽·가림 시작 등). 구간 전후 B가 part_th 이상이거나,
                정지 화면(직전 2초 B 중앙값이 작음)에서 B가 still_th 이상이고 그 중앙값의 10배 이상
    활동 판정은 지난 win초의 중앙값과 비교하므로, 계속 움직이는 화면(블랙박스 등) 안의 디졸브는 놓칠 수 있다.
    기준값은 ①-4(58초 뉴스, 컷 12곳)와 ①-5 쟁점 4구간(Astra 2단계 결과)에 맞춰 정했다."""

    def __init__(self, cut_th=20.0, ratio=4.0, floor=1.5, bfloor=6.0, win=2.0, gap=2, grad_th=8.0, part_th=25.0, still_th=7.0):
        from collections import deque
        self.cut_th, self.ratio, self.floor, self.bfloor, self.win, self.gap = cut_th, ratio, floor, bfloor, win, gap
        self.grad_th, self.part_th, self.still_th = grad_th, part_th, still_th
        self.hist = deque()   # 지난 win초의 (t, G, B)
        self.pend = deque()   # 컷 판정에 뒤 프레임이 필요해 기다리는 후보
        self.post = 5
        self.prev = None
        self.prev_t = None
        self.run = None       # 진행 중인 활동 구간(점진·부분 변화)
        self.events = []
        self.n = 0

    @staticmethod
    def _bmax(a, b) -> float:
        import numpy as np
        return float(np.abs(a - b).astype(np.float32).reshape(6, 6, 8, 8).mean(axis=(1, 3)).max())

    def feed(self, t: float, small) -> None:
        """small: 64x36 회색조 int16 배열."""
        import numpy as np
        self.n += 1
        if self.prev is None:
            self.prev, self.prev_t = small, t
            return
        G = float(np.abs(small - self.prev).mean())
        B = self._bmax(small, self.prev)
        while self.hist and self.hist[0][0] < t - self.win:
            self.hist.popleft()
        gs = [h[1] for h in self.hist]
        bs = [h[2] for h in self.hist]
        gmed = float(np.median(gs)) if gs else 0.0
        bmed = float(np.median(bs)) if bs else 0.0
        pre5 = gs[-5:]
        rpre = G / max(float(np.median(pre5)) if pre5 else 0.0, 0.5)
        if G >= self.cut_th and rpre >= self.ratio:
            self.pend.append({"t": t, "pt": self.prev_t, "G": G, "B": B, "post": []})
        for p in self.pend:
            if p["t"] < t:
                p["post"].append(G)
        while self.pend and len(self.pend[0]["post"]) >= self.post:
            self._decide_cut(self.pend.popleft())
        active = (G >= max(self.floor, 3 * gmed) or B >= max(self.bfloor, 3 * bmed)) \
            and not (G >= self.cut_th and rpre >= self.ratio)
        if active:
            if self.run is None:
                self.run = {"ref": self.prev, "pt": self.prev_t, "s": t, "e": t, "last": small, "miss": 0, "pk": G,
                            "pkb": B, "bmed": bmed}
            else:
                self.run.update(e=t, last=small, miss=0)
                self.run["pk"] = max(self.run["pk"], G)
                self.run["pkb"] = max(self.run["pkb"], B)
        elif self.run is not None:
            self.run["miss"] += 1
            if self.run["miss"] > self.gap:
                self._close_run()
        self.hist.append((t, G, B))
        self.prev, self.prev_t = small, t

    def _decide_cut(self, p) -> None:
        import numpy as np
        post = p["post"]
        rboth = p["G"] / max(float(np.median(post)) if post else 0.0, 0.5)
        kind = "컷" if rboth >= self.ratio else "급변"
        last = self.events[-1] if self.events else None
        if kind == "급변" and last and last["kind"] in ("급변", "컷") and p["t"] - last["e"] <= 1.0:
            last.update(e=p["t"], cnt=last["cnt"] + 1, pk=max(last["pk"], p["G"]), pkb=max(last["pkb"], p["B"]))
            return
        self.events.append({"kind": kind, "pt": p["pt"], "s": p["t"], "e": p["t"], "pk": p["G"], "pkb": p["B"], "cnt": 1})

    def _close_run(self) -> None:
        r, self.run = self.run, None
        import numpy as np
        net_g = float(np.abs(r["last"] - r["ref"]).mean())
        net_b = self._bmax(r["last"], r["ref"])
        if net_g >= self.grad_th and r["e"] - r["s"] >= 0.1:
            kind = "점진 전환"
        elif net_b >= self.part_th or net_g >= self.grad_th or net_b >= max(self.still_th, 10 * r["bmed"]):
            kind = "부분 변화"
        else:
            return
        self.events.append({"kind": kind, "pt": r["pt"], "s": r["s"], "e": r["e"], "pk": r["pk"], "pkb": r["pkb"], "cnt": 1})

    def finish(self):
        while self.pend:
            self._decide_cut(self.pend.popleft())
        if self.run is not None:
            self._close_run()
        out = []
        for e in sorted(self.events, key=lambda e: e["s"]):
            last = out[-1] if out else None
            if last and last["kind"] == "급변" and e["s"] - last["e"] <= 1.0:  # 급변 묶음 뒤 1초 안의 변화는 묶음에 넣음
                last.update(e=max(last["e"], e["e"]), cnt=last["cnt"] + e["cnt"], pk=max(last["pk"], e["pk"]),
                            pkb=max(last["pkb"], e["pkb"]))
                continue
            out.append(e)
        return out


def fmt_ms(sec: float) -> str:
    """초 → 'HH:MM:SS.mmm'(화면 변화 목록용)."""
    total_ms = int(round(sec * 1000))
    h, rem = divmod(total_ms, 3_600_000)
    m, rem = divmod(rem, 60_000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d}.{ms:03d}"


def change_label(e) -> str:
    """timeline.md에 붙일 짧은 표기."""
    span = f"~{fmt_ms(e['e'])}" if e["e"] > e["s"] else ""
    extra = f", {e['cnt']}회" if e["kind"] == "급변" and e["cnt"] > 1 else ""
    return f"{fmt_ms(e['s'])}{span} {e['kind']}{extra}"


def write_changes(changes, frames, info, meta, path: Path) -> None:
    """changes.md: 화면 변화 후보 목록."""
    from collections import Counter
    cnt = Counter(e["kind"] for e in changes)
    span = (f"{vts.fmt_ts(info['start'])}~{vts.fmt_ts(info['end'])}" if info.get("end")
            else f"전체({vts.fmt_ts(info['duration'])})")
    lines = [
        f"# 화면 변화 목록: {meta['title']}",
        "",
        f"- 원본: {meta['source']}",
        f"- 처리 구간: {span}. 이 구간의 모든 프레임 {info.get('decoded', 0)}장을 인접 프레임과 비교했다(64x36 회색조).",
        f"- 결과: 컷 {cnt['컷']}, 급변 {cnt['급변']}, 점진 전환 {cnt['점진 전환']}, 부분 변화 {cnt['부분 변화']} (합계 {len(changes)})",
        "- 최대 차이: 인접 프레임의 화면 전체 평균 차이 / 6x8 칸 가운데 가장 많이 바뀐 칸의 평균 차이(0~255).",
        "- 시각: '직전 프레임 → 첫 변화 프레임'(영상 전체 기준 PTS). 점진 전환·급변·부분 변화는 '~끝'까지가 변화 구간이다.",
        "- 종류: 컷=한 프레임에서 화면 전체가 바뀜 / 급변=충돌·흔들림처럼 큰 변화가 이어짐(1초 안 연속분 묶음) / "
        "점진 전환=디졸브·확대처럼 여러 프레임에 걸쳐 바뀜 / 부분 변화=자막 교체·그래픽·가림 시작처럼 화면 일부가 바뀜",
        "- 한계: 기계 판정 후보다. 무엇이 바뀌었는지(자막 문구, 가림 방식)는 이 목록이 알려 주지 않으므로 해당 시각의 원본 화면에서 확인한다. "
        "계속 움직이는 화면 안의 디졸브, 작은 글자 한두 개의 변화, 아주 옅은 블러는 놓칠 수 있다. "
        "목록에 없다는 것이 변화가 없었다는 뜻은 아니다.",
        "",
        "| 번호 | 종류 | 직전 → 첫 변화 | 끝 | 최대 차이(전체/부분) | 가까운 저장 프레임 |",
        "|---|---|---|---|---|---|",
    ]
    ft = [f["t"] for f in frames]
    for k, e in enumerate(changes, 1):
        near = ""
        if frames:
            j = min(range(len(ft)), key=lambda i: abs(ft[i] - e["s"]))
            near = f"f{frames[j]['n']:03d} ({vts.fmt_ts(ft[j])})"
        end = fmt_ms(e["e"]) if e["e"] > e["s"] else ""
        kind = e["kind"] + (f"({e['cnt']}회)" if e["kind"] == "급변" and e["cnt"] > 1 else "")
        lines.append(f"| {k} | {kind} | {fmt_ms(e['pt'])} → {fmt_ms(e['s'])} | {end} | {e['pk']:.1f} / {e['pkb']:.1f} | {near} |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def extract_frames(src: Path, frames_dir: Path, interval: float, threshold: float,
                   min_gap: float, max_frames: int, width: int, start: float = 0.0, end=None, detect_changes=True):
    """장면 전환 + 최대 간격 기준으로 프레임 저장. start·end(초)를 주면 그 구간만 읽는다. 반환: (frames, info).
    detect_changes가 참이면 모든 프레임을 ChangeDetector에 넣고 info['changes']에 변화 후보를 담는다(v5)."""
    import av
    import numpy as np

    frames_dir.mkdir(parents=True, exist_ok=True)
    with av.open(str(src)) as c:
        vs = c.streams.video[0]
        vs.thread_type = "AUTO"
        duration = float(c.duration) / 1e6 if c.duration else 0.0
        src_w, src_h = vs.codec_context.width, vs.codec_context.height
        r_end = min(end, duration) if (end and duration) else (end or duration)
        span = (r_end - start) if r_end else duration
        # 프레임이 상한을 넘지 않도록 간격 조정(구간을 지정하면 구간 길이 기준)
        if span and max_frames:
            interval = max(interval, span / (max_frames / 2))
            min_gap = max(min_gap, span / max_frames)
        out_w = min(width, src_w) if width else src_w
        out_h = int(round(src_h * out_w / src_w / 2)) * 2
        if start > 0:
            c.seek(int(start * 1_000_000))  # 앞쪽 키프레임으로 건너뜀. 정확한 시작 위치는 아래에서 걸러 맞춘다

        frames, last_small, last_t = [], None, None
        det = ChangeDetector() if detect_changes else None
        decoded = 0
        for frame in c.decode(vs):
            if frame.time is None:
                continue
            t = float(frame.time)
            if t < start:
                continue
            if r_end and t > r_end:
                break
            small = frame.reformat(width=64, height=36, format="gray").to_ndarray().astype(np.int16)
            decoded += 1
            if det is not None:
                det.feed(t, small)
            reason, diff = None, 0.0
            if last_small is None:
                reason = "시작"
            else:
                gap = t - last_t
                diff = float(np.abs(small - last_small).mean())
                if diff >= threshold and gap >= min_gap:
                    reason = "장면 전환"
                elif gap >= interval:
                    reason = "간격"
            if reason is None:
                continue
            n = len(frames) + 1
            name = f"f{n:03d}_{ts_file(t)}.png"
            rgb = frame.reformat(width=out_w, height=out_h, format="rgb24").to_ndarray()
            write_png(frames_dir / name, rgb)
            frames.append({"n": n, "t": t, "file": name, "reason": reason, "diff": diff})
            last_small, last_t = small, t

    # 설정값이 아니라 실제로 고른 프레임 시각(PTS) 사이의 최대 간격을 잰다. 구간 끝까지의 공백도 포함한다(2026-12-14).
    stops = [f["t"] for f in frames] + ([r_end] if r_end else [])
    gaps = [(b - a, a, b) for a, b in zip(stops, stops[1:])]
    head = (frames[0]["t"] - start) if frames else 0.0
    info = {"duration": duration, "size": f"{src_w}x{src_h}", "interval": interval, "min_gap": min_gap,
            "start": start, "end": r_end if (start > 0 or end) else None,
            "max_gap": max(gaps) if gaps else None, "head_gap": head,
            "decoded": decoded, "changes": det.finish() if det is not None else None}
    return frames, info


def build_timeline(frames, segments, info, meta, args, path: Path) -> None:
    dur = info["duration"]
    lines = [
        f"# 타임라인: {meta['title']}",
        "",
        f"- 원본: {meta['source']}",
        f"- 영상 길이: {vts.fmt_ts(dur)} / 해상도: {info['size']}",
        *([f"- 처리 구간: {vts.fmt_ts(info['start'])}~{vts.fmt_ts(info['end'])} (영상 전체가 아니다. 이 밖은 확인하지 않았다)"]
          if info.get("end") else []),
        f"- 전사: {meta['method']}",
        f"- 프레임: {len(frames)}장 (장면 전환 임계값 {args.scene_threshold}, 설정 최대 간격 {info['interval']:.2f}초, "
        f"설정 최소 간격 {info['min_gap']:.2f}초)",
        *([f"- 실측 최대 간격: {info['max_gap'][0]:.2f}초 ({vts.fmt_ts(info['max_gap'][1])}~{vts.fmt_ts(info['max_gap'][2])}), "
           f"처리 시작~첫 프레임 {info['head_gap']:.2f}초. 프레임 사이의 화면은 보지 않았다. "
           "저장 프레임에 없다는 것은 그 구간 전체에 없었다는 뜻이 아니며, 순간 노출·작은 글자는 원본에서 확인한다"]
          if info.get("max_gap") else []),
        *([f"- 화면 변화: 모든 프레임의 인접 차이로 찾은 후보 {len(info['changes'])}곳(컷 "
           f"{sum(e['kind'] == '컷' for e in info['changes'])}곳 포함)은 changes.md에 있고, 각 프레임 구간의 '화면 변화' 줄에도 적었다. "
           "기계 판정 후보이므로 무엇이 바뀌었는지는 원본 화면에서 확인한다"]
          if info.get("changes") is not None else []),
        f"- 생성 일시: {meta['extracted_at']}",
        "- 주의: " + ("외부 전사본의 화자 표기와 시각은 해당 서비스 값이며, 화면과 1~2초 어긋날 수 있다. 인명은 자막과 대조한다."
                     if meta.get("external") else "기계 전사본이며 화자 구분이 없다. 인용할 대사는 원 영상과 대조한다."),
        "",
    ]
    if info.get("end"):  # 구간 지정이면 그 밖의 발화는 타임라인에 넣지 않는다
        lo, hi = info["start"] - 3.0, info["end"] + 3.0
        segments = [s for s in segments if s[1] >= lo and s[0] <= hi]
    for i, fr in enumerate(frames):
        start = fr["t"]
        end = frames[i + 1]["t"] if i + 1 < len(frames) else (info["end"] if info.get("end") else max(dur, start))
        own = [s for s in segments if start <= s[0] < end or (i == 0 and s[0] < start)]
        ongoing = [s for s in segments if s[0] < start and s[1] > start and s not in own]
        reason = fr["reason"] + (f", 차이 {fr['diff']:.1f}" if fr["reason"] == "장면 전환" else "")
        lines.append(f"## f{fr['n']:03d} · {vts.fmt_ts(start)} ({reason})")
        lines.append("")
        lines.append(f"![](frames/{fr['file']})")
        lines.append("")
        if info.get("changes") is not None:
            # 이 프레임 다음부터 다음 저장 프레임까지 생긴 변화(이 프레임을 만든 변화 자체는 제외)
            inner = [e for e in info["changes"] if start < e["s"] < end]
            if inner:
                shown = "; ".join(change_label(e) for e in inner[:8])
                more = f" 외 {len(inner) - 8}곳(changes.md)" if len(inner) > 8 else ""
                lines.append(f"화면 변화(이 프레임 뒤~다음 저장 프레임 전, 저장 프레임에 없음): {shown}{more}")
                lines.append("")
        lines.append(f"전사({vts.fmt_ts(start)}~{vts.fmt_ts(end)}):")
        for s in ongoing:
            lines.append(f"- ↳ 이어지는 발화 [{vts.fmt_ts(s[0])}] {s[2][:40]}…")
        for s in own:
            lines.append(f"- [{vts.fmt_ts(s[0])}] {s[2]}")
        if not own and not ongoing:
            lines.append("- (전사 없음)")
        lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def main():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass

    p = argparse.ArgumentParser(description="영상에서 프레임 캡처 + 전사 타임라인 생성")
    p.add_argument("source", help="로컬 영상 파일 경로(mp4·wmv 등)")
    p.add_argument("-m", "--model", default="cohere-2b",
                   help="전사 모델. cohere-2b(기본, 램 부족 시 Nano 자동 전환)·cohere-nano, "
                        "또는 Whisper 모델(medium·large-v3 등)")
    p.add_argument("-l", "--language", default="ko", help="언어 코드(기본 ko)")
    p.add_argument("--interval", type=float, default=4.0, help="장면 전환이 없어도 프레임을 저장하는 최대 간격(초, 기본 4)")
    p.add_argument("--scene-threshold", type=float, default=30.0,
                   help="장면 전환 판정 기준(축소 회색조 평균 차이 0~255, 기본 30, 낮을수록 프레임 증가)")
    p.add_argument("--min-gap", type=float, default=1.0, help="프레임 사이 최소 간격(초, 기본 1)")
    p.add_argument("--max-frames", type=int, default=200, help="저장 프레임 상한(기본 200)")
    p.add_argument("--width", type=int, default=960, help="저장 PNG 폭(기본 960, 원본보다 크면 원본 크기)")
    p.add_argument("-d", "--outdir", default=str(DEFAULT_OUTDIR), help="출력 상위 폴더(기본: 스크립트 옆 output)")
    p.add_argument("--force", action="store_true", help="같은 이름의 출력 폴더가 있으면 묻지 않고 덮어씀")
    p.add_argument("--no-transcribe", action="store_true", help="전사 없이 프레임만 추출(설정 조정용)")
    p.add_argument("--start", help="처리 시작 시각(초, 분:초, 시:분:초). 긴 영상에서 쟁점 구간만 처리할 때")
    p.add_argument("--end", help="처리 끝 시각(같은 형식). 없으면 끝까지")
    p.add_argument("--transcript", help="외부 전사본(클로바노트 txt·srt 등). 주면 Whisper를 건너뛴다")
    p.add_argument("--no-changes", action="store_true",
                   help="화면 변화 목록(changes.md)을 만들지 않음(v4와 같은 출력)")
    args = p.parse_args()

    src = Path(args.source)
    if not src.exists():
        sys.exit(f"파일을 찾을 수 없습니다: {src}")
    try:
        t_start = parse_time(args.start) if args.start else 0.0
        t_end = parse_time(args.end) if args.end else None
    except ValueError as e:
        sys.exit(f"시각 형식이 맞지 않습니다: {e} (예: 90, 1:30, 01:02:03)")
    if t_end is not None and t_end <= t_start:
        sys.exit("--end는 --start보다 뒤여야 합니다.")
    ext_tr = Path(args.transcript) if args.transcript else None
    if ext_tr and not ext_tr.exists():
        sys.exit(f"전사본 파일을 찾을 수 없습니다: {ext_tr}")
    ranged = bool(args.start or args.end)
    # 구간을 지정하면 전체 처리 결과(같은 이름 폴더)를 지우지 않도록 구간 이름을 붙인 폴더에 저장한다
    tag = f"_구간{ts_file(t_start)}~{ts_file(t_end) if t_end else '끝'}" if ranged else ""
    out_dir = Path(args.outdir) / (src.stem + tag)
    if out_dir.exists():
        if not args.force:
            msg = f"출력 폴더가 이미 있습니다: {out_dir}"
            try:
                ans = input(f"{msg}\n덮어쓸까요? (y/N) ") if sys.stdin.isatty() else ""
            except EOFError:
                ans = ""
            if ans.strip().lower() != "y":
                sys.exit(f"중단했습니다. 덮어쓰려면 --force를 붙이세요. ({msg})")
        shutil.rmtree(out_dir / "frames", ignore_errors=True)

    meta = {"extracted_at": dt.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "source": str(src.resolve()), "title": src.stem + tag}

    print("[프레임 추출 중...]")
    frames, info = extract_frames(src, out_dir / "frames", args.interval, args.scene_threshold,
                                  args.min_gap, args.max_frames, args.width, t_start, t_end,
                                  detect_changes=not args.no_changes)
    meta["duration"] = vts.fmt_ts(info["duration"])
    if ranged and not frames:
        sys.exit("지정한 구간에서 프레임을 찾지 못했습니다. 시각이 영상 길이 안인지 확인하세요.")
    by = {}
    for f in frames:
        by[f["reason"]] = by.get(f["reason"], 0) + 1
    print(f"  프레임 {len(frames)}장 저장 ({', '.join(f'{k} {v}' for k, v in by.items())})")
    if info.get("changes") is not None:
        write_changes(info["changes"], frames, info, meta, out_dir / "changes.md")
        print(f"  화면 변화 후보 {len(info['changes'])}곳 → {out_dir / 'changes.md'}")
    elif (out_dir / "changes.md").exists():
        (out_dir / "changes.md").unlink()  # 이전 실행의 목록이 남아 새 결과로 오인되지 않게

    segments = []
    if args.no_transcribe:
        meta["method"] = "전사 생략(--no-transcribe)"
    elif ext_tr:
        segments, meta["method"] = parse_external_transcript(ext_tr)
        meta["external"] = True
        print(f"  {meta['method']}")
    else:
        save_stem = src.stem + tag
        if args.model in COHERE_MODELS:
            segments, meta["method"] = transcribe_cohere(src, args.model, t_start, t_end, out_dir)
        elif ranged:
            segments, meta["method"] = transcribe_range(str(src), args.model, args.language, t_start, t_end)
            save_stem = src.stem + tag
        else:
            segments, meta["method"] = vts.transcribe_with_whisper(str(src), args.model, args.language)
            save_stem = src.stem
        if segments:
            vts.save(segments, out_dir / save_stem, meta, with_srt=False)
        else:
            print("[경고] 추출된 전사가 없습니다. 타임라인은 프레임만으로 만듭니다.")

    tl = out_dir / "timeline.md"
    build_timeline(frames, segments, info, meta, args, tl)
    print(f"저장 완료: {tl}")


if __name__ == "__main__":
    main()
