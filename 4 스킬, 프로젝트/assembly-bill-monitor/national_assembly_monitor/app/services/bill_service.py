"""국회 API 응답 → 내부 의안 모델 변환, 중복 제거, 변경 감지 해시."""
from __future__ import annotations

import hashlib
import json
from typing import Any


def _clean(v: Any) -> str | None:
    if v is None:
        return None
    s = str(v).strip()
    return s or None


def normalize_list_row(row: dict) -> dict:
    """TVBPMBILL11 행 → 내부 모델. 필드명은 실제 응답 기준."""
    return {
        "bill_no": _clean(row.get("BILL_NO")),
        "bill_id": _clean(row.get("BILL_ID")),
        "bill_name": _clean(row.get("BILL_NAME")),
        "proposer": _clean(row.get("PROPOSER")),
        "proposer_kind": _clean(row.get("PROPOSER_KIND")),
        "propose_date": _clean(row.get("PROPOSE_DT")),
        "committee": _clean(row.get("CURR_COMMITTEE")),
        "proc_result": _clean(row.get("PROC_RESULT_CD")),       # 본회의 등 최종 처리결과
        "proc_date": _clean(row.get("PROC_DT")),
        "cmt_proc_result": _clean(row.get("CMT_PROC_RESULT_CD")),  # 소관위원회 처리결과
        "cmt_proc_date": _clean(row.get("CMT_PROC_DT")),
        "law_proc_result": _clean(row.get("LAW_PROC_RESULT_CD")),  # 법제사법위원회 처리결과
        "law_proc_date": _clean(row.get("LAW_PROC_DT")),
        "source_url": _clean(row.get("LINK_URL")),
        "list_data": json.dumps(row, ensure_ascii=False, sort_keys=True),
    }


def merge_bills(items: list[tuple[str, dict]]) -> dict[str, dict]:
    """(검색 키워드, 정규화된 의안) 목록을 의안번호 기준으로 합친다.
    같은 의안이 여러 키워드로 나오면 키워드만 누적한다."""
    result: dict[str, dict] = {}
    for keyword, bill in items:
        no = bill.get("bill_no")
        if not no:
            continue
        if no not in result:
            result[no] = {**bill, "keywords": []}
        else:  # 비어 있는 값만 보완
            for k, v in bill.items():
                if result[no].get(k) is None and v is not None:
                    result[no][k] = v
        if keyword not in result[no]["keywords"]:
            result[no]["keywords"].append(keyword)
    return result


HASH_FIELDS = ("bill_name", "proposer", "propose_date", "committee", "proc_result", "source_url")
# 2026-12-11 추가: 단계별 처리결과. 값이 하나라도 있을 때만 해시에 넣어,
# 단계 결과가 없는 기존 의안의 해시는 바뀌지 않게 한다(불필요한 '변경' 표시 방지).
STAGE_FIELDS = ("proc_date", "cmt_proc_result", "cmt_proc_date", "law_proc_result", "law_proc_date")


def make_source_hash(bill: dict, summary_text: str | None) -> str:
    parts = [*(bill.get(f) or "" for f in HASH_FIELDS)]
    if any(bill.get(f) for f in STAGE_FIELDS):
        parts += [bill.get(f) or "" for f in STAGE_FIELDS]
    text = "\n".join([*parts, summary_text or ""])
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def status_label(bill: dict) -> str:
    """처리상태 표시 문구. 국회가 준 결과 문구는 그대로 쓰고, 단계와 날짜만 붙인다.
    최종 처리결과(PROC_RESULT_CD) → 법사위 → 소관위 순으로 가장 진행된 단계를 보인다."""
    def with_date(text: str, d: str | None) -> str:
        return f"{text}({d})" if d else text

    if bill.get("proc_result"):
        return with_date(bill["proc_result"], bill.get("proc_date"))
    if bill.get("law_proc_result"):
        return with_date(f"법사위 {bill['law_proc_result']}", bill.get("law_proc_date"))
    if bill.get("cmt_proc_result"):
        return with_date(f"소관위 {bill['cmt_proc_result']}", bill.get("cmt_proc_date"))
    return "계류(처리 전)"


def make_content_hash(summary_text: str | None) -> str | None:
    return hashlib.sha256(summary_text.encode("utf-8")).hexdigest() if summary_text else None
