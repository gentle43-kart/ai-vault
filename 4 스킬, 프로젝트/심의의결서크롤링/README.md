# 심의의결서 크롤링 (kocsc-resolution-crawler)

방송미디어통신심의위원회 홈페이지 '심의의결서' 게시판 첨부파일을 등록일 기간으로 내려받는 Claude Code 스킬과 스크립트.

- 스킬 정본: `SKILL.md` (설치본: `C:\Users\user\.claude\skills\kocsc-resolution-crawler\SKILL.md`)
- 스크립트: `심의의결서 크롤링\kocsc_resolution_downloader.py` (원작: ChatGPT 작업, `D:\9 chatgpt\산출물\심의의결서 크롤링`)
- 결과: `심의의결서 크롤링\심의의결서\`, `심의의결서 OCR 자동 점검.md`
- 부르는 말: "심의의결서 크롤링해줘", "최근 의결서 받아줘", "2026년 의결서 목록만 보여줘"
- 직접 실행: 해당 폴더에서 `python kocsc_resolution_downloader.py --start 2026-01-01 --end 2026-12-31` (`--list`는 목록만)
- 관련: 회의록 크롤링은 `..\회의록크롤링\`(kocsc-meeting-minutes-crawler)

확정 결정(2026-12-08, 사용자): Claude Code 스킬로 만든다 / 정본·저장 폴더는 이 폴더 / 실제 1건 다운로드로 시험.
