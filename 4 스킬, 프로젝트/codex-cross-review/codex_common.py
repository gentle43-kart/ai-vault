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
import http.server
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

VAULT = Path(r"J:\AI 자료")
INDEXER_DIR = Path(r"J:\MCP\ai-vault-mcp")
TIMEOUT_SEC = 400
MODEL = "gpt-6.2-sol"   # 사용자 결정 2026-11-30(astra는 토큰 사용량이 많아 변경). 바꾸면 verify_tools()를 실제 Codex로 다시 확인한다

AUTO, NEEDS_APPROVAL, BLOCKED = "AUTO", "NEEDS_APPROVAL", "BLOCKED"
SOURCE_KINDS = ("vault", "official_web", "fictional", "other")

# 하나라도 없거나 꺼지지 않으면 실행하지 않는다.
REQUIRED_OFF = ("apps", "plugins", "browser_use", "browser_use_external", "computer_use", "in_app_browser",
                "image_generation", "multi_agent", "hooks", "shell_tool")
# 끄기를 요청하지만 꺼지지 않아도 되는 유일한 예외(사용자 승인 2026-11-30). 대신 verify_tools()로 실제 도구 목록을 확인한다.
TOLERATED_ON = ("unified_exec",)
# 이 버전에 있으면 함께 끈다.
OPTIONAL_OFF = ("browser_use_full_cdp_access", "view_image", "remote_plugin", "code_mode_host",
                "skill_search", "tool_suggest", "memories", "goals", "sleep_tool", "code_mode", "code_mode_only",
                "code_mode_interrupt", "multi_agent_v2")
# 비대화형 실행에서는 답할 사람이 없는 질문 도구만 허용한다(뒤의 두 개는 같은 도구를 묶음 안에 넣어 보내는 형식).
ALLOWED_TOOLS = {"request_user_input", "additional_tools/functions(namespace)",
                 "additional_tools/functions/request_user_input"}
# 모델 정보에서 도구를 켜는 항목만 끈 제한본. 차단 옵션만으로는 어느 모델에서도 exec 등이 남는다(2026-11-30 확인).
MODEL_LIMITS = {"tool_mode": "direct", "multi_agent_version": "disabled", "shell_type": "disabled",
                "apply_patch_tool_type": None, "experimental_supported_tools": [], "supports_search_tool": False}
# 점검에 필요 없는 자동 첨부 내용을 뺀다(사용자 결정 2026-11-30). 개인 지침(~/.codex/AGENTS.md)과 Codex 기본 지침 등은 남는다.
CONTEXT_OFF = ("skills.include_instructions=false", "include_environment_context=false")
# 확인용 요청에 이 표시가 하나라도 있으면 위 옵션이 듣지 않은 것으로 보고 중단한다(\는 /로 바꿔 비교).
CONTEXT_MARKS = (("스킬 목록", ("<skills_instructions>", ".codex/skills")),
                 ("실행 환경 정보", ("<environment_context>", "codex_check_")))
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
    tolerated = [f for f in TOLERATED_ON if f in known]
    flags = [x for f in targets + tolerated for x in ("--disable", f)]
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
            if item.get("type") == "error":
                raise SafetyError("Codex 경고가 있어 답변을 버림: " + str(item.get("message"))[:200])
            if item.get("type") not in ALLOWED_ITEMS:
                raise SafetyError(f"도구 사용 등 허용하지 않은 항목({item.get('type')})이 있어 답변을 버림. 이미 실행된 동작은 되돌릴 수 없음")
            if kind == "item.completed" and item.get("type") == "agent_message":
                answer = item.get("text", "")
        if kind == "turn.completed":
            usage, done = ev.get("usage") or {}, True
    if not done or not answer.strip():
        raise SafetyError("정상적으로 끝난 답변이 없음")
    return answer, usage


def cached_models():
    """Codex가 저장해 둔 모델 정보(로그인 정보 아님)를 읽는다."""
    try:
        path = Path.home() / ".codex" / "models_cache.json"
        models = json.loads(path.read_text(encoding="utf-8"))["models"]
        if not any(m["slug"] == MODEL for m in models):
            raise KeyError(MODEL)
        return models
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise SafetyError(f"모델 정보를 확인할 수 없음({type(e).__name__}). Codex 앱을 한 번 실행한 뒤 다시 시도")


def write_catalog(models, folder):
    """제한본을 파일로 만든다. 도구 확인과 실제 실행이 이 파일을 함께 쓴다."""
    model = dict(next(m for m in models if m["slug"] == MODEL), **MODEL_LIMITS)
    model.pop("multi_agent_reasoning_effort", None)
    path = Path(folder) / "model_catalog.json"
    path.write_text(json.dumps({"models": [model]}, ensure_ascii=False), encoding="utf-8")
    return path.as_posix()


def exec_args(codex, flags, catalog, work, extra=()):
    """도구 확인과 실제 실행이 함께 쓰는 명령. extra는 확인용 로컬 서버 설정에만 쓴다."""
    return [codex, "exec", "--ignore-user-config", "--ignore-rules", "--ephemeral", "--skip-git-repo-check",
            "-s", "read-only", "-m", MODEL, "-c", "model_catalog_json=" + json.dumps(catalog, ensure_ascii=False),
            "-c", 'web_search="disabled"', *(x for o in CONTEXT_OFF for x in ("-c", o)),
            *flags, *extra, "-C", work, "--json", "-"]


def offered_tools(body):
    """Codex가 모델에 보낸 요청에서 도구 이름을 모두 꺼낸다(하위 도구 포함). 모르는 구조가 있으면 중단한다."""
    if not isinstance(body, dict) or body.get("model") != MODEL:
        raise SafetyError("도구 확인 실패: 모델이 다르거나 요청 형식을 알 수 없음")

    def walk(tools, prefix=""):
        if not isinstance(tools, list):
            raise SafetyError("도구 확인 실패: 도구 목록 형식을 알 수 없음")
        for t in tools:
            if not isinstance(t, dict):
                raise SafetyError("도구 확인 실패: 도구 형식을 알 수 없음")
            name = prefix + str(t.get("name") or t.get("type") or "이름 없음")
            # 이름이 같아도 일반 함수가 아니면 허용 목록과 일치하지 않게 종류를 붙인다.
            yield name if t.get("type") == "function" else f"{name}({t.get('type')})"
            if "tools" in t:
                yield from walk(t["tools"], name + "/")

    found = list(walk(body.get("tools", [])))
    items = body.get("input")
    if not isinstance(items, list):
        raise SafetyError("도구 확인 실패: 입력 형식을 알 수 없음")
    for item in items:
        kind = item.get("type", "message") if isinstance(item, dict) else None
        if kind == "additional_tools":
            found += list(walk(item.get("tools"), "additional_tools/"))
        elif kind != "message" or "tools" in item:
            raise SafetyError(f"도구 확인 실패: 알 수 없는 입력 항목({kind})")
    return found


def attached_context(body):
    """빼기로 한 자동 첨부 내용 가운데 요청의 입력과 지침에 남은 것의 이름을 돌려준다."""
    text = json.dumps([body.get("instructions"), body.get("input")], ensure_ascii=False)
    text = text.replace("\\\\", "/").lower()
    return [name for name, marks in CONTEXT_MARKS if any(m in text for m in marks)]


def verify_tools(codex, flags, catalog, models, run=subprocess.run):
    """실제 실행과 같은 모델·제한본·차단 옵션으로 PC 안의 가짜 서버(127.0.0.1)에 연결해 제공되는 도구를 확인한다.
    가짜 서버는 도구가 포함된 원래 모델 정보(models)를 내주므로, 제한본이 적용되지 않으면 여기서 드러난다.
    업무 내용은 넣지 않는다. 확인하지 못하거나, 경고가 있거나, 허용하지 않은 도구나 빼기로 한 자동 첨부 내용이 있으면 중단한다.
    한계: 실제 실행은 OpenAI 서버에 연결하므로 도구 목록이 달라질 수 있다. 그래서 read_events()로 실행 기록도 확인한다."""
    seen, lookups = [], []
    original = json.dumps({"models": models}).encode("utf-8")

    class Handler(http.server.BaseHTTPRequestHandler):
        def _handle(self):
            raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
            if self.command == "POST":
                seen.append((self.path, self.headers.get("Authorization") is not None, raw))
                status, reply = 400, b'{"error":{"message":"local tool check","type":"invalid_request_error"}}'
            else:
                lookups.append(self.path)
                status, reply = 200, original
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(reply)))
            self.end_headers()
            self.wfile.write(reply)

        do_GET = do_POST = _handle

        def log_message(self, *args):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        url = f"http://127.0.0.1:{server.server_address[1]}/v1"
        extra = ["-c", 'model_provider="localcheck"',
                 "-c", f'model_providers.localcheck={{name="localcheck",base_url="{url}",wire_api="responses",'
                       "requires_openai_auth=false,request_max_retries=0,stream_max_retries=0,supports_websockets=false}",
                 "-c", "features.enable_request_compression=false"]
        env = dict(clean_env(), NO_PROXY="127.0.0.1,localhost")
        with tempfile.TemporaryDirectory(prefix="codex_check_") as work:
            try:
                result = run(exec_args(codex, flags, catalog, work, extra), input="도구 목록 확인", capture_output=True,
                             text=True, encoding="utf-8", errors="replace", timeout=90, env=env, cwd=work)
            except subprocess.TimeoutExpired:
                raise SafetyError("도구 확인 실패: 시간 초과")
    finally:
        server.shutdown()
        server.server_close()

    if lookups:
        raise SafetyError("도구 확인 실패: 제한본 대신 서버의 모델 정보를 조회함")
    if not seen:
        raise SafetyError("도구 확인 실패: 확인용 요청을 받지 못함")
    for line in result.stdout.splitlines():
        try:
            event = json.loads(line) if line.strip() else {}
        except ValueError:
            raise SafetyError("도구 확인 실패: 실행 기록을 해석할 수 없음")
        # 가짜 서버가 일부러 돌려준 오류(error, turn.failed)는 정상이며, 항목으로 나온 경고·도구 사용은 모두 실패로 본다.
        if str(event.get("type", "")).startswith("item."):
            item = event.get("item") or {}
            raise SafetyError("도구 확인 실패: " + str(item.get("message") or item.get("type"))[:200])
    for path, has_auth, raw in seen:
        if has_auth or not path.split("?")[0].endswith("/responses"):
            raise SafetyError("도구 확인 실패: 예상하지 못한 확인용 요청")
        try:
            body = json.loads(raw)
        except ValueError:
            raise SafetyError("도구 확인 실패: 확인용 요청을 해석할 수 없음")
        not_allowed = [t for t in offered_tools(body) if t not in ALLOWED_TOOLS]
        if not_allowed:
            raise SafetyError("허용하지 않은 도구가 제공되어 보내지 않음: " + ", ".join(not_allowed))
        attached = attached_context(body)
        if attached:
            raise SafetyError("빼기로 한 내용이 자동으로 붙어 보내지 않음: " + ", ".join(attached))


def run_isolated(prompt, codex=None):
    """도구 목록을 확인한 뒤 글만 보내고 답변만 받는다(빈 임시 폴더, 세션 저장 안 함)."""
    codex = codex or find_codex()
    flags = isolation_flags(codex)
    models = cached_models()
    with tempfile.TemporaryDirectory(prefix="codex_review_") as work, \
            tempfile.TemporaryDirectory(prefix="codex_model_") as model_dir:
        catalog = write_catalog(models, model_dir)
        verify_tools(codex, flags, catalog, models)
        args = exec_args(codex, flags, catalog, work)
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
