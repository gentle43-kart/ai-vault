"""선거방송특별규정 제23호 제정일 표기 정정 1차(정형 줄). 기본은 시험 실행, --apply로 반영."""
import sys, pathlib
D = pathlib.Path("J:/AI 자료/0 wiki/조문")
PAIRS = [
 ("P1", "effective_from: 2008-06-18", "effective_from: 2008-06-24"),
 ("P2", '시행일인 2008.6.18.을 적었다. 근거는 국가법령정보센터 제149호 원문의 부칙 제23호(2008.6.18. 제정, "공포한 날부터 시행")이다.',
        '시행일인 2008.6.24.를 적었다(2026-12-09 정정, 종전 기재 2008.6.18.). 근거는 법령 MCP 연혁본(행정규칙 2000000102346)의 부칙 <제23호, 2008. 6. 24.>("공포한 날부터 시행")이다. 국가법령정보센터 제149호 원문의 부칙 목록은 2008.6.18.로 적는다.'),
 ("P3", "| 2008.6.18. 제정(방송통신심의위원회규칙 제23호)~", "| 2008.6.24. 제정(방송통신심의위원회규칙 제23호, 현행본 부칙 목록 표기 2008.6.18.)~"),
]
apply = "--apply" in sys.argv
tot = {k: 0 for k, _, _ in PAIRS}; bad = []
for f in sorted(D.glob("선거방송특별규정 *.md")):
    with open(f, encoding="utf-8", newline="") as h: s = h.read()
    new = s; hit = []
    for k, a, b in PAIRS:
        n = s.count(a)
        if n == 0: continue
        if n != 1: bad.append((f.name, k, n)); continue
        new = new.replace(a, b); tot[k] += 1; hit.append(k)
    if hit:
        print(f.stem, ",".join(hit))
        if apply and not bad:
            with open(f, "w", encoding="utf-8", newline="") as h: h.write(new)
print("합계", tot, "중복", bad, "반영" if apply and not bad else "시험 실행")
