# -*- coding: utf-8 -*-
"""
목적: Codex에 내용을 보내는 도구들의 공통 안전장치(등급 판정, 금지 정보 검사, 승인 확인값, 격리 실행).
입력: 출처 목록, 보낼 글 전체.
출력: 판정(AUTO / NEEDS_APPROVAL / BLOCKED)과 격리 실행 결과.
검증: test_offline.py (외부 전송 없이 실행).

등급 판정은 자료창고 색인기(J:\\MCP\\ai-vault-mcp\\build_index.py)의 Registry.match()와 effective()를 그대로 쓴다.
불러오지 못하면 자동 전송하지 않고 승인을 받게 한다.
한계: 사람 이름이나 미공개 내용을 확실히 가려내지 못하며, 적힌 출처가 실제 출처인지 알 수 없다.
      승인은 스크립트가 아니라 SKILL.md의 절차(대화에서 사용자 확인)로 받는다.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

VAULT = Path(r"J:\AI 자료")
INDEXER_DIR = Path(r"J:\MCP\ai-vault-mcp")
TIMEOUT_SEC = 400

AUTO, NEEDS_APPROVAL, BLOCKED = "AUTO", "NEEDS_APPROVAL", "BLOCKED"
SOURCE_KINDS = ("vault", "official_web", "fictional", "other")

# 하나라도 없거나 꺼지지 않으면 실행하지 않는다.
REQUIRED_OFF = ("apps", "plugins", "browser_use", "browser_use_external", "computer_use", "in_app_browser",
                "image_generation", "multi_agent", "hooks", "shell_tool", "unified_exec")
# 이 버전에 있으면 함께 끈다.
OPTIONAL_OFF = ("browser_use_full_cdp_access", "view_image", "remote_plugin", "code_mode_host",
                "skill_search", "tool_suggest", "memories")
ALLOWED_ITEMS = {"agent_message", "reasoning"}
ALLOWED_EVENTS = {"thread.started", "turn.started", "turn.completed", "item.started", "item.updated", "item.completed"}

FORBIDDEN = (
    ("주민등록번호·외국인등록번호 형식", re.compile(r"(?<!\d)\d{6}[ \t]*[-–][ \t]*[1-8]\d{6}(?!\d)|(?<!\d)\d{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])[1-8]\d{6}(?!\d)")),
    ("전화번호 형식", re.compile(r"(?<![\d-])(?:\+?82[ .-]?)?0?1[016789][ .-]?\d{3,4}[ .-]?\d{4}(?![\d-])"
                          r"|(?<![\d-])0(?:2|[3-6]\d|70)[ .)-]{1,2}\d{3,4}[ .-]\d{4}(?![\d-])")),
    ("이메일 주소", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("카드번호 형식", re.compile(r"(?<!\d)\d{4}[ -]\d{4}[ -]\d{4}[ -]\d{4}(?!\d)")),
    ("인증키·비밀키 형식", re.compile(r"\bsk-[A-Za-z0-9_-]{16,}|\bgh[pousr]_[A-Za-z0-9]{20,}|\bAKIA[0-9A-Z]{16}\b|-----BEGIN [A-Z ]*PRIVATE KEY-----")),
)


class SafetyError(Exception):
    """안전 조건을 만족하지 못해 보내지 않거나 결과를 버려야 할 때."""


# ───────────── 등급 판정 ─────────────
def load_registry():
    """(Registry, effective) 또는 실패 시 None."""
    try:
        if str(INDEXER_DIR) not in sys.path:
            sys.path.insert(0, str(INDEXER_DIR))
        import build_index
        return build_index.Registry(str(VAULT / "SOURCE_REGISTRY.yaml")), build_index.effective
    except Exception:
        return None


def grade_source(src, registry):
    """출처 하나를 판정한다. 돌려주는 값: (자동 전송 가능 여부, 화면에 보일 설명)"""
    kind = src.get("kind")
    if kind == "official_web":
        url = str(src.get("url", ""))
        ok = re.match(r"https://[^\s/]+", url) is not None
        return ok, f"공식 공개자료 {url}" if ok else f"공식 웹주소를 확인할 수 없음: {url or '(없음)'}"
    if kind == "fictional":
        return True, "가상 예시(실제 업무 정보 없음)"
    if kind == "other":
        return False, f"{src.get('grade') or '등급 없음'} | {src.get('label') or '(설명 없음)'}"
    if kind != "vault":
        return False, f"알 수 없는 출처 종류: {kind}"

    rel = str(src.get("path", "")).replace("\\", "/").strip()
    if not rel or ".." in rel.split("/") or Path(rel).is_absolute() or ":" in rel or rel.startswith("/"):
        return False, f"자료창고 경로가 올바르지 않음: {rel or '(없음)'}"
    if registry is None:
        return False, f"등급 판정 기능을 불러오지 못함: {rel}"
    if not (VAULT / rel).is_file():
        return False, f"파일을 찾을 수 없음: {rel}"
    reg, effective = registry
    try:
        entry = reg.match(rel)
        if entry is None:
            return False, f"미등록 | {rel}"
        cls, remote_ok = effective(str(VAULT), rel, entry)
    except Exception as e:
        return False, f"등급 판정 실패({type(e).__name__}): {rel}"
    if cls == "public" and remote_ok:
        return True, f"public(확인 완료·원격 허용) | {rel}"
    if cls == "public":
        return False, f"public이지만 등급 확인 또는 원격 허용이 안 됨 | {rel}"
    return False, f"{cls or 'unknown'} | {rel}"


def find_forbidden(text):
    return [name for name, pattern in FORBIDDEN if pattern.search(text)]


def judge(sources, text, restricted, registry):
    """보낼 글 전체를 판정한다. 돌려주는 값: (판정, 이유 목록)"""
    if restricted is not False:
        return BLOCKED, ["개인정보·비밀 지정 자료·제3자의 비밀이 있거나, 없다고 확인하지 않음(restricted는 false여야 함)"]
    found = find_forbidden(text)
    if found:
        return BLOCKED, [f"금지 형식 발견: {n}" for n in found]
    if not sources:
        return NEEDS_APPROVAL, ["출처가 적혀 있지 않음"]
    graded = [grade_source(s, registry) for s in sources]
    reasons = [("자동 | " if ok else "승인 필요 | ") + desc for ok, desc in graded]
    return (AUTO if all(ok for ok, _ in graded) else NEEDS_APPROVAL), reasons


def fingerprint(text, verdict, reasons):
    """보낼 글과 판정 내용을 묶은 확인값. 하나라도 바뀌면 값이 달라진다."""
    raw = json.dumps([text, verdict, reasons], ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()[:16]


def check_permission(verdict, reasons, code, approved):
    if verdict == BLOCKED:
        raise SafetyError("차단: " + " / ".join(reasons))
    if verdict == NEEDS_APPROVAL and approved != code:
        raise SafetyError("사용자 승인이 필요하거나, 승인한 뒤 내용·출처·등급이 바뀌었음(보내지 않음)")


# ───────────── Codex 격리 실행 ─────────────
def clean_env():
    """API 키 과금으로 바뀌지 않도록 관련 환경변수를 뺀다."""
    drop = ("OPENAI_", "CODEX_API", "CODEX_ACCESS", "AZURE_OPENAI")
    return {k: v for k, v in os.environ.items() if not k.upper().startswith(drop)}


def find_codex():
    base = Path(os.environ.get("LOCALAPPDATA", "")) / "OpenAI" / "Codex" / "bin"
    found = sorted(base.glob("*/codex.exe"), key=lambda p: p.stat().st_mtime, reverse=True) if base.is_dir() else []
    if not found:
        raise SafetyError("Codex 앱의 codex.exe를 찾지 못함(이 PC에 Codex 데스크톱 앱이 있는지 확인)")
    return str(found[0])


def _call(args):
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       timeout=60, env=clean_env(), stdin=subprocess.DEVNULL)
    return r.returncode, r.stdout, r.stderr


def parse_features(out):
    states = {}
    for line in out.splitlines():
        cols = line.split()
        if len(cols) >= 2 and cols[-1] in ("true", "false"):
            states[cols[0]] = cols[-1] == "true"
    return states


def isolation_flags(codex, call=_call):
    """로그인 방식을 확인하고, 실제로 꺼진 것을 확인한 차단 옵션만 돌려준다."""
    code, out, err = call([codex, "login", "status"])
    if code != 0 or "logged in using chatgpt" not in (out + err).lower():
        raise SafetyError("ChatGPT 구독 로그인이 확인되지 않음(API 키 과금을 막으려고 중단)")
    code, out, _ = call([codex, "features", "list"])
    known = parse_features(out)
    missing = [f for f in REQUIRED_OFF if f not in known]
    if code != 0 or missing:
        raise SafetyError("차단 설정을 확인할 수 없음: " + (", ".join(missing) or "기능 목록 조회 실패"))
    targets = list(REQUIRED_OFF) + [f for f in OPTIONAL_OFF if f in known]
    flags = [x for f in targets for x in ("--disable", f)]
    code, out, _ = call([codex, *flags, "features", "list"])
    after = parse_features(out)
    still_on = [f for f in targets if after.get(f) is not False]
    if code != 0 or still_on:
        raise SafetyError("꺼지지 않은 기능이 있음: " + (", ".join(still_on) or "확인 실패"))
    return flags


def read_events(stdout):
    """실행 기록을 확인한다. 답변과 추론 말고 다른 항목이 하나라도 있으면 답변을 버린다."""
    answer, usage, done = "", {}, False
    for line in stdout.splitlines():
        if not line.strip():
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            raise SafetyError("실행 기록을 해석할 수 없어 답변을 버림")
        kind = ev.get("type")
        if kind in ("turn.failed", "error"):
            raise SafetyError("Codex 실행 오류: " + json.dumps(ev, ensure_ascii=False)[:300])
        if kind not in ALLOWED_EVENTS:
            raise SafetyError(f"예상하지 못한 실행 기록({kind})이 있어 답변을 버림")
        if kind.startswith("item."):
            item = ev.get("item") or {}
            if item.get("type") not in ALLOWED_ITEMS:
                raise SafetyError(f"도구 사용 등 허용하지 않은 항목({item.get('type')})이 있어 답변을 버림. 이미 실행된 동작은 되돌릴 수 없음")
            if kind == "item.completed" and item.get("type") == "agent_message":
                answer = item.get("text", "")
        if kind == "turn.completed":
            usage, done = ev.get("usage") or {}, True
    if not done or not answer.strip():
        raise SafetyError("정상적으로 끝난 답변이 없음")
    return answer, usage


def run_isolated(prompt, codex=None):
    """글만 보내고 답변만 받는다(파일·명령·웹·외부 앱 차단, 빈 임시 폴더, 세션 저장 안 함)."""
    codex = codex or find_codex()
    flags = isolation_flags(codex)
    with tempfile.TemporaryDirectory(prefix="codex_review_") as work:
        args = [codex, "exec", "--ignore-user-config", "--ignore-rules", "--ephemeral", "--skip-git-repo-check",
                "-s", "read-only", "-c", 'web_search="disabled"', *flags, "-C", work, "--json", "-"]
        try:
            r = subprocess.run(args, input=prompt, capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=TIMEOUT_SEC, env=clean_env(), cwd=work)
        except subprocess.TimeoutExpired:
            raise SafetyError(f"{TIMEOUT_SEC}초 안에 끝나지 않아 중단(내용은 이미 전송됐을 수 있음)")
        answer, usage = read_events(r.stdout)
        if r.returncode != 0:
            raise SafetyError(f"Codex 종료 코드 {r.returncode}: {r.stderr[-300:]}")
        if any(Path(work).iterdir()):
            raise SafetyError("임시 폴더에 파일이 생겨 답변을 버림")
    return answer, usage
