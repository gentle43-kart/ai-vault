#!/usr/bin/env python3
"""
쟁점 구간만 Astra(gpt-6.3-astra)로 확인하는 도구  v1.1 (2026-12-14)

v1.1: codex.exe를 앱 설치 폴더(WindowsApps)까지 찾아 판이 가장 높은 것을 쓰고, 모델 제공 여부를
      캐시 파일 대신 그 실행 파일의 'debug models'(요청문 없이 목록만 받음)로 확인한다.
      옛 bin 폴더의 0.166.0-alpha는 목록에 6.3이 없어 서버가 거부했다(2026-12-14 15:32·15:40).

목적:
    방송내용 초안 작업에서 로컬 video_to_draft.py로 전체 재료를 만든 뒤, 쟁점 구간(가림 방식, 겹친 발언,
    사투리·비명, 경계에서 잘린 문장, 짧은 자막)만 잘라 Codex CLI의 Astra에 확인을 맡긴다.
    결과는 초안의 '단서'이며, 안건에 쓸 사실은 원본에서 다시 확인한다(도입안_검토.md 8절, 사용자 결정 2026-12-14).

전송 원칙(사용자 결정 2026-12-14, 안건별 승인):
    - 옵션 없이 실행하면 보낼 구간 목록(원본 시각·길이·합계·선정 이유)과 요청문을 보여 주기만 하고 끝난다.
    - 실제 전송은 --run과 --approval(사용자 승인 문구)을 함께 줄 때만 한다. 터미널에서 직접 실행하면 y/N도 한 번 더 묻는다.
    - 승인받은 범위를 넘는 구간 추가·전체 영상 전송은 다시 승인받는다. 선정 이유(--seg의 설명)는 요청문에 넣지 않는다.

호출 방식(시험 0~2단계와 같음):
    codex exec -m gpt-6.3-astra -s read-only --ephemeral --skip-git-repo-check --json
    --disable memories·plugins·apps·browser_use·computer_use·remote_plugin, -c web_search="disabled"
    구간 파일(C1.mp4…)만 있는 임시 폴더에서 실행하고, 끝나면 임시 폴더를 지운다.
    실행 전에 ChatGPT 로그인(API 키 과금 아님)과 기능 차단 상태를 확인하고, 하나라도 다르면 중단한다.

사용법(이 파일이 있는 폴더에서):
    py -3.12 astra_check.py "영상.mp4" --seg "0:58-1:32 영정 블러 범위" --seg "1:55-2:45 블랙박스 사투리·비명"
        → 계획만 출력(전송 없음)
    py -3.12 astra_check.py "영상.mp4" --seg ... --cut-only
        → 구간을 임시 폴더에 잘라 길이만 확인하고 지움(전송 없음)
    py -3.12 astra_check.py "영상.mp4" --seg ... --run --approval "2026-12-15 사용자 승인: 구간 3개 210초"
        → 전송·실행
    py -3.12 astra_check.py "영상.mp4" --suggest "output\\영상\\changes.md"
        → video_to_draft.py v5의 화면 변화 목록에서 구간 후보를 제안만 함

출력(--run): output\\astra\\<영상이름>_<YYYYMMDD-HHMM>\\
    요청문.txt   보낸 요청문 그대로
    응답.md      Astra 답변(머리에 '단서' 표시)
    기록.json    구간·승인 문구·모델·옵션·소요 시간·토큰 사용량·실행한 명령 목록

의존성: av(PyAV), numpy. Codex 데스크톱 앱의 codex.exe(C:\\Program Files\\WindowsApps\\OpenAI.Codex_*\\app\\resources,
        %LOCALAPPDATA%\\OpenAI\\Codex\\bin 가운데 판이 가장 높은 것).
"""
import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
OUT_ROOT = SCRIPT_DIR / "output" / "astra"
MODEL = "gpt-6.3-astra"
DISABLE = ("memories", "plugins", "apps", "browser_use", "computer_use", "remote_plugin")
TIMEOUT_SEC = 1800      # 2단계(224초 분량)는 636초 걸렸다
WARN_TOTAL_SEC = 300    # 도입안 기준: 한 안건의 쟁점 구간은 2~5분

PROMPT_TEMPLATE = """이 폴더의 {files}만 사용하세요({desc}의 일부 구간). 이 폴더 밖의 파일은 읽지 말고, 웹도 쓰지 마세요. 파일을 만들거나 고치지 마세요.

{which} 원본 영상의 다음 구간을 잘라 낸 것입니다. 모든 시각은 원본 기준(파일 시작 시각 + 파일 안 시각)으로 적어 주세요.
- {offsets}

지정 구간에서 직접 확인한 사실만 원본 시간순으로 적어 주세요. 발언과 화면 자막을 분리하고, 화자 근거·동작·편집·효과음·겹침·무음을 구별해 주세요. 전환은 마지막 이전 화면과 첫 다음 화면 사이로 표시해 주세요. 받지 못한 음성·화면, 불확실한 부분과 재확인 구간을 명시해 주세요. 도구 기록이 없으면 표본 간격은 확인 불가로 두세요. 위반 판단과 제재 의견은 제외해 주세요.

다음을 반드시 포함해 주세요.
- 구간별 전체 발언의 축자 전사(사투리·비명 포함, 들리는 그대로). 들리지 않거나 불확실한 말은 [불명확]. 두 사람 이상이 겹쳐 말하면 겹침으로 표시
- 화면 자막(하단 제목 자막, 영상 속 대화 자막, 인터뷰 글 자막)의 문구와 등장·교체 시점
- 얼굴·개인정보 가림의 위치·시점·방식(부드러운 블러인지, 사각형 모자이크인지)과, 확대·재촬영·충돌·초점에 따른 자연적 화질 저하의 구분
{focus}
맨 앞에 다음을 먼저 적어 주세요.
1. 소리를 실제로 들었는지(직접 오디오 입력인지, 도구로 변환한 것인지, 받지 못했는지)
2. 화면을 어떤 방식으로 봤는지(프레임을 몇 초 간격으로 몇 장 뽑아 봤는지)
3. 사용한 도구·명령 목록
"""


def parse_time(s: str) -> float:
    """'90', '1:30', '01:02:03', '1:30.5' → 초."""
    vals = [float(x) for x in s.strip().replace(",", ".").split(":")]
    if not 1 <= len(vals) <= 3:
        raise ValueError(s)
    sec = 0.0
    for v in vals:
        sec = sec * 60 + v
    return sec


def fmt(sec: float, hours: bool) -> str:
    """요청문·목록용 시각. 정수 초는 'MM:SS'(1시간 이상이면 'H:MM:SS'), 소수가 있으면 소수 첫째 자리까지."""
    whole = abs(sec - round(sec)) < 1e-6
    sec = round(sec) if whole else round(sec, 1)
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    ss = f"{int(s):02d}" if whole else f"{s:04.1f}"
    return f"{int(h)}:{int(m):02d}:{ss}" if hours else f"{int(m):02d}:{ss}"


def parse_seg(text: str):
    """'0:58-1:32 이유' → (58.0, 92.0, '이유')."""
    m = re.match(r"^\s*([\d:.,]+)\s*[-~]\s*([\d:.,]+)\s*(.*)$", text)
    if not m:
        raise ValueError(f"구간 형식이 맞지 않습니다: {text!r} (예: \"0:58-1:32 영정 블러 범위\")")
    a, b = parse_time(m.group(1)), parse_time(m.group(2))
    if b <= a:
        raise ValueError(f"구간 끝이 시작보다 앞입니다: {text!r}")
    return a, b, m.group(3).strip()


def video_duration(src: Path) -> float:
    import av
    with av.open(str(src)) as c:
        return float(c.duration) / 1e6 if c.duration else 0.0


def build_prompt(segs, desc: str, focus, hours: bool) -> str:
    names = [f"C{i}.mp4" for i in range(1, len(segs) + 1)]
    files = names[0] if len(names) == 1 else f"{names[0]}~{names[-1]}"
    which = "이 파일은" if len(names) == 1 else "각 파일은"
    offsets = " / ".join(f"{n} = {'원본 ' if i == 0 else ''}{fmt(a, hours)}~{fmt(b, hours)}"
                         for i, (n, (a, b, _)) in enumerate(zip(names, segs)))
    focus_txt = "".join(f"- {f}\n" for f in focus)
    return PROMPT_TEMPLATE.format(files=files, desc=desc, which=which, offsets=offsets, focus=focus_txt)


def print_plan(src: Path, segs, total: float, dur: float, hours: bool, prompt: str) -> None:
    print(f"원본: {src}")
    print(f"영상 길이: {fmt(dur, hours)}" if dur else "영상 길이: 확인 불가")
    print("보낼 구간(원본 시각 기준):")
    for i, (a, b, why) in enumerate(segs, 1):
        print(f"  C{i}  {fmt(a, hours)}~{fmt(b, hours)}  {b - a:5.1f}초  이유: {why or '(적지 않음)'}")
    print(f"합계: {total:.1f}초 ({len(segs)}구간)" + (f" / 영상 전체의 {total / dur * 100:.1f}%" if dur else ""))
    if total > WARN_TOTAL_SEC:
        print(f"[주의] 합계가 {WARN_TOTAL_SEC}초를 넘습니다. 도입안 기준(2~5분)보다 크므로 구간을 줄일 수 있는지 먼저 봅니다.")
    print("선정 이유는 요청문에 넣지 않습니다. 보낼 요청문 전문:")
    print("-" * 60)
    print(prompt.rstrip())
    print("-" * 60)


def cut_clips(src: Path, segs, work: Path):
    """구간을 C1.mp4…로 다시 인코딩해 자른다(시험 2단계 cut.py와 같은 방식: H.264 CRF 20, AAC 48kHz 스테레오).
    반환: [(이름, 첫 프레임 원본 시각, 영상 프레임 수, 파일 크기)]."""
    import av
    out = []
    for i, (a, b, _) in enumerate(segs, 1):
        name = f"C{i}.mp4"
        ic = av.open(str(src))
        vi = ic.streams.video[0]
        ai = ic.streams.audio[0] if ic.streams.audio else None
        ic.seek(int(max(0.0, a - 3) * 1e6))
        oc = av.open(str(work / name), "w")
        vo = oc.add_stream("libx264", rate=vi.average_rate)
        vo.width, vo.height, vo.pix_fmt = vi.codec_context.width, vi.codec_context.height, "yuv420p"
        vo.options = {"crf": "20"}
        ao = rs = None
        if ai is not None:
            ao = oc.add_stream("aac", rate=48000)
            ao.layout = "stereo"
            rs = av.AudioResampler(format="fltp", layout="stereo", rate=48000)
        first, nv, n_a = None, 0, 0
        streams = [vi] + ([ai] if ai is not None else [])
        for pk in ic.demux(*streams):
            for fr in pk.decode():
                if fr.time is None or fr.time < a or fr.time >= b:
                    continue
                if isinstance(fr, av.VideoFrame):
                    if first is None:
                        first = float(fr.time)
                    nf = av.VideoFrame.from_ndarray(fr.to_ndarray(format="yuv420p"), format="yuv420p")
                    nf.pts = None
                    for p in vo.encode(nf):
                        oc.mux(p)
                    nv += 1
                else:
                    for r in rs.resample(fr):
                        r.pts = n_a
                        n_a += r.samples
                        for p in ao.encode(r):
                            oc.mux(p)
            if pk.stream is vi and pk.pts is not None and float(pk.pts * vi.time_base) > b + 1:
                break
        for p in vo.encode():
            oc.mux(p)
        if ao is not None:
            for p in ao.encode():
                oc.mux(p)
        oc.close()
        ic.close()
        if not nv:
            raise SystemExit(f"{name}: 구간 {a}~{b}초에서 영상 프레임을 찾지 못했습니다.")
        out.append((name, first, nv, (work / name).stat().st_size))
    return out


def codex_version(exe: Path):
    """'codex-cli 0.177.4' → (0, 177, 4). 실행에 실패하면 None."""
    try:
        r = subprocess.run([str(exe), "--version"], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=30)
    except Exception:
        return None
    m = re.search(r"(\d+)\.(\d+)\.(\d+)", r.stdout)
    return tuple(int(x) for x in m.groups()) if r.returncode == 0 and m else None


def find_codex() -> Path:
    # 앱은 업데이트되며 WindowsApps 쪽 실행 파일을 쓰고, %LOCALAPPDATA% bin에는 옛 판이 남는다(2026-12-14 확인).
    # 서버는 클라이언트 판에 따라 모델 제공을 달리하므로 판이 가장 높은 실행 파일을 쓴다.
    pf = Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "WindowsApps"
    bases = [(pf, "OpenAI.Codex_*/app/resources/codex.exe"),
             (Path(os.environ.get("LOCALAPPDATA", "")) / "OpenAI" / "Codex" / "bin", "*/codex.exe")]
    found = []
    for base, pat in bases:
        try:
            found += list(base.glob(pat)) if base.is_dir() else []
        except OSError:
            pass
    ranked = sorted(((v, p) for p in found if (v := codex_version(p))), reverse=True)
    if not ranked:
        raise SystemExit("Codex 앱의 codex.exe를 찾지 못했습니다(WindowsApps\\OpenAI.Codex_*, %LOCALAPPDATA%\\OpenAI\\Codex\\bin).")
    return ranked[0][1]


def check_codex(codex: Path):
    """ChatGPT 로그인과 기능 차단을 확인한다. 반환: (버전, 끌 기능 옵션 목록)."""
    def call(args):
        r = subprocess.run([str(codex), *args], capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=60)
        return r.returncode, r.stdout + r.stderr
    _, ver = call(["--version"])
    code, out = call(["login", "status"])
    if code != 0 or "logged in using chatgpt" not in out.lower():
        raise SystemExit("ChatGPT 계정 로그인이 확인되지 않아 중단합니다(API 키 과금을 막기 위함).")
    flags = [x for f in DISABLE for x in ("--disable", f)]
    code, out = call([*flags, "features", "list"])
    state = {}
    for line in out.splitlines():
        parts = line.split()
        if len(parts) >= 2 and parts[-1] in ("true", "false"):
            state[parts[0]] = parts[-1] == "true"
    bad = [f for f in DISABLE if state.get(f) is not False]
    if code != 0 or bad:
        raise SystemExit("꺼지지 않은 기능이 있어 중단합니다: " + (", ".join(bad) or "기능 목록 조회 실패"))
    # 이 실행 파일이 서버에서 받은 모델 목록에 MODEL이 없으면 요청문도 보내지 않는다.
    # 'debug models'는 요청문 없이 목록만 받는다. 캐시 파일은 앱과 CLI가 번갈아 써서 판정이 틀렸다(2026-12-14 15:40).
    r = subprocess.run([str(codex), "debug", "models"], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=60)
    try:
        slugs = [m.get("slug") or m.get("id") for m in json.loads(r.stdout)["models"]]
    except Exception:
        raise SystemExit("모델 목록을 받지 못해 중단합니다(전송 없음): " + (r.stderr.strip()[-300:] or "응답 해석 실패"))
    if MODEL not in slugs:
        raise SystemExit(f"{MODEL}이(가) 이 계정의 Codex 모델 목록에 없어 중단합니다(전송 없음). "
                         f"목록: {', '.join(s for s in slugs if s)}. 다른 모델로 바꿀지는 사용자가 정합니다.")
    return ver.strip(), flags


def read_events(stdout: str):
    """--json 이벤트에서 답변·토큰 사용량·실행 명령을 뽑는다."""
    answer, usage, cmds, errors = "", {}, [], []
    for line in stdout.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        kind = ev.get("type")
        if kind in ("turn.failed", "error"):
            errors.append(json.dumps(ev, ensure_ascii=False)[:500])
        item = ev.get("item") or {}
        if kind == "item.completed":
            if item.get("type") == "agent_message":
                answer = item.get("text", "")
            elif item.get("type") == "command_execution":
                cmds.append(str(item.get("command", ""))[:300])
            elif item.get("type") == "error":
                errors.append(str(item.get("message"))[:300])
        if kind == "turn.completed":
            usage = ev.get("usage") or {}
    return answer, usage, cmds, errors


def suggest(changes_md: Path, pad: float = 3.0) -> None:
    """화면 변화 목록(video_to_draft.py v5)에서 구간 후보를 제안한다. 선정은 사람이 한다."""
    rows = []
    for line in changes_md.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*\d+\s*\|\s*([^|(]+?)(?:\((\d+)회\))?\s*\|\s*[\d:.]+\s*→\s*([\d:.]+)\s*\|\s*([\d:.]*)\s*\|", line)
        if m:
            s = parse_time(m.group(3))
            rows.append((m.group(1).strip(), s, parse_time(m.group(4)) if m.group(4) else s))
    if not rows:
        raise SystemExit(f"화면 변화 표를 찾지 못했습니다: {changes_md}")
    cand = []
    for kind, s, e in rows:   # 급변(충돌·흔들림) 앞뒤
        if kind == "급변":
            cand.append([s - 5, e + 5, "급변"])
    parts = [s for k, s, _ in rows if k == "부분 변화"]
    for i, s in enumerate(parts):   # 10초 안에 부분 변화가 3번 이상(자막 교체가 잦은 구간)
        group = [x for x in parts[i:] if x - s <= 10]
        if len(group) >= 3:
            cand.append([s - pad, group[-1] + pad, f"부분 변화 {len(group)}회/10초"])
    cand.sort()
    merged = []
    for a, b, why in cand:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
            if why not in merged[-1][2]:
                merged[-1][2] += ", " + why
        else:
            merged.append([max(0.0, a), b, why])
    hours = any(b >= 3600 for _, b, _ in merged)
    print(f"화면 변화 목록에서 고른 구간 후보 {len(merged)}개(제안일 뿐이며, 보낼 구간은 사람이 정함):")
    for a, b, _ in merged:
        n_part = sum(1 for k, s, _ in rows if k == "부분 변화" and a <= s <= b)
        n_jump = sum(1 for k, s, _ in rows if k == "급변" and a <= s <= b)
        why = ", ".join(x for x in (f"급변 {n_jump}" if n_jump else "", f"부분 변화 {n_part}" if n_part else "") if x)
        print(f"  --seg \"{fmt(round(a), hours)}-{fmt(round(b), hours)} {why}\"   ({b - a:.0f}초)")
    print("부분 변화가 잦은 곳은 자막 교체가 많은 곳일 뿐 쟁점이라는 뜻은 아니다. 스튜디오 대담 구간은 보통 빼도 된다.")
    print("가림 방식·겹친 발언·사투리·경계 절단처럼 화면 변화로 드러나지 않는 쟁점은 timeline.md와 원본을 보고 따로 고릅니다.")


def main():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass
    p = argparse.ArgumentParser(description="쟁점 구간만 잘라 Astra로 확인(기본은 계획 출력만)")
    p.add_argument("source", nargs="?", help="원본 영상 경로")
    p.add_argument("--seg", action="append", default=[],
                   help='구간과 선정 이유. 예: "0:58-1:32 영정 블러 범위"(여러 번 사용). 이유는 요청문에 넣지 않음')
    p.add_argument("--desc", default="실제 방송 프로그램 녹화",
                   help="요청문 첫 줄의 영상 설명(기본 '실제 방송 프로그램 녹화'). 방송사·날짜·민원 내용은 넣지 않는다")
    p.add_argument("--focus", action="append", default=[],
                   help="요청문에 덧붙일 확인 항목(여러 번 사용). 승인받을 요청문에 그대로 보인다")
    p.add_argument("--cut-only", action="store_true", help="구간을 임시 폴더에 잘라 확인만 하고 지움(전송 없음)")
    p.add_argument("--run", action="store_true", help="실제 전송·실행(--approval 필요)")
    p.add_argument("--approval", help="사용자 승인 문구(날짜와 승인 범위). 기록.json에 남긴다")
    p.add_argument("--suggest", metavar="CHANGES_MD", help="video_to_draft.py의 changes.md에서 구간 후보만 제안")
    p.add_argument("--timeout", type=int, default=TIMEOUT_SEC, help=f"Codex 실행 제한 시간(초, 기본 {TIMEOUT_SEC})")
    args = p.parse_args()

    if args.suggest:
        suggest(Path(args.suggest))
        return
    if not args.source or not args.seg:
        p.error("원본 영상과 --seg가 필요합니다(구간 후보만 보려면 --suggest).")
    src = Path(args.source)
    if not src.is_file():
        sys.exit(f"파일을 찾을 수 없습니다: {src}")
    try:
        segs = sorted(parse_seg(s) for s in args.seg)
    except ValueError as e:
        sys.exit(str(e))
    for (a1, b1, _), (a2, _, _) in zip(segs, segs[1:]):
        if a2 < b1:
            sys.exit(f"구간이 겹칩니다: {a1}~{b1}초와 {a2}초 시작. 합쳐서 하나로 적어 주세요.")
    dur = video_duration(src)
    if dur and segs[-1][1] > dur + 0.5:
        sys.exit(f"구간 끝({segs[-1][1]:.1f}초)이 영상 길이({dur:.1f}초)를 넘습니다.")
    hours = max(dur, segs[-1][1]) >= 3600
    total = sum(b - a for a, b, _ in segs)
    prompt = build_prompt(segs, args.desc, args.focus, hours)
    print_plan(src, segs, total, dur, hours, prompt)

    if not (args.run or args.cut_only):
        print("계획만 출력했습니다(전송 없음). 사용자가 위 목록을 승인하면 --run --approval \"승인 문구\"를 붙여 다시 실행합니다.")
        return
    if args.run:
        if not args.approval or not args.approval.strip():
            sys.exit("--run에는 --approval \"사용자 승인 문구(날짜·범위)\"가 필요합니다. 전송하지 않았습니다.")
        if sys.stdin.isatty():
            try:
                ans = input("위 구간을 OpenAI(Codex Astra)로 보냅니다. 진행할까요? (y/N) ")
            except EOFError:  # Windows 백그라운드 실행은 입력이 없어도 isatty가 참일 수 있다(2026-12-14 확인)
                ans = None
                print("\n입력을 받을 수 없는 실행 환경이라 --approval 문구로 확인을 대신합니다.")
            if ans is not None and ans.strip().lower() != "y":
                sys.exit("중단했습니다. 전송하지 않았습니다.")
        codex = find_codex()
        ver, flags = check_codex(codex)
        print(f"Codex {ver}, ChatGPT 로그인 확인, 끈 기능: {', '.join(DISABLE)}")

    work = Path(tempfile.mkdtemp(prefix="astra_"))
    try:
        print(f"[구간 자르기] 임시 폴더 {work}")
        clips = cut_clips(src, segs, work)
        for (name, first, nv, size), (a, b, _) in zip(clips, segs):
            print(f"  {name}: 첫 프레임 원본 {first:.3f}초(요청 시작 {a:.3f}초, 차이 {first - a:+.3f}), "
                  f"영상 {nv}프레임, {size / 1e6:.1f}MB")
        extra = [x.name for x in work.iterdir() if x.name not in {c[0] for c in clips}]
        if extra:
            sys.exit(f"임시 폴더에 구간 파일 말고 다른 파일이 있어 중단합니다: {extra}")
        if args.cut_only:
            print("자르기만 확인했습니다(전송 없음).")
            return

        stamp = dt.datetime.now().strftime("%Y%m%d-%H%M")
        out_dir = OUT_ROOT / f"{src.stem}_{stamp}"
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "요청문.txt").write_text(prompt, encoding="utf-8")
        cmd = [str(codex), "exec", "-m", MODEL, "-s", "read-only", "--ephemeral", "--skip-git-repo-check",
               *flags, "-c", 'web_search="disabled"', "-C", str(work), "--json", "-"]
        print(f"[Astra 실행] {MODEL}, 합계 {total:.1f}초. 2단계 시험(224초)은 약 10.6분 걸렸습니다.")
        t0 = time.time()
        try:
            r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace",
                               cwd=str(work), timeout=args.timeout)
            stdout, rc = r.stdout, r.returncode
            stderr_tail = r.stderr[-2000:]
        except subprocess.TimeoutExpired as e:
            stdout = (e.stdout or b"").decode("utf-8", "replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
            rc, stderr_tail = None, f"제한 시간 {args.timeout}초 초과"
        elapsed = time.time() - t0
        answer, usage, cmds, errors = read_events(stdout)
        record = {
            "도구": "astra_check.py v1.1", "실행 일시": stamp, "원본": str(src.resolve()),
            "승인": args.approval, "모델": MODEL, "codex 버전": ver,
            "옵션": cmd[1:-4] + ["-C", "<임시 폴더>", "--json", "-"],
            "구간": [{"파일": n, "원본 시작": a, "원본 끝": b, "길이": round(b - a, 3), "첫 프레임": round(f, 3),
                     "선정 이유": why} for (n, f, _, _), (a, b, why) in zip(clips, segs)],
            "합계 초": round(total, 3), "소요 초": round(elapsed, 1), "종료 코드": rc,
            "토큰": usage, "실행 명령": cmds, "오류": errors, "stderr 끝": stderr_tail if rc else "",
        }
        (out_dir / "기록.json").write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
        if answer.strip():
            head = (f"<!-- astra_check.py v1.1, {stamp}, {MODEL}, 구간 {len(segs)}개 {total:.1f}초. 승인: {args.approval} -->\n"
                    "> **단서(Astra 확인 결과).** 안건에 쓸 사실은 원본에서 다시 확인한다. "
                    "발언 인용·한두 프레임짜리 표시의 부재 단정·위반 판단에는 그대로 쓰지 않는다.\n\n")
            (out_dir / "응답.md").write_text(head + answer, encoding="utf-8")
        tok = (f"입력 {usage.get('input_tokens', 0):,}(캐시 {usage.get('cached_input_tokens', 0):,}), "
               f"출력 {usage.get('output_tokens', 0):,}") if usage else "기록 없음"
        print(f"소요 {elapsed:.0f}초, 토큰 {tok}, 실행 명령 {len(cmds)}개")
        if errors or not answer.strip():
            print("[경고] 정상 답변을 받지 못했습니다: " + ("; ".join(errors)[:500] or f"종료 코드 {rc}"))
        print(f"저장: {out_dir}")
        if errors or not answer.strip():
            sys.exitcode = 1
    finally:
        shutil.rmtree(work, ignore_errors=True)
        print(f"임시 폴더 삭제: {'완료' if not work.exists() else '실패, 직접 지워 주세요 → ' + str(work)}")


if __name__ == "__main__":
    main()
    sys.exit(getattr(sys, "exitcode", 0))
