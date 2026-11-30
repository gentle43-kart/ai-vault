# -*- coding: utf-8 -*-
"""
목적: 교차 점검 도구의 안전장치를 외부 전송 없이 시험한다(Codex 실행 함수는 가짜로 바꾼다).
실행: py -3.12 test_offline.py
"""
import contextlib
import http.client
import io
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import codex_common as cc
import cross_review as cr

PUBLIC = {"kind": "vault", "path": "2 data_csv/통계_csv/방송/기준본_분할_csv/18-25_part06.csv"}
OTHER = {"kind": "other", "label": "사용자 작성 메모", "grade": "unknown"}
REG = cc.load_registry()


def request(**kw):
    r = {"type": "general", "mode": "independent", "restricted": False, "question": "빠진 쟁점이 있는가?",
         "facts": [{"text": "시험용 사실", "status": "확인", "sources": [1]}],
         "supporting": "없음", "opposing": "없음", "references": "없음", "constraints": "없음",
         "sources": [PUBLIC]}
    r.update(kw)
    return r


def first_file(grade):
    """실제 자료창고에서 해당 등급의 파일 하나를 찾는다(경로만 사용, 내용은 읽지 않음)."""
    reg, effective = REG
    for e in reg.entries:
        target = cc.VAULT / e["_path"]
        files = [target] if target.is_file() else (p for p in target.rglob("*") if p.is_file()) if target.is_dir() else []
        for p in files:
            rel = p.relative_to(cc.VAULT).as_posix()
            hit = reg.match(rel)
            if hit and effective(str(cc.VAULT), rel, hit)[0] == grade:
                return rel
            break
    return None


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.sent = []
        self.patches = [
            mock.patch.object(cc, "run_isolated", side_effect=lambda p: (self.sent.append(p) or "시험 답변", {"input_tokens": 1, "output_tokens": 1})),
            mock.patch.object(cr, "LOG", self.dir / "log.csv"),
        ]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.tmp.cleanup()

    def save(self, req):
        path = self.dir / "req.json"
        path.write_text(json.dumps(req, ensure_ascii=False), encoding="utf-8")
        return str(path)

    def run_cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = cr.main(list(args))
        return code, out.getvalue(), err.getvalue()


class GradeTest(Base):
    def verdict(self, sources, text="시험", restricted=False, registry=REG):
        return cc.judge(sources, text, restricted, registry)[0]

    def test_registry_loaded(self):
        self.assertIsNotNone(REG, "자료창고 등급 판정 기능을 불러오지 못함")

    def test_public_auto(self):
        self.assertEqual(self.verdict([PUBLIC]), cc.AUTO)
        self.assertEqual(self.verdict([{"kind": "official_web", "url": "https://www.law.go.kr/"}]), cc.AUTO)
        self.assertEqual(self.verdict([{"kind": "fictional"}]), cc.AUTO)

    def test_internal_and_unknown_need_approval(self):
        for grade in ("internal", "unknown"):
            rel = first_file(grade)
            with self.subTest(grade=grade, rel=rel):
                if rel is None:
                    self.skipTest(f"{grade} 등급 파일이 없음")
                self.assertEqual(self.verdict([{"kind": "vault", "path": rel}]), cc.NEEDS_APPROVAL)
                self.assertEqual(self.verdict([PUBLIC, {"kind": "vault", "path": rel}]), cc.NEEDS_APPROVAL)

    def test_uncertain_need_approval(self):
        for s in (OTHER, {"kind": "vault", "path": "없는파일.md"}, {"kind": "vault", "path": "../밖.md"},
                  {"kind": "vault", "path": "C:/Windows/win.ini"}, {"kind": "vault", "path": "AGENTS.md"},
                  {"kind": "vault"}, {"kind": "official_web", "url": "http://example.com"}, {"kind": "x"}):
            with self.subTest(source=s):
                self.assertEqual(self.verdict([s]), cc.NEEDS_APPROVAL)
        self.assertEqual(self.verdict([]), cc.NEEDS_APPROVAL)
        self.assertEqual(self.verdict([PUBLIC], registry=None), cc.NEEDS_APPROVAL)

    def test_public_without_remote_needs_approval(self):
        reg = mock.Mock()
        reg.match.return_value = {}
        self.assertEqual(self.verdict([PUBLIC], registry=(reg, lambda *a: ("public", False))), cc.NEEDS_APPROVAL)

    def test_wiki_page_grade_wins(self):
        _, effective = REG
        entry = {"type": "wiki", "classification": "public", "remote_allowed": True}
        for body in ("---\nclassification: internal\n---\n", "---\nclassification: [깨짐\n---\n"):
            (self.dir / "p.md").write_text(body, encoding="utf-8")
            self.assertFalse(effective(str(self.dir), "p.md", entry)[1])

    def test_restricted_blocked(self):
        for value in (True, None, "false", 0):
            self.assertEqual(self.verdict([PUBLIC], restricted=value), cc.BLOCKED)

    def test_forbidden_patterns(self):
        for t in ("900101-1234567", "9001011234567", "010-1234-5678", "01012345678", "+82 10-1234-5678", "02-123-4567",
                  "031) 123-4567", "070-1234-5678", "someone@example.com", "1234-5678-1234-5678",
                  "sk-" + "a" * 24, "-----BEGIN PRIVATE KEY-----"):
            with self.subTest(text=t):
                self.assertEqual(self.verdict([PUBLIC], t), cc.BLOCKED)

    def test_case_numbers_not_forbidden(self):
        for t in ("2023-20-0133", "제2021-방송-16-0115호", "2020-광고-26-0319", "2021.05.25. 22:30~00:10", "20201228", "2022-07-0041"):
            with self.subTest(text=t):
                self.assertEqual(cc.find_forbidden(t), [])


class SendTest(Base):
    def code_of(self, path):
        return cr.prepare(path)[4]

    def test_public_sends_without_approval_and_logs_no_content(self):
        code, out, _ = self.run_cli("send", self.save(request(question="기록되면안되는질문")))
        self.assertEqual((code, len(self.sent)), (0, 1))
        log = (self.dir / "log.csv").read_text(encoding="utf-8-sig")
        self.assertNotIn("기록되면안되는질문", log)
        self.assertNotIn("시험 답변", log)

    def test_check_never_sends(self):
        self.run_cli("check", self.save(request()))
        self.assertEqual(self.sent, [])

    def test_other_requires_matching_approval(self):
        path = self.save(request(sources=[OTHER]))
        approved = self.code_of(path)
        for args in ((), ("--approved", "0" * 16)):
            self.assertEqual(self.run_cli("send", path, *args)[0], 2)
        self.assertEqual(self.sent, [])
        self.assertEqual(self.run_cli("send", path, "--approved", approved)[0], 0)
        self.assertEqual(len(self.sent), 1)

    def test_change_after_approval_is_refused(self):
        path = self.save(request(sources=[OTHER]))
        approved = self.code_of(path)
        for changed in (request(sources=[OTHER], question="빠진 쟁점이 있는가?!"),
                        request(sources=[dict(OTHER, grade="internal")])):
            self.assertEqual(self.run_cli("send", self.save(changed), "--approved", approved)[0], 2)
        self.assertEqual(self.sent, [])

    def test_blocked_even_with_approval(self):
        for req in (request(question="연락처 010-1234-5678"), request(restricted=True)):
            path = self.save(req)
            self.assertEqual(self.run_cli("send", path, "--approved", self.code_of(path))[0], 2)
        self.assertEqual(self.sent, [])

    def test_no_send_when_log_fails(self):
        with mock.patch.object(cr, "write_log", side_effect=PermissionError("잠김")):
            self.assertEqual(self.run_cli("send", self.save(request()))[0], 1)
        self.assertEqual(self.sent, [])

    def test_format_errors(self):
        bad = (request(mode="independent", opinion="의견"), request(mode="rebuttal"), request(opposing=""),
               request(type="x"), request(sources="x"), request(facts=[]),
               request(facts=[{"text": "사실", "status": "아마", "sources": [1]}]),
               request(facts=[{"text": "사실", "status": "확인", "sources": [2]}]),
               request(facts=[{"text": "사실", "status": "확인"}]), request(question="가" * (cr.MAX_CHARS + 1)))
        for req in bad:
            self.assertEqual(self.run_cli("send", self.save(req))[0], 2)
        self.assertEqual(self.sent, [])

    def test_prompt_hides_sources_and_law_has_no_level(self):
        prompt = cr.build_prompt(request(type="law"))
        self.assertNotIn("18-25_part06", prompt)
        self.assertIn("수위를 추천하거나 암시하지 마세요", prompt)
        self.assertNotIn("수위", cr.build_prompt(request(type="plan")))


class IsolationTest(unittest.TestCase):
    ALL = list(cc.REQUIRED_OFF)

    def fake(self, login="Logged in using ChatGPT", names=None, stuck=()):
        names = self.ALL if names is None else names

        def call(args):
            if "login" in args:
                return 0, "", login
            off = {args[i + 1] for i, a in enumerate(args) if a == "--disable"}
            return 0, "\n".join(f"{n} stable {'false' if n in off and n not in stuck else 'true'}" for n in names), ""
        return call

    def test_flags_ok(self):
        self.assertEqual(cc.isolation_flags("codex", self.fake()).count("--disable"), len(self.ALL))

    def test_only_unified_exec_is_tolerated(self):
        names = self.ALL + ["unified_exec", "goals"]
        flags = cc.isolation_flags("codex", self.fake(names=names, stuck=("unified_exec",)))
        self.assertIn("unified_exec", flags)
        self.assertEqual(cc.TOLERATED_ON, ("unified_exec",))
        with self.assertRaises(cc.SafetyError):
            cc.isolation_flags("codex", self.fake(names=names, stuck=("goals",)))

    def test_refuses_when_unsafe(self):
        for call in (self.fake(login="Logged in using an API key"), self.fake(login="Not logged in"),
                     self.fake(names=self.ALL[:-1]), self.fake(stuck=("shell_tool",))):
            with self.assertRaises(cc.SafetyError):
                cc.isolation_flags("codex", call)

    def test_events(self):
        def lines(*evs):
            return "\n".join(json.dumps(e) for e in evs)
        msg = {"type": "item.completed", "item": {"type": "agent_message", "text": "답"}}
        done = {"type": "turn.completed", "usage": {"input_tokens": 3}}
        self.assertEqual(cc.read_events(lines(msg, done)), ("답", {"input_tokens": 3}))
        tool = {"type": "item.started", "item": {"type": "command_execution"}}
        for bad in (lines(tool, msg, done), lines(msg), lines(done), lines({"type": "새기록"}, msg, done),
                    lines({"type": "turn.failed"}), "깨진 줄\n" + lines(msg, done),
                    lines({"type": "item.completed", "item": {"type": "error", "message": "경고"}}, msg, done),
                    lines({"type": "item.completed", "item": {"type": "web_search"}}, msg, done)):
            with self.assertRaises(cc.SafetyError):
                cc.read_events(bad)

    def test_api_keys_removed(self):
        with mock.patch.dict("os.environ", {"OPENAI_API_KEY": "x", "CODEX_API_KEY": "x"}):
            self.assertFalse({"OPENAI_API_KEY", "CODEX_API_KEY"} & set(cc.clean_env()))


class ToolCheckTest(unittest.TestCase):
    ASK = {"type": "function", "name": "request_user_input"}

    def body(self, **kw):
        b = {"model": cc.MODEL, "tools": [self.ASK], "input": [{"type": "message", "role": "user"}]}
        b.update(kw)
        return b

    def check(self, *bodies, path="/v1/responses", headers=None, stdout="", lookup=False):
        """가짜 Codex가 로컬 확인 서버로 요청을 보내게 한다."""
        def run(args, **kw):
            port = int(re.search(r"127[.]0[.]0[.]1:([0-9]+)", " ".join(args)).group(1))
            if lookup:
                c = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                c.request("GET", "/v1/models")
                c.getresponse().read()
                c.close()
            for b in bodies:
                c = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                c.request("POST", path, b if isinstance(b, bytes) else json.dumps(b).encode(), headers or {})
                c.getresponse().read()
                c.close()
            return mock.Mock(stdout=stdout)
        cc.verify_tools("codex", ["--disable", "shell_tool"], "catalog.json", [{"slug": cc.MODEL}], run)

    def test_allows_only_question_tool(self):
        self.check(self.body())
        self.check(self.body(tools=[]))
        group = {"type": "namespace", "name": "functions", "tools": [self.ASK]}
        self.check(self.body(tools=[], input=[{"type": "additional_tools", "tools": [group]}, {"type": "message"}]),
                   stdout='{"type":"thread.started"}\n{"type":"turn.failed"}\n')

    def test_refuses_on_warning_or_model_lookup(self):
        # 2026-11-30: 모델 정보 경고를 놓쳐 도구 목록을 잘못 확인한 적이 있다.
        warning = json.dumps({"type": "item.completed", "item": {"type": "error", "message": "Model metadata not found"}})
        for kw in ({"stdout": warning}, {"stdout": "깨진 기록"}, {"lookup": True}):
            with self.subTest(kw=kw), self.assertRaises(cc.SafetyError):
                self.check(self.body(), **kw)

    def test_catalog_turns_tools_off(self):
        source = {"slug": cc.MODEL, "tool_mode": "code_mode_only", "shell_type": "unified_exec",
                  "multi_agent_version": "v2", "multi_agent_reasoning_effort": "xhigh", "context_window": 1}
        with tempfile.TemporaryDirectory() as d:
            saved = json.loads(Path(cc.write_catalog([{"slug": "x"}, source], d)).read_text(encoding="utf-8"))["models"]
        self.assertEqual(len(saved), 1)
        self.assertEqual({k: saved[0][k] for k in cc.MODEL_LIMITS}, cc.MODEL_LIMITS)
        self.assertNotIn("multi_agent_reasoning_effort", saved[0])
        self.assertEqual(saved[0]["context_window"], 1)
        self.assertEqual(source["tool_mode"], "code_mode_only")

    def test_refuses_without_model_info(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(cc.Path, "home", return_value=Path(d)):
            (Path(d) / ".codex").mkdir()
            for text in (None, "깨짐", "{}", '{"models":[{"slug":"other"}]}'):
                if text is not None:
                    (Path(d) / ".codex" / "models_cache.json").write_text(text, encoding="utf-8")
                with self.subTest(text=text), self.assertRaises(cc.SafetyError):
                    cc.cached_models()

    def test_refuses_other_or_hidden_tools(self):
        fn = {"type": "function", "name": "exec"}
        group = {"type": "namespace", "name": "functions", "tools": [fn]}
        for b in (self.body(tools=[self.ASK, fn]), self.body(tools=[{"type": "web_search"}]),
                  self.body(tools=[{"type": "custom", "name": "request_user_input"}]),
                  self.body(tools=[{"type": "namespace", "name": "x", "tools": [self.ASK]}]),
                  self.body(tools=[dict(self.ASK, tools=[fn])]),
                  self.body(input=[{"type": "additional_tools", "tools": [group]}]),
                  self.body(input=[{"type": "additional_tools", "tools": [dict(group, name="other", tools=[self.ASK])]}]),
                  self.body(input=[{"type": "additional_tools"}]), self.body(input=[{"type": "새항목"}]),
                  self.body(input=[{"type": "message", "tools": [fn]}]), self.body(input="글"),
                  self.body(tools={"exec": {}}), self.body(tools=None), self.body(tools=["exec"]),
                  self.body(model="gpt-6.1-sol"), ["목록"]):
            with self.subTest(body=b), self.assertRaises(cc.SafetyError):
                self.check(b)

    def test_every_request_is_checked(self):
        with self.assertRaises(cc.SafetyError):
            self.check(self.body(), self.body(tools=[{"type": "function", "name": "exec_command"}]))

    def test_refuses_when_check_fails(self):
        timeout = mock.Mock(side_effect=cc.subprocess.TimeoutExpired("codex", 1))
        for call in (lambda: self.check(), lambda: self.check("깨진 요청".encode()),
                     lambda: self.check(self.body(), path="/v1/other"),
                     lambda: self.check(self.body(), headers={"Authorization": "Bearer x"}),
                     lambda: cc.verify_tools("codex", [], "catalog.json", [], timeout)):
            with self.assertRaises(cc.SafetyError):
                call()

    def test_refuses_attached_context(self):
        for text in ("<skills_instructions>", "r0 = C:/Users/x/.codex/skills", r"C:\Users\x\.codex\skills",
                     "<environment_context>", r"C:\Temp\codex_check_ab12"):
            msg = {"type": "message", "role": "developer", "content": [{"type": "input_text", "text": text}]}
            for bodies in ([self.body(input=[msg])], [self.body(instructions=text)], [self.body(), self.body(input=[msg])]):
                with self.subTest(bodies=bodies), self.assertRaisesRegex(cc.SafetyError, "자동으로 붙어"):
                    self.check(*bodies)

    def test_context_options_in_real_and_check(self):
        for args in (cc.exec_args("codex", [], "C.json", "W"), cc.exec_args("codex", [], "C.json", "W", ["EXTRA"])):
            for option in ("skills.include_instructions=false", "include_environment_context=false"):
                self.assertEqual(args[args.index(option) - 1], "-c")

    def test_check_and_real_run_share_command(self):
        real = cc.exec_args("codex", ["--disable", "shell_tool"], "C:/모델.json", "W")
        check = cc.exec_args("codex", ["--disable", "shell_tool"], "C:/모델.json", "W", ["EXTRA"])
        self.assertIn('model_catalog_json="C:/모델.json"', real)
        self.assertEqual([a for a in check if a != "EXTRA"], real)
        self.assertEqual(real[real.index("-m") + 1], "gpt-6.2-sol")

    def test_real_run_never_starts_if_check_fails(self):
        with mock.patch.object(cc, "isolation_flags", return_value=[]), \
                mock.patch.object(cc, "cached_models", return_value=[{"slug": cc.MODEL}]), \
                mock.patch.object(cc, "verify_tools", side_effect=cc.SafetyError("확인 실패")), \
                mock.patch.object(cc.subprocess, "run") as real:
            with self.assertRaises(cc.SafetyError):
                cc.run_isolated("보내면 안 되는 글", "codex")
            real.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
