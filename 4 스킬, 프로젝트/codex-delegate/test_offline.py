# -*- coding: utf-8 -*-
"""
목적: 외주 도구를 외부 전송 없이 시험한다(Codex 실행 함수는 가짜로 바꾼다).
실행: py -3.12 test_offline.py
"""
import contextlib
import csv
import io
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import delegate as d

cc = d.cc
PHONE = "010-" + "1234-5678"


def answer_for(prompt, change=None):
    """보낸 글의 항목마다 올바른 답을 만든다. change(번호, 행)로 행을 바꾸거나 None으로 뺀다."""
    out = []
    for no, body in re.findall(r"=====항목 (\d{4})=====\n(.*?)(?=\n\n=====항목 |\Z)", prompt, re.S):
        row = {"번호": no, "요지": "시험 요지", "근거": body.strip()[:20]}
        row = change(no, row) if change else row
        if row is not None:
            out += [json.dumps(r, ensure_ascii=False) if not isinstance(r, str) else r
                    for r in (row if isinstance(row, list) else [row])]
    return "\n".join(out)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name).resolve()
        self.vault = self.dir / "vault"
        self.vault.mkdir()
        self.work = self.dir / "work"
        self.grades = {}
        self.sent, self.change, self.fail_at = [], None, None
        registry = (mock.Mock(match=lambda rel: {"rel": rel}),
                    lambda root, rel, entry: self.grades.get(rel, ("unknown", False)))
        self.patches = [mock.patch.object(cc, "VAULT", self.vault), mock.patch.object(d, "LOG", self.dir / "log.csv"),
                        mock.patch.object(cc, "load_registry", return_value=registry),
                        mock.patch.object(cc, "run_isolated", side_effect=self.fake_run)]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.tmp.cleanup()

    def fake_run(self, prompt):
        self.sent.append(prompt)
        if len(self.sent) == self.fail_at:
            raise cc.SafetyError("시험용 실패")
        return answer_for(prompt, self.change), {"input_tokens": 10, "output_tokens": 2}

    def add(self, rel, text, grade=("public", True)):
        path = self.vault / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        self.grades[rel] = grade
        return {"kind": "vault", "path": rel}

    def items(self, n, extra=""):
        return "머리말\n" + "".join(f"## 항목{i}\n본문 {i}번의 시험용 내용입니다.{extra}\n" for i in range(1, n + 1))

    def job(self, files, **kw):
        j = {"task": "요지를 쓰세요.", "restricted": False, "files": files, "task_sources": [],
             "split": {"by": "pattern", "start": "^## "}, "columns": [{"name": "요지", "desc": "핵심 내용"}]}
        j.update(kw)
        path = self.dir / "job.json"
        path.write_text(json.dumps(j, ensure_ascii=False), encoding="utf-8")
        return str(path)

    def cli(self, command, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = d.main([command, *args, "--work", str(self.work)])
        return code, out.getvalue(), err.getvalue()

    def report(self):
        self.assertEqual(self.cli("collect")[0], 0)
        return json.loads((self.work / "점검.json").read_text(encoding="utf-8"))

    def rows(self):
        with open(self.work / "결과.csv", encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))


class SourceTest(Base):
    def test_only_listed_files_are_read(self):
        a = self.add("a.md", self.items(2))
        self.add("b.md", "## 다른파일비밀\n읽으면 안 되는 내용")
        read, original = [], d.read_text
        with mock.patch.object(d, "read_text", side_effect=lambda p: read.append(p.name) or original(p)):
            self.assertEqual(self.cli("send", self.job([a]))[0], 0)
        self.assertEqual(read, ["a.md"])
        self.assertNotIn("다른파일비밀", "".join(self.sent))

    def test_bad_paths_are_refused(self):
        inside = self.add("a.md", self.items(1))
        (self.dir / "x.hwp").write_text("글", encoding="utf-8")
        full = (self.vault / "a.md").as_posix()
        for f in ({"kind": "vault", "path": "../log.csv"}, {"kind": "vault", "path": full}, {"kind": "vault", "path": "없음.md"},
                  {"kind": "fictional", "path": full}, {"kind": "other", "path": full},
                  {"kind": "official_web", "path": full, "url": "https://example.com/"},
                  {"kind": "other", "path": "상대경로.md"}, {"kind": "other", "path": (self.dir / "x.hwp").as_posix()}):
            with self.subTest(file=f):
                self.assertEqual(self.cli("send", self.job([f]))[0], 2)
        self.assertEqual(self.cli("send", self.job([inside, inside]))[0], 2)
        self.assertEqual(self.sent, [])

    def test_link_to_other_file_is_refused(self):
        entry = self.add("a.md", self.items(1))
        with mock.patch.object(d.Path, "resolve", autospec=True,
                               side_effect=lambda p, *a: self.vault / "other.md" if p.name == "a.md" else p):
            with self.assertRaisesRegex(cc.SafetyError, "실제 파일 위치가 다름"):
                d.resolve_file(entry)

    def test_work_folder_must_be_outside_vault(self):
        a = self.add("a.md", self.items(1))
        for folder in (self.vault / "w", d.HERE / "w"):
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(d.main(["check", self.job([a]), "--work", str(folder)]), 2)
            self.assertFalse(folder.exists())


class PermissionTest(Base):
    def test_check_never_sends_and_writes_full_text(self):
        code, out, _ = self.cli("check", self.job([self.add("a.md", self.items(3))]))
        self.assertEqual((code, self.sent), (0, []))
        self.assertIn("AUTO", out)
        self.assertIn("본문 3번의 시험용 내용", (self.work / "보낼글.txt").read_text(encoding="utf-8-sig"))

    def test_mixed_grades_need_approval(self):
        a, b = self.add("a.md", self.items(1)), self.add("b.md", self.items(1), ("internal", False))
        job = self.job([a, b])
        self.assertEqual(d.prepare(job)["verdict"], cc.NEEDS_APPROVAL)
        self.assertEqual(self.cli("send", job)[0], 2)
        self.assertEqual(self.cli("send", job, "--approved", "0" * 16)[0], 2)
        self.assertEqual(self.sent, [])
        self.assertEqual(self.cli("send", job, "--approved", d.prepare(job)["code"])[0], 0)
        self.assertEqual(len(self.sent), 1)

    def test_task_source_counts(self):
        job = self.job([self.add("a.md", self.items(1))], task_sources=[{"kind": "other", "label": "내부 기준"}])
        self.assertEqual(d.prepare(job)["verdict"], cc.NEEDS_APPROVAL)

    def test_any_change_needs_new_approval(self):
        entry = self.add("a.md", self.items(3), ("internal", False))
        approved = d.prepare(self.job([entry], max_items=2))["code"]

        def refused(job):
            self.assertEqual(self.cli("send", job, "--approved", approved)[0], 2)

        refused(self.job([entry], max_items=2, task="다른 일"))
        refused(self.job([entry], max_items=1))
        refused(self.job([entry], max_items=2, range=[1, 2]))
        refused(self.job([entry], max_items=2, columns=[{"name": "요지", "desc": "다른 설명"}]))
        refused(self.job([entry], max_items=2, task_sources=[{"kind": "fictional"}]))
        self.grades["a.md"] = ("unknown", False)
        refused(self.job([entry], max_items=2))
        self.grades["a.md"] = ("internal", False)
        with mock.patch.object(cc, "MODEL", "other-model"):
            refused(self.job([entry], max_items=2))
        self.add("a.md", self.items(3, "!"), ("internal", False))
        refused(self.job([entry], max_items=2))
        self.assertEqual(self.sent, [])

    def test_restricted_and_forbidden_task_blocked(self):
        a = self.add("a.md", self.items(1))
        for kw in ({"restricted": True}, {"restricted": None}, {"task": "연락처 " + PHONE}):
            job = self.job([a], **kw)
            self.assertEqual(d.prepare(job)["verdict"], cc.BLOCKED)
            self.assertEqual(self.cli("send", job, "--approved", d.prepare(job)["code"])[0], 2)
        self.assertEqual(self.sent, [])

    def test_many_batches_need_confirmation(self):
        job = self.job([self.add("a.md", self.items(6))], max_items=1)
        self.assertEqual(self.cli("send", job)[0], 2)
        self.assertEqual(self.cli("send", job, "--batches", "5")[0], 2)
        self.assertEqual(self.sent, [])
        self.assertEqual(self.cli("send", job, "--batches", "6")[0], 0)
        self.assertEqual(len(self.sent), 6)

    def test_format_errors(self):
        a = self.add("a.md", self.items(1))
        self.assertEqual(self.cli("send", self.job([]))[0], 2)
        for kw in ({"task": ""}, {"task_sources": None}, {"split": {"by": "x"}},
                   {"split": {"by": "pattern"}}, {"split": {"by": "pattern", "start": "("}}, {"range": [2, 1]},
                   {"columns": []}, {"columns": [{"name": "근거", "desc": "x"}]}, {"columns": [{"name": "요지"}]},
                   {"columns": [{"name": "요지", "desc": "x", "values": []}]}, {"max_items": 0}, {"max_chars": "많이"}):
            with self.subTest(kw=kw):
                self.assertEqual(self.cli("send", self.job([a], **kw))[0], 2)
        self.assertEqual(self.sent, [])


class ExcludeTest(Base):
    def test_forbidden_item_is_left_out_and_reported(self):
        text = self.items(3).replace("본문 2번의", f"전화 {PHONE} 본문 2번의")
        self.assertEqual(self.cli("send", self.job([self.add("a.md", text)]))[0], 0)
        self.assertNotIn(PHONE, "".join(self.sent))
        self.assertNotIn("본문 2번의", "".join(self.sent))
        r = self.report()
        self.assertEqual((r["결과 범위"], r["전체 항목"], r["보낸 항목"], r["제외 건수"]), ("부분 결과", 3, 2, 1))
        self.assertEqual((r["제외"][0]["번호"], [x["번호"] for x in self.rows()]), ("0002", ["0001", "0003"]))
        self.assertNotIn(PHONE, (self.work / "점검.json").read_text(encoding="utf-8"))

    def test_whole_file_left_out_when_location_unknown(self):
        key = "-----BEGIN PRIVATE " + "KEY-----\n## 나머지\n" + "A" * 30
        good = self.add("good.md", self.items(1))
        bad = self.add("bad.md", "## 하나\n" + key)
        p = d.prepare(self.job([good, bad]))
        self.assertEqual([i["파일"] for i in p["items"]], ["good.md"])
        self.assertEqual(len(p["summary"]["제외"]), 2)
        self.assertIn("파일 전체 제외", p["summary"]["제외"][1]["이유"])
        with mock.patch.object(cc, "find_forbidden", side_effect=lambda t: ["시험 형식"] if "머리말" in t and "## " in t else []):
            with self.assertRaisesRegex(cc.SafetyError, "보낼 항목이 없음"):
                d.prepare(self.job([good]))

    def test_long_or_marker_items_are_left_out(self):
        text = self.items(1) + "## 긴 항목\n" + "가" * 300 + "\n## 표시\n=====항목 0001=====\n"
        p = d.prepare(self.job([self.add("a.md", text)], max_chars=200))
        self.assertEqual([i["번호"] for i in p["items"]], ["0001"])
        self.assertEqual(len(p["summary"]["제외"]), 2)

    def test_range_and_dropped_text_are_reported(self):
        text = self.items(3).replace("## 항목3", "# 다음 회의\n버려지는 글\n## 항목3")
        entry = self.add("a.md", text)
        p = d.prepare(self.job([entry], range=[2, 3], split={"by": "pattern", "start": "^## ", "stop": "^# "}))
        self.assertEqual(p["summary"]["범위 밖"], 1)
        self.assertGreater(p["summary"]["파일"][0]["나누기에서 빠진 글자"], 0)
        self.assertNotIn("버려지는 글", "".join(b["글"] for b in p["batches"]))

    def test_csv_rows_and_line_numbers(self):
        entry = self.add("a.csv", '이름,내용\n가,"첫 줄\n둘째 줄"\n나,짧은 내용입니다\n')
        p = d.prepare(self.job([entry], split={"by": "row"}))
        self.assertEqual([(i["시작줄"], i["글"]) for i in p["items"]],
                         [(2, "이름: 가\n내용: 첫 줄\n둘째 줄"), (4, "이름: 나\n내용: 짧은 내용입니다")])
        for bad in ("이름,내용\n가\n", "", '이름\n"닫히지 않음\n'):
            with self.subTest(csv=bad), self.assertRaises(cc.SafetyError):
                d.prepare(self.job([self.add("b.csv", bad)], split={"by": "row"}))


class ResumeTest(Base):
    def start(self):
        job = self.job([self.add("a.md", self.items(3))], max_items=1)
        self.fail_at = 2
        self.assertEqual(self.cli("send", job)[0], 2)
        self.assertEqual(len(self.sent), 2)
        return job

    def test_stops_then_resumes_only_after_confirmation(self):
        job = self.start()
        self.assertEqual(self.report()["결과 범위"], "부분 결과")
        for args in ((), ("--resend", "1"), ("--resend", "3")):
            self.assertEqual(self.cli("send", job, *args)[0], 2)
        self.assertEqual(len(self.sent), 2)
        self.assertEqual(self.cli("send", job, "--resend", "2")[0], 0)
        self.assertEqual(len(self.sent), 4)
        self.assertEqual(self.sent[1], self.sent[2])
        self.assertEqual(self.report()["결과 범위"], "보낸 파일의 모든 항목")
        self.assertEqual(self.cli("send", job)[0], 0)
        self.assertEqual(len(self.sent), 4)

    def test_changed_job_cannot_resume(self):
        self.start()
        self.add("a.md", self.items(3, "!"))
        job = self.job([{"kind": "vault", "path": "a.md"}], max_items=1)
        self.assertEqual(self.cli("send", job, "--resend", "2")[0], 2)
        self.assertEqual(len(self.sent), 2)

    def test_log_has_no_content_and_is_required(self):
        job = self.job([self.add("a.md", self.items(1))], task="기록되면안되는지시")
        with mock.patch.object(d, "write_log", side_effect=PermissionError("잠김")):
            self.assertEqual(self.cli("send", job)[0], 1)
        self.assertEqual(self.sent, [])
        self.assertEqual(self.cli("send", job)[0], 0)
        log = (self.dir / "log.csv").read_text(encoding="utf-8-sig")
        for text in ("기록되면안되는지시", "본문 1번", "시험 요지"):
            self.assertNotIn(text, log)


class ResultTest(Base):
    def run_with(self, change, n=3, **kw):
        self.change = change
        self.assertEqual(self.cli("send", self.job([self.add("a.md", self.items(n))], **kw))[0], 0)
        return self.report()

    def one(self, change, **kw):
        return self.run_with(lambda no, row: change(row) if no == "0002" else row, **kw)

    def test_all_good(self):
        r = self.run_with(None)
        self.assertEqual((r["자동확인 통과"], r["항목 문제"], r["연결할 수 없는 문제"]), (3, {}, []))
        self.assertEqual({x["내용확인"] for x in self.rows()}, {"미검증"})

    def test_missing(self):
        r = self.one(lambda row: None)
        self.assertEqual((r["항목 문제"], r["처리된 항목"], r["결과 범위"]), ({"0002": ["누락"]}, 2, "부분 결과"))

    def test_duplicate(self):
        self.assertEqual(self.one(lambda row: [row, row])["항목 문제"], {"0002": ["중복"]})

    def test_unknown_number_and_broken_line(self):
        r = self.one(lambda row: [row, dict(row, 번호="9999"), "깨진 줄", "[1]"])
        self.assertEqual((len(r["연결할 수 없는 문제"]), r["결과 범위"]), (3, "부분 결과"))

    def test_number_from_other_batch(self):
        r = self.one(lambda row: [row, dict(row, 번호="0001")], max_items=1)
        self.assertEqual((len(r["연결할 수 없는 문제"]), r["항목 문제"]), (1, {}))

    def test_quote_must_be_in_same_item(self):
        for quote, word in (("원문에 없는 지어낸 문구입니다", "원문에 없음"), ("본문 1번의 시험용 내용입니다", "원문에 없음"),
                            ("본문", "너무 짧음"), ("", "너무 짧음")):
            self.work = self.dir / f"w{len(self.sent)}"
            with self.subTest(quote=quote):
                self.assertIn(word, self.one(lambda row: dict(row, 근거=quote))["항목 문제"]["0002"][0])

    def test_keys_types_and_allowed_values(self):
        cols = [{"name": "요지", "desc": "분류", "values": ["시험 요지"]}]
        for change in (lambda r: dict(r, 요지="다른 값"), lambda r: dict(r, 추가="x"), lambda r: dict(r, 요지=["시험 요지"]),
                       lambda r: {"번호": r["번호"], "근거": r["근거"]}):
            self.work = self.dir / f"w{len(self.sent)}"
            self.assertIn("0002", self.one(change, columns=cols)["항목 문제"])

    def test_sample_size(self):
        for n, size in ((3, 3), (6, 5), (60, 6)):
            self.work = self.dir / f"s{n}"
            self.assertEqual(len(self.run_with(None, n=n, max_items=50)["표본"]), size)

    def test_formula_is_neutralised(self):
        self.one(lambda row: dict(row, 요지="=HYPERLINK(1)"))
        self.assertEqual(self.rows()[1]["요지"], "'=HYPERLINK(1)")

    def test_show_and_mark(self):
        self.run_with(None)
        self.assertIn("본문 2번의", self.cli("show", "--ids", "2")[1])
        self.assertEqual(self.cli("show", "--ids", "99")[0], 2)
        self.assertEqual(self.cli("mark", "--ok", "1", "--error", "1")[0], 2)
        self.assertEqual(self.cli("mark", "--ok", "1", "--error", "3")[0], 0)
        self.assertEqual([x["내용확인"] for x in self.rows()], ["원문 대조함", "미검증", "오류"])


class RealRegistryTest(unittest.TestCase):
    def test_public_file_is_auto_with_real_registry(self):
        """실제 등급 판정과 연결되는지 확인한다(파일을 읽기만 하고 보내지 않음)."""
        rel = "1 documents_md/회의록_md/방송소위_md/연도별_방송소위_회의결과_정제본/방송소위_회의결과_2024_정제.md"
        with tempfile.TemporaryDirectory() as t:
            job = Path(t) / "job.json"
            job.write_text(json.dumps({
                "task": "요지", "restricted": False, "task_sources": [], "files": [{"kind": "vault", "path": rel}],
                "split": {"by": "pattern", "start": "^### 제", "stop": "^#{1,2} "}, "range": [1, 3],
                "columns": [{"name": "요지", "desc": "요지"}]}, ensure_ascii=False), encoding="utf-8")
            p = d.prepare(job)
        self.assertEqual((p["verdict"], p["summary"]["보낼 항목"]), (cc.AUTO, 3))


if __name__ == "__main__":
    unittest.main(verbosity=2)
