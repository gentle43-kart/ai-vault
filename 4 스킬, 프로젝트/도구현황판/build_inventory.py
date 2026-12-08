# -*- coding: utf-8 -*-
"""도구 현황판 목록 수집 스크립트.

목적: 흩어진 바로가기·스킬·스크립트·지침을 모아 현황판 앱이 읽을 목록 파일을 만든다.
입력:
  - J:\\AI 작업\\01 실행 모음\\*.lnk 와 00 안내.md
  - J:\\AI 자료\\4 스킬, 프로젝트\\**\\SKILL.md (재귀), C:\\Users\\user\\.claude\\skills\\*\\SKILL.md
  - J:\\AI 자료\\4 스킬, 프로젝트\\_스킬_카탈로그.md
  - J:\\AI 자료\\4 스킬, 프로젝트\\*.py (루트만)
  - data\\보충메모.json (사람이 고친 값, 이 스크립트는 읽기만 함)
출력: data\\도구목록.json (임시 파일에 쓴 뒤 바꿔치기)
사용: python build_inventory.py          → 목록 파일 생성
      python build_inventory.py --check  → 파일을 쓰지 않고 요약만 출력
검증값(2026-12-08): 바로가기 14, 스킬 13(.venv 안의 fastapi 제외), 카탈로그 16행.
설계: 설계\\03_상세기술설계서.md 12~18절
"""
from __future__ import annotations

import base64
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

VERSION = "0.5"
HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
SKILL_ROOT = Path(r"J:\AI 자료\4 스킬, 프로젝트")
RUN_DIR = Path(r"J:\AI 작업\01 실행 모음")
USER_SKILLS = Path(os.path.expanduser(r"~\.claude\skills"))
CATALOG = SKILL_ROOT / "_스킬_카탈로그.md"
EXCLUDE_DIRS = {"_보관", "_to_delete", ".venv", "venv", "node_modules", ".git", "__pycache__", "site-packages"}
LNK_CATEGORY = {"1": "문서", "2": "자료", "3": "녹음", "4": "번역·스크랩", "5": "백업"}


def today_str(ts: float) -> str:
    return datetime.fromtimestamp(ts).strftime("%Y-%m-%d")


def md_table(text: str) -> list[dict]:
    """문서의 첫 번째 마크다운 표를 dict 목록으로 읽는다."""
    rows, header = [], None
    for line in text.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            if header and rows:
                break
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if header is None:
            header = cells
        elif all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        else:
            rows.append(dict(zip(header, cells)))
    return rows


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    m = re.match(r"\ufeff?---\s*\n(.*?)\n---", text, re.S)
    out = {}
    if not m:
        return out
    for line in m.group(1).splitlines():
        mm = re.match(r"([A-Za-z_]+):\s*(.*)$", line)
        if mm:
            v = mm.group(2).strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            out[mm.group(1)] = v
    return out


def pick_trigger(desc: str) -> str:
    quoted = re.findall(r"'([^']{2,60})'", desc)
    for q in quoted:
        if re.search(r"(줘|해|\?)$", q):
            return q
    return quoted[0] if quoted else ""


def first_sentence(desc: str, limit: int = 160) -> str:
    s = re.split(r"(?<=[.。])\s", desc, maxsplit=1)[0]
    return s if len(s) <= limit else s[: limit - 1] + "…"


def walk(root: Path, name: str):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in EXCLUDE_DIRS]
        if name in filenames:
            yield Path(dirpath) / name


def resolve_shortcuts(folder: Path) -> dict:
    """PowerShell WScript.Shell로 .lnk 대상을 한 번에 해석한다(S1 T4에서 검증)."""
    ps = (
        "[Console]::OutputEncoding=[Text.Encoding]::UTF8;"
        "$s=New-Object -ComObject WScript.Shell;"
        f"Get-ChildItem -LiteralPath '{folder}' -Filter *.lnk | ForEach-Object {{"
        "$l=$s.CreateShortcut($_.FullName);"
        "[pscustomobject]@{n=$_.Name;t=$l.TargetPath;a=$l.Arguments;w=$l.WorkingDirectory} }"
        " | ConvertTo-Json -Compress"
    )
    enc = base64.b64encode(ps.encode("utf-16-le")).decode()
    r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-EncodedCommand", enc],
                       capture_output=True, timeout=60)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.decode("utf-8", "replace")[:300])
    out = r.stdout.decode("utf-8", "replace").strip()
    data = json.loads(out) if out else []
    if isinstance(data, dict):
        data = [data]
    return {d["n"]: d for d in data}


def collect_shortcuts(errors: list) -> list[dict]:
    items = []
    guide = {}
    try:
        for row in md_table((RUN_DIR / "00 안내.md").read_text(encoding="utf-8")):
            name = row.get("바로가기", "")
            parts = [p.strip() for p in name.split(" / ")]
            prefix = parts[0].split(" - ")[0] + " - " if " - " in parts[0] else ""
            for i, p in enumerate(parts):
                key = p if i == 0 or " - " in p else prefix + p
                guide[key] = row
    except Exception as e:  # 안내 문서가 없어도 바로가기 수집은 계속한다
        errors.append(f"00 안내.md: {e}")
    try:
        targets = resolve_shortcuts(RUN_DIR)
    except Exception as e:
        errors.append(f"바로가기 해석: {e}")
        targets = {}
    for lnk in sorted(RUN_DIR.glob("*.lnk")):
        stem = lnk.stem
        m = re.match(r"(\d+)\s+(\S+)\s+-\s+(.+)$", stem)
        cat = LNK_CATEGORY.get(m.group(1), m.group(2)) if m else "미분류"
        name = m.group(3) if m else stem
        row = next((r for k, r in sorted(guide.items(), key=lambda kv: -len(kv[0])) if stem.startswith(k)), None)
        t = targets.get(lnk.name, {})
        target = t.get("t", "") or ""
        args = t.get("a", "") or ""
        loc = row.get("원래 위치", "").strip("`") if row else ""
        if loc in ("같은 곳", ""):
            loc = str(Path(target).parent) if target and Path(target).is_file() else target
        warnings = []
        if target and not Path(target).exists():
            warnings.append("경로 없음")
        if not target:
            warnings.append("대상 해석 안 됨")
        items.append({
            "id": "lnk:" + stem, "name": name, "kind": "program", "category": cat,
            "summary": row.get("하는 일", "") if row else "", "action": "run",
            "run_path": str(lnk), "target": target + ((" " + args) if args else ""),
            "location": loc, "trigger": "", "version": "",
            "updated": today_str(lnk.stat().st_mtime), "status": "", "confirm": False,
            "warnings": warnings, "sources": ["실행 모음"] + (["00 안내.md"] if row else []), "hidden": False,
        })
    return items


def collect_catalog(errors: list) -> dict:
    try:
        rows = md_table(CATALOG.read_text(encoding="utf-8"))
        return {r.get("항목", ""): r for r in rows if r.get("항목")}
    except Exception as e:
        errors.append(f"카탈로그: {e}")
        return {}


def collect_skills(catalog: dict, errors: list) -> list[dict]:
    found: dict[str, dict] = {}
    for root, where in ((SKILL_ROOT, "정본"), (USER_SKILLS, "설치본")):
        if not root.exists():
            errors.append(f"폴더 없음: {root}")
            continue
        for p in walk(root, "SKILL.md"):
            try:
                fm = frontmatter(p)
            except Exception as e:
                errors.append(f"{p}: {e}")
                continue
            name = fm.get("name") or p.parent.name
            rec = found.setdefault(name, {"fm": fm, "정본": None, "설치본": None})
            if rec[where] is None:
                rec[where] = p
            if where == "정본":
                rec["fm"] = fm
    items = []
    for name, rec in sorted(found.items()):
        fm = rec["fm"]
        desc = fm.get("description", "")
        main = rec["정본"] or rec["설치본"]
        cat = catalog.get(name)
        warnings = []
        if rec["정본"] is None:
            warnings.append("정본 없음(설치본만 있음)")
        if cat is None:
            warnings.append("카탈로그 미등록")
            if rec["설치본"] is None:
                warnings.append("설치 확인 안 됨")
        else:
            if cat.get("상태", "정상") != "정상":
                warnings.append("카탈로그 상태: " + cat.get("상태", ""))
            mc = re.match(r"(\d+)", cat.get("미커밋", "0"))
            if mc and int(mc.group(1)) > 0:
                warnings.append(f"미커밋 {mc.group(1)}개")
        items.append({
            "id": "skill:" + name, "name": name, "kind": "skill", "category": "미분류",
            "summary": first_sentence(desc), "description": desc, "action": "copy",
            "run_path": "", "target": str(main), "location": str(main.parent),
            "installed": str(rec["설치본"]) if rec["설치본"] else "",
            "trigger": pick_trigger(desc), "version": cat.get("버전", "") if cat else fm.get("version", ""),
            "updated": today_str(main.stat().st_mtime), "status": cat.get("상태", "") if cat else "미등록",
            "confirm": False, "warnings": warnings,
            "sources": [w for w in ("정본", "설치본") if rec[w]] + (["카탈로그"] if cat else []), "hidden": False,
        })
    return items


def collect_guides(catalog: dict, skill_names: set) -> list[dict]:
    items = []
    for name, row in catalog.items():
        if name in skill_names:
            continue
        loc = SKILL_ROOT / row.get("정본 위치", "")
        docs = re.split(r"<br>", row.get("정본 문서", ""))
        first = docs[0].strip() if docs and docs[0].strip() not in ("", "-") else ""
        target = Path(first) if first and Path(first).is_absolute() else (loc / first if first else loc)
        warnings = [] if target.exists() else ["경로 없음"]
        items.append({
            "id": "guide:" + name, "name": name, "kind": "guide", "category": "지침",
            "summary": "정본 문서: " + ", ".join(d.strip() for d in docs if d.strip() not in ("", "-")) if first else "",
            "action": "view", "run_path": "", "target": str(target), "location": str(loc),
            "trigger": "", "version": row.get("버전", ""),
            "updated": today_str(target.stat().st_mtime) if target.exists() else "",
            "status": row.get("상태", ""), "confirm": False, "warnings": warnings,
            "sources": ["카탈로그"], "hidden": False,
        })
    return items


def collect_scripts() -> list[dict]:
    items = []
    for p in sorted(SKILL_ROOT.glob("*.py")):
        text = p.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"input\(\s*[\"'](.+?)[\"']", text)
        items.append({
            "id": "py:" + p.stem, "name": p.stem.replace("_", " "), "kind": "script", "category": "문서",
            "summary": ("실행하면 묻는 내용: " + m.group(1)) if m else "", "action": "run",
            "run_path": str(p), "target": str(p), "location": str(p.parent), "trigger": "",
            "version": "", "updated": today_str(p.stat().st_mtime), "status": "", "confirm": False,
            "warnings": [], "sources": ["루트 스크립트"], "hidden": False,
        })
    return items


SCHED_STATE = {"Ready": "사용 중", "Disabled": "사용 안 함", "Running": "실행 중", "Queued": "대기"}
# 예약 작업 상태를 읽는 PowerShell(읽기 전용). 앱도 같은 내용을 카드를 열 때 실행해 최신 상태를 보여 준다.
SCHED_PS = (
    "[Console]::OutputEncoding=[Text.Encoding]::UTF8;"
    "$n=@({names});"
    "Get-ScheduledTask | Where-Object {{ $n -contains $_.TaskName }} | ForEach-Object {{"
    "$i=$_ | Get-ScheduledTaskInfo; $a=$_.Actions | Select-Object -First 1; $t=$_.Triggers | Select-Object -First 1;"
    "[pscustomobject]@{{n=$_.TaskName; s=[string]$_.State;"
    "next=$(if($i.NextRunTime){{$i.NextRunTime.ToString('yyyy-MM-dd HH:mm')}}else{{''}});"
    "last=$(if($i.LastRunTime -and $i.LastRunTime.Year -gt 2000){{$i.LastRunTime.ToString('yyyy-MM-dd HH:mm')}}else{{''}});"
    "res=$i.LastTaskResult; exe=$a.Execute; arg=$a.Arguments; rep=$(if($t){{[string]$t.Repetition.Interval}}else{{''}})}} }}"
    " | ConvertTo-Json -Compress"
)


def human_interval(iso: str) -> str:
    """작업 스케줄러의 반복 간격(ISO 8601, 예: PT5M, PT1H30M, P1D)을 '5분'·'1시간 30분'·'1일'로 바꾼다."""
    m = re.fullmatch(r"P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?", (iso or "").strip())
    if not m or not any(m.groups()):
        return iso or ""
    return " ".join(f"{int(v)}{u}" for v, u in zip(m.groups(), ("일", "시간", "분", "초")) if v and int(v))


def ps_quote_list(names: list[str]) -> str:
    return ",".join("'" + n.replace("'", "''") + "'" for n in names)


def collect_scheduled(errors: list) -> list[dict]:
    """보충메모 scheduled에 적은 예약 작업을 보기 전용 항목으로 만든다(P1). 실행·수정은 하지 않는다."""
    try:
        notes = json.loads((DATA / "보충메모.json").read_text(encoding="utf-8-sig"))
    except Exception:
        return []
    names = [n for n in notes.get("scheduled") or [] if isinstance(n, str) and n]
    if not names:
        return []
    ps = SCHED_PS.format(names=ps_quote_list(names))
    try:
        enc = base64.b64encode(ps.encode("utf-16-le")).decode()
        r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-EncodedCommand", enc],
                           capture_output=True, timeout=60)
        if r.returncode != 0:
            raise RuntimeError(r.stderr.decode("utf-8", "replace")[:300])
        out = r.stdout.decode("utf-8", "replace").strip()
        data = json.loads(out) if out else []
        if isinstance(data, dict):
            data = [data]
    except Exception as e:
        errors.append(f"예약 작업 읽기 실패: {e}")
        return []
    found = {d["n"]: d for d in data}
    items = []
    for n in names:
        d = found.get(n)
        warnings = []
        if d is None:
            warnings.append("예약 작업 없음")
            d = {}
        elif d.get("res") not in (0, None) and d.get("last"):
            warnings.append(f"마지막 실행 결과 코드 {d['res']}")
        cmd = " ".join(x for x in (d.get("exe") or "", d.get("arg") or "") if x)
        rep = human_interval(d.get("rep") or "")
        items.append({
            "id": "task:" + n, "name": n, "kind": "scheduled", "category": "예약 작업",
            "summary": ("반복 간격 " + rep + ". " if rep else "") + ("실행 내용: " + cmd if cmd else ""),
            "action": "view", "run_path": "", "target": "", "location": "", "trigger": "",
            "version": "", "updated": "", "status": SCHED_STATE.get(d.get("s", ""), d.get("s", "")),
            # 사용 안 함 상태에서도 스케줄러가 다음 실행 시각을 돌려주지만 실제로는 실행되지 않으므로 비운다.
            "next_run": "" if d.get("s") == "Disabled" else d.get("next", ""), "last_run": d.get("last", ""),
            "last_result": "" if d.get("res") is None else str(d.get("res")),
            "confirm": False, "warnings": warnings, "sources": ["보충메모 scheduled", "작업 스케줄러"], "hidden": False,
        })
    return items


DEFAULT_ENV = {
    "skill": "Claude Code(이 PC). 문구를 복사해 Claude Code 대화창에 붙여 넣으면 스킬이 실행된다",
    "program": "Windows(이 PC). [실행]을 누르면 바로 실행된다",
    "script": "Windows(이 PC)의 Python 3.12. [실행]하면 콘솔 창이 열리고 폴더 경로를 묻는다",
    "guide": "",
    "scheduled": "Windows 작업 스케줄러(이 PC). 현황판은 상태만 보여 주고 실행·수정하지 않는다",
}


# 앱의 편집 화면에서 고칠 수 있는 필드. 보충메모로 덮어쓰기 전 수집값을 collected에 남겨 비교·되돌리기에 쓴다.
EDITABLE = ("name", "category", "trigger", "env", "hidden", "favorite")


def apply_notes(items: list[dict], errors: list) -> tuple[list[dict], list[str]]:
    path = DATA / "보충메모.json"
    if not path.exists():
        return items, []
    try:
        notes = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as e:
        errors.append(f"보충메모.json 읽기 실패(수집값만 사용): {e}")
        return items, []
    by_id = {it["id"]: it for it in items}
    orphans = []
    for iid, over in (notes.get("items") or {}).items():
        it = by_id.get(iid)
        if it is None:
            orphans.append(iid)
            continue
        for k, v in over.items():
            if k in ("id", "kind", "sources", "warnings", "collected"):
                continue
            if k in EDITABLE:
                it.setdefault("collected", {}).setdefault(k, it.get(k))
            if k == "target":
                it[k] = v
                it["warnings"] = [w for w in it["warnings"] if w != "경로 없음"] + ([] if Path(v).exists() else ["경로 없음"])
            else:
                it[k] = v
        it["sources"].append("보충메모")
    return items, orphans


def build() -> dict:
    errors: list[str] = []
    catalog = collect_catalog(errors)
    items = collect_shortcuts(errors)
    skills = collect_skills(catalog, errors)
    items += skills
    items += collect_guides(catalog, {s["name"] for s in skills})
    items += collect_scripts()
    items += collect_scheduled(errors)
    for it in items:  # 종류별 기본 사용 환경. 항목마다 다른 조건은 보충메모의 env로 덮어쓴다.
        it["env"] = DEFAULT_ENV.get(it["kind"], "")
        it["favorite"] = False  # 즐겨찾기(P2)는 보충메모의 favorite: true로만 켠다
    items, orphans = apply_notes(items, errors)
    kinds = {}
    for it in items:
        kinds[it["kind"]] = kinds.get(it["kind"], 0) + 1
    return {
        "schema": 1,
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "generator": f"build_inventory.py {VERSION}",
        "counts": {"전체": len(items), "경고": sum(1 for i in items if i["warnings"]), "종류": kinds,
                   "orphans": orphans},
        "errors": errors,
        "items": items,
    }


def write_json_atomic(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, path)


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    inv = build()
    c = inv["counts"]
    print(f"항목 {c['전체']}개 {c['종류']}, 경고 {c['경고']}개, 오류 {len(inv['errors'])}개")
    for e in inv["errors"]:
        print("  오류:", e)
    for o in c["orphans"]:
        print("  보충메모에만 있는 id:", o)
    if "--check" in sys.argv:
        for it in inv["items"]:
            w = (" ⚠ " + ", ".join(it["warnings"])) if it["warnings"] else ""
            print(f"  [{it['kind']}/{it['category']}] {it['name']} | {it['trigger'] or it['summary'][:40]}{w}")
        return 0
    write_json_atomic(DATA / "도구목록.json", inv)
    print("저장:", DATA / "도구목록.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
