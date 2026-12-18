---
type: log
---

# 작업 이력

형식과 규칙은 AGENTS.md 9절을 따른다. 맨 아래에 추가만 한다.

## [2026-11-02] ingest | 지각·조퇴·외출 휴가 반영 기준 관련 세부내용 변환·문서 페이지 | Claude Opus 5.5
- 사용자 지시: "소스 폴더 법령-일반 하위 폴더에 내용 추가했어. 확인 후 위키 반영". 3 source_raw/법령 등_raw/일반_raw/에서 2026-10-30 이후 추가 파일은 1건(하위 폴더 없음). 변환본이 없어 6.7 변환을 포함해 처리
- 원본: 3 source_raw/법령 등_raw/일반_raw/지각·조퇴·외출 휴가 반영 기준 관련 세부내용.pdf(7쪽, 텍스트 PDF). 붙임(p.1~3)과 직원 안내문 "(참고)"(p.4~7). 노사합의에 따른 복무 기준, 2026.11.1. 시행. 작성일·문서번호 없음
- 변환본 추가(6.7): 1 documents_md/법령_md/일반_md/지각·조퇴·외출 휴가 반영 기준 관련 세부내용.md. 도구 pdftotext(쪽 단위, 기본 모드), 쪽마다 `<!-- p.N -->`. 점검: 쪽 7/7, 대체문자 0, 공백 제거 후 pdftotext -layout 추출본과 2,804자 일치
- registry: `law_general`(폴더 단위, public·원격 허용·ingest wiki) 범위라 SOURCE_REGISTRY.yaml은 고치지 않음. 노사합의 관련 자료이나 사용자 기본값(public, 2026-10-16 결정)에 따름
- 생성: [[지각·조퇴·외출 휴가 반영 기준 관련 세부내용]](doc_kind 기타, domain 제도·조직, base_date 시행일 2026-11-01)
- 갱신: [[안_「방송미디어통신심의위원회 사무처 취업세칙」 제정안]] 2절(제27조 제4항 병가 미사용 가산이 종전에 없는 신설 조항이고 이 기준이 그 시행 전을 전제함), 4절(관련 링크, "제27조 제4항 미대조" 문구 정정), sources 추가. 문서/_index.md
- 대조: 종전 취업세칙(규정집(2024) 기준본 변환본 9985행~, 제20조 10065행·제21조 10069행·제22조 10071행·제27조 10093~10118행·제29조 10120·10126행)과 제정안(변환본 130~144·166~176·200~211행). 종전 제27조에 병가 미사용 가산 없음("병가를 사용하지" 0건)
- 〔추론〕으로 기록: 붙임 p.2의 "병가 미사용에 따른 다음 연도 연차휴가 추가 부여 대상에서 제외"(현재형)와 안내문 p.6의 "향후 … 추가 부여제도 시행 시"의 표현 차이 → 제정안 제27조 제4항 시행을 전제한 항목으로 봄. 누계 병가일수가 제29조 제3항(연간 6일 초과 공제)에 들어가는지와 진단서 예외 적용은 원본에 없음
- 파급 갱신 검토: 위키에서 "지각·조퇴·병가"를 다루는 페이지는 취업세칙 제정안 외에 없음(소송 현황 페이지의 일치는 무관한 낱말). 2022 단협 변환본(internal, ingest none)은 대조하지 않음
- 확인하지 못함: 노사합의서·시행 공문, 취업세칙 제정안의 시행 여부
- lint: wiki_lint.py. 새 오류 없음(broken_links 38·sources_bad 6·broken_sources 4는 기존 건과 같음)
- 색인: reindex.request 생성
- 커밋: 하지 않음(코워크와 같은 방식). 커밋 대상: 1 documents_md/법령_md/일반_md/지각·조퇴·외출 휴가 반영 기준 관련 세부내용.md, 0 wiki/문서/지각·조퇴·외출 휴가 반영 기준 관련 세부내용.md, 0 wiki/문서/안_「방송미디어통신심의위원회 사무처 취업세칙」 제정안.md, 0 wiki/문서/_index.md, 0 wiki/log.md, 3 source_raw/법령 등_raw/일반_raw/지각·조퇴·외출 휴가 반영 기준 관련 세부내용.pdf(사용자 추가 원본, .gitignore 대상이면 제외)
- 커밋 메시지 초안: wiki: 지각·조퇴·외출 휴가 반영 기준(2026.11.1. 시행) 변환·문서 페이지 작성, 취업세칙 제정안 제27조 제4항 연결

## [2026-11-03] fix | 수신함 파일 이동: 검토 메모 2건 @clippings → @Inbox, 스크랩.md @clippings → 1 documents_md/노션_md | Claude Opus 5.5
- 사용자 지시: "옵시디언 자료 중 반영 안 된 것 반영해줘". 이동은 Claude가 제안한 목록을 사용자가 선택지로 승인함(2026-11-03, "@Inbox로 옮겨 반영", "노션_md로 옮겨 검색 전용")
- 이동(2.2절, 내용 수정 없음, 목적지에 같은 이름 없음 확인):
  - 0 wiki/@clippings/방미통심위 심의를 거치지 않는 온라인 불법정보 삭제·차단 분야.md → 0 wiki/@Inbox/같은 이름 (기사가 아니라 챗지피티 검토 메모. 수신함 템플릿, status 대기)
  - 0 wiki/@clippings/보건복지부 자살예방정보 삭제 권한 관련.md → 0 wiki/@Inbox/같은 이름 (같은 이유)
  - 0 wiki/@clippings/스크랩.md → 1 documents_md/노션_md/스크랩.md (노션 내보내기 기사 스크랩 아카이브, 1.3MB·7,457줄. 위키 ingest 하지 않고 검색·인용만)
- 위키 sources 영향: 세 파일 경로를 적은 위키 페이지 없음(이동 전 grep 확인)
- 보안등급 영향: 스크랩.md는 news_clippings(public·원격 허용)에서 notion_notes(classification internal, ingest search_only) 범위로 옮겨짐. SOURCE_REGISTRY.yaml은 고치지 않음(폴더 단위 항목 범위)
- 참고: git에는 이전 이름 `0 wiki/@clippings/스크랩 60a981da1d104962bb341cff6c998e12.md`가 추적 중이며 작업 트리에서는 삭제(D) 상태임(사용자가 이름을 바꾼 것으로 보임)

## [2026-11-03] ingest | 기사 4건(5·18 '폭동' 항소심, KBS 홈쇼핑 연계편성, 방미통위 회피위원 정족수, 음성권 무단 녹음)과 수신함 메모 4건(의약품·건강기능식품, KBS 수신료 등록 면제, 심의 없는 삭제·차단 경로, 자살유발정보) | Claude Opus 5.5
- 사용자 지시: "지금 옵시디언 자료 중 반영 안 된 것 반영해줘"
- 미반영 판정: @clippings는 위키 sources·분석/기사 반영 기록에 경로가 없는 파일, @Inbox는 status 대기 파일
- 기사 반영(6.3, 기사별 문서 페이지 없음):
  - 5·18 '폭동' 항소심 무죄(연합뉴스 2026-10-16) → [[5·18민주화운동 허위사실정보(통신심의)]] 4절 관련 보도, 7절 항목
  - KBS 연계편성(미디어오늘 2026-10-10) → [[방송심의규정 제56조]] 3.2절 신설
  - 회피위원 정족수(연합뉴스 2026-09-23) → [[법제처 해석례 26-0621(2026.9.15.) 방미통위법 제13조제2항 의사정족수·의결정족수 산정]] 관련 보도
  - 음성권 무단 녹음(미디어오늘 idxno=211053, 게재일 미확인) → [[방송심의규정 제19조]] 3절 관련 보도, 7절 항목
  - [[기사 반영 기록]] 3~6절 누적
- 수신함 반영(status 대기 → 완료, 본문 수정 없음. 보안등급 public 2건, unknown 2건은 6.3에 따라 public으로 봄):
  - 의약품과 건강기능식품의 차이 → [[방송심의규정 제50조]] 2절 "현행 정의 대조"(약사법 제2조 제4호, 건강기능식품법 제3조 제1호·제2호). 해설집 표기 "약사법 제2조제2호"는 현행 약사(藥師) 정의임을 적음
  - KBS 수신료 면제 요건과 방미심위 해당 여부 → [[방송위원회·방통심의위의 국가기관성과 시정요구의 처분성]] 2-4절 신설
  - 방미통심위 심의를 거치지 않는 삭제·차단 분야, 보건복지부 자살예방정보 삭제 권한 → 새 쟁점 [[위원회 심의를 거치지 않는 정부기관의 삭제·차단 요청(통신심의)]] 생성(메모 related의 페이지 이름을 aliases에 넣음), [[자살유발정보(통신심의)]] 1절·5절·7절 갱신, [[지식재산권 침해정보(통신심의)]]·[[디지털성범죄정보(통신심의)]]·[[통신심의 절차와 소속 위원회]] 5절에 연결 1줄씩, 쟁점/_index 등재
- 원문 확인(법령·판례 MCP get_law_text·get_decision_text, 국가법령정보센터 웹 화면과의 동일성은 별도 확인하지 않음): 자살예방법 MST 279695 efYd 20261112(제2조의2·제19조의4·제19조의5, 법률 제21113호), 저작권법 MST 285693(제133조의2, 시행 2026.10.29.), 공직선거법 MST 285629(제82조의4), 성폭력처벌법 MST 289993(제23조의2), 산업표준화법 MST 289543 efYd 20270316(제21조의3), 약사법 MST 285341(제2조), 건강기능식품법 MST 285331(제3조), 대법원 2023두39724(판례일련번호 237561). 로컬 대조: 방송법 시행령 제36687호 변환본 949행(제39조 제19호), 정보통신망법 제21305호 변환본 597~598행(제44조의7 제3항), 현행 설치법 변환본 272행·428행
- 원문 미대조(메모 기재로 표시): 저작권법 제133조의3, 성폭력방지법 제7조의3·시행규칙 제2조의6, 전기통신사업법 제22조의5, 공중위생관리법 제4조의2, 약사법 제61조의2 제5항, 설치법 제3조 제2항·제27조 제4항, 기사 속 판결 원문(대구지법 2026.10.16., 뉴스타파 음성권 소송)
- 반영하지 않음: 메모·기사의 평가·논평(정치인 발언, 연구자 비판)은 성격을 밝힌 범위에서만 요약
- lint: wiki_lint.py. 새 broken_links·sources_bad·broken_sources 없음. broken_sources 4건은 기존 건(`‘노무현 조롱’ 계정, 결국 불법 아닌 ‘유해정보’로 차단 의결.md` 클리핑이 @clippings에 없음)
- 커밋: 하지 않음(코워크와 같은 방식). 커밋 대상: 0 wiki/쟁점/위원회 심의를 거치지 않는 정부기관의 삭제·차단 요청(통신심의).md, 0 wiki/쟁점/5·18민주화운동 허위사실정보(통신심의).md, 0 wiki/쟁점/자살유발정보(통신심의).md, 0 wiki/쟁점/지식재산권 침해정보(통신심의).md, 0 wiki/쟁점/디지털성범죄정보(통신심의).md, 0 wiki/쟁점/통신심의 절차와 소속 위원회.md, 0 wiki/쟁점/방송위원회·방통심의위의 국가기관성과 시정요구의 처분성.md, 0 wiki/쟁점/_index.md, 0 wiki/조문/방송심의규정 제19조.md, 0 wiki/조문/방송심의규정 제50조.md, 0 wiki/조문/방송심의규정 제56조.md, 0 wiki/문서/법제처 해석례 26-0621(2026.9.15.) 방미통위법 제13조제2항 의사정족수·의결정족수 산정.md, 0 wiki/분석/기사 반영 기록.md, 0 wiki/log.md
- 커밋 메시지 초안: wiki: 기사 4건·수신함 메모 4건 반영, 심의 없는 삭제·차단 요청 쟁점 신설, 수신함 파일 이동(메모 2건 @Inbox, 스크랩 노션_md)
- 색인: reindex.request 생성 → reindex_last.log [2026-11-03 11:05:30] exit=0

## [2026-11-03] fix | 누락 클리핑 복구: 미디어오늘 「‘노무현 조롱’ 계정, 결국 불법 아닌 ‘유해정보’로 차단 의결」 | Claude Opus 5.5
- 사용자 지시: "'노무현 조롱' 미디어오늘 기사를 Web Clipper로 다시 저장했어"(직전 세션에서 Claude가 끊긴 sources 4건 해소를 위해 재저장을 권함)
- 확인: 재저장 파일이 0 wiki/@Inbox/에 저장되어 있었음(2026-11-03 02:11). 파일명은 위키 sources 경로의 파일명과 바이트 단위로 같고, 머리말은 클리핑 형식(tags clippings, status 없음), source https://www.mediatoday.co.kr/news/articleView.html?idxno=337286&page=3&total=57, published 2026-09-22, created 2026-11-03(최초 클리핑 2026-09-25와 다름)
- 이동(2.2절, 내용 수정 없음, 목적지에 같은 이름 없음 확인): 0 wiki/@Inbox/‘노무현 조롱’ 계정, 결국 불법 아닌 ‘유해정보’로 차단 의결.md → 0 wiki/@clippings/같은 이름
- 내용 대조: [[기사 반영 기록]] 2.1절에 적은 미디어오늘 요지(2026.9.22. 통신소위, 11개 계정 접속차단, 2026.8.6. 의결보류, 불법정보 아닌 유해정보로 심의, 적용 조항 제8조 제2호 바목·제3호 바목·제4호 바목·제5호, 계정 전체 시정요구)와 재저장본이 일치함. 위키 내용은 고치지 않음
- lint: wiki_lint.py exit=0. broken_sources 4건 → 0건(유해정보(통신심의), 통신심의규정 제8조, 정보통신망법 제44조의7, 기사 반영 기록). 남은 sources_bad 2건은 기존 중복본 지정 건
- 커밋: 하지 않음. 커밋 대상: 0 wiki/@clippings/‘노무현 조롱’ 계정, 결국 불법 아닌 ‘유해정보’로 차단 의결.md, 0 wiki/log.md
- 커밋 메시지 초안: wiki: 누락 클리핑(미디어오늘 '노무현 조롱' 유해정보 차단 의결) 재저장분 복구

## [2026-11-04] query | 선거유형별 선거방송심의위원회 설치 기간 | Claude Opus 5.5
- 사용자 지시: 질의("선거유형별 선거방송심의위원회 구성 기간?") 답변 후 "위 내용 위키에 추가"
- 생성: [[2026-11-04 선거유형별 선거방송심의위원회 설치 기간]]
- 갱신: [[선거방송특별규정 제3조]] 4절에 "관련 분석" 링크만 추가(내용 변경 없음, status 유지), 분석/_index.md 등재
- 근거: 법령 MCP get_law_text로 공직선거법 현행 원문 조회(MST 285629, 2026.4.22. 공포, 제8조의2·제33조·제60조의2). 국가법령정보센터 웹 화면과의 동일성은 별도로 확인하지 않음. 로컬 변환본 「선거_공직선거법(법령단위비교 260602)」의 제8조의2·제60조의2 문언과 일치 확인. 규정집(2024) 「선거방송심의위원회의 구성 및 운영에 관한 규칙」 제3조. 선방위 회의록 분할본 part02·03·05·06·10의 운영기간 보고(제6·7·8회 지방선거, 제20대 총선, 제19대 대선)
- 계산: 선거일 기준 설치 시작·종료일은 Python datetime으로 산출. 제6·7·8회 지방선거와 제20대 총선은 회의록 운영기간과 일치
- 미확인: 2025.10.1. 설치법 개정 이후 선방위 구성·운영 규칙의 새 제정 여부. 제19대 대선(궐위선거) 운영기간 시작일 3.20.이 법문 계산값(3.10.)과 다른 이유
- 커밋: 하지 않음(코워크와 같은 방식). 커밋 대상: 0 wiki/분석/2026-11-04 선거유형별 선거방송심의위원회 설치 기간.md, 0 wiki/분석/_index.md, 0 wiki/조문/선거방송특별규정 제3조.md, 0 wiki/log.md
- 커밋 메시지 초안: wiki: 선거유형별 선거방송심의위원회 설치 기간 분석 페이지 추가

## [2026-11-04] schema | AGENTS.md v1.30 → v1.31: 6.3절 수신함 행에 대조 확인한 부분의 근거 사용 명시 | Claude Opus 5.5
- 6.3절 표 수신함 행의 "수신함 메모는 1.1의 ④에 준하는 미검증 자료로 취급하여 결론의 단독 근거로 쓰지 않는다." 뒤에 추가: "다만 ingest할 때 메모 내용을 공식 원문 또는 ①·② 자료와 대조해 확인한 부분은, 그 확인한 자료를 `sources`에 함께 적고 결론의 근거로 쓸 수 있다. 이 경우에도 메모는 확인 대상을 찾은 경로로만 기록한다(v1.31, 사용자 승인 2026-11-04)." 머리말 개정일·판 번호 갱신
- 등급 ②(규칙 명확화. 메모 자체의 지위는 바꾸지 않음). 승인: 2026-11-04 사용자가 대화에서 제안한 문안을 가리켜 "니 제안대로 AGENTS.md에 수정 반영해줘". 배경 질문: 검증된 정보를 @Inbox에 넣은 경우에도 나중에 ingest하면 결론의 단독 근거로 쓸 수 있는지
- 제안 문안 그대로 반영함. 같은 대화에서 설명한 "메모의 source·본문 근거는 대조 단서, 다시 확인할 수 없는 근거만 있으면 메모 근거임을 밝힘" 부분은 제안 문안에 없어 반영하지 않음(반영 중 넣었다가 승인 범위를 넘어 되돌림)
- 기존 위키 페이지 영향: 없음
- 백업: Claude outputs/schema_backup/AGENTS_v1.30_20261104.md
- 커밋: 하지 않음(코워크와 같은 방식). 커밋 대상: AGENTS.md, Claude outputs/schema_backup/AGENTS_v1.30_20261104.md, 0 wiki/log.md
- 커밋 메시지 초안: schema: AGENTS v1.31 6.3절 수신함 메모 대조 확인 부분의 근거 사용 명시

## [2026-11-04] schema | AGENTS.md v1.31 → v1.32: 6.3절 수신함 행에 메모 근거의 처리 방법 추가 | Claude Opus 5.5
- 6.3절 표 수신함 행의 v1.31 추가 문장 뒤에 추가: "메모 머리말의 `source`나 본문에 적힌 근거(조문 번호, 문서번호, 의결번호, URL 등)는 대조할 대상을 찾는 단서로 쓰고, 다시 확인할 수 없는 근거(구두 답변 등)만 있는 내용은 메모에 근거함을 밝혀 반영한다(v1.32, 사용자 승인 2026-11-04)." 머리말 판 번호 갱신
- 등급 ②. 승인: 2026-11-04 사용자가 v1.31 보고의 "반영하지 않은 부분"을 가리켜 "반영하지 않은 부분도 추가 반영해줘". 사용자 발언: 메모에 넣는 내용 중 근거와 소스가 명확한 내용은 사용자가 따로 적어 두기로 함
- 기존 위키 페이지 영향: 없음
- 백업: Claude outputs/schema_backup/AGENTS_v1.31_20261104.md
- 커밋: 하지 않음(코워크와 같은 방식). 커밋 대상: AGENTS.md, Claude outputs/schema_backup/AGENTS_v1.31_20261104.md, 0 wiki/log.md
- 커밋 메시지 초안: schema: AGENTS v1.32 6.3절 수신함 메모 근거의 처리 방법 추가

## [2026-11-05] query | 화면에 노출된 메모지(연락처·업체 인증정보)의 적용 조항 | Claude Opus 5.5
- 사용자 지시: 식당 POS 화면 스케치 영상에 비밀번호·휴대전화번호가 적힌 포스트잇이 노출된 사안의 적용 조항 질의와 후속 질의(개인사업자 정보, 개인정보 보호법 제58조, 제19조·제39조 동시 적용 여부, 2015고정1144 설명) 뒤 "위 내용서 조사/정리한 내용 위키에 반영해줘"
- 생성: [[2026-11-05 방송 화면에 노출된 메모지(연락처·업체 인증정보)의 적용 조항]]
- 갱신: [[방송심의규정 제19조]] 3절에 "화면 속 연락처·인증정보·업체 정보 노출" 소절 추가, 관련 조문에 제20조·제39조 추가, sources 추가 / [[방송심의규정 제39조]] 3절에 "제19조(사생활 보호)와의 관계" 소절 추가, 관련 조문에 제19조 추가, sources 추가 / [[방송심의규정 제20조]] 3절에 신설 배경 후보(2020-방송-14-0147)와 인증정보 비대상 〔추론〕 추가, 추가 확인 필요 1항목 추가 / 분석/_index.md 등재. 세 조문 페이지 모두 draft였으므로 status 변경 없음
- 근거: 통계 CSV(보정본·분할본·△26.01.-09.csv 2026.07~09 행), 방송심의소위원회 회의록(2018 part1of3 제18차, 2020 part1of2 제15차, 2015 part2of2 제28차), 방송소위 회의결과 2022 정제본, 방송심의사례집(병합 2010-2024). 법령 MCP로 개인정보 보호법 현행 원문(MST 283839, 2026.9.11. 시행) 제2조·제58조·제59조·제71조·제73조·제75조와 판례 2건(서울서부지법 2015고정1144, 대법원 2017도15226) 조회. 국가법령정보센터 웹 화면과의 동일성은 별도로 확인하지 않음. 개인정보보호위원회 해설서의 개인사업자 정보 해석은 기고·보도 2차 인용(〔외부 자료〕)
- 계산: 제19조·제33조(법령의 준수) 동시 적용 행 수. stats_articles.py(v1.3) --verify 모두 일치 확인 뒤, 그 load·bangsim_articles 함수를 불러 쓴 일회성 코드로 12,722행 조회(동시 적용 0행, 제19조 208행·법령의 준수 154행은 조문 페이지 통계와 일치). 일회성 코드는 저장하지 않음
- 제외: 질의 답변의 위반 가능성 등급 등 검토 의견
- 〔충돌〕 표시: 2022-방송-43-0394의 방송일·적용 항(회의결과 정제본 2022.10.11.·제1항 / 통계 CSV 2020.9.9.·제3항)
- lint: wiki_lint.py exit=0. 새 페이지의 broken_links·broken_sources 없음
- 커밋: 하지 않음(코워크와 같은 방식). 커밋 대상: 0 wiki/분석/2026-11-05 방송 화면에 노출된 메모지(연락처·업체 인증정보)의 적용 조항.md, 0 wiki/분석/_index.md, 0 wiki/조문/방송심의규정 제19조.md, 0 wiki/조문/방송심의규정 제39조.md, 0 wiki/조문/방송심의규정 제20조.md, 0 wiki/log.md
- 커밋 메시지 초안: wiki: 화면 속 메모지(연락처·업체 인증정보) 노출의 적용 조항 분석 추가, 제19·20·39조 페이지 보완

## [2026-11-10] schema | 2026년 방송심의 통계를 고정 파일명 잠정본으로 전환(△26.01-10), AGENTS.md v1.32 → v1.33(통계기준 7.1), SOURCE_REGISTRY.yaml v1.48 → v1.49 | Claude Opus 5.5
- 사용자 지시 2026-11-10: "위키 data 폴더에 통계 업데이트분(△26.01.-10) 해서 추가했어. △26.01.-09이랑 제미나이 노트북용 분할 폴더 안에 있는 26.01-06는 불필요해 보이는데 삭제 가능하면 삭제해줘". 처리 방식은 사용자 선택 "기준본 전환 후 삭제", 월별 갱신 방식(고정 파일명·의결번호 인용·연 1회 집계 갱신)과 반영안 ①~⑤는 사용자 승인 "전부 승인"(②등급)
- 새 파일 대조: `쳇지피팅용 병합_csv/△26.01-10.csv` 422행(19열, 기존 14열 뒤에 조항·원처분·재심/판결일·참고·제척기피회피 추가), 의결일 2026-04-20~10-27. 월별 04 30·05 49·06 135·07 46·08 73·09 43·10 46. △26.01.-09(376행)의 의결번호·내용·순번은 모두 같고 10월 46행만 추가. 26.01-06(214행)은 모두 같은 의결번호로 있고 내용이 다른 2행(2026-방송-12-0053 관련조항, 2026-09-0041 의결 내용)은 2026-10-13 기록과 같은 정정
- 파일: `제미나이 노트북용 분할_csv/2026_잠정.csv`(△26.01-10.csv 복사본) 생성. `쳇지피팅용 병합_csv/△26.01.-09.csv`, `제미나이 노트북용 분할_csv/26.01-06.csv` 삭제(사용자 지시). △26.01-10.csv 원본은 사용자 투입본으로 그대로 둠
- SOURCE_REGISTRY.yaml v1.49: stats.period(2012.01~2025.12, 2026년은 stats_2026_recent), stats_2026_recent의 path(분할_csv/2026_잠정.csv)·period(2026.01~10 잠정, 기준일 2026-10-27, 422행)·period_use(2026.01~)·notes(매월 덮어쓰기·파일명 고정·확정본 교체), stats_merged.notes(△ 파일은 사용자 투입본). 보안 필드는 바꾸지 않음
- AGENTS_통계기준.md(7.1 대상 자료): "2026.07 이후 행은 stats_2026_recent의 해당 월 행만 추가" → "2026년 행은 stats_2026_recent(잠정본)를 쓰고 기준일을 적는다. 잠정본이 교체되어도 기존 집계는 다시 계산하지 않고, 재집계는 사용자 요청 시와 확정본 반영 시에만 한다"
- 백업: Claude outputs/schema_backup/AGENTS_v1.32_20261110.md, AGENTS_통계기준_v1.32_20261110.md, SOURCE_REGISTRY_v1.48_20261110.yaml
- 위키 78쪽(조문 75, 분석 2, 문서 1): 대상 자료 문구의 `쳇지피팅용 병합_csv/△26.01.-09.csv`(73건)와 `△26.01.-09.csv`(3건)를 "stats_2026_recent(2026 잠정본, 2026-09-29 기준판)"으로, sources 경로 6건을 `제미나이 노트북용 분할_csv/2026_잠정.csv`로 교체. 수치는 바꾸지 않음(새 파일의 2026.07~09 행은 같은 162행이라 기존 집계가 그대로 재현됨)
- 행 출처 6건 `26.01-06.csv 순번 N` → `2026_잠정.csv 순번 M`(광고심의규정 제5·15·21·26·28·55조). 대응표 Claude outputs/stats_seqmap_2026-11-10.json, 각 페이지의 의결일·의결번호와 일치 확인
- 이력: 이 파일의 이전 기록에 있는 △26.01.-09·26.01-06 표기는 당시 파일 기준이며 고치지 않음
- 미완료(클로드 코드 인계): stats_articles.py는 분할 폴더 csv를 모두 읽으므로 2026_잠정.csv가 기본 집계에 들어가고 --recent는 옛 경로를 가리킴. 수정 전까지 통계 스크립트 실행 금지. refine_subcommittee_results.py 보조 CSV 경로도 교체 필요. 월별 갱신 검증 스크립트 신설
- lint: wiki_lint.py exit=0. broken_sources 0, broken_links 38·sources_bad 2·yaml_error 1은 기존 건
- 커밋: 하지 않음(코워크). 커밋 대상: AGENTS.md, AGENTS_통계기준.md, SOURCE_REGISTRY.yaml, 위 백업 3개, Claude outputs/stats_seqmap_2026-11-10.json, 0 wiki 78쪽, 0 wiki/log.md
- 커밋 메시지 초안: schema: AGENTS v1.33·registry v1.49 2026 통계 잠정본(2026_잠정.csv) 고정 파일명 전환, 위키 출처 표기 교체

## [2026-11-10] fix | 통계 스크립트를 2026_잠정.csv 기준으로 정비, 월별 갱신 스크립트 신설 | Claude Sonnet 5.5
- stats_articles.py v1.3 → v1.4: load()가 2026_잠정.csv를 따로 처리(기본은 의결일 2026-06-30 이하, `--recent`는 07-01 이후 추가, `--until YYYY-MM-DD` 신설, 기본 잠정본 전체). RECENT 상수를 분할_csv/2026_잠정.csv로 교체. 인계메모는 v1.2 → v1.3으로 적었으나 실제 파일은 이미 v1.3(보정본, 2026-10-21)이어서 v1.4로 올림
- `--until` 전달: ad_articles.py v1.4, hyup_articles.py v1.2, section_stats.py v1.2, count_article_item.py v1.2, sanction_results.py v1.2. refine_subcommittee_results.py는 34행 보조 CSV 경로만 2026_잠정.csv로 교체(재실행 안 함)
- 검증: `--verify` 12,560행 모두 일치, `--recent --until 2026-09-30` 12,722행(제46조 1,361·제44조 761·제27조 782·제14조 1,138·제9조 339 기존 확장 검증값과 같음), `--recent` 12,768행
- 광고 검증값: 보정본(v1.30) 기준 `--until 2026-09-30`에서 조 식별 3,317행·제18조 1,540행. 2026-10-13에 적은 3,315·1,538은 보정본 적용 전(분할본 12-17_part, load(split=True)) 값이며 split=True로 재현됨(3,315·1,538). 기준 12,560행은 3,277·1,514(AGENTS_통계기준.md와 같음). 위키의 기존 수치는 바꾸지 않음
- 신설 update_stats_2026.py v1.0: 기본 dry-run, `--apply`는 잠정본 덮어쓰기 → registry stats_2026_recent period·notes 갱신(백업·version+0.01) → log.md → reindex.request. 현재 △26.01-10.csv로 dry-run: "누락 0, 추가 0, 변경 0". --apply는 임시 복사본으로 registry·log 갱신 부분만 시험함(실제 파일에는 적용 안 함)
- lint: wiki_lint.py exit=0, broken_sources 0, broken_links 38·sources_bad 2·yaml_error 1은 기존 건
- 커밋: 작업 1~3(스크립트)과 2026-11-10 schema 항목 대상을 분리해 커밋(push 안 함)

## [2026-11-10] schema | AGENTS.md v1.33 → v1.34(2.1절 ①등급에 stats_2026_recent 월별 period·notes 갱신 추가) | Claude Sonnet 5.5
- 등급: ③(2.1절 자체의 변경). 승인 2026-11-10: 제안 문안을 가리켜 "승인 후 반영"
- 변경: 2.1절 표 ①행 끝에 "`stats_2026_recent`의 `period`·`notes` 이력만 바꾸는 월별 갱신(update_stats_2026.py --apply, path·보안 필드 불변)" 추가. 다른 규칙은 바꾸지 않음
- 백업: Claude outputs/schema_backup/AGENTS_v1.33_20261110.md
- 커밋 대상: AGENTS.md, 위 백업, 0 wiki/log.md

## [2026-11-11] schema | log.md 월별 분할: AGENTS.md v1.34 → v1.35(3절 트리·10절·부록), CLAUDE.md log 규칙 2곳, build_index.py·wiki_lint.py v1.4 정비, split_log.py 신설 | Claude Sonnet 5.5
- 등급 ②(규칙 변경, 승인 범위 A~E). 승인: 2026-11-11 사용자가 제안서(작업 3 log 분할안)를 가리켜 "A~E 승인"
- 분할: 0 wiki/log.md(576,642바이트, 295개) → log/2026-09.md(380,398바이트, 203개), log/2026-10.md(169,797바이트, 81개), 새 log.md(26,447바이트, 2026-11 항목 11개 + 이 항목). 항목 내용은 바이트 그대로 옮겼고, 원본 == 머리말 + 조각 2개 + 새 log.md 본문이 바이트 단위로 일치함(split_log.py 적용 전후 검증)
- AGENTS.md: 3절 폴더 트리에 log/YYYY-MM.md 추가, 10절에 "끝 50줄만 확인·월 바뀔 때 지난 달 이전" 규칙, 부록 개정 이력 위치 표기. 판 번호·개정일 갱신. CLAUDE.md: log 쓰기 규칙(끝 50줄 확인), 코워크 항목 탐색 범위에 직전 달 log/ 포함
- 스크립트: J:\MCP\ai-vault-mcp\build_index.py(WIKI_LOG_DIR 추가, 0 wiki/log/ 색인 제외), Claude outputs/wiki_lint.py v1.4(log/ 조각은 머리말·stray 점검에서 제외, 링크 스캔에는 포함해 고립 판정 유지), Claude outputs/split_log.py v1.0 신설(점검 전용 기본, --apply로 적용, 매월 롤오버에 사용)
- 검증: wiki_lint.py 분할 전후 결과 동일(orphans 0, broken_links 38 같은 항목, broken_sources 0. yaml_error·stray 1건은 사용자의 웹클리퍼 템플릿 파일로 기존 건)
- 백업: Claude outputs/schema_backup/AGENTS_v1.34_20261111.md, CLAUDE_20261111.md. log.md 원본·스크립트 원본은 세션 작업 공간에만 보관(저장소에 넣지 않음)
- 기존 항목의 내용은 고치지 않음. 머리말 안내문의 "AGENTS.md 9절"은 이번에 고치지 않음
- 커밋 메시지 초안: schema: AGENTS v1.35 log.md 월별 분할(log/YYYY-MM.md), 색인·lint 제외 반영, split_log.py 신설

## [2026-11-11] schema | AGENTS.md v1.35 → v1.36: 0절 1항에 AGENTS_절차.md·AGENTS_원격.md를 AGENTS.md의 일부로 명시(③-1만 반영) | Claude Sonnet 5.5
- 등급 ③(0절 변경, 항목별 승인). 승인: 2026-11-11 사용자가 경량화안(작업 2)의 ③-1을 가리켜 "③-1 승인". ③-2(0절 3항 원격 규칙 이동)·③-3(2.1절 이동)과 ②등급 묶음은 승인 전이라 반영하지 않음
- 0절 1항 문구 확장: `AGENTS.md(7.1절 본문인 AGENTS_통계기준.md 포함)` → `AGENTS.md(7.1절 본문인 AGENTS_통계기준.md, 절차 본문인 AGENTS_절차.md, 부록 AGENTS_원격.md 포함)`. 두 파일은 아직 만들지 않았고(후속 ②등급 반영 예정), 지금은 이름만 선언된 상태
- 판 번호·개정일 갱신(v1.36). 기존 위키 페이지 영향 없음
- 백업: Claude outputs/schema_backup/AGENTS_v1.35_20261111.md
- 커밋 메시지 초안: schema: AGENTS v1.36 0절 1항에 AGENTS_절차.md·AGENTS_원격.md 명시(③-1)

## [2026-11-11] schema | AGENTS.md v1.36: 0절 3항(원격 규칙)을 AGENTS_원격.md로, 2.1절 본문을 AGENTS_절차.md로 이동(③-2, ③-3) | Claude Sonnet 5.5
- 등급 ③(항목별 승인). 승인: 2026-11-11 사용자가 경량화안(작업 2)의 ③-2와 ③-3을 가리켜 "③-2 승인, ③-3 승인". ②등급 묶음(2·3·4·5·6·9·10절 이동, 대응표, CLAUDE.md 수정 등)은 승인 전이라 반영하지 않음
- ③-2: 0절 3항 원문(remote_allowed: false 자료의 원격 제공 금지, AIVAULT_REMOTE_EXTRA_IDS 예외는 개별 승인)을 새 파일 AGENTS_원격.md에 그대로 옮기고, 0절 3항에는 "원격 규칙은 AGENTS_원격.md에 있으며 현재 원격 경로는 연결하지 않는다, 연결하게 되면 그 파일을 따른다"만 남김. 내용은 바꾸지 않았고 위치만 옮김
- ③-3: 2.1절 본문(등급표, ①등급 조건, 승인 요건, 반영 6단계, 되돌리기)을 새 파일 AGENTS_절차.md 2.1절로 그대로 옮기고, AGENTS.md에는 요지 4줄만 남김. 2.1절 뒤쪽의 쓰기 범위 단락은 AGENTS.md에 그대로 둠
- 검증: 이동 전 AGENTS.md(v1.36) 비어 있지 않은 397줄 중 새 파일 3개에 그대로 없는 줄 0. AGENTS.md 26,534 → 24,656자
- 현재 상태: AGENTS_절차.md에는 2.1절만 있고 대응표는 아직 없음(②등급 반영 때 추가). AGENTS_원격.md에는 0절 3항만 있고 2.1절 표의 ChatGPT 행은 AGENTS.md에 남아 있음
- 백업: Claude outputs/schema_backup/AGENTS_v1.36_20261111.md
- 커밋 메시지 초안: schema: AGENTS v1.36 0절 3항 원격 규칙을 AGENTS_원격.md로, 2.1절 본문을 AGENTS_절차.md로 이동(③-2·③-3)

## [2026-11-11] schema | AGENTS.md v1.36 경량화 완료(②등급): 2.2·2.3·3.1~3.4·4·5·6.2~6.7·9·10절을 AGENTS_절차.md로 이동, 대응표 신설, CLAUDE.md 첫머리 수정 | Claude Sonnet 5.5
- 등급 ②. 승인: 2026-11-11 사용자가 경량화안(작업 2)의 ②등급 묶음을 가리켜 "②등급 묶음 승인". ③-1·③-2·③-3은 앞선 두 항목에서 반영함
- 이동: 2.2, 2.3, 3.1~3.4, 4.1~4.3, 5, 6.2~6.7, 9, 10절 전문을 AGENTS_절차.md로(절 번호 유지, 내용 변경 없음). AGENTS.md에는 3절 끝 안내 1줄, 4절·9절 요지, 6절 안내 1줄, "작업별 읽을 문서" 대응표를 둠. 2절 권한 표의 스키마 파일 행에 AGENTS_절차.md·AGENTS_원격.md 추가, 구성요소 표의 ChatGPT 행은 원문 그대로 AGENTS_원격.md로 이동
- CLAUDE.md: 첫머리의 "AGENTS.md와 SOURCE_REGISTRY.yaml을 반드시 읽고" 지시를 삭제하고 "AGENTS.md 자동 로드, 대응표의 절은 작업 전에 읽는다, REGISTRY는 관련 id·path와 defaults만 검색해 읽는다"로 바꿈. 나머지 규칙은 그대로
- 검증: 이동 전 AGENTS.md 비어 있지 않은 376줄 중 새 파일 3개(AGENTS.md, AGENTS_절차.md, AGENTS_원격.md)에 그대로 없는 줄은 1줄(의도한 변경: 2절 표의 스키마 파일 행). 누락 0
- 분량: 상시 로드 AGENTS.md 8,825자 + CLAUDE.md 2,845자 = 11,670자(이전 29,279자). AGENTS_절차.md 19,818자. wiki_lint.py exit=0
- 기존 위키 페이지가 인용한 "AGENTS.md ○절"은 대응표로 찾음(페이지 수정 없음). 위키 변경이 아니어서 색인 요청은 하지 않음
- 백업: Claude outputs/schema_backup/AGENTS_v1.36_20261111_2.md, CLAUDE_20261111_2.md
- 미반영(후속 후보): SOURCE_REGISTRY.yaml의 notes·중복본·remote_allowed 정리는 이번 범위 밖
- 커밋 메시지 초안: schema: AGENTS v1.36 경량화(작업별 절차를 AGENTS_절차.md로 분리, 대응표, CLAUDE.md 정리)

## [2026-11-11] fix | Claude outputs의 옛 사본 정리: build_index.py·mcp_server.py·README 사본·stats_seqmap json 삭제, 동일 사본 4건 삭제, README.md 안내문으로 교체 | Claude Sonnet 5.5
- 승인: 2026-11-11 사용자가 작업 4 처분안을 가리켜 "A+B 승인"(AGENTS.md 2.1절 삭제는 사용자 확인 후)
- 삭제(A): Claude outputs/build_index.py(50,012바이트, 실제 52,819), mcp_server.py(26,087, 실제 28,380), ai-vault-mcp_README.md, stats_seqmap_2026-11-10.json(43KB, 읽는 스크립트 없음). README.md는 옛 README 사본(위 파일과 동일 내용)이라 안내문으로 교체
- 삭제(B): search.py, check_index.py, check_md_quality.py, convert_haesul.py(J:\MCP\ai-vault-mcp의 파일과 바이트 단위로 동일한 사본. 삭제 전 cmp로 확인). 실제 버전은 모두 J:\MCP\ai-vault-mcp에 있음
- 사전 확인: 위키 페이지·SOURCE_REGISTRY.yaml이 이 파일들을 경로로 참조하지 않음(log.md 이력과 2026-09-23 lint 보고의 말 언급뿐). refine_subcommittee_results.py는 이미 J:\MCP 경로를 지정해 영향 없음. 사본 build_index.py를 import하던 search.py·check_md_quality.py는 함께 삭제(B)
- 새 README.md: 실제 버전 위치, wiki_lint.py v1.4·split_log.py 등 이 폴더 주요 스크립트 안내. 11-11 log 분할 때 약속한 split_log.py 설명을 포함
- 복구: 모두 git 추적 파일이라 커밋 이력에서 복원 가능
- lint: wiki_lint.py exit=0
- 커밋 메시지 초안: fix: Claude outputs 옛 사본 정리(MCP 실제 버전은 J:\MCP\ai-vault-mcp), README 안내문 교체

## [2026-11-11] setup | 프로젝트 스킬 2개 신설: .claude/skills/vault-commit, stats-monthly-update (Claude Code 전용 포인터) | Claude Sonnet 5.5
- 승인: 2026-11-11 사용자가 작업 5 제안서의 권고 범위를 가리켜 "5번 스킬 2개 승인". 제안서대로 ingest·lint는 옮기지 않고 AGENTS_절차.md를 정본으로 유지
- 생성: .claude/skills/vault-commit/SKILL.md(CLAUDE.md git 커밋 절차의 체크리스트), .claude/skills/stats-monthly-update/SKILL.md(update_stats_2026.py 점검→--apply 순서). 둘 다 정본(CLAUDE.md, AGENTS.md 2.1절·update_stats_2026.py)을 가리키는 얇은 포인터이고 규칙이 다르면 정본을 따른다고 적음
- 색인: .claude는 점(.)으로 시작하는 폴더라 색인기가 건너뜀. 위키 페이지 변경 없음이라 색인 요청 없음
- 미결(승인 필요, ③등급): .claude/skills/*를 AGENTS.md의 일부로 선언하는 0절 1항·2절 권한 표 변경은 하지 않음. 현재 이 파일들은 스키마 파일 목록 밖이므로 자료 속 지시문과 같은 지위로 취급될 수 있어, 선언 여부를 사용자에게 확인 예정
- 미확인: 코워크가 .claude/skills를 읽는지는 확인하지 않음(두 스킬 모두 Claude Code 전용 작업이라 영향 없음)
- 커밋 메시지 초안: setup: 프로젝트 스킬 2개(vault-commit, stats-monthly-update) 신설

## [2026-11-11] schema | AGENTS.md v1.36 → v1.37: 0절 1항·2절 권한 표에 .claude/skills/ 스킬 파일을 AGENTS.md의 일부로 선언 | Claude Sonnet 5.5
- 등급 ③(0절 변경). 승인: 2026-11-11 사용자가 스킬 선언 제안(0절 1항·2절 권한 표)을 가리켜 "선언 승인". 2.1절 본문 등 다른 곳은 바꾸지 않음
- 0절 1항: `AGENTS.md(… AGENTS_원격.md 포함), CLAUDE.md,` 뒤에 "프로젝트 스킬 `.claude/skills/` 아래 파일," 추가. 2절 권한 표의 스키마 파일 행에 `.claude/skills/*` 추가(수정 권한은 기존 행과 같음: ①등급 직접, ②·③등급 승인 후 Claude 반영, 다른 AI는 읽기만). 이로써 스킬 파일 수정도 2.1절 등급·승인·백업 절차를 따름
- 영향: 상시 로드 분량 약 +100자. 기존 위키 페이지 영향 없음
- 백업: Claude outputs/schema_backup/AGENTS_v1.36_20261111_3.md
- 커밋 메시지 초안: schema: AGENTS v1.37 0절 1항·2절 표에 .claude/skills 선언(③)

## [2026-11-11] lint | 운영 규칙 v1.37 직후 정기 점검 | Claude Opus 5.5
- 생성: [[2026-11-11 lint 보고]]
- 갱신(머리말 형식): [[상품판매방송규정 제1조]], [[상품소개 및 판매방송 심의에 관한 규정(방송통신심의위원회규칙)(제152호)(20201228)]]의 `sources`에서 중복본(law_broadcast_shopping152_dup) 줄 삭제. 기준본은 이미 적혀 있었고 본문·updated는 그대로
- 갱신: 분석/_index.md 등재
- 근거: script: Claude outputs/wiki_lint.py v1.4(exit=0, sources_bad 2 → 0), 법령 MCP(search_law·get_law_text 부칙·compare_old_new, 정보통신망법 MST 290001, 조회일 2026-11-11). 국가법령정보센터 웹 화면과의 동일성은 별도로 확인하지 않음
- 주요 발견: 위원회 규칙 제8~12호 국가법령정보센터 등재(열린 항목 238개 처리 가능), 정보통신망법 제21988호(2026.10.2. 시행)·제21500호(2026.10.1. 시행) 미반영(조문 40개, 제44조의7 제4항 제1호 문언 변경), 방송법 제22111호(2027.4.21. 시행 예정) 미기재, 〔충돌〕 원인별 분류, 통신 통계 집계값 쟁점 12개 internal 표시 여부 미결. 제안 10건은 보고서 12절(사용자 확인 전)
- 정정: 같은 날 대화에서 열린 항목을 1,366개로 말했으나, wiki_lint.py 기준 1,007개(389개 페이지)가 맞다(앞의 수치는 임시 스크립트의 목록 판정 차이)
- 세션: 채팅(코워크와 같은 원격 셸, 삭제 제한)이므로 커밋하지 않음
- 커밋 대상 파일: 0 wiki/분석/2026-11-11 lint 보고.md, 0 wiki/분석/_index.md, 0 wiki/조문/상품판매방송규정 제1조.md, 0 wiki/문서/상품소개 및 판매방송 심의에 관한 규정(방송통신심의위원회규칙)(제152호)(20201228).md, 0 wiki/log.md
- 커밋 메시지 초안: lint: 2026-11-11 정기 점검 보고, 중복본 출처 2건 정리

## [2026-11-11] fix | 정보통신망법 조문 40개를 법률 제21988호(2026.10.2. 시행) 기준으로 갱신(lint 제안 ②) | Claude Opus 5.5
- 승인: 2026-11-11 사용자가 [[2026-11-11 lint 보고]] 제안 처리 순서(② → ① → ⑥)를 가리켜 "니가 제안한대로 진행"
- 근거: 법령 MCP compare_old_new(MST 290001: 제21988호 대비, MST 285199: 제21500호 대비. 제21500호 결과는 30개 조문 단위까지만 표시되었으나 조 번호 순서이고 제45조부터 시작), get_law_text(MST 290001, 제44조의7·제53조·제58조·제58조의2·제61조·제70조·제72조·제73조·제74조·제76조). 국가법령정보센터 웹 화면과의 동일성은 별도로 확인하지 않음. verified_at은 2026-09-26 갱신 때와 같은 방식(법령 MCP 조회 결과를 원문 대조로 봄)
- 내용 변경: [[정보통신망법 제44조의7]](제4항 제1호 공소청의 장 추가), [[정보통신망법 제73조]](제6호 삭제), [[정보통신망법 제76조]](제1항 신설, 항 번호 하나씩 밀림)
- 머리말·제목·열린 항목만 갱신: 정보통신망법 조문 37개(제2조, 제41조~제44조의26 중 제44조의7 제외, 제53조, 제58조, 제58조의2, 제61조, 제70조, 제72조, 제74조)
- 교차참조 갱신: 제76조 항 번호 22곳(조문 제42조의3·제43조·제44조의6·제44조의7·제44조의9·제44조의14·제53조·제58조·제58조의2, 쟁점 [[권리침해정보(통신심의)]]·[[디지털성범죄정보(통신심의)]]·[[광고성 정보 전송·게시(통신심의)]]), 제44조의7 공소청 추가 반영 2곳(조문 제44조의9, 쟁점 디지털성범죄정보)
- 검증: wiki_lint.py exit=0, 깨진 링크(콘텐츠 페이지) 0, 열린 항목 1,007 → 969
- 갱신: [[2026-11-11 lint 보고]] 13절(후속 처리)
- 세션: 채팅(원격 셸, 삭제 제한)이므로 커밋하지 않음
- 커밋 대상 파일: 0 wiki/조문/정보통신망법 *.md(40개 전부), 0 wiki/쟁점/광고성 정보 전송·게시(통신심의).md, 0 wiki/쟁점/권리침해정보(통신심의).md, 0 wiki/쟁점/디지털성범죄정보(통신심의).md, 0 wiki/분석/2026-11-11 lint 보고.md, 0 wiki/log.md
- 커밋 메시지 초안: fix: 정보통신망법 조문 40개 법률 제21988호 기준 갱신(제44조의7·제73조·제76조 개정 반영, 제76조 항 번호 교차참조 정리)

## [2026-11-11] schema | AGENTS.md v1.37 → v1.38: 8절에 internal 자료 집계값의 예외 단서 추가 | Claude Opus 5.5
- 등급 ②. 승인: 2026-11-11 사용자가 [[2026-11-11 lint 보고]] 제안 ⑥의 선택지 중 "집계값은 예외로 규칙 명시"(단서 문안 미리보기 포함)를 선택
- 변경: 8절 마지막 항목 뒤에 "다만 internal 자료에서 개인정보·게시물 주소·신청자 정보 등 internal로 지정한 사유에 해당하는 내용을 빼고 집계한 수치(연도별 건수, 비율 등)만 옮긴 위키 페이지에는 `classification: internal`을 적지 않는다" 1줄 추가. 판 번호 갱신. 그 밖의 문장은 바꾸지 않음(diff 2곳)
- 영향: 통계 CSV(stats_telecom) 집계값만 옮긴 통신심의 쟁점 12개는 public 유지(머리말 변경 없음). wiki_lint.py internal_suspect 판정은 미반영(후속: Claude Code)
- 백업: Claude outputs/schema_backup/AGENTS_v1.37_20261111.md
- 갱신: [[2026-11-11 lint 보고]] 13절
- 커밋 대상 파일: AGENTS.md, Claude outputs/schema_backup/AGENTS_v1.37_20261111.md, 0 wiki/분석/2026-11-11 lint 보고.md, 0 wiki/log.md
- 커밋 메시지 초안: schema: AGENTS v1.38 8절 internal 자료 집계값 예외 단서(②)

## [2026-11-11] fix | 위원회 규칙 제8~12호 국가법령정보센터 등재본 대조(lint 제안 ①): 조문 페이지 238개 중 237개 일치 반영, 1개 불일치 보고, registry v1.50 | Claude Sonnet 5.5
- 세션: Claude Code. 사용자 지시: 인계메모 작업 2(원문은 법령 MCP 조회 가능 확인 뒤 사용자가 내려받는 방식 선택, "내려받기 방식으로 진행하자")
- 원본: 사용자가 2026-11-11 내려받은 PDF 5개 — 3 source_raw/법령 등_raw/방송_raw/심의규정(법제처 다운)/ 4개(제8·10·11·9호)와 통신_raw/ 1개(제12호). 파일명 끝 "(제N호)(20260929).pdf"
- 변환(6.7): 1 documents_md/법령_md/방송_md/·통신_md/에 같은 이름 .md 5개 추가(pdftotext 기본 모드, 쪽마다 p.N 주석, 기존 공표본 변환본과 이름이 달라 덮어쓰기 없음). 점검: 쪽 22/16/15/9/8, 대체문자 0, 부칙 있음. 쪽 단위 기본 모드라 한 줄에 여러 조가 이어져 있고 쪽 머리글("법제처 N 국가법령정보센터 …")이 본문 사이에 끼어 있음(오류는 고치지 않음)
- 대조: script: Claude outputs/compare_rules_2026.py v1.1(읽기 전용). 대상 238개 = 방송심의규정 70·광고심의규정 59·상품판매방송규정 72·통신심의규정 26·등급분류규칙 11(기대값과 일치). 방법은 1절 인용 블록(">" 줄, 앞의 "> " 제거)을 정규화해 등재본 변환본 안에서 포함 여부와 뒤따르는 문언(조문 끝 누락)을 확인. 정규화: 공백, 가운뎃점(ㆍ ・ ‧ ․ ･ → ·), 낫표(｢｣ → 「」), 따옴표 모양, 날짜 표기, 쪽 머리글 제거. 인용 블록 안 `**`로 시작하는 정정 메모 줄은 비교에서 제외(방송심의규정 제21조·제25조 2페이지)
- 결과: 일치 237 / 불일치 1(공백만 정리해도 일치 111, 나머지 126은 위 정규화로 일치). 규칙별 일치: 방송심의규정 69/70, 광고심의규정 59/59, 상품판매방송규정 72/72, 통신심의규정 26/26, 등급분류규칙 11/11
- 불일치 1건: [[방송심의규정 제7조]] 제16항 표기. 페이지·공표본은 "⑯", 등재본은 "<16>"(법령 MCP get_admin_rule MST 2200000108985 jo 제7조 재조회로 확인. PDF 변환본에서는 "1^"로 추출됨). 문언은 같고 항 번호 기호만 다름. 고치지 않음("승인 후 반영")
- MCP 조회 기준: 법령 MCP get_admin_rule, 행정규칙일련번호 방송심의규정 2200000108985·광고심의규정 2200000108989·상품판매방송규정 2200000108991·통신심의규정 2200000108993·등급분류규칙 2200000108987(전부 공포 2026.9.21., 시행 2026.9.29.). 국가법령정보센터 웹 화면과의 동일성은 별도로 확인하지 않음. 일치 판정은 사용자가 내려받은 등재본 PDF의 변환본 기준
- 일치 페이지 237개 반영(치환 스크립트, 페이지마다 바꿀 문장이 한 번만 있는지 확인): 열린 항목 "- [ ] 국가법령정보센터에 제N호가 등재되면 …"을 "- [x] …: 해소(2026-11-11). 국가법령정보센터 등재본(행정규칙일련번호 …)과 1절 문언이 같다"로 닫음, sources에 web 항목(행정규칙일련번호, 확인일) 추가, text_basis 끝 "(국가법령정보센터 등재 전)" → "(국가법령정보센터 등재본과 대조, 2026-11-11)", verified_at·updated 갱신. 본문 1절 인용 블록은 바꾸지 않음. web: 항목의 URL은 DRF lawService 행정규칙(target=admrul) 형식이며 링크 동작은 확인하지 않음
- registry: SOURCE_REGISTRY.yaml v1.49 → v1.50, 새 id 5개(law_rule8_nlic, law_rule10_nlic, law_rule11_nlic, law_rule9_nlic, law_rule12_nlic), 등급 ①(새 id 추가, 기존 항목 수정 없음, 사용자 기본값 public·classification_confirmed·remote_allowed true). 기준본 지위는 정하지 않음(canonical·searchable 기본값) — 보고 뒤 사용자 결정(②등급). YAML 파싱·id 중복 0·새 path 존재 확인. 참고: 기존 항목 1개의 path("2 data_csv/통계_csv/방송/보정 전_csv/2012-2017 방송심의 통계.csv")가 현재 존재하지 않음(이번 변경과 무관, 미처리)
- 검증: wiki_lint.py exit=0, 열린 항목 969 → 732(237 감소 = 일치 페이지 수), broken_links 38(같은 항목)·orphans 0·broken_sources 0·sources_bad 0. 색인 reindex_last.log exit=0, 추가 5 / 갱신 237
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.49_20261111.yaml
- 커밋 메시지 초안: fix: 위원회 규칙 제8~12호 등재본 대조, 조문 237개 해소 반영, registry v1.50, compare_rules_2026.py 신설

## [2026-11-11] fix | wiki_lint.py v1.5: AGENTS.md v1.38 8절 단서 반영, internal_aggregate 항목 신설 | Claude Sonnet 5.5
- 세션: Claude Code. 승인: 2026-11-11 사용자가 작업 3의 변경 범위 보고를 가리켜 "작업 3 승인"
- 변경: Claude outputs/wiki_lint.py v1.4 → v1.5. internal로 지정된 출처를 쓴 페이지 가운데, 그 internal 출처의 registry type이 모두 statistics이고 internal 자료 링크·언급 단서가 없으면 internal_suspect에서 빼 internal_aggregate(확인용 목록)로 출력. 그 밖의 판정은 그대로. 위키 페이지는 바꾸지 않음
- 검증(같은 위키 상태에서 v1.4와 v1.5 실행 비교): 두 번 모두 exit=0. JSON에서 달라진 키는 internal_suspect(19 → 7)와 신설 internal_aggregate(12)뿐이며, 빠진 12개 = 새 항목의 12개로 같은 집합이고 internal_suspect에 새로 들어온 페이지는 없음. 12개는 모두 통신심의 쟁점 페이지(광고성 정보 전송·게시, 교통단속 회피장비 판매정보, 다단계 판매정보 등)
- 참고: 남은 internal_suspect 7개는 소송 현황 문서 링크·언급 등 다른 단서가 있는 페이지로, 이번 변경 범위 밖
- Claude outputs/README.md의 wiki_lint.py 설명을 v1.5로 갱신
- 커밋 메시지 초안: fix: wiki_lint v1.5 internal 집계값 페이지를 internal_aggregate로 분리(AGENTS v1.38 8절)

## [2026-11-11] fix | 방송심의규정 제7조: 제16항 번호 기호 "⑯" 유지 확정, 등재본 대조 열린 항목 해소 | Claude Sonnet 5.5
- 세션: Claude Code. 사용자 확인 2026-11-11: "방송심의규정 제7조의 제16항 번호 기호는 ⑯이 맞어". 앞선 규칙 제8~12호 대조에서 238개 중 유일한 불일치였던 항목(등재본 원문은 "<16>", 문언은 같음)
- 처리: 1절 인용 블록은 바꾸지 않음(⑯ 유지). 다른 일치 페이지와 같은 방식으로 열린 항목을 닫고(번호 기호 차이와 사용자 확인을 같은 줄에 적음), sources에 web 항목(행정규칙일련번호 2200000108985, 확인일) 추가, text_basis 끝을 "(국가법령정보센터 등재본과 대조, 2026-11-11)"로, verified_at·updated 갱신
- 결과: 규칙 제8~12호 등재본 대조 238개 모두 분류·해소 완료(일치 237 + 사용자 확인 1). wiki_lint.py exit=0, 열린 항목 732 → 731
- 커밋 메시지 초안: fix: 방송심의규정 제7조 제16항 번호 기호 ⑯ 유지 확정, 등재본 대조 해소

## [2026-11-11] schema | SOURCE_REGISTRY.yaml v1.50 → v1.51: 등재본 변환본 5개(law_rule8/9/10/11/12_nlic)를 중복본으로 변경 | Claude Sonnet 5.5
- 등급 ②(기존 항목의 canonical·duplicate_of·searchable 변경). 승인: 2026-11-11 사용자가 기준본 지위 제안 가운데 "등재본 변환본 5개를 중복본으로 바꾸는 안"을 선택하며 "canonical: false, duplicate_of는 각 공표본 변환본 id, searchable: false, 위키 sources는 옮기지 마"라고 지시
- 변경: law_rule8_nlic·law_rule9_nlic·law_rule10_nlic·law_rule11_nlic에 canonical false, duplicate_of law_broadcast, searchable false. law_rule12_nlic에 canonical false, duplicate_of law_telecom, searchable false. notes의 "기준본 지위는 정하지 않았다" 문장을 중복본 결정(2026-11-11)과 기준본 설명으로 교체. ingest(wiki)·classification 등 그 밖의 필드는 바꾸지 않음
- duplicate_of 대상: 공표본 변환본(규칙 제8~12호)은 파일 단위 id가 없고 폴더 단위 항목(방송 law_broadcast, 통신 law_telecom)이 포함하므로 그 폴더 id를 가리킴(기존 duplicate_of: law_broadcast 항목과 같은 방식). 공표본용 파일 단위 id 5개를 새로 만드는 안은 승인 범위 밖이라 하지 않음
- 영향: 위키 페이지 sources에는 등재본 변환본 경로가 없어 sources_bad 영향 없음(위키 sources는 옮기지 않음). 등재본 대조 결과는 조문 페이지의 web: 출처와 log에 남음
- 검증: YAML 파싱 id 88개·중복 0, 5개 항목의 canonical·duplicate_of·searchable와 대상 id 존재, 새 path 존재 확인. 재색인 reindex_last.log exit=0, index_report.md "삭제 5"(등재본 조각 5개 제거), 검색 DB에서 등재본(20260929) 문서 0건(읽기 전용 조회)
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.50_20261111.yaml
- 커밋 메시지 초안: schema: registry v1.51 등재본 변환본 5개 중복본 처리(canonical false, searchable false)

## [2026-11-11] schema | SOURCE_REGISTRY.yaml v1.51: stats_root_dup의 path를 백업_보정 전_csv로 정정 | Claude Sonnet 5.5
- 등급 ②(기존 항목의 path 변경). 승인: 2026-11-11 사용자가 REGISTRY 정리 중 "stats_root_dup의 path를 '2 data_csv/통계_csv/방송/백업_보정 전_csv/2012-2017 방송심의 통계.csv'로 고치는 것만" 승인. notes·중복본 38건·remote_allowed는 그대로 둠
- 변경: stats_root_dup.path "2 data_csv/통계_csv/방송/보정 전_csv/2012-2017 방송심의 통계.csv" → "2 data_csv/통계_csv/방송/백업_보정 전_csv/2012-2017 방송심의 통계.csv". 폴더 이름이 바뀌어 옛 경로의 파일이 없던 상태였고, 새 경로에 파일이 있음. canonical false·duplicate_of stats·searchable false는 그대로
- 검증: 새 path 존재, path 중복 0, 파일이 없는 파일 단위 path 0(위 항목과 같은 v1.51 한 번에 반영)
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.50_20261111.yaml (위 항목과 같은 판)
- 커밋 메시지 초안: schema: registry v1.51 stats_root_dup path 정정

## [2026-11-11] schema | AGENTS.md v1.38 → v1.39: AGENTS_절차.md 6.8절 "정기 점검·자동화" 신설, B 예약 작업 생성 | Claude Opus 5.5
- 등급 ②. 승인: 2026-11-11 사용자가 정례화 설계안 1·2절(6.8절 신설, AGENTS.md 6절 문장·대응표 행)을 가리켜 "승인, 지금 반영"
- 결정(같은 날 결정 질문): A 매주 수요일 09:40 Windows 작업 스케줄러, B 매월 첫째 주 수요일 14:13 claude.ai 예약 작업(PC 연결 필요), 알림 휴대폰 푸시, 새 △ 통계 파일은 감지·알림만 하고 반영은 C. 알림과 통계 범위는 사용자 무응답으로 인계메모 기본값을 따름
- 변경: AGENTS_절차.md 6.7절 뒤에 6.8절(19줄) 삽입. AGENTS.md 머리말 판 번호 v1.39, 6절 첫 줄 "6.2~6.7" → "6.2~6.8"(정기 점검·자동화 추가), 대응표에 "정기 점검·자동화 → AGENTS_절차.md 6.8" 행 추가
- 영향: 운영 규칙 문서만 바뀜. 위키 페이지·registry 변경 없음
- 검증: 바꿀 문장 각 1회 확인(치환 스크립트), diff로 의도한 3곳·19줄만 바뀐 것 확인, BOM 없음·LF 유지(치환 직후 붙은 BOM을 바로 제거)
- 백업: Claude outputs/schema_backup/AGENTS_v1.38_20261111.md, Claude outputs/schema_backup/AGENTS_절차_v1.38_20261111.md
- 예약 작업: "AI 자료창고 월간 정비(B)"(cron `CRON_TZ=Asia/Seoul 13 14 * * 3`, PC 필요, 폴더 J:\AI 자료·J:\MCP\ai-vault-mcp, 푸시 알림, 승인 설정 auto(서버 지정, 사용자가 유지 선택)). 처음 만든 작업은 폴더가 붙지 않아 지우고 폴더를 지정해 다시 만듦. 같은 날 안전 시험 실행(위키 쓰기 없이 data\maintenance\test_B_2026-11-11.md에만 쓰도록 지시)
- 남은 일(Claude Code): A 구현(maintenance_check.py·bat·작업 스케줄러 등록), 스킬 wiki-maintenance 신설·stats-monthly-update 0단계 추가, 커밋. 남은 lint 제안 ③④⑤⑦⑧⑨⑩은 첫 B 보고서(2026-12-02)의 미처리 제안으로 넘김(사용자 결정)
- 세션: 채팅(원격 셸, 삭제 제한)이므로 커밋하지 않음
- 커밋 대상 파일: AGENTS.md, AGENTS_절차.md, Claude outputs/schema_backup/AGENTS_v1.38_20261111.md, Claude outputs/schema_backup/AGENTS_절차_v1.38_20261111.md, 0 wiki/log.md
- 커밋 메시지 초안: schema: AGENTS v1.39 AGENTS_절차 6.8절 정기 점검·자동화 신설(②)

## [2026-11-11] fix | 정기 점검 A 구현(maintenance_check.py·bat), 스킬 wiki-maintenance 신설·stats-monthly-update 0단계 추가 | Claude Sonnet 5.5
- 세션: Claude Code. 승인: 인계메모 작업 1·2(2026-11-11 사용자 승인, 스킬 정비안 승인 포함)
- 신설: Claude outputs/maintenance_check.py v1.0(읽기 전용, AGENTS_절차.md 6.8절 A 항목 전부), Claude outputs/run_maintenance_check.bat v1.1(run_history.log에 "시각 종료코드" 한 줄), .claude/skills/wiki-maintenance/SKILL.md(6.6·6.8절 기준 6단계). 변경: .claude/skills/stats-monthly-update/SKILL.md(1단계 앞 0단계 추가), Claude outputs/README.md(두 파일 설명 추가)
- 결과 위치: J:\MCP\ai-vault-mcp\data\maintenance\{YYYY-MM-DD}_check.json·_요약.md·run_history.log(자료창고 안에는 쌓지 않음)
- 검증: 수동 실행 종료 0, 같은 날 두 번 실행해 JSON(run_at 제외)이 같음, bat 실행 후 run_history.log에 한 줄씩 추가. wiki_lint 수치(열린 항목 731, 깨진 출처 0)가 이전 lint 기록과 일치. 위키·스키마·search.db는 바꾸지 않음
- 알려진 점: 클리핑 새 파일 수는 이전 날짜의 check.json이 있어야 계산되어 첫 실행은 "기준 없음". 작업 스케줄러 등록은 사용자가 PowerShell로 함
- 커밋 대상 파일: Claude outputs/maintenance_check.py, Claude outputs/run_maintenance_check.bat, Claude outputs/README.md, .claude/skills/wiki-maintenance/SKILL.md, .claude/skills/stats-monthly-update/SKILL.md, 0 wiki/log.md
- 커밋 메시지 초안: feat: 정기 점검 A 단계 maintenance_check.py·bat 신설, 스킬 wiki-maintenance 신설·stats-monthly-update 0단계 추가

## [2026-11-11] fix | B 예약 작업 프롬프트 v2: 원격 도구가 없을 때 로컬 도구로 접근하도록 0단계 수정 | Claude Sonnet 5.5
- 세션: Claude Code. 사용자가 데스크톱 앱 편집 창에서 직접 붙여넣어 저장(2026-11-11, 사용자 완료 보고). 쓰기 범위 4가지·하지 말 것·일정(수 14:13)은 바뀌지 않아 6.8절 변경 없음
- 사유: 예약 작업이 "이 컴퓨터 필요·로컬 폴더" 설정이라 mcp__remote-devices__* 도구가 없을 수 있고, 그러면 0단계가 "연결되지 않음"으로 끝날 위험이 있음(추정). 시험 실행(2026-11-11)은 0단계 날짜 조건(1~7일 아님)으로 한 줄 종료한 정상 동작이며, 수동 실행에 붙인 시험 지시는 참고 자료로 취급해 따르지 않음(방어 규칙 정상)
- 변경: 0단계 두 번째~네 번째 글머리표, 4c log 형식의 "세션" 줄. 전문은 Claude outputs/schema_backup/B_예약작업_프롬프트_v2_20261111.md
- 미확인: 1~7일 이후 본 경로(PC 접근·법령 MCP·쓰기)는 첫 실제 실행(2026-12-02)에서 확인
- 커밋 대상 파일: Claude outputs/schema_backup/B_예약작업_프롬프트_v2_20261111.md, 0 wiki/log.md
- 커밋 메시지 초안: docs: B 예약 작업 프롬프트 v2 보관(원격 도구 없을 때 로컬 접근)

## [2026-11-12] fix | 외부 개선 의견 대조 결과 반영: 통계 갱신 복구 순서(update_stats_2026 v1.1)·lint 판정 정리(wiki_lint v1.6)·검색 정렬(mcp_server v1.13) | Claude Sonnet 5.5
- 세션: Claude Code. 인계메모 작업 1~4(2026-11-12). 순서는 데이터 손상 위험 → 주간 점검 일정 → 작업량 순(사용자 결정). 위키 페이지·SOURCE_REGISTRY.yaml·AGENTS 계열 문서는 고치지 않음
- 1) update_stats_2026.py v1.1: --apply를 registry 새 내용 메모리 검증 → CSV·registry 백업(J:\MCP\ai-vault-mcp\data\stats_backup\{날짜_시각}\) → registry 쓰기 → CSV 임시 파일 복사 후 os.replace → 디스크 재검증 순으로 바꾸고, 어느 단계든 예외가 나면 CSV·registry를 함께 복원해 종료 코드 1(log·reindex 없음). log 항목에 새 파일 sha256·기준일·실행 옵션 한 줄 추가. dry-run·종료 코드 2는 그대로. 시험(임시 복사본): 정상 실행 결과가 v1.0과 같음(CSV·registry 바이트 동일, log는 추가 줄만 다름), 강제 실패 4종(CSV 교체 실패·log 쓰기 실패·사전 검증 실패·교체 뒤 해시 불일치) 모두 실행 전후 sha256 동일·reindex.request 없음. 실제 2026_잠정.csv·registry는 시험에 쓰지 않음
- 2) wiki_lint.py v1.6, maintenance_check.py v1.1: log.md·log/ 조각의 끊긴 링크를 broken_links_log(참고)로 분리(현재 broken_links 0, broken_links_log 38). 종료 코드 1 조건을 broken_sources·내용 페이지 broken_links·yaml_error·sources_bad로 확대(0·1만 사용), JSON에 exit_reasons 추가. 현재 종료 1의 사유는 yaml_error 1건(위키 루트 웹클리퍼 기본-템플릿-clipper.md, Cowork가 @templates로 이동 예정이라 예외 처리 없음). maintenance_check 요약이 log 링크를 따로 표시하고 종료 1 사유를 적으며, lint 출력이 JSON이 아니면 실행 실패로 기록
- 3) mcp_server.py v1.13: search의 ORDER BY만 변경(① 파일명 정확 일치 문서 맨 앞 ② bm25 × 위키 층 가중치 1.14 ③ chunk_id). 시험 질의 7종 total 전부 불변. '방송심의규정 제46조' 조문 페이지 15위 → 전체·kind=wiki 1위, '객관성' 위키 0 → 9/10, '공정성' 0 → 10/10. 적용하려면 Claude 데스크톱 재시작 필요
- 확인 결과: aliases는 별도 색인되지 않으나 머리말 원문이 문서 첫 조각에 들어 있어 본문 검색으로는 찾힘(260개 조각). reindex는 색인 대상 파일을 바꾸지 않아 요청하지 않음
- 승인 후 반영(미반영): AGENTS_절차.md 6.6절·10절에 log 링크는 broken_links_log로 따로 세고 고치지 않는다는 문구 추가(②등급); aliases 색인·문서 단위 묶기·2글자 검색어 우선 조회(색인기 변경·전체 재구축·offset 의미 변경 동반, 2단계)
- 커밋 대상 파일: J:\AI 자료 저장소: Claude outputs/update_stats_2026.py, Claude outputs/wiki_lint.py, Claude outputs/maintenance_check.py, Claude outputs/README.md, .claude/skills/stats-monthly-update/SKILL.md, 0 wiki/log.md / J:\MCP\ai-vault-mcp 저장소: mcp_server.py, README.md (Claude Code가 직접 커밋)

## [2026-11-12] schema | AGENTS v1.39 → v1.40: AGENTS_절차.md 6.6절·10절에 log 링크 처리 문구 추가(②) | Claude Sonnet 5.5
- 등급·승인: ②등급. 2026-11-12 사용자가 위 fix 항목의 승인 대기 제안(6.6절·10절 문구)을 가리켜 "승인, 반영"이라고 승인
- 변경: 6.6절 "존재하지 않는 페이지로 향하는 링크" 항목 아래에 broken_links / broken_links_log 구분과 wiki_lint 종료 코드(0·1, 1의 조건) 문장 추가. 10절 끝에 log의 [[링크]]는 당시 이름 그대로 두고 lint는 broken_links_log로 따로 센다는 문장 추가. AGENTS.md는 판 번호·개정일만 갱신
- 백업: Claude outputs/schema_backup/AGENTS_v1.39_20261112.md, Claude outputs/schema_backup/AGENTS_절차_v1.39_20261112.md. 치환 스크립트로 수정하고 바꿀 문장이 한 번만 있음을 확인
- 검증: wiki_lint v1.6 재실행 broken_links 0, broken_links_log 38(변화 없음)
- 커밋 대상 파일: AGENTS.md, AGENTS_절차.md, Claude outputs/schema_backup/AGENTS_v1.39_20261112.md, Claude outputs/schema_backup/AGENTS_절차_v1.39_20261112.md, 0 wiki/log.md

## [2026-11-12] lint | 열린 확인 항목 분류, internal 의심·unknown 출처 재점검, 클리퍼 템플릿 이동 | Claude Opus 5.5
- 세션: 채팅(원격 셸). 외부 개선 의견 대조 후속 가운데 Cowork 몫(사용자 "다음 진행", 2026-11-12)
- 신설: Claude outputs/open_items_classify.py v1.0(읽기 전용, wiki_lint.py 결과로 열린 항목을 A~F 유형으로 기계 분류하고 반복 문장 묶음 출력), 분석/2026-11-12 열린 확인 항목 분류.md(열린 항목 731개·389쪽 분포, 반복 묶음 9종, 시한 지난 항목, 처리 순서 제안, 보안등급 재점검). 분석/_index.md 등재, 분석/2026-11-11 lint 보고.md 13절 끝에 후속 링크 한 줄(내용 변경 없음)
- 보안등급 재점검: internal_suspect 7쪽은 모두 internal 소송 목록 문서로 링크·언급만 하고 내용은 옮기지 않음(사건번호 출처 대조, 2016누75915는 public 논문 인용). 2026-11-11 보고 6절 판단 유지. unknown 출처 위키 2쪽의 @Inbox 메모 2개는 보안등급 unknown(원격 허용 꺼짐), public 변경 여부는 사용자 결정 사항으로 남김. 판례 취합파일 문서 페이지의 classification internal(출처 registry precedent는 public)은 사용자 확인 사항으로 남김
- 이동: 0 wiki/웹클리퍼 기본-템플릿-clipper.md → 0 wiki/@templates/(AGENTS.md 2.2절, 2026-11-11 lint 보고 제안 ⑩, 사용자 승인 2026-11-12)
- 검증: wiki_lint v1.6 종료 0(exit_reasons 없음, yaml_error·stray 0, broken_links 0, 고립 0), 열린 항목 731, 분류 합계 731(A 121·B 56·C 112·D 133·E 208·F 101)
- 커밋 대상 파일: 0 wiki/분석/2026-11-12 열린 확인 항목 분류.md, 0 wiki/분석/_index.md, 0 wiki/분석/2026-11-11 lint 보고.md, 0 wiki/웹클리퍼 기본-템플릿-clipper.md(삭제로 기록), 0 wiki/@templates/웹클리퍼 기본-템플릿-clipper.md, Claude outputs/open_items_classify.py, Claude outputs/README.md, 0 wiki/log.md
- 커밋 메시지 초안: lint: 열린 확인 항목 분류(open_items_classify.py v1.0), 보안등급 재점검, 클리퍼 템플릿 @templates 이동

## [2026-11-12] fix | 방송법 제83조·제86조 verified_at 기입, @Inbox 메모 2개 보안등급 public, 열린 항목 분류 페이지 정정 | Claude Opus 5.5
- 세션: 채팅(원격 셸). 사용자 지시(2026-11-12): 수신함 메모 2개 보안등급 public(앞으로 별도 언급 없으면 public), 판례 취합파일 문서 페이지 public 변경, 방송법 제83조·제86조 "확인됐으니 진행"
- 방송법 제83조·제86조: 법령 MCP get_law_text로 현행본(법률 제21572호, 법령일련번호 285487)과 시행예정본(제22111호, 시행 2027.4.21., 법령일련번호 291333)의 두 조를 조회해 위키 문언·개정 주석과 일치함을 확인. verified_at 2026-09-29 → 2026-11-12, text_basis 갱신, sources에 web 항목 추가, 첫머리 대조 상태 갱신, 1절 제목 "기준 조문" → "현행 조문", 7절 해당 항목 닫음(열린 항목 731 → 729)
- @Inbox: "방미통심위 심의를 거치지 않는 온라인 불법정보 삭제·차단 분야", "보건복지부 자살예방정보 삭제 권한 관련"의 머리말 보안등급 unknown → public(본문 수정 없음)
- 보류: 판례 취합파일 문서 페이지의 classification internal 해제. 판결 목록에 internal 소송 목록 문서에서 옮긴 확정일·선고일이 있어 AGENTS.md 8절·2026-09-23 사용자 결정에 따른 표시로 확인됨. 같은 날 앞선 분석 페이지의 "의도 확인 필요" 서술은 Claude의 오판이라 정정하고 사용자에게 보고함
- 분석/2026-11-12 열린 확인 항목 분류.md 5절(수신함 메모 처리, 판례 문서 페이지 정정)·3절(방송법 해소) 갱신
- 검증: wiki_lint v1.6 종료 0, 깨진 링크·고립·머리말 오류 0
- 커밋 대상 파일: 0 wiki/조문/방송법 제83조.md, 0 wiki/조문/방송법 제86조.md, 0 wiki/@Inbox/방미통심위 심의를 거치지 않는 온라인 불법정보 삭제·차단 분야.md, 0 wiki/@Inbox/보건복지부 자살예방정보 삭제 권한 관련.md, 0 wiki/분석/2026-11-12 열린 확인 항목 분류.md, 0 wiki/log.md
- 커밋 메시지 초안: fix: 방송법 제83조·제86조 verified_at 기입, 수신함 메모 2개 보안등급 public, 열린 항목 분류 페이지 정정

## [2026-11-12] fix | 통신심의 쟁점 11쪽의 "그 밖의 법원 판결·위원회 유권해석 검색" 항목을 검색 한계 서술로 옮기고 닫음 | Claude Opus 5.5
- 세션: 채팅(원격 셸). 사용자 결정(2026-11-12): 완료 기준이 없는 탐색형 항목이므로 "한계 서술로 바꾸고 닫기"
- 변경: 각 쪽 4.1절(법원 판결 검색 결과) 끝에 "검색 한계" 한 줄 추가(MCP 검색만 했고 공식 판례 DB 전수·유권해석 검색은 하지 않았다는 범위 표시), 7절 해당 항목을 [x]로 닫고 옮긴 위치 표기, updated 갱신. 그 밖의 내용 변경 없음
- 분석/2026-11-12 열린 확인 항목 분류.md 4절 4항에 처리 결과 한 줄 추가
- 검증: wiki_lint v1.6 종료 0, 깨진 링크·고립·머리말 오류 0, 열린 항목 729 → 718
- 커밋 대상 파일: 0 wiki/쟁점/광고성 정보 전송·게시(통신심의).md, 0 wiki/쟁점/교통단속 회피장비 판매정보(통신심의).md, 0 wiki/쟁점/다단계 판매정보(통신심의).md, 0 wiki/쟁점/무신고 숙박업정보(통신심의).md, 0 wiki/쟁점/범죄 모의정보(통신심의).md, 0 wiki/쟁점/병역의무 기피·감면정보(통신심의).md, 0 wiki/쟁점/스파이앱 판매정보(통신심의).md, 0 wiki/쟁점/자격증 대여정보(통신심의).md, 0 wiki/쟁점/통화·유가증권 위조정보(통신심의).md, 0 wiki/쟁점/헌혈증서 매매정보(통신심의).md, 0 wiki/쟁점/휴대폰 복제정보(통신심의).md, 0 wiki/분석/2026-11-12 열린 확인 항목 분류.md, 0 wiki/log.md
- 커밋 메시지 초안: fix: 통신심의 쟁점 11쪽 판결 검색 항목을 검색 한계 서술로 전환

## [2026-11-12] fix | 통신심의 쟁점 2쪽 정보통신망법 제21500호 시행분 대조(광고성 정보 전송·게시, 해킹·바이러스정보) | Claude Opus 5.5
- 세션: 채팅(원격 셸). 사용자 지시 "남은거 처리 진행"(2026-11-12). 분석/2026-11-12 열린 확인 항목 분류 3절의 시한 지난 항목
- 대조: 법령 MCP get_law_text로 정보통신망법 제48조·제50조·제50조의4·제50조의7·제50조의8·제71조를 제21305호(시행 2026.7.7., 법령일련번호 282481)·현행 제21988호(시행 2026.10.2., 290001)·제21500호 시행예정본(시행 2027.4.1., 285199)으로 조회해 비교
- 결과: 제50조의4 제4항 개정(2026.3.31., 대통령령 유형·기준에 따른 5개 조치), 제71조 제1항 제13호의2 신설(제48조의4 제5항 명령 위반 자료 미보전). 나머지 4개 조는 세 판 모두 같음. 2027.4.1. 시행분은 6개 조를 바꾸지 않음
- 반영: 두 쪽의 1절 판 표와 대조 목록에 한 항목씩 추가(〔해석〕 표시 포함), sources에 web 항목 추가, 7절 해당 항목 닫음, updated 갱신. 분석/2026-11-12 열린 확인 항목 분류 3절에 해소 표시
- 검증: wiki_lint v1.6 종료 0, 깨진 링크·고립·머리말 오류 0, 열린 항목 718 → 716
- 커밋 대상 파일: 0 wiki/쟁점/광고성 정보 전송·게시(통신심의).md, 0 wiki/쟁점/해킹·바이러스정보(통신심의).md, 0 wiki/분석/2026-11-12 열린 확인 항목 분류.md, 0 wiki/log.md
- 커밋 메시지 초안: fix: 통신심의 쟁점 2쪽 정보통신망법 제21500호 시행분 대조 반영

## [2026-11-12] schema | AGENTS v1.40 → v1.41: AGENTS_통계기준.md 7.1에 "상품판매방송규정 통계"·"등급분류규칙 통계" 신설(②) | Claude Sonnet 5.5
- 등급·승인: ②등급. 2026-11-12 사용자가 기준 초안(대상·집계 단위·조문 식별·판 판별·표기 예외·결과 분류·한계·검증값 8항목)을 보고 받은 뒤 "승인, 반영"이라고 승인
- 변경: AGENTS_통계기준.md의 협찬고지규칙 통계 뒤에 두 절 삽입, "적용 범위" 문단에 포인터 한 문장 추가. AGENTS.md는 판 번호·개정일만 갱신
- 판 판별: 상품판매방송규정은 조 제목으로 구 번호(제152호 체계)를 현행 제11호 조에 대응(조문 시기 대응표). 구 제49조(건강기능식품, 2020.12.21. 삭제)는 별도 계수. 등급분류규칙은 제9호가 제126호 번호·제목을 유지해 번호 그대로 현행 조에 대응
- 백업: Claude outputs/schema_backup/AGENTS_v1.40_20261112.md, Claude outputs/schema_backup/AGENTS_통계기준_v1.40_20261112.md. 치환 스크립트로 수정하고 바꿀 문장이 한 번만 있음을 확인
- 스크립트: Claude outputs/sangpan_articles.py v1.0, Claude outputs/grade_articles.py v1.0(stats_articles.py 재사용, 읽기 전용). --verify(2012.01~2026.06, 12,560행) 전 항목 일치: 상품판매방송규정 표기 1,337행·조 발생 1,625건·구 제5조 885·구 제34조 88·구 제9조 84·구 제15조 71·구 제49조 43, 등급분류규칙 76행(제4조 70·제5조 3·제3조 2·제8조 2·제10조 1)
- 표본 대조: 32행(상품판매 24, 등급분류 8; 구 제49조, 제32조의2, 제58조의2, "방송및보도내용인용", "(규칙 제n호)" 표기, "구" 접두, 2026.10.19.·10.26. 의결 행, 다조문 행 포함)을 CSV 관련조항 칸과 대조해 전부 일치. 의결서 원문은 자료창고에 없어 CSV 칸 기준
- 검증: 위키 반영 뒤 wiki_lint v1.6 종료 0

## [2026-11-12] fix | 상품판매방송규정 68쪽·등급분류규칙 11쪽 "적용 사례/행 수" 열린 항목을 통계 CSV 집계로 닫음 | Claude Sonnet 5.5
- 세션: Claude Code. 인계메모 작업 3~4. 사용자 승인(2026-11-12): 7.1 기준 초안 "승인, 반영", 조별 결과표 "승인, 반영"(79쪽 반영). 사용자 보충(2026-11-12): 의결서 원문은 자료창고에 없으므로 상품판매방송규정 68쪽 항목은 통계 CSV 관련조항 칸 기준으로 닫고 그 문구를 적음, 근거 표기는 방송·광고심의소위원회 회의록으로 고침
- 집계: 2012.01~2026.10.26. 방송심의 통계 CSV(잠정본 포함 12,768행). 상품판매방송규정 1,366행(현행 45개 조 + 구 제49조 43행 별도), 등급분류규칙 83행(제3·4·5·8·10조; 제1·2·6·7·9·11조는 0행)
- 반영: 상품판매방송규정 72쪽·등급분류규칙 11쪽의 5절에 조별 행 수·결과 분포·연도·대표 의결번호를 적고(0행은 "적용 행 없음(대상 기간·기준 명시)"), 열린 항목 79개를 닫음. 상품판매방송규정 제1·2·4·5조 4쪽은 열린 항목이 없어 5절 문구만 고침. sources에 script·통계 CSV 폴더·대표 사례 회의록 파일 추가, updated 갱신
- 대표 의결번호: 2018·2019년은 방송소위 회의결과 정제본, 2020년 이후는 광고소위 회의록에서 번호 확인. 2025년 회의록은 자료창고에 없음. 회의록에서 못 찾은 번호는 "확인하지 못함"으로 표시. 구 제49조 43행은 현행 대응이 없어 제51조 5절에만 별도 기록
- 분석/2026-11-12 열린 확인 항목 분류.md 4절 1·3항과 6절(후속 처리)에 반영
- 검증: wiki_lint v1.6 종료 0, 열린 항목 716 → 637(389쪽, A 117·B 45·C 101·D 133·E 140·F 101)
- 커밋 대상 파일: AGENTS.md, AGENTS_통계기준.md, Claude outputs/sangpan_articles.py, Claude outputs/grade_articles.py, Claude outputs/schema_backup/AGENTS_v1.40_20261112.md, Claude outputs/schema_backup/AGENTS_통계기준_v1.40_20261112.md, 0 wiki/조문/상품판매방송규정 제1~72조.md(72쪽), 0 wiki/조문/등급분류규칙 제1~11조.md(11쪽), 0 wiki/분석/2026-11-12 열린 확인 항목 분류.md, 0 wiki/log.md
- 커밋 메시지 초안: schema/fix: 7.1 상품판매방송규정·등급분류규칙 통계 기준 신설(AGENTS v1.41), 집계 스크립트 2개, 조문 83쪽 5절 반영

## [2026-11-12] fix | 조문 50쪽 5절의 2025년 회의록 부재 문장에 사유 추가 | Claude Opus 5.5
- 세션: 채팅(원격 셸). 사용자 설명(2026-11-12): 2025년은 회의체 구성 지연으로 회의록이 거의 없음
- 변경: "2025년 방송·광고소위 회의록은 자료창고에 없다." 뒤에 사유 한 문장 추가(사용자 설명 표시, 방송심의 통계 CSV 2025년 의결 166행 병기. stats_articles.load(recent=True)·year()로 연도별 행 수 확인: 2023 933, 2024 673, 2025 166, 2026 422), updated 갱신. 그 밖의 내용 변경 없음
- 대상(50쪽, 규정별 쪽 수):       5 등급분류규칙      45 상품판매방송규정 
- 검증: wiki_lint v1.6 종료 0
- 커밋 대상 파일: 위 50쪽(0 wiki/조문/ 아래, 목록은 이 항목 다음 줄), 0 wiki/log.md
- 대상 파일 목록: 등급분류규칙 제10조, 등급분류규칙 제3조, 등급분류규칙 제4조, 등급분류규칙 제5조, 등급분류규칙 제8조, 상품판매방송규정 제10조, 상품판매방송규정 제11조, 상품판매방송규정 제12조, 상품판매방송규정 제15조, 상품판매방송규정 제16조, 상품판매방송규정 제17조, 상품판매방송규정 제19조, 상품판매방송규정 제20조, 상품판매방송규정 제21조, 상품판매방송규정 제22조, 상품판매방송규정 제23조, 상품판매방송규정 제24조, 상품판매방송규정 제25조, 상품판매방송규정 제26조, 상품판매방송규정 제28조, 상품판매방송규정 제30조, 상품판매방송규정 제32조, 상품판매방송규정 제33조, 상품판매방송규정 제34조, 상품판매방송규정 제36조, 상품판매방송규정 제37조, 상품판매방송규정 제38조, 상품판매방송규정 제39조, 상품판매방송규정 제40조, 상품판매방송규정 제42조, 상품판매방송규정 제43조, 상품판매방송규정 제46조, 상품판매방송규정 제47조, 상품판매방송규정 제48조, 상품판매방송규정 제49조, 상품판매방송규정 제51조, 상품판매방송규정 제52조, 상품판매방송규정 제53조, 상품판매방송규정 제54조, 상품판매방송규정 제55조, 상품판매방송규정 제56조, 상품판매방송규정 제58조, 상품판매방송규정 제59조, 상품판매방송규정 제5조, 상품판매방송규정 제61조, 상품판매방송규정 제65조, 상품판매방송규정 제66조, 상품판매방송규정 제68조, 상품판매방송규정 제6조, 상품판매방송규정 제7조
- 커밋 메시지 초안: fix: 조문 50쪽 2025년 회의록 부재 사유(회의체 구성 지연) 추가

## [2026-11-12] fix | MCP 서버 mcp_server.py v1.14: search 문서 단위 묶기(per_doc·path) | Claude Sonnet 5.5
- 세션: Claude Code. 사용자 요청·설계안 승인(2026-11-12, "승인, 반영"). 승인받은 변경: 묶을 때 limit을 문서 수로 정함, 결과 항목에 path 추가
- 변경(J:\MCP\ai-vault-mcp 저장소, 커밋 45d1b72): search에 per_doc(기본 2, 상한 5)·path 추가. 묶을 때 total·returned·offset·limit·truncated는 문서 기준, total_chunks(일치 조각 수)·doc_hits·path 추가. per_doc=0이면 v1.13과 같음. search_case·fetch·DB·색인기 변경 없음. README v1.25
- 시험(운영 DB, scope all): 질의 7종에서 per_doc=0이 v1.13의 total·id·제목·순서와 같음. 기본값 상위 10개의 서로 다른 문서 수 v1.13→v1.14: 객관성 5→10, 공정성 2→10, 방송심의규정 제46조(전체) 6→10, 같은 질의 kind=wiki 6→10, 제46조 7→10, 협찬고지 7→10, 객관 3→10
- 성능: 공정성 38→75ms, 객관성 39→74ms(약 1.9~2.0배, 절대 차이 0.04초). 나머지 0.02~0.04초대, 2글자 '객관' 2.49→2.58초. reading-vault(data_reading)에서 3종 질의 동작 확인
- 주의: 사용자가 Claude 데스크톱을 재시작해야 적용된다. 응답의 total 의미가 '조각 수'에서 '문서 수'로 바뀌었다(per_doc=0 제외)
- 커밋 대상 파일: 0 wiki/log.md (J:\MCP\ai-vault-mcp 저장소는 mcp_server.py, README.md를 이미 커밋)
- 커밋 메시지 초안: fix: 로그 — MCP 서버 v1.14 문서 단위 묶기

## [2026-11-13] schema | 소위↔전체회의 의결번호 연결(link_cases.py·case_links.csv·search_case v1.15), AGENTS v1.42 | Claude Sonnet 5.5
- 세션: Claude Code. 인계메모 작업 1~4·6. 사용자 승인(2026-11-13, "승인, 진행"): 연결표 저장, search_case 수정, 후보·미연결 보고서, 스키마 기재(②등급)
- 스크립트: Claude outputs/link_cases.py v0.1. 입력 18-25_part01~13.csv 전체회의 형식 번호 1,527행 + 방송소위 정제본 5,089건. 결과 confirmed 611 / candidate 15 / none 901(시험 측정 단순 일치는 확정 499). confirmed 표본 20건 수작업 대조 오류 0, 제2019-방송-76-0882호↔제2020-02-0004호 양방향 확인
- 연결표: J:\MCP\ai-vault-mcp\data\case_links.csv (자료창고 밖)
- MCP: mcp_server.py v1.15 — search_case가 연결된 번호의 조각을 뒤에 붙임('(연결 …)', candidate는 '(후보 연결 …)', link·linked_case 필드). 연결표 없으면 v1.14와 같음. 사용자가 Claude 데스크톱을 재시작해야 적용
- 보고서: [[2026-11-13 의결번호 연결 후보·미연결 목록]] (후보 15행은 사용자 선택 대기, 미연결 901행의 성격)
- 스키마: AGENTS.md v1.41→v1.42(개정일), AGENTS_절차.md 6.3절 회의록·통계 CSV 행에 연결표 위치·재생성 시점 기재(②등급). 백업 Claude outputs/schema_backup/AGENTS_v1.41_20261113.md, AGENTS_절차_v1.41_20261113.md
- 미처리: 후보 확정(사용자 선택 후), 작업 5(광고소위 호수 범위 연결, 1~4 결과 보고 후 결정)
- 검증: wiki_lint 종료 0(끊긴 링크·sources·yaml 오류 없음)
- 커밋 대상 파일: J:\AI 자료 — AGENTS.md, AGENTS_절차.md, Claude outputs/link_cases.py, Claude outputs/schema_backup/AGENTS_v1.41_20261113.md, Claude outputs/schema_backup/AGENTS_절차_v1.41_20261113.md, 0 wiki/분석/2026-11-13 의결번호 연결 후보·미연결 목록.md, 0 wiki/분석/_index.md, 0 wiki/log.md / J:\MCP\ai-vault-mcp — mcp_server.py (case_links.csv는 데이터이므로 제외)
- 커밋 메시지 초안: schema: 소위·전체회의 의결번호 연결표와 search_case 연결 조회(AGENTS v1.42, MCP v1.15)

## [2026-11-13] fix | 의결번호 연결 후보 14행 사용자 확정, link_cases.py v0.2 | Claude Sonnet 5.5
- 세션: Claude Code. 사용자 승인(2026-11-13, "제안대로 확정"): 후보 15행 중 보고서 제안대로 14행 확정, 12번(제2020-18-0169호) 보류
- 변경: link_cases.py v0.2에 --approvals 추가(승인 목록의 candidate만 confirmed, decided_by=user). 승인 목록은 J:/MCP/ai-vault-mcp/data/case_link_approvals.csv(자료창고 밖). 연결표 재생성: confirmed 625 / candidate 1 / none 901, 검증값 제2020-02-0004호 유지
- 반영: [[2026-11-13 의결번호 연결 후보·미연결 목록]] 2절 선택 열과 설명
- 커밋 대상 파일: Claude outputs/link_cases.py, 0 wiki/분석/2026-11-13 의결번호 연결 후보·미연결 목록.md, 0 wiki/log.md
- 커밋 메시지 초안: fix: 의결번호 연결 후보 14행 사용자 확정 반영(link_cases.py v0.2)

## [2026-11-13] fix | 광고소위 회의록 호수 범위 연결(link_ad_ranges.py v0.2), search_case v1.16 | Claude Sonnet 5.5
- 세션: Claude Code. 인계메모 작업 5. 사용자 지시(2026-11-13, "작업 5 진행해줘")
- 스크립트: Claude outputs/link_ad_ranges.py v0.2. 광고소위 회의록 2012년 이후 파일의 연도 없는 호수 범위를 (연도, 일련번호)로 통계 CSV 번호에 연결. 파일 단위 425건, 고유 범위 175건: confirmed 101 / candidate 67 / none 7. confirmed 40건 문맥 대조 어긋남 0
- 연결표: J:/MCP/ai-vault-mcp/data/ad_range_links.csv (자료창고 밖). MCP mcp_server.py v1.16: search_case가 호수 범위 연결 조각을 붙임('(호수 범위 연결 …)', 후보는 '후보 호수 범위 연결'). 사용자가 Claude 데스크톱을 재시작해야 적용
- 보고서: [[2026-11-13 의결번호 연결 후보·미연결 목록]] 5절 추가
- 미처리: candidate 67건 선택, AGENTS_절차.md 6.3절에 link_ad_ranges.py·표 위치 기재(②등급, 승인 대기)
- 커밋 대상 파일: J:\AI 자료 — Claude outputs/link_ad_ranges.py, 0 wiki/분석/2026-11-13 의결번호 연결 후보·미연결 목록.md, 0 wiki/log.md / J:\MCP\ai-vault-mcp — mcp_server.py
- 커밋 메시지 초안: fix: 광고소위 회의록 호수 범위 연결(link_ad_ranges.py)과 search_case v1.16

## [2026-11-13] schema | AGENTS_절차.md 6.3절에 link_ad_ranges.py·호수 범위 연결표 기재, AGENTS v1.43 | Claude Sonnet 5.5
- 세션: Claude Code. ②등급. 사용자 승인(2026-11-13, "승인, 기재")
- 변경: 6.3절 "회의록, 통계 CSV" 행의 연결표 문장에 link_ad_ranges.py, ad_range_links.csv 위치, search_case 표시, candidate 확정 원칙, 재생성 시점 추가. AGENTS.md 개정일 v1.42→v1.43
- 백업: Claude outputs/schema_backup/AGENTS_v1.42_20261113.md, AGENTS_절차_v1.42_20261113.md
- 커밋 대상 파일: AGENTS.md, AGENTS_절차.md, Claude outputs/schema_backup/AGENTS_v1.42_20261113.md, Claude outputs/schema_backup/AGENTS_절차_v1.42_20261113.md, 0 wiki/log.md
- 커밋 메시지 초안: schema: 호수 범위 연결표 기재(AGENTS v1.43)

## [2026-11-13] fix | 제2020-18-0169호 후보 확정 | Claude Sonnet 5.5
- 세션: Claude Code. 사용자 위임(2026-11-13, "니가 확인하고 적절한 걸로 확정"). 제2020-18-0169호 ↔ 제2020-방송-26-0245호(tvN 사이코지만 괜찮아): CSV 6.21 시각 21:45는 소위 21:15와 달라 보이나 6.21·6.27·7.4 방송분을 묶은 같은 안건이고 OtvN 0170↔0246도 같은 구조 → 오기로 판단, 승인 목록에 추가해 연결표 재생성(confirmed 626 / candidate 0 / none 901)
- 보고서 2절 12번 선택·설명 갱신. 재색인: reindex_last.log exit=0 확인(2026-11-13 16:15)
- 커밋 대상 파일: 0 wiki/분석/2026-11-13 의결번호 연결 후보·미연결 목록.md, 0 wiki/log.md
- 커밋 메시지 초안: fix: 제2020-18-0169호 연결 확정

## [2026-11-13] fix | 호수 범위 candidate 처리(link_ad_ranges.py v0.3) | Claude Sonnet 5.5
- 세션: Claude Code. 사용자 위임(2026-11-13, "네가 가려서 확정해"). 고유 범위 candidate 67건: 광고 번호로 풀린 17범위 확정(이름·방송일 일치, 일부만 풀린 범위는 풀린 번호만, 2015년 602~610호는 603~610호), 방송 번호로만 풀린 44범위 기각(내용 불일치, confirmed는 전부 광고 번호), 7범위 보류
- 변경: link_ad_ranges.py v0.3에 --approvals 추가(candidate만 대상). 처리 목록 J:/MCP/ai-vault-mcp/data/ad_range_approvals.csv(자료창고 밖). 연결표 재생성: 파일 단위 confirmed 259 / candidate 15 / none 151
- 반영: [[2026-11-13 의결번호 연결 후보·미연결 목록]] 5절. search_case에서 확정 17범위 중 1범위가 기존 조회에 없던 조각을 추가(나머지는 색인이 이미 같은 조각을 찾음)
- 커밋 대상 파일: Claude outputs/link_ad_ranges.py, 0 wiki/분석/2026-11-13 의결번호 연결 후보·미연결 목록.md, 0 wiki/log.md
- 커밋 메시지 초안: fix: 광고소위 호수 범위 candidate 처리(link_ad_ranges.py v0.3)

## [2026-11-13] fix | 호수 범위 보류 7범위 정리(link_ad_ranges.py v0.3) | Claude Sonnet 5.5
- 세션: Claude Code. 사용자 요청(2026-11-13, "보류 7범위도 확인해서 정리해줘"). 회의록 문맥 확인: 확정 4범위(2014년 320~322호, 2021년 99~104호 중 99·100호, 2021년 242~243호 중 243호, 2024년 203~223호), 기각 3범위(2022년 207~218호·207~209호·210~218호, 발언의 AIM 광고와 CSV 행 불일치)
- 변경: J:/MCP/ai-vault-mcp/data/ad_range_approvals.csv(자료창고 밖)에 7행 추가, 연결표 재생성: 파일 단위 confirmed 268 / candidate 0 / none 157(고유 범위 확정 121 / 연결 없음 54)
- 반영: [[2026-11-13 의결번호 연결 후보·미연결 목록]] 5절
- 커밋 대상 파일: 0 wiki/분석/2026-11-13 의결번호 연결 후보·미연결 목록.md, 0 wiki/log.md
- 커밋 메시지 초안: fix: 광고소위 호수 범위 보류 7범위 정리

## [2026-11-13] setup | 통계 정형 색인(decision_rows·decision_articles)과 query_decisions 도구 | Claude Sonnet 5.5
- 세션: Claude Code. 사용자 승인(2026-11-13): "재구성 방식으로 진행"(설계), "승인, 반영"(운영 반영·전체 재색인)
- 작업 1(집계 대상 점검): decisions 14,291행 = 방송심의 12,768(보정본 6,136 + 18-25 분할본 6,210 + 2026 잠정 422) + 선방위 1,523. 파일 사이 중복 없음. 잠정본 중 의결일 2026-06-30 이하 214행만 넣으면 12,560행으로 통계기준 검증 범위와 일치. 기존 decisions 표 한계: 보정본 6,136행의 채널·프로그램 칸이 비어 있고 의결번호를 날짜로 읽은 47행(예: 제2014-04-070호 → 2014-04-07), 의결번호 없음 643행(스크립트는 625행) → decisions는 재사용하지 않고 새 표를 만듦
- 작업 2: 저장소 J:\MCP\ai-vault-mcp에 decision_parse.py v0.1(통계기준 규칙·조문 파서를 stats_articles/ad/hyup/sangpan/grade_articles.py에서 옮김, 항·호는 신규), check_decision_parse.py. build_index.py v1.16(PARSER_VERSION 2.0→2.1)이 decision_rows(12,768행)·decision_articles(16,877행)를 채움. 대조: 12,560행 원본 스크립트와 행 단위 차이 0, 검증값 일치(방송심의규정 제46조 1,351 / 제44조 760 / 제27조 777 / 제14조 1,117 / 제9조 332, 광고심의규정 3,277, 협찬고지규칙 216, 상품판매방송규정 1,337, 등급분류규칙 76, 의결일 미식별 1,135). 미해석: 관련조항이 있는 11,296행 중 119행(1.05%), 기타규정 20행
- 작업 3: mcp_server.py v1.17 query_decisions(decision_query.py). unit(row|case) 필수, 재현 정보·검증값·의결번호 목록 자동 첨부
- 작업 4: 질문 3개를 기존 스크립트와 새 도구로 비교해 모두 일치(제14조 연도·결과별 2020~2025 426행, MBN 주의 이상 61행, 제46조 결과별 1,351행: 권고 489 등). 호출은 3회 이상 → 1회, 응답 1,600~2,800자(추정)
- 재색인: build_index.py --full, 2026-11-13 16:35~16:38, 성공 0 실패, 1,432개·140,676조각, quick_check ok, 세대 64. 옛 DB는 data/search.db.bak_20261113_1638로 보관. 운영 DB에서 검증값·질문 3개·search_case 연결(제2019-방송-76-0882↔제2020-02-0004) 재확인
- 주의: 사용자가 Claude 데스크톱을 재시작해야 query_decisions가 보인다
- 미처리: 작업 5(스키마 반영 diff 승인 대기: 4.1 reviewed 절차, 외부 확인 대기 목록·wiki_lint, 6.1·7.1 query_decisions 사용 규칙), 작업 6(다음 단계)
- 커밋 대상 파일: J:\AI 자료 — 0 wiki/log.md / J:/MCP/ai-vault-mcp — build_index.py, mcp_server.py, decision_parse.py, decision_query.py, check_decision_parse.py
- 커밋 메시지 초안: setup: 통계 정형 색인과 query_decisions(MCP v1.17, 색인기 v1.16)

## [2026-11-13] schema | reviewed 요청 방식·외부 확인 대기 목록·query_decisions 사용 규칙, AGENTS v1.44 | Claude Sonnet 5.5
- 세션: Claude Code. ②등급. 사용자 승인(2026-11-13, 변경안 diff를 보고 "승인, 반영")
- 변경: ① AGENTS_절차.md 4.1절·AGENTS.md 4절 요지: reviewed는 답변·문서에 실제로 인용한 페이지만 그때 사용자가 검토(사용자 선택 2026-11-13) ② AGENTS_절차.md 6.6절: 외부 확인 대기 목록(분석/외부 확인 대기.md)과 `- [→]` 표시, 옮기는 일은 사용자 확인 뒤에만 ③ AGENTS.md 6.1절·AGENTS_통계기준.md 머리: 통계 건수·비율·분포는 query_decisions로 먼저 답하고 reproduction을 옮김, 지원 밖 집계나 검증값 불일치 때는 7.1절을 읽고 스크립트로 확인
- 스크립트: Claude outputs/wiki_lint.py v1.7(`[→]` 항목을 external로 읽어 R['external_wait'] 집계), maintenance_check.py(요약 JSON에 external_wait 한 줄 추가, 다음 정기 실행에서 확인)
- 백업: Claude outputs/schema_backup/AGENTS_v1.43_20261113.md, AGENTS_절차_v1.43_20261113.md, AGENTS_통계기준_v1.43_20261113.md
- 검증: wiki_lint 실행 종료 0(끊긴 링크·출처·머리말 오류 0), external_wait 0(목록 페이지 아직 없음), 열린 항목 637곳(286쪽, `[ ]` 기준)
- 미처리: 외부 확인 대기 목록 페이지 생성과 기존 항목 이동(사용자 확인 후), 작업 6(열린 항목 정리)
- 커밋 대상 파일: AGENTS.md, AGENTS_절차.md, AGENTS_통계기준.md, Claude outputs/wiki_lint.py, Claude outputs/maintenance_check.py, Claude outputs/schema_backup/AGENTS_v1.43_20261113.md, Claude outputs/schema_backup/AGENTS_절차_v1.43_20261113.md, Claude outputs/schema_backup/AGENTS_통계기준_v1.43_20261113.md, 0 wiki/log.md
- 커밋 메시지 초안: schema: reviewed 요청 방식·외부 확인 대기 목록·query_decisions 사용 규칙(AGENTS v1.44)

## [2026-11-13] query | 통계 대조 열린 항목 241개 점검 | Claude Sonnet 5.5
- 생성: [[2026-11-13 통계 대조 열린 항목 점검]]
- 세션: Claude Code. 사용자 요청(2026-11-13, "통계 대조 242곳 점검"). 읽기 전용: 위키 페이지의 항목·수치는 고치지 않음
- 결과: C 101 + E 140 = 241개(통신 94·선거 27은 query_decisions 범위 밖, 방송심의 120). 방송심의의 수치·기간 주장 31건을 운영 DB로 재집계해 30건 일치, 1건은 비교 불가(키워드 검색 결과 vs 조 전체 행 수)
- 발견: 위키 조문 페이지 번호는 2026.9.29. 시행 새 규칙(제8·10호) 번호이고 통계 CSV는 구 번호(제150·151호)다. 조문 시기 대응표 2A절로 구 번호에 바꿔 조회해야 항목의 수치와 맞는다(예: 광고심의규정 제48조 = 구 제40조 29행). 도구 옵션 추가는 사용자 승인 후
- lint 대상: 없음(수정 없음)
- 커밋 대상 파일: 0 wiki/분석/2026-11-13 통계 대조 열린 항목 점검.md, 0 wiki/분석/_index.md, 0 wiki/log.md
- 커밋 메시지 초안: query: 통계 대조 열린 항목 점검 보고

## [2026-11-13] schema | query_decisions article_basis=current(MCP v1.18), AGENTS v1.45 | Claude Sonnet 5.5
- 세션: Claude Code. ②등급(AGENTS.md 6.1절 문구). 사용자 승인(2026-11-13, "옵션 추가")
- 배경: 위키 조문 페이지 번호는 2026.9.29. 시행 새 규칙(제8·10호) 번호이고 통계 CSV는 구 번호(제150·151호)라 위키 번호를 그대로 넣으면 다른 조의 행이 나온다([[2026-11-13 통계 대조 열린 항목 점검]] 4절)
- 변경: MCP 저장소 article_map.py(조문 시기 대응표 2A절을 읽음), decision_query.py v0.2, mcp_server.py v1.18에 article_basis('csv' 기본 | 'current') 추가. 'current'이면 방송심의규정·광고심의규정의 위키 조 번호를 구 번호로 바꿔 세고, 응답에 article_basis·article_mapping_notes와 article 묶음의 article_current를 싣는다. 항·호는 변환하지 않음(notes에 경고). 기본값은 v1.17과 같음
- 검증: 점검 수치 주장 14건(위키 번호 + current)이 모두 항목의 수치와 일치, 기본(csv) 제46조 1,351행 유지, 대응 없는 조는 0행과 안내문. DB·색인 변경 없음. Claude 데스크톱 재시작 필요
- 스키마: AGENTS.md v1.44→v1.45(6.1절에 article_basis 안내 한 문장), 백업 Claude outputs/schema_backup/AGENTS_v1.44_20261113.md
- 보고서 [[2026-11-13 통계 대조 열린 항목 점검]] 7절 항목을 닫음
- 커밋 대상 파일: J:/AI 자료 — AGENTS.md, Claude outputs/schema_backup/AGENTS_v1.44_20261113.md, 0 wiki/분석/2026-11-13 통계 대조 열린 항목 점검.md, 0 wiki/log.md / J:/MCP/ai-vault-mcp — mcp_server.py, decision_query.py, article_map.py
- 커밋 메시지 초안: schema: query_decisions 현행 조 번호 기준 옵션(MCP v1.18, AGENTS v1.45)

## [2026-11-13] fix | 외부 확인 대기 목록 생성과 열린 항목 70개 이동 | Claude Sonnet 5.5
- 생성: [[외부 확인 대기]]
- 세션: Claude Code. 사용자 확인(2026-11-13, "목록 만들고 옮기기"). AGENTS_절차.md 6.6절 "외부 확인 대기"(v1.44)에 따름
- 대상: 열린 항목 중 판결·소송 결과, 자료창고에 없는 원본·의결서·개정 사유서, 사무처 내부 문서·공문, 유권해석, 사용자 판단으로 가려낸 81개(키워드 기계 분류, 법령 원문이 근거인 10개는 법령 MCP로 확인할 수 있어 제외). 그중 classification internal 페이지의 판결·소송 11개는 internal 내용을 목록으로 옮기지 않으려고 이동하지 않고 각 페이지에 남김(AGENTS.md 8절)
- 이동: 51쪽의 70개를 `- [→] 요지 → [[외부 확인 대기]]` 한 줄로 바꾸고 전체 문장은 목록으로 옮김(원본·의결서 30, 판결·소송 18, 내부 문서 11, 유권해석 9, 사용자 판단 2). 페이지의 사실·수치·판단은 바꾸지 않아 status 유지
- lint: wiki_lint.py v1.7 `_wait` 판정을 `.md` 접미로 고침. 종료 0, external_wait moved_marks 70·waiting 70, 열린 항목 638 → 568(278쪽), 깨진 링크 0, 색인 누락 0
- 커밋 대상 파일: 0 wiki/분석/외부 확인 대기.md, 0 wiki/분석/_index.md, 이동한 51쪽(0 wiki/ 아래 조문·쟁점·문서·분석·사례), Claude outputs/wiki_lint.py, 0 wiki/log.md
- 커밋 메시지 초안: fix: 외부 확인 대기 목록 생성과 열린 항목 70개 이동

## [2026-11-13] query | A 유형 조문 문언 대조 점검 | Claude Sonnet 5.5
- 생성: [[2026-11-13 조문 문언 대조 점검]]
- 세션: Claude Code. 사용자 요청(2026-11-13, "조문 문언 대조"). 읽기 전용: 위키 페이지의 항목은 고치지 않음
- 방법: 법령 MCP search_law·search_admin_rule(history)·get_admin_rule·compare_admin_rule_old_new. 9개 규정의 기준 판이 현행과 같음을 확인(법령 단위 현행성)
- 결과: 제141호 시행일 8개 항목의 답(공표일 2019.9.27., 부칙 표제 9.23.), 방송심의규정 제9조 1개, 협찬고지규칙 제1·3·6·7조 판 확인, 협찬고지규칙에 제51호(2018.10.1.) 판이 있음 발견. 부분 확인 3개(협찬 제2·8·9조), 인용 법령·시행령 개정 여부 등 약 60개는 미점검
- lint 대상: 없음(수정 없음). 반영은 사용자 확인 뒤
- 커밋 대상 파일: 0 wiki/분석/2026-11-13 조문 문언 대조 점검.md, 0 wiki/분석/_index.md, 0 wiki/log.md
- 커밋 메시지 초안: query: 조문 문언 대조 점검 보고

## [2026-11-13] fix | 제141~143호 시행일 2019.9.27. 반영 | Claude Sonnet 5.5
- 세션: Claude Code. 사용자 승인(2026-11-13, "반영안 적용"). 근거: 법령 MCP·국가법령정보센터 제141호 공포일·시행일 2019.9.27.(부칙은 "공표한 날부터 시행", 부칙 표제 2019.9.23.), 광고심의규정 제142호·상품판매방송규정 제143호도 같은 날
- 변경: [[조문 시기 대응표]] 제141호 행(시행일 확정)과 제11조의2 신설 시작일 2019.9.27., 광고심의규정 제5·12·13·15·24·39조의 개정 이력 시행 기간 "2019.9.27.(제142호 시행. 개정 표기 2019.9.23.)~현행", 구 판 끝 날짜 "~2019.9.22." → "~2019.9.26." 15곳(6쪽). 규정 본문의 개정 표기 "2019. 9. 23."은 그대로. effective_from 필드는 2019-09-23인 페이지가 없어 변경 없음
- 영향: 방송일 2019.9.23.~26. 행 6행 중 제141호가 바꾼 조에 걸린 행은 제46조 1행. 광고·상품판매 행 없음. 페이지 status는 draft 유지
- 검증: wiki_lint 종료 0
- 커밋 대상 파일: 0 wiki/분석/조문 시기 대응표.md, 0 wiki/조문/ 아래 변경 6쪽, 0 wiki/분석/2026-11-13 조문 문언 대조 점검.md, 0 wiki/log.md
- 커밋 메시지 초안: fix: 제141~143호 시행일 2019.9.27. 반영

## [2026-11-13] query | 인용 법령·시행령 현행 대조 점검 | Claude Sonnet 5.5
- 생성: [[2026-11-13 인용 법령·시행령 현행 대조 점검]]
- 세션: Claude Code. 사용자 요청(2026-11-13, 인계메모 작업 1~3). 읽기 전용: 위키 페이지의 항목은 고치지 않음
- 방법: 법령 MCP execute_tool(compare_admin_rule_old_new)·search_law·get_law_text·get_annexes. 협찬고지규칙 제56호 신구대조(일련번호 2100000204626), 인용 법령 22개, 정보통신망법 시행령(MST 290483) 개정 주석
- 결과: 협찬고지규칙 제2·8·9조 제56호 변경 확정. 위키와 다른 것은 도로교통법 제116조 제2·3항(2025.12.30. 신설)과 제152조 제6·7호, 화장품법 제2조 제3호 삭제(2025.1.31.), 보험업법 시행령 제42조의4 삭제(2021.3.23.). 시행령 제31~35조의2는 2026.7.7. 개정
- lint 대상: 분석 페이지 1쪽, _index. 반영은 사용자 확인 뒤
- 커밋 대상 파일: 0 wiki/분석/2026-11-13 인용 법령·시행령 현행 대조 점검.md, 0 wiki/분석/_index.md, 0 wiki/log.md
- 커밋 메시지 초안: query: 인용 법령·시행령 현행 대조 점검 보고

## [2026-11-13] ingest | 전체회의 의결서 2019년분 변환·검색 등록 | Claude Sonnet 5.5
- 세션: Claude Code. 사용자 요청(인계메모 2, 승인 2026-11-13: 변환 위치·원본 복사 위치·레지스트리 안). 위키 페이지는 고치지 않음
- 원본: E:\1 대구사무소\01-심의\00 회의자료\01.전체회의\전체회의 의결서(모음_자료용)\AI 크롤링 결과물(출범~ )_업데이트 중\텍스트 추출 가능\2019년*.pdf 48건(읽기만). '방송심의 자료용' 2019년 9건은 크롤링 종편보도채널 9건과 바이트까지 같아 제외
- 변환본: 1 documents_md/회의록_md/전체회의_md/의결서_md/2019/ 47개(2.0MB). 도구 pdfplumber(표본 5건에서 pdftotext·PyMuPDF와 비교, 조문 번호·의결번호·날짜·따옴표·띄어쓰기 보존이 가장 좋음), 스크립트 Claude outputs/convert_decisions_2019.py. 쪽 주석 <!-- p.N -->, 사건 제목 `## ■ 제YYYY-NN-NNNN호`와 `### 주문`·`### 이유`만 추가, 본문 그대로
- 원본 복사: 3 source_raw/회의록_raw/전체회의/의결서_raw/2019/ 47건, SHA-256 E: 원본과 전부 일치
- 제외: 제01차 지상파방송 0598-0(숫자·따옴표 추출 실패), OCR 필요 12건(2017년 이전 이미지 PDF와 같이 이번에 OCR하지 않음). 2019년 외 연도는 변환하지 않음
- 품질 점검: 쪽 수=쪽 주석 수 47/47, 제목 줄을 뺀 본문 글자 수 PDF 추출과 47/47 일치, 깨진 글자 0, 사건 제목 201개(중복 없음). 제목 6개(제2019-09-151호 등)는 원본이 3자리로 적은 표기 그대로
- 레지스트리: SOURCE_REGISTRY.yaml v1.51 → v1.52, 새 id minutes_plenary_decisions(①등급, 보안등급 public은 사용자 기본값(public)에 따름). 백업 Claude outputs/schema_backup/SOURCE_REGISTRY_v1.51_20261113.yaml. 검증: YAML 파싱, id 89개 중복 없음, path·raw_source 존재
- 색인: build_index.py·PARSER_VERSION 변경 없음(`## ■` 제목을 기존 CASE_HEAD_RE가 읽음). 증분 색인 exit=0, 추가 47/실패 0, 664조각
- 시험 측정: ① search_case("2019-21-0315")가 판단 조각('이유')을 포함해 의결서 2조각·회의록·통계 행을 돌려줌 ② 변환본 사건 번호 195개(전체회의 형식) 중 190개가 통계 CSV 2019 전체회의 형식 번호 246개와 일치, CSV에만 있는 56개는 제외·OCR 보류 파일의 사건으로 추정(2019-08 8, 2019-12 7, 2019-17 7 등), 변환본에만 있는 5개(2019-04-0039, 2019-20-0311~0314)는 CSV에 없음 ③ 검색 3건: 사건 키워드 검색은 의결서가 2위로 추가되고 다른 결과는 밀리지 않음, 나머지 2건은 모든 단어 일치 조건이라 변화 없음. 조문 번호 20건 수동 비교는 하지 않음(표본 5건에서 확인)
- 후속: 다른 연도 확대, OCR 12건과 0598-0 처리는 사용자 결정 대기
- 커밋 대상 파일: SOURCE_REGISTRY.yaml, Claude outputs/convert_decisions_2019.py, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.51_20261113.yaml, 0 wiki/log.md (1 documents_md·3 source_raw는 .gitignore 대상)
- 커밋 메시지 초안: ingest: 전체회의 의결서 2019년분 변환 및 minutes_plenary_decisions 등록

## [2026-11-13] ingest | 전체회의 의결서 2020년분 변환·검색 등록 | Claude Sonnet 5.5
- 세션: Claude Code. 사용자 요청(2026-11-13 "2020년 의결서도 같은 절차로 진행해줘"). 위키 페이지는 고치지 않음
- 원본: E: 전체회의 의결서(모음_자료용)\AI 크롤링 결과물\ 2020년 67건(텍스트 추출 가능 60, OCR 미처리 7, 서로 다른 파일). '방송심의 자료용/2020년' 14건은 크롤링 파일과 바이트까지 같아 제외. E:는 읽기만
- 변환본: 1 documents_md/회의록_md/전체회의_md/의결서_md/2020/ 60개(1.6MB). 2019년과 같은 방법(pdfplumber, 쪽 주석, `## ■ 제YYYY-NN-NNNN호`·`### 주문`·`### 이유`만 추가). 스크립트는 연도 인자를 받도록 Claude outputs/convert_decisions.py로 일반화(2019년 스크립트 convert_decisions_2019.py는 그대로)
- 변환 오류 처리: 제22차 지상파방송 0716-1 파일의 쪽 꼬리말에서 공백 글리프가 NUL로 추출되어(10곳) 공백으로 바꿈. 스크립트에도 같은 처리를 추가. 2019년 변환본에는 NUL 없음
- 원본 복사: 3 source_raw/회의록_raw/전체회의/의결서_raw/2020/ 60건, SHA-256 E: 원본과 전부 일치
- 제외: OCR 필요 7건(OCR하지 않음). 숫자·조문 추출 실패 파일 없음
- 품질 점검: 쪽 주석·본문 글자 수 일치 60/60, 깨진 글자 0, 사건 제목 132개(중복 없음, 비표준 표기 없음)
- 색인: 레지스트리 path가 의결서_md/ 전체라 스키마 변경 없이 증분 색인 exit=0, 추가 60/실패 0, minutes_plenary_decisions 107문서·1,178조각(2019+2020)
- 시험 측정: search_case("2020-17-0158")가 의결서 조각 5개와 회의록 조각을 돌려줌. 변환본 사건 번호 132개 중 126개가 통계 CSV 2020 전체회의 형식 번호 182개와 일치, CSV에만 있는 56개는 OCR 보류 7건의 사건 등으로 추정(2020-20 16, 2020-07 10, 2020-21 8 등), 변환본에만 있는 6개는 2020-04-0012, 2020-17-0158~0162(CSV에 없음)
- 후속: SOURCE_REGISTRY.yaml의 minutes_plenary_decisions `period`·`notes`가 2019년만 적혀 있어 2020년 반영 필요(②등급, 사용자 승인 대기)
- 커밋 대상 파일: Claude outputs/convert_decisions.py, 0 wiki/log.md (1 documents_md·3 source_raw는 .gitignore 대상)
- 커밋 메시지 초안: ingest: 전체회의 의결서 2020년분 변환, 변환 스크립트 연도 인자화

## [2026-11-13] schema | SOURCE_REGISTRY v1.53 minutes_plenary_decisions period·notes 2020년 반영 | Claude Sonnet 5.5
- 등급: ②(기존 항목 수정). 승인: 사용자 2026-11-13 "승인"(제안: period를 "2019~2020(107개 파일)"로, notes에 2020년분 추가, 버전 1.53)
- 변경: SOURCE_REGISTRY.yaml v1.52 → v1.53, minutes_plenary_decisions의 period·notes만 수정. path·보안 필드·ingest는 그대로
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.52_20261113.yaml
- 검증: YAML 파싱, id 89개 중복 없음, path·raw_source 존재. 색인 영향 없음(경로·검색 대상 변화 없음)
- 커밋 대상 파일: SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.52_20261113.yaml, 0 wiki/log.md
- 커밋 메시지 초안: schema: minutes_plenary_decisions period·notes에 2020년분 반영(v1.53)

## [2026-11-13] fix | 협찬고지규칙 제43·51호 판 반영(최소안)과 인용 법령 정정 3건 | Claude Sonnet 5.5
- 세션: Claude Code. 사용자 승인(2026-11-13): 제51호 반영안 (가) 최소안, 현행과 다른 내용 3건 모두 정정, 정보통신망법 시행령 3절 정정은 요청 없음(하지 않음)
- 변경(1.1절 (가)): 조문/협찬고지규칙 제1~7·9~13조 12쪽의 출처 문장을 "제38호와 제56호 사이에 제43호(2016.3.16.)·제51호(2018.10.1.) 두 판이 있고 신구대조(법령 MCP)로 확인, 원문은 보관함에 없음"으로, 분석/조문 시기 대응표 362행도 같게. 열린 항목 닫음: 제1·2·3·6·7조 각 1개, 제8조 시행일·제43호 날짜(나머지는 `[ ]`로 분리해 유지), 제9조 1개. `effective_from`·개정 이력 표는 그대로
- 변경(정정 3건): 쟁점/무등록 자동차운전학원정보(통신심의)(도로교통법 제116조 제2·3항 신설, 제152조 제6·7호, 열린 항목 닫음), 조문/상품판매방송규정 제55조(화장품법 제2조 제3호 삭제, 열린 항목 닫음), 조문/광고심의규정 제35조(같은 내용 참고 문장), 조문/광고심의규정 제43조·상품판매방송규정 제62조(보험업법 시행령 제42조의4 삭제, 열린 항목 닫음). 규정 본문을 인용한 구 판 문언은 그대로 둠. 근거는 분석/2026-11-13 인용 법령·시행령 현행 대조 점검(법령 MCP 조회)
- 분석 페이지: 2026-11-13 인용 법령·시행령 현행 대조 점검에 5.1 처리 결과 추가, 2026-11-13 조문 문언 대조 점검의 6절 두 항목을 `[x]`
- 검증: wiki_lint 종료 0. 변경 페이지 21쪽의 `updated`를 2026-11-13으로 갱신
- 커밋 대상 파일: 0 wiki/조문/협찬고지규칙 제1~13조.md(13쪽), 0 wiki/분석/조문 시기 대응표.md, 0 wiki/쟁점/무등록 자동차운전학원정보(통신심의).md, 0 wiki/조문/상품판매방송규정 제55조.md·제62조.md, 0 wiki/조문/광고심의규정 제35조.md·제43조.md, 0 wiki/분석/2026-11-13 인용 법령·시행령 현행 대조 점검.md, 0 wiki/분석/2026-11-13 조문 문언 대조 점검.md, 0 wiki/log.md
- 커밋 메시지 초안: fix: 협찬고지규칙 제43·51호 판 반영(최소안), 인용 법령 정정 3건

## [2026-11-13] schema | MCP 서버 v1.19 query_decisions에 의결 내용 키워드 필터(content) 추가 | Claude Sonnet 5.5
- 세션: Claude Code. 사용자 승인 2026-11-13("3 가안": query_decisions에 의결 내용 키워드 필터 추가). 코드 변경이며 위키·레지스트리 변경 없음
- 변경: J:\MCP\ai-vault-mcp\mcp_server.py v1.18 → v1.19, decision_query.py v0.2 → v0.3. content 매개변수: 통계 CSV 행의 '의결 내용' 칸 안에서만 찾음, 공백 구분 단어는 모두 포함, 단어 안의 '|'는 대안, 공백·줄바꿈 무시. 비워 두면 v1.18과 같음. DB·색인 변경 없음(chunks_fts 행 조각 텍스트를 읽음)
- 시험(읽기 전용, search.db): 필터 없음 11,905건(의결번호)·12,560행 불변, "보라카이 소규모투어" → 2019-21-0315 1건, 공백 무시·OR·빈 값·잘못된 입력(오류 문구) 확인, 2012~2017 보정본(2013 "협찬" 105행)도 동작, 2019 "간접광고" 31행이 전체 칸 LIKE 31행과 같고 제47조 조건과 겹침(배틀 트립은 제47조 간접광고)
- 적용: Claude 데스크톱 재시작 필요(재시작 전에는 도구가 content를 받지 못함). 검색 DB 재색인은 불필요
- 후속: 의결 내용 칸 검색이 필요한 열린 항목 약 15개의 점검은 사용자 지시 대기
- 커밋 대상 파일(J:\MCP\ai-vault-mcp): mcp_server.py, decision_query.py. (J:\AI 자료) 0 wiki/log.md
- 커밋 메시지 초안: feat: query_decisions에 의결 내용 키워드 필터(content) 추가(MCP v1.19)

## [2026-11-13] query | 의결 내용 칸 검색 열린 항목 점검 | Claude Sonnet 5.5
- 생성: [[2026-11-13 의결 내용 칸 검색 열린 항목 점검]]. 수정: [[2026-11-13 통계 대조 열린 항목 점검]] 7절 마지막 항목 `[x]`, 분석/_index.md 등재
- 세션: Claude Code. 사용자 요청(2026-11-13 "점검 시작"). 읽기 전용: 조문 페이지의 항목은 고치지 않음
- 방법: query_decisions content 필터(MCP v1.19)와 같은 코드(decision_query.py v0.3)를 search.db 읽기 전용으로 직접 호출(Claude 데스크톱 재시작 전이라 MCP 도구에는 content가 아직 없음). 스크립트 Claude outputs/open_items_content_check.py, 검증값 12,560행 일치
- 결과: 근거가 의결 내용 칸 검색인 광고심의규정 조문 15개 항목 점검. 제11조(친환경·무공해 28행 모두 구 제18조=현행 제21조)와 제40조(학습효과 구 제18조 3행·구 제23조 1행)는 닫을 후보, 제5·6·8·13조는 "다른 조로 의결한 예"를 키워드로 찾지 못함, 제16·7조는 키워드가 넓어 판단 불가, 나머지는 방향만 확인(부분). 제11·16·40조 항목의 "제18조(진실성)"는 구 번호(현행 제21조)임을 발견
- lint 대상: 분석 페이지 1쪽, _index, 통계 대조 점검 1쪽. 반영(항목 닫기)은 사용자 확인 뒤
- 커밋 대상 파일: 0 wiki/분석/2026-11-13 의결 내용 칸 검색 열린 항목 점검.md, 0 wiki/분석/_index.md, 0 wiki/분석/2026-11-13 통계 대조 열린 항목 점검.md, Claude outputs/open_items_content_check.py, 0 wiki/log.md
- 커밋 메시지 초안: query: 의결 내용 칸 검색 열린 항목 점검 보고

## [2026-11-13] fix | 의결 내용 칸 검색 점검 결과 반영(제11·40조 항목 닫기, 점검 메모) | Claude Sonnet 5.5
- 세션: Claude Code. 사용자 승인(2026-11-13 "추천대로 진행"): 제11조·제40조 항목 닫기, 부분 항목은 읽지 않고 유지
- 변경: 조문/광고심의규정 제11조 열린 항목 `[x]`(친환경·무공해 28행 모두 구 제18조=현행 제21조), 제40조 통계 부분 `[x]`와 광고소위 회의록 항목 분리 유지, 제5·6·8·13·16조 항목에는 `→ 점검 메모`만 덧붙임(닫지 않음, 제16조는 구 번호 설명 포함). 7쪽 `updated` 갱신. 분석/2026-11-13 의결 내용 칸 검색 열린 항목 점검 4절 항목 `[x]`
- 검증: wiki_lint 종료 0
- 커밋 대상 파일: 0 wiki/조문/광고심의규정 제5·6·8·11·13·16·40조.md, 0 wiki/분석/2026-11-13 의결 내용 칸 검색 열린 항목 점검.md, 0 wiki/log.md
- 커밋 메시지 초안: fix: 의결 내용 칸 검색 점검 결과 반영(제11·40조 항목 닫기)

## [2026-11-16] query | 정보통신망법 시행령 개정 조문 대조 | Claude Sonnet 5.5
- 생성: [[2026-11-16 정보통신망법 시행령 개정 조문 대조]]. 수정: [[2026-11-13 인용 법령·시행령 현행 대조 점검]] 3절 두 행 정정, 분석/_index.md 등재
- 세션: Claude Code. 사용자 요청(2026-11-16 "정보통신망법 시행령 개정 조문 대조 진행해줘", 현행 시행령 변환본을 사용자가 1 documents_md/법령_md/통신_md/에 추가). 읽기 전용: 조문 페이지는 고치지 않음
- 방법: 현행 시행령(대통령령 제36728호, 시행 2026.10.2.) 변환본과 2023 규정집 수록판(제33612호)의 제24~28·31~36조(구 제35조의2 포함)·제66조의2·제66조의7을 글자 단위로 대조(공백·낫표·개정 주석·기관 명칭 정규화). 별표 1·1의2·1의3·1의4와 신설 제2조의2·제35조의2~13을 직접 읽음
- 결과: 제31·32조(분쟁조정 신청 목적·분쟁조정부 명칭), 제34조(공소청 추가, 법 제44조의7 제4항 인용), 제35조(제5항 제2호 인용) 개정, 구 제35조의2는 제35조의3(별표 1의2→1의3), 구 제36조는 제35조의10으로 이동, 제66조의2 제3호 "납입자본금", 제24~28·33·66조의7은 실질 변동 없음. 신설 조문 요약표와 반영 후보 7건
- 정정: 2026-11-13 보고서가 제44조의9에 붙인 시행령 제35조의2(법 제44조의7 제6항 위임)와 분쟁조정부 구성 규정의 이동처(제35조의10)를 바로잡음
- 검증: wiki_lint 종료 0
- 커밋 대상 파일: 0 wiki/분석/2026-11-16 정보통신망법 시행령 개정 조문 대조.md, 0 wiki/분석/2026-11-13 인용 법령·시행령 현행 대조 점검.md, 0 wiki/분석/_index.md, 0 wiki/log.md (1 documents_md의 시행령 변환본은 사용자 추가 파일, .gitignore 대상)
- 커밋 메시지 초안: query: 정보통신망법 시행령 개정 조문 대조 보고

## [2026-11-16] fix | 정보통신망법 시행령 개정 조문 대조 결과 반영(7건 모두) | Claude Sonnet 5.5
- 세션: Claude Code. 사용자 승인(2026-11-16 "모두 반영"): [[2026-11-16 정보통신망법 시행령 개정 조문 대조]] 5절 반영 후보 1~7번
- 변경: 조문/정보통신망법 제44조의6(시행령 제31~33조 현행 문언), 제44조의7(제34·35조, 공소청·제4항·제5항 인용), 제44조의9(제35조의3 이동, 별표 1의3 내용), 제44조의18(종전 제36조 → 제35조의10, 기본규칙 항목 분리), 제44조의24(제35조의11·12, 별표 1의4 요약), 제44조의12·14·16·26(신설 시행령 조문으로 열린 항목 닫기, 제44조의16은 제6항 부분 분리), 제44조의15·17·25(점검 메모만), 제53조(제66조의2 "납입자본금", 제66조의3 이하 분리), 제58조(제66조의7 변동 없음). 14쪽의 `updated`와 `sources`(현행 시행령 변환본 추가) 갱신. 분석 보고서 7절 항목 `[x]`
- 근거: 1 documents_md/법령_md/통신_md/ 시행령(대통령령)(제36728호)(20261002).md(사용자가 추가한 파일)와 ★2023 통신심의 관련 법령 규정집.md의 수록판 대조
- 남은 열린 항목: 기본규칙·위원회 규칙 현행본 비교, 제44조의16 제6항 위임, 제66조의3 이하, 분쟁조정부 위원 임기
- 검증: wiki_lint 종료 0
- 커밋 대상 파일: 0 wiki/조문/정보통신망법 제44조의6·7·9·12·14·15·16·17·18·24·25·26.md, 제53조.md, 제58조.md, 0 wiki/분석/2026-11-16 정보통신망법 시행령 개정 조문 대조.md, 0 wiki/log.md
- 커밋 메시지 초안: fix: 정보통신망법 시행령 개정 조문 반영(제44조의6·7·9·18·24 등 14쪽)

## [2026-11-16] schema | AGENTS.md v1.46: 자료 검토 요청 처리 절차와 원본 추가(2.4절) | Claude Opus 5.5
- 세션: 코워크형(원격 기기 셸). 등급 ②(승인 후 반영). 사용자 승인 2026-11-16 "이 수정을 포함한 최종안으로 승인!"(인박스 ②안 통일, "검토해줘" 뒤 "반영해줘"를 후보 목록 승인으로 보는 수정 포함)
- CLAUDE.md: 10행 쓰기 권한에 AGENTS.md 2.4절 원본 추가를 넣음. 13행 수신함 요청 표현에서 "인박스 새로 넣은 자료 검토해줘"를 빼고 새 항목을 따르도록 함. 새 항목 "자료 검토 요청의 처리" 추가("검토해줘"=보고만, 이어서 "반영해줘"=⑧ 후보 목록 승인, "검토 후 반영해줘"=보고→승인→반영, 모호하면 "검토해줘", 보고 항목 ①~⑧, 수신함 반영 시 status 완료)
- AGENTS.md: 판 v1.45→v1.46, 개정일 2026-11-16. 2절 표의 `3 source_raw/` 행, 예외 문장, 쓰기 경로 문장에 2.4절 원본 추가를 넣음. 작업별 대응표 "파일 이동, 보정본 추가, 원본 추가 | 2.2, 2.3, 2.4"
- AGENTS_절차.md: 2.4절 "원본 추가" 신설(승인된 반영 목록에 있을 때만 새 파일로 추가, 중복 확인, 덮어쓰기 금지, 내용 불변, 보안등급 기본값 public, registry는 2.1절 등급, log 기록). 6.7절 첫 문장에 2.4절 경로를 넣음
- 방법: Claude outputs 밖 임시 치환 스크립트(바꿀 문장마다 파일 안 1회 등장 확인 후 치환), 줄바꿈 LF 유지, 백업과 diff로 변경 범위 확인
- 백업: Claude outputs/schema_backup/AGENTS_v1.45_20261116.md, AGENTS_절차_v1.45_20261116.md, CLAUDE_20261116.md
- 커밋 대상 파일: AGENTS.md, AGENTS_절차.md, CLAUDE.md, Claude outputs/schema_backup/AGENTS_v1.45_20261116.md, Claude outputs/schema_backup/AGENTS_절차_v1.45_20261116.md, Claude outputs/schema_backup/CLAUDE_20261116.md, 0 wiki/log.md
- 커밋 메시지 초안: schema: AGENTS.md v1.46 자료 검토 요청 처리 절차(CLAUDE.md)와 원본 추가 2.4절 신설

## [2026-11-16] ingest | 검토_md CTS 기부금품 자료(2010년 제18차 전체회의 CTS 특별모금방송 안건·회의록) | Claude Opus 5.5
- 세션: 코워크형(원격 기기 셸). 사용자 요청 "검토 후 위키 반영해줘" → 검토 보고(⑧ 반영 목록 1~6) → 사용자 승인 2026-11-16 "반영해줘"(1~5번 반영. 6번 원본 추가는 원본 PDF 경로를 받지 않아 보류)
- 자료: 1 documents_md/검토_md/CTS 안건(기부금품).md(안건 붙임 39쪽, 새 자료, review_md로 색인 유지), CTS 회의록(기부금품).md(기준본 전체회의_회의록_2010.md 16505~16693행과 같은 내용), CTS 기부금품 Markdown.zip(쪽 이미지 16장, 사용자 지시로 반영 제외. 주주 구성은 안건 32쪽 텍스트로 확인)
- 신설: 사례/방송심의 제2010-18-0231호 CTS기독교TV CTS 창사 15주년 특별모금방송(절차 경과, 결정 사유, 종교단체 예외·신도 요건·편성 분량 논쟁점, 해외 사례. 개인 형사 관련 기재는 8절에 따라 제외)
- 갱신: 조문/방송심의규정 제66조(3절 "종교방송사업자의 자기 시설 모금" 추가, 5절 "통계 기간 밖 사례(2012년 전)" 표 추가, sources·tags), 쟁점/기타 일반기준(3절 1줄), 사례/_index.md
- 기재 차이 기록: 방송 시간 12시간/18시간(회의에서 18시간으로 정리), 종전 검찰 처분 대상 방송 2003년/2004년 표기, 의결일 미확인
- schema: SOURCE_REGISTRY.yaml v1.53→v1.54. 새 항목 review_md_cts_minutes_dup(CTS 회의록(기부금품).md를 minutes_plenary의 중복본으로 지정, searchable: false). 등급 ②(canonical·duplicate_of 지정). 승인 2026-11-16 "반영해줘"(검토 보고 ⑧ 5번). 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.53_20261116.yaml. 검증: YAML 파싱, id 중복 없음, path 존재
- 검증: wiki_lint 종료 0(broken_links·broken_sources 없음)
- 남은 일: 검색 DB 재색인(J:\MCP\ai-vault-mcp\build_index.py, 새 사례 페이지·중복본 지정 반영), 안건 원본 PDF 입수 시 3 source_raw 추가(2.4절), 제18차 전체회의 의결일·의결서 확인
- 커밋 대상 파일: 0 wiki/사례/방송심의 제2010-18-0231호 CTS기독교TV CTS 창사 15주년 특별모금방송.md, 0 wiki/조문/방송심의규정 제66조.md, 0 wiki/쟁점/기타 일반기준.md, 0 wiki/사례/_index.md, 0 wiki/log.md, SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.53_20261116.yaml
- 커밋 메시지 초안: ingest: CTS 특별모금방송(2010) 사례 신설, 제66조 종교방송 자기 모금 판단 추가, 회의록 중복본 지정

## [2026-11-16] fix | CTS 특별모금방송(제2010-18-0231호) 의결일 확인 반영, 검색 DB 재색인 요청 | Claude Opus 5.5
- 세션: 코워크형(원격 기기 셸). 사용자 요청(2026-11-16 "남은 작업 처리해줘": 앞 ingest 항목의 남은 일 3건)
- 의결일: 자료창고 밖 전체회의 의결서 모음(E:\1 대구사무소\01-심의\00 회의자료\01.전체회의\전체회의 의결서(모음_자료용)\AI 크롤링 결과물(출범~ )_업데이트 중\)의 2010년 제18차 의결서 2개 확인. 지상파방송 [0004-0](제2010-18-221~226호, 텍스트 PDF)과 유료방송 [0019-0](제2010-18-227~230호, OCR 미처리 이미지 PDF를 쪽 이미지로 확인) 모두 2010년 9월 29일자. 이 건(제2010-18-231호, 의견제시)의 의결서는 두 파일에 없음. 회의록(전체회의_회의록_2010.md 15041행 이하)에는 개회 시각만 있고 날짜는 없음
- 변경: 사례/방송심의 제2010-18-0231호 … (머리말 decision_date 2010-09-29, 1절 의결일 행, 4절 전체회의 행 일자와 근거 각주), 조문/방송심의규정 제66조(5절 표 결과 칸 "2010.9.29. 제18차 전체회의")
- 출처 표기: 근거 PDF가 자료창고 밖이라 4.1절 sources 형식(상대 경로·script·web)에 맞지 않아 sources에는 넣지 않고 본문 각주에 경로를 적음. 의결서를 3 source_raw에 원본 추가(2.4절)할지는 사용자 결정 대기
- 재색인: J:\MCP\ai-vault-mcp\data\reindex.request 생성(README "색인 요청" 절차, 작업 스케줄러가 증분 색인 실행). 새 사례 페이지 색인과 review_md_cts_minutes_dup 중복본 제외 반영 목적
- 미처리: 안건 원본 PDF(3 source_raw 추가)는 원본 경로를 아직 받지 못함. git 커밋은 정해진 방식(2026-10-06)대로 Claude Code에서 처리
- 재색인 1차(2026-11-16 18:56, 세대 78): 추가 4·갱신 2·실패 0. 새 사례 페이지 검색 확인, 중복본 CTS 회의록(기부금품).md 제외 확인. 그런데 1 documents_md/검토_md/CTS 기부금품 Markdown/(zip 압축 해제본: 안건·회의록 md 사본 2개와 쪽 이미지 16장, 2026-11-16 18:44 생성)의 md 2개가 중복 색인됨(바깥 파일과 바이트 동일)
- 정리: 사용자 지시(2026-11-16 "삭제")로 위 압축 해제 폴더를 삭제하고 재색인을 다시 요청. zip 원본과 바깥 md 2개는 유지
- 검증: wiki_lint 종료 0(broken_links·broken_sources·orphans 0)
- 커밋 대상 파일: 0 wiki/사례/방송심의 제2010-18-0231호 CTS기독교TV CTS 창사 15주년 특별모금방송.md, 0 wiki/조문/방송심의규정 제66조.md, 0 wiki/log.md
- 커밋 메시지 초안: fix: CTS 특별모금방송(2010-18-0231) 의결일 2010.9.29. 반영

## [2026-11-16] fix | CTS 특별모금방송(2010) 선례의 판단 근거 정정(〔추론〕 2곳 등) | Claude Opus 5.5
- 세션: 코워크형(원격 기기 셸). 사용자 승인 2026-11-16 "위키 〔추론〕 문장 2곳 수정"
- 오류: 같은 날 ingest에서 이 선례를 "심의규정 독자 해석을 확인하면서 첫 지적 사례 등을 고려해 적용을 유보한 사례"로 추론했다. 회의록 결론 정리 발언(16653·16673행)은 CTS를 기부금품법상 종교단체로 보고 "종교단체에서 모금활동을 할 수는 있지만" 방송사업자로서 공공성 유의를 당부하는 의견제시를 하자는 것이었고, '독자 해석' 동의는 중간 논의였다. '최초 지적 사례'는 사무처 감안 사유였다
- 변경: 사례/방송심의 제2010-18-0231호 CTS기독교TV CTS 창사 15주년 특별모금방송(5절에 결론 정리 발언 인용 2개 추가, 〔추론〕 교체·정정 표시, 중복 문장 1개 삭제), 조문/방송심의규정 제66조(3절 결론·〔추론〕 교체, 방송법 제100조 제1항 단서와의 형식 불일치 명시), 쟁점/기타 일반기준(3절 1줄), 사례/_index.md(요약 1줄)
- 검증: wiki_lint 종료 0(broken_links·broken_sources 없음)
- 커밋 대상 파일: 위 4개 페이지, 0 wiki/log.md
- 커밋 메시지 초안: fix: CTS 특별모금방송 선례 판단 근거를 결론부 기준으로 정정

## [2026-11-17] fix | 2010년 제18차 전체회의 의결서 원본 추가, CTS 사례 sources 갱신 | Claude Opus 5.5
- 세션: 코워크형(원격 기기 셸). 사용자 요청 2026-11-17 "2010년 18차 의결서도 자료창고에 넣어조"(AGENTS_절차.md 2.4절 원본 추가)
- 추가: 3 source_raw/회의록_raw/전체회의/의결서_raw/2010/(새 연도 폴더)에 원본 파일명 그대로 2개. 「2010년 제18차 전체회의 의결서 - 지상파방송 [0004-0] [원본 텍스트 있음].pdf」(제2010-18-221~226호), 「2010년 제18차 전체회의 의결서 - 유료방송 [0019-0] [OCR 미처리].pdf」(제2010-18-227~230호). 출처는 E:\1 대구사무소\01-심의\00 회의자료\01.전체회의\전체회의 의결서(모음_자료용)\AI 크롤링 결과물(출범~ )_업데이트 중\. 복사 후 SHA-256 일치 확인, 내용 불변, 자료창고에 같은 자료 없음 확인. 보안등급은 기본값 public
- registry: decisions_plenary의 raw_source가 이미 의결서_raw/ 폴더를 가리켜 변경 없음. md 변환은 하지 않음(유료방송 파일은 OCR 필요)
- 변경: 사례/방송심의 제2010-18-0231호 … sources에 위 2개 추가, 4절 각주의 근거 경로를 자료창고 경로로 바꿈, updated 2026-11-17
- 안내: 안건 원본 PDF는 사용자가 직접 넣기로 함(권장 위치 3 source_raw/회의록_raw/전체회의/안건_raw/2010/)
- 커밋 대상 파일: 0 wiki/사례/방송심의 제2010-18-0231호 CTS기독교TV CTS 창사 15주년 특별모금방송.md, 0 wiki/log.md (3 source_raw의 PDF 2개는 .gitignore 대상이라 커밋하지 않음)
- 커밋 메시지 초안: fix: 2010년 제18차 전체회의 의결서 원본 추가, CTS 사례 근거 갱신

## [2026-11-19] fix | 검토_md 구조 변경(_처리완료 하위 폴더 신설, CTS 기부금품 자료 이동) | Claude Opus 5.5
- 세션: 코워크형(원격 기기 셸). 사용자 요청 2026-11-19 "검토_md 안에 새 파일 넣을 경우 기존에 있던 파일들과 혼동될 것 같아. 폴더를 새로 만들고 옮기는 방식 등 검토해서 변경해줘" → A안(처리 끝난 자료만 하위 폴더로)·B안(묶음마다 폴더) 제시 → 사용자가 A안 선택(파일 이동과 규칙·registry 수정 승인 포함)
- 이동(2.2절): 1 documents_md/검토_md/의 CTS 안건(기부금품).md, CTS 회의록(기부금품).md, CTS 기부금품 Markdown.zip → 1 documents_md/검토_md/_처리완료/2026-11-16 CTS 기부금품/(파일 내용 불변). 이동 후 검토_md 바로 아래는 비어 있음
- 위키 경로 갱신: 사례/방송심의 제2010-18-0231호 CTS기독교TV CTS 창사 15주년 특별모금방송(sources 1곳, 본문 출처 1곳), 조문/방송심의규정 제66조(sources 1곳, 본문 출처 1곳), 쟁점/기타 일반기준(sources 1곳)
- schema: SOURCE_REGISTRY.yaml v1.54→v1.55(review_md_cts_minutes_dup의 path를 새 경로로 변경). AGENTS.md v1.46→v1.47(개정일 2026-11-19), AGENTS_절차.md 6.3절 검토 대기 자료 행에 "검토·반영을 마친 파일은 `_처리완료/{YYYY-MM-DD 주제}/` 하위 폴더로 옮겨 이 폴더 바로 아래에는 검토 대기 자료만 둔다. 옮길 때는 2.2절에 따라 위키 sources와 registry path를 함께 고친다" 추가. 등급 ②. 승인 2026-11-19(A안 선택). review_md 항목은 폴더 경로라 하위 폴더도 그대로 포함되어 변경 없음
- 백업: Claude outputs/schema_backup/AGENTS_v1.46_20261119.md, AGENTS_절차_v1.46_20261119.md, SOURCE_REGISTRY_v1.54_20261119.yaml
- 검증: YAML 파싱, id 중복 없음(90개), 새 path 존재 확인. wiki_lint 종료 0(broken_sources·broken_links·orphans 0). 위키에 옛 경로(검토_md/CTS …) 남은 곳 없음(log 제외)
- 재색인: J:\MCP\ai-vault-mcp\data\reindex.request 생성
- 참고: review_md 항목 notes의 "이동은 사용자가 한다"는 2.2절(v1.27) 이후 문구와 맞지 않으나 이번 승인 범위 밖이라 그대로 둠
- 커밋 대상 파일: 0 wiki/사례/방송심의 제2010-18-0231호 CTS기독교TV CTS 창사 15주년 특별모금방송.md, 0 wiki/조문/방송심의규정 제66조.md, 0 wiki/쟁점/기타 일반기준.md, AGENTS.md, AGENTS_절차.md, SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/AGENTS_v1.46_20261119.md, Claude outputs/schema_backup/AGENTS_절차_v1.46_20261119.md, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.54_20261119.yaml, 0 wiki/log.md
- 커밋 메시지 초안: fix: 검토_md에 _처리완료 하위 폴더 신설, CTS 자료 이동과 경로 갱신(AGENTS v1.47, REGISTRY v1.55)

## [2026-11-19] ingest | 검토_md 개선계도 시행방식 변경 관련 자료(지역사무소 심의업무 개선방안 2013·2016, 2023 내부 검토 메모) | Claude Opus 5.5
- 세션: 코워크형(원격 기기 셸). 사용자 요청 "검토하고 위키 반영해줘" → 검토 보고(⑧ 반영 목록 1~6) → 사용자 승인 2026-11-19 "보안등급은 모두 퍼블릭이야. 원본은 J:\AI 자료\3 source_raw\조직_raw\개선계도 시행방식 변경 관련에 넣었어. 반영해줘"(1~6번 전체)
- 자료: 변환본 12개(방송심의기획팀-60·-73·-137·-138·-257·-258 공문과 붙임, 내부 검토 메모 '개선계도 시행방식 변경 관련_수정'). 원본 PDF 14개는 사용자가 직접 3 source_raw/조직_raw/개선계도 시행방식 변경 관련/에 추가함(2.4절의 Claude 원본 추가는 하지 않음)
- 원본 대조: 2016.4. 개선방안 PDF 1쪽에서 대상 두 항목(권고·의견제시 수준 미만 / 수준인 것 중 지역방송 특성 고려) 확인. 130318 PDF의 변경 대조표는 원본에서도 공란. 공문 예시 문언 확인. 메모 PDF 생성일 2023-03-14(메타데이터)
- 신설: 쟁점/지역사무소 개선계도(정의, 2013·2016 대상·절차 대조, 메모 요지, 〔충돌〕 메모의 '대상 변경' 기재 vs 원문의 대상 확대, 기재 차이 2건, 추가 확인 6건)
- 갱신: 쟁점/권고·의견제시의 처분성(5절 1항목 추가, sources 1개, updated), 쟁점/_index.md
- 법령 확인: 법령 MCP get_law_text(방송법 MST 285487, 시행 2026-04-21) 제33조·제100조. 국가법령정보센터 웹 화면과의 동일성은 별도로 확인하지 않음
- 이동(2.2절): 1 documents_md/검토_md/개선계도 시행방식 변경 관련/(12개) → 1 documents_md/검토_md/_처리완료/2026-11-19 개선계도 시행방식/(파일 내용 불변). 승인: 위 "반영해줘"(⑧ 5번)
- schema: SOURCE_REGISTRY.yaml v1.55→v1.56. 새 항목 3개: review_md_gaeseon_notice_dup(「…」변경·시행 통보.md, 130319 본문의 접수본), review_md_gaeseon_plan_v11_dup(130207 붙임 v11, 130219 붙임1과 거의 같음) — 둘 다 canonical: false, duplicate_of: review_md, searchable: false(등급 ②, ⑧ 2번 승인). raw_org_gaeseon(원본 폴더, classification public·confirmed·remote_allowed. 상위 raw_org internal을 사용자 지정으로 public 처리, 등급 ③ — 사용자 개별 지정 "보안등급은 모두 퍼블릭이야", ⑧ 3·4번). 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.55_20261119.yaml. 검증: YAML 파싱, id 중복 없음(93개), 새 path 3개 존재
- 검증: wiki_lint 종료 0(broken_links·broken_sources·orphans·sources_bad 0). 새 페이지가 [[방송법 제100조]]·[[방송법 제33조]]로 링크하나 역링크는 없음(lint 교차참조 제안 대상, 이번에 추가하지 않음)
- 참고: 원본 폴더의 '붙임1-지역사무소 심의업무 개선방안.pdf'·'붙임2-개선계도 공문 예시.pdf'는 130219 붙임과 크기는 같고 해시가 다름. 변환본 없음
- 재색인: J:\MCP\ai-vault-mcp\data\reindex.request 생성
- 커밋 대상 파일: 0 wiki/쟁점/지역사무소 개선계도.md, 0 wiki/쟁점/권고·의견제시의 처분성.md, 0 wiki/쟁점/_index.md, SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.55_20261119.yaml, 0 wiki/log.md
- 커밋 메시지 초안: ingest: 지역사무소 개선계도 쟁점 신설(2013·2016 개선방안, 2023 검토 메모), 중복본 2건·원본 폴더 등록(REGISTRY v1.56)

## [2026-11-19] fix | 개선계도 자료 정리본 작성, 깨진 OCR 변환본 검색 제외 | Claude Opus 5.5
- 세션: 코워크형(원격 기기 셸). 사용자 지시 2026-11-19 "지금 pdf 보니까 깨진 내용이 너무 많네. 중복 내용 등 불필요한 것 제외하고, 주요 내용만 반영해줘"
- 해석: 깨진 OCR 변환본 대신 원본 PDF를 대조한 정리본을 만들어 검색·위키 근거로 쓰고, OCR 변환본은 지우지 않고 검색에서만 뺌
- 추가: 1 documents_md/검토_md/_처리완료/2026-11-19 개선계도 시행방식/개선계도 관련 공문·검토메모 정리본(2013-2023).md. 원본 PDF 텍스트 층(pdftotext)과 쪽 이미지(pdftoppm)를 대조해 주요 내용을 원문 그대로 옮김. 제외: 결재란·주소, 중복 사본 2개, 원본에서도 빈 별첨 사례 본문(소제목만 기재). 기계 변환본이 아니라 AGENTS_절차 6.7(요약·수정 금지 기계 변환)의 예외로 사용자 지시에 따름. 파일명의 '~'는 기기 전송 도구가 막아 '-'로 씀
- 원본 확인: 2013 개선방안 별첨 심의사례(PDF 2~9쪽)는 원본에서도 사례 본문 상자가 비어 있음. 2013.3.18.·3.19. 변경 대조표도 원본에서 공란
- schema: SOURCE_REGISTRY.yaml v1.56→v1.57. 새 항목 review_md_gaeseon_summary(정리본, search_only, public·confirmed·remote_allowed, raw_source 원본 폴더), review_md_gaeseon_ocr(폴더 단위, canonical: false, duplicate_of: review_md_gaeseon_summary, searchable: false). build_index.py의 match(파일 단위 우선, 그다음 가장 긴 폴더 경로)로 정리본만 색인되고 OCR 변환본 12개는 제외됨을 모의 확인. 등급 ②(기준본 관계 지정). 승인: 위 사용자 지시. 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.56_20261119.yaml. 검증: YAML 파싱, id 중복 없음(95개), 새 path 존재
- 위키 갱신: 쟁점/지역사무소 개선계도(sources를 정리본과 원본 폴더 2개로 줄임, 본문 출처 8곳을 정리본 절 번호로 바꿈, 3절 별첨 사례 서술과 6절 확인 항목 1건을 원본 상태에 맞게 정정), 쟁점/권고·의견제시의 처분성(sources·본문 출처 경로를 정리본으로)
- 검증: wiki_lint 종료 0
- 재색인: J:\MCP\ai-vault-mcp\data\reindex.request 생성
- 커밋 대상 파일: 0 wiki/쟁점/지역사무소 개선계도.md, 0 wiki/쟁점/권고·의견제시의 처분성.md, SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.56_20261119.yaml, 0 wiki/log.md (1 documents_md의 정리본은 저장소 관리 대상이면 함께 add)
- 커밋 메시지 초안: fix: 개선계도 자료 정리본 추가, OCR 변환본 검색 제외(REGISTRY v1.57), 위키 출처 갱신

## [2026-11-19] fix | 개선계도 OCR 변환본 12개·중복 사본 PDF 4개 삭제 | Claude Opus 5.5
- 세션: 코워크형(원격 기기 셸). 사용자 지시 2026-11-19 "깨진 내용이 많은 불필요한 md파일과 pdf 원본은 삭제해줘" → PDF 범위를 물어 사용자가 "중복 사본만 삭제(권장)" 선택. 삭제 권한은 J:\AI 자료 폴더에 세션 단위로 승인받음
- 삭제(1 documents_md/검토_md/_처리완료/2026-11-19 개선계도 시행방식/): OCR 변환본 12개 전부. 정리본(개선계도 관련 공문·검토메모 정리본(2013-2023).md)만 남김
- 삭제(3 source_raw/조직_raw/개선계도 시행방식 변경 관련/): 「지역사무소 심의업무 개선방안」변경·시행 통보.pdf(-138 부산사무소 접수본), 130207 (붙임)13-0206-개선방안v11.pdf(통보 붙임1과 거의 같은 보고 붙임), 붙임1-지역사무소 심의업무 개선방안.pdf, 붙임2-개선계도 공문 예시.pdf(130219 붙임의 별도 사본). 남은 원본 10개
- schema: SOURCE_REGISTRY.yaml v1.57→v1.58. 삭제된 파일을 가리키던 review_md_gaeseon_notice_dup·review_md_gaeseon_plan_v11_dup·review_md_gaeseon_ocr 3개 id 삭제, raw_org_gaeseon·review_md_gaeseon_summary notes에 삭제 사실 기재. 등급 ②(id 삭제). 승인: 위 사용자 지시와 선택. 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.57_20261119.yaml. 검증: YAML 파싱, id 중복 없음(92개), 모든 path 존재
- 참고: 정리본 머리말의 '넣지 않은 것'에는 삭제된 중복 사본 PDF 이름이 그대로 남아 있음(정리본 내용은 고치지 않음, registry notes에 삭제 사실 기재)
- 검증: wiki_lint 종료 0(broken_sources 0. 위키 2쪽은 정리본만 가리킴)
- 재색인: J:\MCP\ai-vault-mcp\data\reindex.request 생성
- 커밋 대상 파일: SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.57_20261119.yaml, 0 wiki/log.md
- 커밋 메시지 초안: fix: 개선계도 OCR 변환본·중복 사본 삭제에 따른 registry 정리(v1.58)

## [2026-11-19] query | 방송법 제33조 심의규정의 범위(5개 위원회 규칙) | Claude Opus 5.5
- 세션: 채팅(원격 기기 셸). 사용자 질의 2026-11-19 "방송법 제33조에 따른 심의규정에 방송심의규정·광고심의규정·상품판매방송규정까지 포함되는가", 이어서 "선거방송심의에 관한 특별규정과 등급분류규칙은 제외되는가", 사용자 지시 "반영해줘". 2026-10-08 대화(세 규정의 위임 관계) 결과도 함께 보존
- 생성: [[2026-11-19 방송법 제33조 심의규정의 범위]](분석/_index.md 등재)
- 갱신: [[방송법 제33조]](2절 심의규정의 범위, 3.2절·3.3절 〔추론〕 보완, 관련 조문 4개 추가, 관련 분석 신설), [[광고심의규정 제1조]](2절 위임 근거 ③을 현행 방송심의규정 제3조제3항으로 고치고 ③의 성격 추가), [[상품판매방송규정 제1조]](2절 방송심의규정 조 번호 정정, 방송법 제100조제5항 근거 추가), [[등급분류규칙 제1조]](2절 제33조제1항 심의규정과의 구분 추가), [[선거방송특별규정 제1조]](2절 공직선거법 제8조의2제4항·제5항과의 관계 추가), [[방송법 제100조]](관련 분석 링크). 모두 status draft 유지, updated 2026-11-19, sources 보완
- 정정: 광고심의규정 제1조·상품판매방송규정 제1조 해설과 방송법 제33조 관련 조문에 남아 있던 "방송심의규정 제4조 제3항"(2026.9.29. 전 번호)을 현행 "제3조제3항"으로 고침. 개정 이력 표와 종전 조문 인용의 구 번호는 그대로 둠
- 근거: 국가법령정보센터 「방송법」 제33조·제100조·제108조, 「공직선거법」 제8조의2, 설치법 제22조·제25조 현행 원문(확인일 2026-11-19), 행정규칙 검색(선거방송특별규정 제149호 현행), 규칙 제8~11호·제149호 변환본, 유권해석 모음(2022.2.14. 검토의견), 류희림 패소 판결모음(위임일탈설 판결)
- 한계: 이 쟁점을 직접 다룬 판례·해석례, 등급분류규칙 조항만으로 법정제재를 의결한 사례는 확인하지 않음(분석 페이지 5절)
- 검증: wiki_lint 종료 0(처음 실행에서 분석 페이지 표 안의 `\|` 별칭 링크 4개가 broken_links로 잡혀 별칭 없는 링크로 고친 뒤 재실행)
- 재색인: J:\MCP\ai-vault-mcp\data\reindex.request 생성
- 커밋 대상 파일: 0 wiki/분석/2026-11-19 방송법 제33조 심의규정의 범위.md, 0 wiki/분석/_index.md, 0 wiki/조문/방송법 제33조.md, 0 wiki/조문/광고심의규정 제1조.md, 0 wiki/조문/상품판매방송규정 제1조.md, 0 wiki/조문/등급분류규칙 제1조.md, 0 wiki/조문/선거방송특별규정 제1조.md, 0 wiki/조문/방송법 제100조.md, 0 wiki/log.md
- 커밋 메시지 초안: query: 방송법 제33조 심의규정의 범위 분석 추가, 관련 조문 6쪽 갱신

## [2026-11-19] ingest | 「방송평가에 관한 규칙」 일부개정(안) 행정예고(공고 제2026-259호)와 현행 제61호 전문 | Claude Opus 5.5
- 세션: 채팅(원격 기기 셸·내장 브라우저). 사용자 요청 "방미통위는 11월 18일 제50차 회의에서 방송평가에 관한 규칙을 새로 의결했어. 해당 내용 원문 찾아서 위키 갱신해줘" → 사전 보고(반영 목록 1~6) → 사용자 승인 2026-11-19 "반영해줘"(1~6번 전체)
- 원문 확인: 의결본·발령본은 2026-11-19 현재 미공표(방미통위 누리집 공지사항 최신본이 제61호). 공식 원문 중 가장 가까운 행정예고안(방미통위 누리집 입법예고 340번, boardSeq 69485, 2026-09-21 등록)을 내장 브라우저로 받음. 의결 사실·적용 시기는 언론 보도와 정책브리핑 전재본으로만 확인(〔외부 자료〕)
- 원본 추가(2.4절, 반영 목록 1번): 3 source_raw/법령 등_raw/방송_raw/에 「1. 방송미디어통신위원회공고 제2026-259호_「방송평가에 관한 규칙」 일부개정(안) 행정예고.hwp」(67,072B), 「2. 「방송평가에 관한 규칙」 일부개정(안).hwp」(186,880B), 「3. [참고] 「방송평가에 관한 규칙」 별표 신구조문 비교표.hwp」(133,632B). 내려받을 때 파일명의 공백이 '+'로 바뀌어 공백으로 되돌림(내용 불변). 같은 자료 없음 확인
- 변환(6.7절, 반영 목록 2·5번): 1 documents_md/법령_md/방송_md/에 위 3개 hwp의 .md와 「방송평가에 관한 규칙(전문)_방미통위 공고 제2024-13호, 규칙 제61호 .md」 추가. hwp는 pyhwp hwp5html + 새 스크립트 Claude outputs/hwp_html_to_md.py(hwp5txt는 표를 버려 쓰지 않음), PDF는 pdftotext -layout(쪽 주석 p.1~p.35). 점검: 개정안 474행·표 33개·별표 9개 사업자군 만점 표기 9개, 깨진 글자 0. 제61호 제1조~제19조 연속. 변환 오류(고치지 않음): 개정안 감점표의 원문자 ①~⑧ 누락, 비교표의 칸 안 표는 '[표] 칸 / 칸 ; 줄' 한 줄로 펼쳐짐. 원본 제61호 PDF는 사용자가 이미 넣어 둔 것(반영 목록 5번의 원본 추가는 불필요)
- registry: 새 파일 4개는 폴더 단위 항목 law_broadcast(public·confirmed·remote_allowed)에 포함되어 SOURCE_REGISTRY.yaml은 고치지 않음
- 생성: 문서/안_「방송평가에 관한 규칙」 일부개정안(2026. 9. 행정예고)(경과·주요 개정·중앙 지상파TV 배점 조정 예·감점표 대조 결과·추가 확인 3건). 문서/_index.md 등재
- 갱신: 조문/방송법 제86조(관련 문서에 방송평가 '사전지적 비율→누락 건수' 연결, sources 2개, updated. status draft 유지)
- 확인 필요로 남김: ① 의결본·발령본 대조 ② 개정안 감점표가 방송심의규정 '제3절의2 재난'을 인용하나 현행 규칙 제8호는 '제4절' ③ 새 방송평가 세부기준
- 검증: wiki_lint 종료 0(처음 실행에서 문서 페이지 sources의 제8호 중복본 경로가 sources_bad로 잡혀 기준본 경로로 고친 뒤 재실행)
- 커밋 대상 파일: 0 wiki/문서/안_「방송평가에 관한 규칙」 일부개정안(2026. 9. 행정예고).md, 0 wiki/문서/_index.md, 0 wiki/조문/방송법 제86조.md, Claude outputs/hwp_html_to_md.py, 0 wiki/log.md (1 documents_md·3 source_raw의 새 파일은 저장소 관리 대상이면 함께 add)
- 커밋 메시지 초안: ingest: 방송평가 규칙 일부개정 행정예고안(2026.9.) 원본·변환본·문서 페이지 추가, 현행 제61호 변환본 추가, hwp 표 변환 스크립트 추가

## [2026-11-19] fix | 중복본 md 변환본 7개 삭제, registry id 7개 삭제 | Claude Opus 5.5
- 세션: 채팅(원격 기기 셸). 사용자 지시 2026-11-19 "｢방송평가에 관한 규칙 개정(‘24.2.)｣에 따른('24.2.6.)은 중복 같은데, 이 규정처럼 사용하지 않는 자료는 위키에서 선별해서 지워줘" → 후보 4묶음 제시 → 사용자 선택 "위 사례 모두 중복본이면 전부 지워줘". 삭제 권한은 J:\AI 자료 폴더에 세션 단위로 승인받음
- 삭제하지 않음: 3 source_raw/법령 등_raw/방송_raw/｢방송평가에 관한 규칙 개정(‘24.2.)｣에 따른('24.2.6.).pdf. 제61호 전문(35쪽)의 중복본이 아니라 별도 문서 「방송평가 세부기준」(2024.2., 편성평가정책과, 69쪽)이며 현행 기준이라 남김(두 파일의 해시가 다름). 국가법령정보센터 등재본(law_rule8~12_nlic)과 통계 CSV 분할본·병합본은 쓰임이 있어 후보에서 뺌
- 중복 확인(문자 정규화 후 10자 조각 대조, 후보 조각 중 기준본에 있는 비율): 해설집(2016) 기존 변환본→재변환본 0.904(나머지는 기존본의 문단 뒤섞임·가운뎃점), 사례집 2020·2021·2022 단권→통신심의사례집 병합(18-24) 0.952·0.961·0.950(나머지는 쪽머리 등), 상품판매방송규정 제152호 기존 변환본→업로드본 0.963, 2023 통신심의 규정집 제2장삭제판→전체본 1.000, 일반_md 규정집(2024)→방송_md 규정집(2024) 1.000(정규화 글자 수도 같음)
- 삭제(1 documents_md/): 법령_md/방송_md/▲방송심의에관한 규정 해설집(2016).md, 논문_md/2020 사례집.md, 논문_md/2021 사례집.md, 논문_md/2022 통신심의 사례집.md, 법령_md/방송_md/상품소개 및 판매방송 심의에 관한 규정(방송통신심의위원회규칙)(제152호)(20201228).md, 법령_md/통신_md/★2023 통신심의 관련 법령 규정집_제2장삭제.md, 법령_md/일반_md/★방송통신심의위원회 규정집(2024).md. 원본(3 source_raw)은 지우지 않음
- 위키 갱신(삭제된 경로를 가리키던 곳): 문서/방송심의에관한 규정 해설집(2016)(변환본 표에 삭제 사실), 문서/상품소개 및 판매방송 심의에 관한 규정(방송통신심의위원회규칙)(제152호)(20201228)(출처를 기준본 경로로), 조문/상품판매방송규정 제1조(출처를 기준본 9~11행으로), 문서/2023 통신심의 관련 법령 규정집·문서/방송통신심의위원회 규정집(2024)(registry_id 칸에 삭제 사실). 모두 status draft 유지, updated 2026-11-19. 지난 log 항목은 고치지 않음
- 검증: wiki_lint 종료 0(broken_links·broken_sources·orphans·sources_bad 0)
- 재색인: J:\MCP\ai-vault-mcp\data\reindex.request 생성

## [2026-11-19] schema | SOURCE_REGISTRY.yaml v1.58→v1.59, AGENTS_절차.md 4.3절 예시 경로 정정 | Claude Opus 5.5
- SOURCE_REGISTRY.yaml: 삭제한 파일의 id 7개 삭제(commentary_2016_old, research_papers_casebook_2020_dup·_2021_dup·_2022_dup, law_broadcast_shopping152_dup, telecom_rulebook_2023_dup, law_general_rulebook_dup). 등급 ②(id 삭제). 승인: 사용자 선택 "위 사례 모두 중복본이면 전부 지워줘"(후보 질문에 "SOURCE_REGISTRY의 해당 id도 정리합니다"를 밝힘). 검증: YAML 파싱, id 중복 없음(85개), 모든 path 존재. 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.58_20261119.yaml
- AGENTS_절차.md 4.3절: 출처 표기 예시의 해설집 경로를 삭제된 기존 변환본에서 기준본(`…해설집(2016)_재변환.md`)으로 바꿈. 등급 ①(실제와 다른 파일명 표기 정정, 규칙 의미 불변)이라 판 번호는 바꾸지 않음. 백업: Claude outputs/schema_backup/AGENTS_절차_v1.47_20261119.md
- 커밋 대상 파일(위 fix 항목과 함께): SOURCE_REGISTRY.yaml, AGENTS_절차.md, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.58_20261119.yaml, Claude outputs/schema_backup/AGENTS_절차_v1.47_20261119.md, 0 wiki/문서/방송심의에관한 규정 해설집(2016).md, 0 wiki/문서/상품소개 및 판매방송 심의에 관한 규정(방송통신심의위원회규칙)(제152호)(20201228).md, 0 wiki/조문/상품판매방송규정 제1조.md, 0 wiki/문서/2023 통신심의 관련 법령 규정집.md, 0 wiki/문서/방송통신심의위원회 규정집(2024).md, 0 wiki/log.md (삭제된 1 documents_md 파일 7개는 저장소 관리 대상이면 git rm)
- 커밋 메시지 초안: fix: 중복본 md 변환본 7개 삭제와 registry id 정리(v1.59), 위키 출처 경로 갱신

## [2026-11-19] fix | 방송평가 세부기준(2024.2.) 원본 파일명 변경 반영 | Claude Opus 5.5
- 세션: 채팅(원격 기기 셸). 사용자 알림 2026-11-19 "'24.2.6. 파일 <방송평가에 관한 규칙 개정(‘24.2.)에 따른 세부기준>으로 파일명 변경했어. 반영해줘"
- 확인: 3 source_raw/법령 등_raw/방송_raw/의 「｢방송평가에 관한 규칙 개정(‘24.2.)｣에 따른('24.2.6.).pdf」가 사용자에 의해 「방송평가에 관한 규칙 개정(‘24.2.)에 따른 세부기준('24.2.6.).pdf」로 바뀐 것을 확인. 이 원본을 가리키는 위키 sources·SOURCE_REGISTRY path·스키마 문서는 없음(앞 fix 항목의 옛 이름 기재는 이력이므로 고치지 않음)
- 갱신: 문서/안_「방송평가에 관한 규칙」 일부개정안(2026. 9. 행정예고) 6절 3번에 현행 세부기준 원본의 새 경로를 적음(변환본은 아직 없음)
- 재색인: J:\MCP\ai-vault-mcp\data\reindex.request 생성
- 커밋 대상 파일: 0 wiki/문서/안_「방송평가에 관한 규칙」 일부개정안(2026. 9. 행정예고).md, 0 wiki/log.md
- 커밋 메시지 초안: fix: 방송평가 세부기준(2024.2.) 원본 새 파일명을 개정안 문서 페이지에 반영

## [2026-11-20] fix | 안건 작성 예시 파일 이동(3 source_raw/기타_raw → 작성예시_raw·작성예시_md) | Claude Opus 5.5
- 세션: 채팅(원격 기기 셸). 사용자 지시 2026-11-20 "J:\AI 자료\3 source_raw\기타_raw\안건작성 예시 에 안건 예시 파일을 넣었어 … 위키에 반영해줘 … 니가 보고 적당한 곳으로 다시 옮겨줘(폴더 생성 등)". 이동 전 대상·목적지를 사용자에게 보고(2.2절)
- 폴더 이동: 3 source_raw/기타_raw/안건작성 예시/ → 3 source_raw/작성예시_raw/안건/ (남은 원본: 예시2 붙임 안건.pdf, 예시3 지역 안건.pdf, (예시1_전체안건(본문,붙임))2019년 제66-67차 방송소위 안건.txt)
- 파일 이동: 위 폴더의 md 3개와 images/(예시2 그림 26개, 예시3 그림 17개, manifest.json 2개) → 1 documents_md/작성예시_md/안건/ (md의 그림 링크가 상대경로라 images/를 함께 옮김). 파일 내용은 바꾸지 않음
- 폴더 이름: '안건'이 아니라 '작성예시'로 함. 4 스킬, 프로젝트/안건, 의결서 등 작성/에 의결서·개선계도문·권고문 예시도 있어 나중에 같은 상위 폴더에 넣을 수 있게 함
- 확인: 예시1 PDF는 원래 폴더에 없었음(4 스킬, 프로젝트/안건, 의결서 등 작성/안건예시/에만 있음). 예시2·예시3 PDF는 그 폴더의 같은 이름 PDF와 MD5가 같음. 예시1 md는 txt에서 쪽 표시를 빼고 세부안건마다 ## 제목을 붙인 것(차이 517줄)

## [2026-11-20] schema | SOURCE_REGISTRY.yaml v1.59→v1.60 | Claude Opus 5.5
- 새 id 2개: drafting_examples(1 documents_md/작성예시_md/, normalized, internal_doc, ingest wiki, public·confirmed·remote_allowed), raw_drafting_examples(3 source_raw/작성예시_raw/, canonical_raw, searchable false). 등급 ①(새 id 추가, 기존 항목 불변, 경로 겹침 없음). 사용자 기본값(public)에 따름(사용자 결정 2026-10-16)
- 검증: YAML 파싱, id 중복 없음(87개), 새 path 존재. 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.59_20261120.yaml

## [2026-11-20] ingest | 안건 작성 예시 3건(예시1 2019 소위 전체안건, 예시2 2024 전체회의 붙임 안건, 예시3 지역 안건) | Claude Opus 5.5
- 세션: 채팅(원격 기기 셸). 사용자 요청 "해당 프로젝트('안건작성')가 아닌 경우에도 안건 작성방식, 예시 등 관련해서 너한테 질문하고 참고할 수 있게 위키에 반영해줘". 생성할 페이지 목록을 먼저 보고함
- 생성: 쟁점/심의안건 작성 방식(허브: 안건 종류와 제안사유·의결주문 문안, 본문·세부안건 서식, 방송내용 서술 표현, 참고사항 내용, 시청자민원 검토의견 보고 유형 기준, 2019년과 2024~2025년 서식 차이, 예시 색인 14행, 추가 확인 4건), 문서/(예시1_전체안건(본문,붙임))2019년 제66-67차 방송소위 안건, 문서/예시2 붙임 안건, 문서/예시3 지역 안건. 쟁점/_index.md·문서/_index.md 등재
- 서술 방식 정리는 세 예시에서 반복되는 관행을 모은 것으로 〔추론〕 표시. 조항은 심의 당시 표기로 적고 현행 조문 페이지로 링크(제27조→제33조, 제30조→제36조, 제21조→제22조, 제21조의3→제24조, 제46조→제56조, 제55조의2→제69조, 제9·14·16조는 번호 같음)
- 개인정보: 예시3 대구MBC 안건(성추행 피해자 개인정보 노출 사안)은 본문·붙임에 피해자 실명 없음. 방송화면 그림 007은 해상도가 낮아 서류 글자를 읽을 수 없음을 확인. 위키에는 일반인 이름을 적지 않음
- 기존 페이지 갱신 없음(관련 쟁점·조문 페이지는 허브에서 링크만 함). 각 안건의 최종 의결 결과는 통계 CSV와 대조하지 않음
- 검증: wiki_lint 종료 0(처음 실행에서 허브 표 안의 `\|` 별칭 링크 13개가 broken_links로 잡혀 "심의 당시 표기 ([[현행 페이지]])" 형식으로 고친 뒤 재실행)
- 커밋 대상 파일: 0 wiki/쟁점/심의안건 작성 방식.md, 0 wiki/문서/(예시1_전체안건(본문,붙임))2019년 제66-67차 방송소위 안건.md, 0 wiki/문서/예시2 붙임 안건.md, 0 wiki/문서/예시3 지역 안건.md, 0 wiki/쟁점/_index.md, 0 wiki/문서/_index.md, SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.59_20261120.yaml, 0 wiki/log.md (1 documents_md/작성예시_md/·3 source_raw/작성예시_raw/의 새 파일은 저장소 관리 대상이면 함께 add)
- 커밋 메시지 초안: ingest: 안건 작성 예시 3건 정리(작성예시_raw·작성예시_md 신설), 쟁점 '심의안건 작성 방식'과 문서 페이지 3개 추가, registry v1.60
- 재색인: J:\MCP\ai-vault-mcp\data\reindex.request 생성

## [2026-11-20] ingest | 안건 작성 예시 추가 3건(2026년 제29·31·32차 방송심의소위원회 회의자료) | Claude Opus 5.5
- 세션: 채팅(원격 기기 셸). 사용자 요청 "…안건 예시 3건 추가했어. 검토 후 위키 반영해줘(MD 변환 포함)" → 검토 보고(반영 목록 1~5, 1-A/1-B) → 사용자 승인 2026-11-20 "반영해줘"(1-A 기준 1~5번 전체)
- 원본: 3 source_raw/작성예시_raw/안건/2026년 제29차(68쪽)·제31차(156쪽)·제32차(70쪽) 방송심의소위원회 회의자료.pdf(사용자 추가, ezPDF Maker, 텍스트층 있음). 자료창고 안 중복 없음. 공개여부 모두 "공개", 사용자 기본값(public)에 따름. 원본 추가(2.4절)는 불필요
- 변환(6.7절, 반영 목록 1-A): 1 documents_md/작성예시_md/안건/에 같은 이름 .md 3개. 도구는 docs-to-md-merge 스킬 기준 kordoc 4.25.2(기존 예시2·3 md와 같은 판임을 재변환 대조로 확인). 쪽마다 `-p N --no-images --plain`으로 변환해 `<!-- p.N -->` 주석으로 이음(그림 미추출, 그림 자리 표시 제거). 점검: 쪽 주석 68·156·70, 깨진 글자(U+FFFD) 0, 표 29·40·27개, 한글 음절 수는 pdftotext 대비 99.1~99.5%이며 차이는 kordoc이 지운 쪽 바닥글("의결 - 가 - n(붙임)", 쪽당 5자)뿐. 변환 오류(고치지 않음): 표 밖 문단의 줄 중간 끊김, 세로쓰기 표지 글자('의/결/사/항')가 한 글자 줄로 남음, 그림으로만 있는 쪽(사과문·국회 청원 현황·번역 비교표·참고사진)은 제목만 남음
- 법령 대조: ｢방송미디어통신위원회의 설치 및 운영에 관한 법률｣ 제26조제2항(의견진술 기회 부여)을 법령 MCP로 현행본(MST 285177, 2026.10.1. 시행)과 시행예정본(MST 286823, 2026.12.10. 시행)에서 확인, 문언 같음
- 생성: 문서/2026년 제29차 방송심의소위원회 회의자료, 문서/2026년 제31차 방송심의소위원회 회의자료, 문서/2026년 제32차 방송심의소위원회 회의자료. 문서/_index.md 등재
- 갱신: 쟁점/심의안건 작성 방식(머리말 sources·tags, 도입문, 1절, 2절 [확인 필요] 해소와 2026년 의견진술·의결보류 제안사유 문안, 4.3절 시기 비교표에 2026년 열, 4.4절 '2026년 서식' 신설, 4.3절 끝 조 번호 문단을 관찰 사실로 고침, 7절 보고사항 이름 변경과 [확인 필요], 8절 색인 10행, 9절 관련 항목, 10절 첫 항목). 쟁점/_index.md 요약줄. status draft 유지
- 개인정보: 32차 0205호 참고사항의 출연자 생년월일·학력, 붙임 보도 전문의 인터뷰 대상자 이름은 위키에 옮기지 않음(변환본에는 기계 변환이라 남음)
- 확인 필요로 남김: 「심의신청 등 검토의견」 보고 본문, 현행 전체회의·지역 안건 원본, 2026.9.29. 이후 방송분 안건의 조 번호 표기. 32차는 회의일(11.24.) 전 배포본이라 의결 결과 없음. 각 안건의 최종 의결 결과는 통계 CSV와 대조하지 않음
- 검증: wiki_lint 종료 0(broken_links·orphans·sources_bad·broken_sources 0. stray_root_files 1건 '0 wiki/Untitled.md'(70B, 2026-11-16)는 이 작업과 무관해 그대로 둠)
- 재색인: J:\MCP\ai-vault-mcp\data\reindex.request 생성
- 커밋 대상 파일: 0 wiki/문서/2026년 제29차 방송심의소위원회 회의자료.md, 0 wiki/문서/2026년 제31차 방송심의소위원회 회의자료.md, 0 wiki/문서/2026년 제32차 방송심의소위원회 회의자료.md, 0 wiki/문서/_index.md, 0 wiki/쟁점/심의안건 작성 방식.md, 0 wiki/쟁점/_index.md, SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.60_20261120.yaml, 0 wiki/log.md (1 documents_md/작성예시_md/안건/·3 source_raw/작성예시_raw/안건/의 새 파일은 저장소 관리 대상이면 함께 add)
- 커밋 메시지 초안: ingest: 2026년 제29·31·32차 방송소위 회의자료 변환본·문서 페이지 추가, 쟁점 '심의안건 작성 방식'에 2026년 서식 반영, registry v1.61

## [2026-11-20] schema | SOURCE_REGISTRY.yaml v1.60→v1.61 | Claude Opus 5.5
- drafting_examples·raw_drafting_examples의 notes에 2026년 제29·31·32차 회의자료(원본·변환본)를 적음. path·보안 필드 불변. 등급 ②(기존 항목 notes 변경, 정정이 아님). 승인: 검토 보고 반영 목록 4번에 대한 사용자 발언 "반영해줘"(2026-11-20)
- 검증: YAML 파싱, id 중복 없음(87개), 두 path 존재. 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.60_20261120.yaml

## [2026-11-20] schema | AGENTS.md v1.47→v1.48(AGENTS_절차.md 6.7절 보완·6.7.1절 신설·6.3절 표 1행), SOURCE_REGISTRY.yaml v1.61→v1.62 | Claude Opus 5.5
- 배경: 사용자 결정 2026-11-20 "앞으로는 pdf 변환하지 않고 한글을 소스에 넣을께 니가 검토후 md로 변환해 적절한 폴더로 옮기고 소스폴더에 한글로 두든 pdf 변환본을 두든 더 효율적인 방법을 택해줘". Claude가 한글 원본 보관을 택하고 개정안 1~3번을 제안 → 사용자 승인 2026-11-20 "모두 승인"
- 폴더: 3 source_raw/_검토대기/ 신설(빈 폴더)
- AGENTS_절차.md: 6.7절 3단계에 "(한글 원본은 6.7.1절)" 추가. 6.7.1절 신설(한글 원본은 한글 그대로 보관하고 PDF 변환본을 만들지 않음, 원본 수신 폴더에 넣고 검토를 요청하면 검토 보고·md 변환·대응 폴더 이동은 별도 승인 없이 하고 위키 반영은 승인 후, 멈추고 묻는 경우, kordoc 판 고정·그림 추출·쪽 주석 생략, 폴더 관리). 6.3절 ingest 범위 표에 원본 수신 폴더 행 추가
- AGENTS.md: 개정일·판(v1.48), 작업별 읽을 문서 대응표의 원본 변환 행에 6.7.1 추가
- SOURCE_REGISTRY.yaml: 새 id raw_review_inbox(3 source_raw/_검토대기/, canonical_raw, searchable false, ingest none, classification public). version 1.62
- 등급: ②(규칙 추가·권한 변경. 새 id는 ①이나 함께 승인받음). 사용자 기본값(public)에 따름
- 검증: YAML 파싱, id 중복 없음(88개), 새 path 존재, wiki_lint 종료 0
- 백업: Claude outputs/schema_backup/AGENTS_v1.47_20261120.md, AGENTS_절차_v1.47_20261120.md, SOURCE_REGISTRY_v1.61_20261120.yaml
- 남은 제안(승인 전): CLAUDE.md "자료 검토 요청의 처리"의 "검토 후 반영해줘: 승인 전에는 자료창고에 쓰지 않는다"에 6.7.1절 예외를 적는 문구
- 커밋 대상 파일: AGENTS.md, AGENTS_절차.md, SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/AGENTS_v1.47_20261120.md, Claude outputs/schema_backup/AGENTS_절차_v1.47_20261120.md, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.61_20261120.yaml, 0 wiki/log.md
- 커밋 메시지 초안: schema: 한글 원본 보관·원본 수신 폴더(_검토대기) 절차 신설(AGENTS v1.48, 6.7.1), registry v1.62

## [2026-11-20] schema | AGENTS.md v1.48→v1.49(AGENTS_절차.md 6.7.1절 처리 순서·6.3절 표 행 개정), SOURCE_REGISTRY.yaml v1.62→v1.63 | Claude Opus 5.5
- 사용자 결정 2026-11-20 "검토대기에 넣는 한글 파일도 동일하게 니가 검토 후 나한테 보고하면 내가 승인한 뒤 이후 절차 진행하는 것으로 하자"
- AGENTS_절차.md 6.7.1절: 처리 순서를 "검토 보고 → 사용자 승인 → 승인 항목만 ① md 변환 ② 원본 이동 ③ 위키 반영·스키마 수정"으로 바꿈(v1.48의 "변환·이동은 별도 승인 없이" 삭제). 승인 전에는 이동·자료창고 쓰기를 하지 않고, 임시 변환본은 자료창고 밖에 둠. "멈추고 묻는 경우"를 "보고에 따로 적을 사항"으로 바꿈. 6.3절 원본 수신 폴더 행도 같은 취지로 고침
- SOURCE_REGISTRY.yaml raw_review_inbox notes를 같은 취지로 고침. version 1.63
- 등급: ②(처리 절차 변경). 사용자 발언이 변경 내용을 직접 정한 지시이므로 승인으로 봄
- 철회: 앞 schema 항목의 "남은 제안(CLAUDE.md 예외 문구)"은 이번 개정으로 CLAUDE.md "자료 검토 요청의 처리"와 충돌이 없어져 필요 없음
- 검증: YAML 파싱, id 중복 없음(88개), wiki_lint 종료 0
- 백업: Claude outputs/schema_backup/AGENTS_절차_v1.48_20261120.md, AGENTS_v1.48_20261120.md, SOURCE_REGISTRY_v1.62_20261120.yaml
- 커밋 대상 파일: AGENTS.md, AGENTS_절차.md, SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/AGENTS_절차_v1.48_20261120.md, Claude outputs/schema_backup/AGENTS_v1.48_20261120.md, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.62_20261120.yaml, 0 wiki/log.md
- 커밋 메시지 초안: schema: 원본 수신 폴더 처리 순서를 검토 보고 후 승인으로 개정(AGENTS v1.49, registry v1.63)

## [2026-11-22] ingest | 유형별 안건 모음(2009-2014) (부산사무소 백업 안건 115개) | Claude Opus 5.5
- 승인: 검토 보고(반영 목록 1~6) 뒤 사용자 선택 "전체 반영", 방송화면 그림 "포함", 보안등급 "public 유지"(2026-11-22). 사용자 추가 지시: 현행 안건 작성 프로그램은 굵게·밑줄 등 텍스트 강조를 쓸 수 없음
- 원본 추가(2.4절): D:\9 백업(이전부서) 등\91 백업(부산사무소)\1 심의업무\1 방송심의\3 안건 모음\0 유형별 안건 모음 → 3 source_raw/작성예시_raw/안건/유형별 안건 모음(2009-2014)/ (HWP 106, PDF 9, 해시 대조 일치). 제외: 완전 중복 2, 내용 동일 사본 4, CD 표지·회순, .hwx 1(열리지 않음), 텍스트 없는 PDF 1, zip·wma, xlsx 2
- 변환본: 1 documents_md/작성예시_md/안건/유형별 안건 모음(2009-2014)/ md 115개(kordoc 4.25.2, 원본 폴더 구성 유지), 그림 369개(각 폴더 images/, 링크 깨짐 0). PDF 3건(겟잇뷰티 징계 안건, CTS 기부금품 안건·회의록)은 글꼴 인코딩(Unidocs-HWP2002 등) 손상으로 kordoc 결과가 깨져 tesseract 5(kor, 300dpi) OCR 결과로 대체(파일 첫머리에 주석, 쪽 주석 포함). 그 밖의 품질 점검: 깨진 글자(U+FFFD·사용자 정의 영역) 0
- 생성: [[방송내용 서술 방식]], [[유형별 안건 모음(2009-2014)]]
- 갱신: [[심의안건 작성 방식]](sources, 5절 첫머리 연결 문단, 9절 관련 항목), 쟁점/_index.md, 문서/_index.md
- 검증: 쟁점 페이지 인용 59개를 변환본과 대조(1건 따옴표 종류 수정), wiki_lint 종료 0, broken_links 없음
- 커밋 대상 파일: 0 wiki/쟁점/방송내용 서술 방식.md, 0 wiki/문서/유형별 안건 모음(2009-2014).md, 0 wiki/쟁점/심의안건 작성 방식.md, 0 wiki/쟁점/_index.md, 0 wiki/문서/_index.md, 0 wiki/log.md, SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.63_20261122.yaml, 1 documents_md/작성예시_md/안건/유형별 안건 모음(2009-2014)/ 폴더 전체, 3 source_raw/작성예시_raw/안건/유형별 안건 모음(2009-2014)/ 폴더 전체
- 커밋 메시지 초안: ingest: 유형별 안건 모음(2009-2014) 원본·변환본 추가, 쟁점 '방송내용 서술 방식' 신설, registry v1.64

## [2026-11-22] schema | SOURCE_REGISTRY.yaml v1.63→v1.64 | Claude Opus 5.5
- drafting_examples·raw_drafting_examples의 notes에 유형별 안건 모음(2009-2014)(변환본 115개·OCR 3건, 원본 115개, 보안등급 public 유지 결정)을 적음. path·보안 필드 불변
- 등급: ②(기존 항목 notes 변경). 승인: 검토 보고 반영 목록 6번을 포함한 "전체 반영" 선택(2026-11-22)
- 검증: YAML 파싱, id 중복 없음(88개). 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.63_20261122.yaml

## [2026-11-22] fix | 방송내용 서술 방식 5.1절 현행 작성 원칙 | Claude Opus 5.5
- 사용자 결정 2026-11-22: "▲ 사용은 일단 보류. 다만 문장 안에서 ·,※,【】나 따옴표 등은 사용 가능", 복잡한 내용은 서술로 단락을 구분하고 단락 안에서 음성·영상·자막을 접속사·연결어구로 이어 서술하는 것을 원칙으로 함, 순서는 유연(문제 부분에 따라 영상 설명 후 음성 기술 가능)
- 갱신: [[방송내용 서술 방식]] 머리 안내(5.1절 안내), 5절을 5.1(현행 작성 원칙: 원칙, 기호별 쓰임 표, 연결어구 표, 옛 안건 3건의 재서술 예, 강조 대체 방법)과 5.2(그 밖의 차이)로 나눔. 이전 판의 ▲·◆ 기반 대체안은 삭제. 8절 미확인 항목 갱신(기호 사용 가능 확인, 표·그림은 미확인)
- 검증: 재서술 예의 발언·자막 인용 11개를 변환본과 대조(일치)
- 커밋 대상 파일: 0 wiki/쟁점/방송내용 서술 방식.md, 0 wiki/log.md
- 커밋 메시지 초안: fix: 방송내용 서술 방식에 현행 작성 원칙(▲ 보류, 서술형 연결) 반영

## [2026-11-22] fix | 방송내용 서술 방식 그림·표 처리 | Claude Opus 5.5
- 사용자 확인 2026-11-22: 그림은 별도 첨부로 올리면 방송내용 맨 마지막의 정해진 위치에 표시됨, 본문에 표는 넣을 수 없음, 표는 그림 형태로 안건 말미 참고자료로 붙일 수 있음
- 갱신: [[방송내용 서술 방식]] 4절 도입(현행 제약 안내), 4.3절 방송화면 배치, 5.1절 원칙(방송화면 그림, 표는 그림으로 참고자료에), 8절 미확인 항목 정리
- 커밋 대상 파일: 0 wiki/쟁점/방송내용 서술 방식.md, 0 wiki/log.md
- 커밋 메시지 초안: fix: 방송내용 서술 방식에 그림·표 처리 제약 반영

## [2026-11-22] fix | 방송내용 서술 방식 라디오 안건 절 신설 | Claude Opus 5.5
- 사용자 결정 2026-11-22: 라디오 안건도 모든 원칙은 같고 영상이 없다는 점만 다름. 영상을 안건만 보고도 이해하도록 기술하는 과정이 없고, 음성으로 언급된 내용을 체계적으로 정리하는 데 초점
- 갱신: [[방송내용 서술 방식]] 5.2절 신설(라디오 안건: 정리 기준 표, 작성 시 확인할 점, 병원 인터뷰 재서술 예), 기존 5.2절을 5.3절로, 머리 안내·3절 'TV와 라디오의 차이'에 5.2절 연결
- 검증: 재서술 예의 인용 9개를 변환본과 대조(일치), 비공인 출연자 이름은 적지 않음
- 커밋 대상 파일: 0 wiki/쟁점/방송내용 서술 방식.md, 0 wiki/log.md
- 커밋 메시지 초안: fix: 방송내용 서술 방식에 라디오 안건 절(5.2) 신설

## [2026-11-22] ingest | 안건 작성예시 색인 신설(유형별 안건 모음 2009-2014) | Claude Sonnet 5.5
- 사용자 요청 2026-11-22: 작성예시 색인 작업, 추가분은 월 1회 위키 점검·반영 때 함께 처리. 의결 결과 열은 두지 않음
- 생성: [[안건 작성예시 색인]](변환본 md 115개: 세부안건 74, 본문·붙임·녹취록·참고 등 41. 쟁점 폴더 26개와 폴더 밖 문서 묶음별 표, 열은 구분·방송사·프로그램·의결번호·의결일·방송일·프로그램유형·적용조항·포함 내용·경로)
- 갱신: 분석/_index.md 등재, [[유형별 안건 모음(2009-2014)]] 4절, [[심의안건 작성 방식]] 8절 안내문·9절 관련 분석. 스킬 broadcast-content-draft의 SKILL.md 3단계·서술규칙.md 2절에 색인 경로 연결
- 스크립트: Claude outputs/index_drafting_examples.py 신설(--check 추가·사라진 파일 보고, --rows --only-new 새 행 생성, --build 전체 표). 표 값은 머리표·'적용조항' 절을 기계로 옮겼고 적용조항 자동 추출 실패 3건만 본문에서 직접 옮김
- 검증: --check 115/115(새 파일 0, 사라진 파일 0), wiki_lint 종료 0(broken_links·broken_sources·yaml_error 없음), 세부안건 74개(머리표 정규식 수정 전 75개는 투자자문 참고표 1건 오검출)
- 미반영: 정기 점검(AGENTS_절차.md 6.8절 A단계)에 '색인에 빠진 예시 파일' 점검 추가는 ②등급 승인 대기
- 커밋 대상 파일: 0 wiki/분석/안건 작성예시 색인.md, Claude outputs/index_drafting_examples.py (분석/_index.md·문서/유형별 안건 모음(2009-2014).md·쟁점/심의안건 작성 방식.md·log.md는 앞선 미커밋 변경과 섞여 있어 함께 커밋할 때 포함)
- 커밋 메시지 초안: ingest: 안건 작성예시 색인(유형별 안건 모음 2009-2014 115개)과 갱신 스크립트 추가

## [2026-11-22] schema | AGENTS.md v1.49→v1.50(AGENTS_절차.md 6.8절) | Claude Sonnet 5.5
- 변경: 6.8절 A단계 '하는 일'에 안건 작성예시 색인에 없는 예시 md 수·사라진 파일 수(`index_drafting_examples.py --check`) 추가, 6.8절 끝에 '색인 추가분은 A·B가 알리기만 하고 새 행 반영은 C에서 `--rows --only-new`로 한다' 항목 추가. AGENTS.md는 판 번호·개정일만 갱신. 일정·실행 수단·쓰기 범위는 불변
- 등급: ②(규칙 추가). 승인: 사용자 "승인"(2026-11-22, '정기 점검 6.8절 A단계에 색인 점검 추가' 제안에 대한 답)
- 연동: Claude outputs/maintenance_check.py v1.1→v1.2(⑧ 색인 점검, 요약에 한 줄·JSON에 examples_index). 시험 실행 종료 0, '빠진 파일 없음'. B는 A 요약의 관리 항목으로 읽으므로 예약 작업 설정은 바꾸지 않음
- 백업: Claude outputs/schema_backup/AGENTS_v1.49_20261122.md, AGENTS_절차_v1.49_20261122.md
- 커밋 대상 파일: Claude outputs/maintenance_check.py, Claude outputs/schema_backup/AGENTS_v1.49_20261122.md, Claude outputs/schema_backup/AGENTS_절차_v1.49_20261122.md (AGENTS.md·AGENTS_절차.md·log.md는 앞선 미커밋 변경과 섞여 있어 함께 커밋할 때 포함)
- 커밋 메시지 초안: schema: 정기 점검 6.8절에 안건 작성예시 색인 점검 추가(v1.50)

## [2026-11-22] ingest | 대구사무소 안건(2023-2026) 7건 추가, 안건 작성예시 색인 확장 | Claude Sonnet 5.5
- 사용자 승인 2026-11-22: 검토 보고(Downloads\대구사무소 안건 12개 파일) 뒤 "반영해줘"(반영 목록 1~7번 전체). 12건 중 새 예시 6건, 예시3 건진법사 초안의 개정판 1건을 추가했고, 이미 자료창고에 있는 4건(예시2 굿데이, 예시3 TBC 8뉴스·푸른방송·피해자 신원 노출)과 글자 층이 없는 그림 PDF 1건(HCN뉴스와이드, 34쪽)은 추가하지 않았다
- 원본 추가(2.4절): 3 source_raw/작성예시_raw/안건/대구사무소 안건(2023-2026)/ 아래 쟁점 폴더 5개(광고효과·뉴스보도·방송사고·선방위·자막고지)에 HWP 7건을 복사. Downloads 원본은 그대로 둠
- 변환본(6.7절): 1 documents_md/작성예시_md/안건/대구사무소 안건(2023-2026)/ 같은 구조. kordoc 4.25.2, 글자 깨짐(U+FFFD) 0, 그림은 각 폴더 images/. 변환 오류·문서 안 불일치(포항MBC 방송시간 본문·표 상이, CMB 파일에 2건 중복)는 고치지 않음
- 생성: [[대구사무소 안건(2023-2026)]]
- 갱신: [[안건 작성예시 색인]](대구사무소 절 5개·쓰는 법·갱신 방법), [[심의안건 작성 방식]](8절 표 7행, sources, 관련 문서), 문서/_index.md
- 스크립트: Claude outputs/index_drafting_examples.py v1.0→v1.1(두 폴더 스캔, 적용조항 칸의 그림 링크·쪽 꼬리말 제거). --check 122/122(새 파일 0, 사라진 파일 0)
- 스키마(②등급): SOURCE_REGISTRY.yaml v1.64→v1.65(drafting_examples·raw_drafting_examples notes 추가). 승인은 위 반영 목록 6번. 백업 Claude outputs/schema_backup/SOURCE_REGISTRY_v1.64_20261122.yaml. YAML 파싱·id 88개 중복 없음. 보안등급은 사용자 기본값(public)에 따름
- 스킬: ~/.claude/skills/broadcast-content-draft SKILL.md·references/서술규칙.md 2절에 대구사무소 예시 연결(자료창고 밖)
- 검증: wiki_lint 종료 0(yaml_error 0, broken_links 0, broken_sources 0, orphans 0, index_missing 0)
- 커밋 대상 파일: 0 wiki/문서/대구사무소 안건(2023-2026).md, 0 wiki/문서/_index.md, 0 wiki/분석/안건 작성예시 색인.md, 0 wiki/쟁점/심의안건 작성 방식.md, 0 wiki/log.md, SOURCE_REGISTRY.yaml, Claude outputs/index_drafting_examples.py, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.64_20261122.yaml (documents_md·source_raw는 .gitignore 대상)
- 커밋 메시지 초안: ingest: 대구사무소 안건(2023-2026) 7건과 색인 확장(registry v1.65)

## [2026-11-22] ingest | 안건 작성예시 색인 확장(예시1~3·2026년 회의자료 안건별 행, 스크립트 v2.0) | Claude Sonnet 5.5
- 사용자 요청 2026-11-22: 2026년 제32차 회의자료 같은 최근 회의자료 전체도 색인에 포함하고, 앞으로 같은 형태의 안건 예시가 늘어도 되게 해 달라("응 그렇게 진행해줘")
- 스크립트: Claude outputs/index_drafting_examples.py v1.1→v2.0. 안건 폴더 전체를 읽고(새 폴더는 코드 수정 없이 인식, 시험으로 확인), 안건 머리 3가지 형식(HTML 표 머리, "## 프로그램 의결번호" 제목, 첫 줄 표)을 찾아 머리가 2개 이상인 파일은 안건마다 1행으로 만든다. 2009~2014년 폴더는 예전 방식(첫 줄 머리표) 유지. 적용조항은 사유 문장이 앞에 있어도 「…」 조항부터 적고 쪽 주석·표 제목은 뺀다. 이전 판 백업은 세션 임시 폴더에만 있음(v1.1은 같은 날 커밋 24f29b4에 있음)
- Claude outputs/maintenance_check.py: --check 출력 문구 변경(새 행·사라진 행)에 맞춰 정규식을 '새 (파일|행)'으로 수정. A단계 기록 형식은 그대로
- 갱신: [[안건 작성예시 색인]](절 '예시·회의자료' 79행 신설: 예시1 34, 예시2 8, 예시3 4, 2026-29 11, 2026-31 15, 2026-32 7. 대구사무소 방송사고 절에 CMB수성방송 행 추가. 대상·쓰는 법·갱신 방법 문장 수정), [[심의안건 작성 방식]] 8절 안내문. 스킬 broadcast-content-draft SKILL.md·서술규칙.md의 색인 설명(자료창고 밖)
- 검증: 안건 수가 파일 안의 의결번호 수와 일치(예시1 34·예시2 8·예시3 4, 회의자료 11·15·7). 79행 모두 적용조항이 「 또는 ｢로 시작. --check 128개 파일·202행 중 새 행 0·사라진 행 0. wiki_lint 종료 0(yaml_error·broken_links·broken_sources·orphans·index_missing·sources_bad 모두 0)
- 한계: 안건 머리는 위 3가지 형식만 찾는다(새 형식이 나오면 --check가 새 행을 0으로 보고하므로 md 수와 행 수를 함께 본다). 같은 의결번호를 다른 회의에서 다시 상정한 안건(예: 0196호는 제29·31차)은 따로 행이 된다. 프로그램 이름이 변환 중 줄바꿈으로 갈라진 경우 공백이 들어간다(KBO리 그)
- 커밋 대상 파일: 0 wiki/분석/안건 작성예시 색인.md, 0 wiki/쟁점/심의안건 작성 방식.md, 0 wiki/log.md, Claude outputs/index_drafting_examples.py, Claude outputs/maintenance_check.py
- 커밋 메시지 초안: ingest: 안건 작성예시 색인에 예시1~3·2026 회의자료 79행 추가, 색인 스크립트 v2.0(안건 폴더 전체·안건별 행)

## [2026-11-22] ingest | 대구사무소 안건 현대HCN 'HCN뉴스와이드' OCR 변환본 추가 | Claude Sonnet 5.5
- 사용자 요청 2026-11-22: "HCN뉴스와이드 OCR 변환해줘"(앞선 검토 보고에서 글자 층이 없는 그림 PDF로 보류했던 12번 파일)
- 원본 추가(2.4절): 3 source_raw/작성예시_raw/안건/대구사무소 안건(2023-2026)/뉴스보도, 시사프로/붙임_현대HCN 새로넷방송 'HCN뉴스와이드'.pdf (Downloads 원본은 그대로)
- 변환본(6.7절): 같은 구조의 1 documents_md/…/뉴스보도, 시사프로/…'HCN뉴스와이드'.md. PyMuPDF 1.28.2로 17쪽을 300dpi로 그린 뒤 tesseract 5(kor, --psm 4)로 쪽마다 읽음(원본에 글자 층 0자). 파일 첫머리에 OCR 주석, 쪽 주석 `<!-- p.N -->` 포함. 점검: 글자 19,027자 중 한글·영숫자·일반 부호 밖 문자 0.5%, U+FFFD 0. 한계: 표 구조와 방송화면 그림은 남지 않음, 영문 HCN·원문자·따옴표 일부 오인식, 방송화면 캡션 쪽(p.7)은 글자가 크게 깨짐
- 갱신: [[대구사무소 안건(2023-2026)]](8건, 의결본 1건 설명), [[안건 작성예시 색인]](뉴스보도 절 3행, 대상 8개), [[심의안건 작성 방식]] 8절 1행, 문서/_index.md. 스킬 문서의 건수(8건)
- 검증: index_drafting_examples.py --check 129개 파일·203행 중 새 행 0·사라진 행 0. wiki_lint 종료 0(yaml_error·broken_links·broken_sources·orphans·index_missing·sources_bad 모두 0)
- 미반영: SOURCE_REGISTRY.yaml drafting_examples·raw_drafting_examples notes의 '7건'·'HCN뉴스와이드는 복사하지 않음' 문구는 ②등급이라 승인 대기(사용자에게 제안)
- 커밋 대상 파일: 0 wiki/문서/대구사무소 안건(2023-2026).md, 0 wiki/문서/_index.md, 0 wiki/분석/안건 작성예시 색인.md, 0 wiki/쟁점/심의안건 작성 방식.md, 0 wiki/log.md (documents_md·source_raw는 .gitignore 대상)
- 커밋 메시지 초안: ingest: 대구사무소 안건에 현대HCN 뉴스와이드(OCR 변환본) 추가, 색인 8건

## [2026-11-22] schema | SOURCE_REGISTRY.yaml v1.65→v1.66(대구사무소 안건 notes 8건 반영) | Claude Sonnet 5.5
- 승인: 사용자가 직전 제안("레지스트리 notes를 8건에 맞게 고칠까요?")에 "승인"(②등급)
- 변경: drafting_examples·raw_drafting_examples notes의 7건→8건, 'HCN뉴스와이드는 복사하지 않음' 문구를 'PDF 1건 복사·OCR 변환' 설명으로 교체. 그 밖의 항목·경로는 그대로
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.65_20261122.yaml. 검증: YAML 파싱, id 88개 중복 없음
- 커밋 대상 파일: SOURCE_REGISTRY.yaml, 0 wiki/log.md, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.65_20261122.yaml
- 커밋 메시지 초안: schema: SOURCE_REGISTRY v1.66 대구사무소 안건 notes 8건 반영

## [2026-11-22] ingest | 현대HCN 'HCN뉴스와이드' OCR 변환본을 HWP 초안본과 대조해 보완 | Claude Sonnet 5.5
- 사용자 요청 2026-11-22: 3 source_raw/…/대구사무소 안건(2023-2026)/에 넣은 HCN 초안(HWP, 최종본 전 상정안)과 비교해 OCR 변환본을 보완
- 대조: HWP를 kordoc 4.25.2로 세션 임시 폴더에만 변환(자료창고에 변환본 추가 안 함). 초안은 최종본과 달라(제2024-방송-00-0000호, 방송시간 20:00~20:30, 민원 7건·12건 차이, 방송화면 번호, 참고사항) 본문은 초안으로 바꾸지 않음. 붙임 1 보도 전문 6건은 문장이 같아(글자만 비교 시 일치율 97~98%) 초안을 근거로 보정
- 변환본 보완(1 documents_md/…/뉴스보도, 시사프로/…'HCN뉴스와이드'.md): p.11~16 오인식 글자 54곳(출·혹·촉·충·총·창·훈 등)·A/B씨 표기·'HCN NEWS' 서명·YMCA·낱줄 잡음 5곳 보정(보정 후 초안과 글자 일치율 99.4%, 남은 차이는 쪽 꼬리말·쪽 주석·밑줄 표시뿐). 프로그램명 'HCN뉴스와이드'(p.1·2·3·4·정정보도문), '2019' 연도 2곳, '시립' 4곳, '1번보도' 보정. 첫머리 OCR 주석에 보완 내용 기록. 이전 판은 세션 임시 폴더에만 있음
- 남은 한계: △·○ 부호가 '스·ㅅ·(7' 등으로, 표·방송화면 캡션·p.7이 그대로 깨져 있음. 정확한 내용은 원본 PDF
- 갱신: [[대구사무소 안건(2023-2026)]] 문서 페이지에 초안본 존재와 보완 설명
- 검증: index_drafting_examples.py --check 129개 파일·203행, 새 행 0·사라진 행 0, U+FFFD 0
- 커밋 대상 파일: 0 wiki/문서/대구사무소 안건(2023-2026).md, 0 wiki/log.md (documents_md·source_raw는 .gitignore 대상)
- 커밋 메시지 초안: ingest: HCN뉴스와이드 OCR 변환본을 HWP 초안과 대조해 보완

## [2026-11-22] ingest | 원노트 내보내기(검토_md/원노트_2026-11-22) 검토 보고 반영 추천 16건 | Claude Opus 5.5
- 승인: 검토 보고(166쪽 중 추천 16·보류 10) 뒤 사용자 "반영추천 16개는 모두 반영해"
- 생성: [[미디어권과 스포츠 보도 영상 사용]], [[SO 지역채널 보도 범위]], [[방송평가와 재허가·재승인의 심의제재 반영]]
- 갱신: [[선거방송특별규정 제21조]] 3.5절(출연 제한 시작 시점 표, 행사 중계 사례), [[방송심의규정 제16조]] 3절(일반·선거 여론조사 고지 항목 비교, 하위표본 관련 보도), [[선거방송특별규정 제18조]] 3절(비교 안내), [[방송심의규정 제66조]] 3절(계좌번호 노출, 기부금품법 적용 제외 모금, HCN경북 문의), [[선거방송심의 대상인 선거방송의 범위]] 3.1절(민원 처리 기준), [[광고심의규정 제56조]] 3절(지자체장 공익 캠페인 출연), [[재난방송]] 3.1절(무안공항 사고 충격 영상 9건·명단 공개), [[방송심의규정 제26조]] 4.1절(연구반 논의, 현행 신상공개 법률), [[방송심의규정 제47조]] 3절(제1항·제2항 적용 구분 메모), [[선거방송특별규정 제6조]] 3절(교육감선거와 제3항), [[통신심의 절차와 소속 위원회]] 2.5절(긴급 서면의결 9개 대상), [[방송심의규정 제50조]] 3절(의료기관 명칭의 전문과목 표시), 쟁점/_index.md, [[기사 반영 기록]] 7절
- 근거: 1 documents_md/검토_md/원노트_2026-11-22/ 아래 원노트 메모 20쪽(사용자 정리 2차 자료로 취급), 국가법령정보센터 현행 원문(공직선거법 제8조의2·제33조·제60조의2·제82조의2·제86조, 지방교육자치법 제49조, 기부금품법 제3조·제4조, 방송법 제76조의3, 방송법 시행령 제55조, 방송법 시행규칙 제14조, 방미통위법 제23조(2025.10.1. 시행본과 대조), 의료법 시행규칙 제40조·제41조, 특정중대범죄신상공개법 제4조, 특정강력범죄법 제8조의2, 개인정보 보호법 제2조), 통계 CSV(선방위 통계, 18-25 분할본)
- 보고와 달라진 점: 10번(구 제39조 재연)은 2015년 개정 경위가 [[방송심의규정 제47조]]에 이미 있어 메모의 적용 구분 의견과 사례 3건만 반영했다. 9번(가해자 신상공개)도 제141호 개정이유는 이미 있어 연구반 논의와 현행 법률 변경만 반영했다. 5·6·13번 보안등급은 사용자가 따로 정하지 않아 기본값 public으로 처리했다
- 반영하지 않은 부분: 기부금품 메모의 동창회 후원금 분석(근거 불명, 결론 상충), 후보자 출연 메모의 공직선거법 제93조 분석(근거 미기재), 방송평가 메모에 섞인 예산 용어 설명
- 비고: 원노트 내보내기 폴더는 보류 10건 검토가 끝난 뒤 `1 documents_md/검토_md/_처리완료/2026-11-22 원노트/`로 한꺼번에 옮길 예정이다. 옮길 때 위 페이지들의 sources 경로(`1 documents_md/검토_md/원노트_2026-11-22/`)를 일괄 치환해야 한다(AGENTS_절차.md 2.2)
- 커밋 대상 파일: 0 wiki/조문/선거방송특별규정 제21조.md, 0 wiki/조문/방송심의규정 제16조.md, 0 wiki/조문/선거방송특별규정 제18조.md, 0 wiki/조문/방송심의규정 제66조.md, 0 wiki/쟁점/선거방송심의 대상인 선거방송의 범위.md, 0 wiki/조문/광고심의규정 제56조.md, 0 wiki/쟁점/재난방송.md, 0 wiki/조문/방송심의규정 제26조.md, 0 wiki/조문/방송심의규정 제47조.md, 0 wiki/조문/선거방송특별규정 제6조.md, 0 wiki/쟁점/통신심의 절차와 소속 위원회.md, 0 wiki/조문/방송심의규정 제50조.md, 0 wiki/쟁점/미디어권과 스포츠 보도 영상 사용.md, 0 wiki/쟁점/SO 지역채널 보도 범위.md, 0 wiki/쟁점/방송평가와 재허가·재승인의 심의제재 반영.md, 0 wiki/쟁점/_index.md, 0 wiki/분석/기사 반영 기록.md, 0 wiki/log.md
- 커밋 메시지 초안: ingest: 원노트 내보내기 검토 반영 16건(새 쟁점 3, 조문·쟁점 13쪽 보완)

## [2026-11-22] ingest | 원노트 보류 1번(위원 정원 및 의결정족수 관련 판단 종합 분석) 반영 | Claude Opus 5.5
- 승인: 수정 반영 후보 1~3번 제시 뒤 사용자 선택 "3번 반영, 2번 반영, 1번 반영"(인계 메모의 원래 후보 ①·②를 원문 대조 결과에 맞춰 고친 목록)
- 갱신: [[방통위 2인 체제 의결의 적법성]] 2.3절(판결모음 21건 5분류: 위법 4·적법 3·의결 사항 아님 5·판단하지 않음 5·쟁점 없음 3), 2.4절(2024구합56283 방심위 결원 상태 7인 출석·4인 찬성 의결 적법 판단), 2.5절(구법·현행 결원·정족수 규정 비교표), 2절 끝 안내 문장, sources 3개 추가. 쟁점/_index.md 요약 갱신
- 근거: 1 documents_md/판례_md/류희림 패소 판결모음_260318(21건).md(재판부·선고일, 판단 위치 행 번호), 국가법령정보센터 현행 원문(방미통위법 2026.10.1. 시행본 제4·7·13·18·23조, 2026.12.10. 시행 개정본 제13조, 시행령 2026.5.19. 시행본 제6조, 법령 MCP 조회)
- 메모와 달라진 점: 메모의 "위법 8건" 가운데 62615·68330·68347·71459는 원고 주장 요지를 판단으로 읽은 것이어서 "판단하지 않음"으로 분류했다(판결 결론부 "더 나아가 판단하지 않는다"). 메모의 '선방위 사건 사이 판단 분열', 56283의 "7인 전원 출석·찬성"(판결은 7인 출석·4인 찬성), 법률·시행령 규범 위계에 따른 해석 차이 분석은 원문과 맞지 않거나 판결에 없어 반영하지 않았다. 메모의 비교표가 구법 기준이어서 현행 조문(제13조 제2항 4명 이상 출석 개의 등)을 따로 확인했다. 결원·정족수 비교는 메모가 제안한 5절 대신 2.4·2.5절에 넣었다
- 검증: 수정 페이지 위키링크 깨짐 0, YAML 머리말 파싱, U+FFFD 0(쟁점/_index.md의 [[페이지 이름]]은 기존 형식 예시)
- 커밋 대상 파일: 0 wiki/쟁점/방통위 2인 체제 의결의 적법성.md, 0 wiki/쟁점/_index.md, 0 wiki/log.md
- 커밋 메시지 초안: ingest: 원노트 보류 1번 반영, 2인 체제 판결 21건 분류·방심위 결원 의결·현행 정족수 비교 추가

## [2026-11-23] ingest | 원노트 보류 2~10번 검토 반영(2·3·4·5·7·10번) | Claude Opus 5.5
- 승인: 2026-11-22 검토 보고(보류 2~10번, 후보 2-1~10-2) 뒤 사용자 "6,8,9 제외하고 나머지는 모두 니 제안대로 처리해줘". 반영 항목: 2-1, 2-2, 3-1, 4-1, 4-2, 5-1, 7-1, 7-2, 10-1, 10-2(2-3은 검토 보고에서 하지 않기를 권한 항목이라 제외). 6·8·9번은 반영하지 않음
- 생성: [[2026-11-23 2022 심의규정 개정 수요와 2026 제정 규칙 반영 여부]](7-1. 개정 수요 10개를 제8호·등급분류규칙 제9호와 대조, 반영 확인 0개)
- 갱신: [[국가보안법 위반정보(통신심의)]] 4.1절(대법원 2012두26432 판결요지, 현행 정보통신망법 제44조의7 제4항 대응), [[통신심의규정 제18조]] 3절·관련 쟁점(2-2), [[지식재산권 침해정보(통신심의)]] 4.1절(대법원 2017도19025 전원합의체, 3-1), [[방송심의규정 제56조]] 5절 주류 상품 광고효과 14건 표(4-1)·공익성 캠페인 협찬주 광고효과 4건 표(5-1)·3.2절 2021·2022 연계편성 점검 결과(10-1), [[협찬고지규칙 제7조]] 5.2절 주류 제조사 협찬고지 2건(4-2), 7-2로 [[방송심의규정 제50조]]·[[방송심의규정 제27조]]·[[방송심의규정 제16조]]·[[방송심의규정 제60조]]·[[방송심의규정 제79조]]·[[등급분류규칙 제5조]] 7절에 한 줄과 링크, 분석/_index.md 등재
- 원본 추가(2.4절, 10-2): 3 source_raw/기타_raw/방통위 보도자료/(보도자료) 방통위, 방송사의 ’22년도 연계편성 점검결과 발표(9.28).pdf (원노트 resources/e872c26315ac4f0eb069cf57f1f4805e.pdf를 그대로 복사, cmp 일치. 원노트 쪽 파일은 그대로)
- 근거: 국가법령정보센터 판례 원문(2012두26432 일련번호 177879, 2017도19025 일련번호 234953), 정보통신망법 현행(2026.10.2. 시행본) 제44조의7, 통계 CSV(2012-2017 보정본, 18-25 분할본. 의결일·의결번호로 식별, 검색 스크립트는 세션 임시 파일로 Claude outputs에 저장하지 않음), 방송심의규정 제8호·제150호·등급분류규칙 제9호 변환본, 방통위 보도자료 PDF
- 메모와 달라진 점: 주류 메모의 MBC M 건(메모는 "복지TV"), 한국경제TV 건 결과(메모 "경고", CSV "관계자 징계 및 경고")는 CSV를 따랐다. YTN(구 제47조 정보전달)·tvN(구 제47조 간접광고) 건은 메모가 광고효과로 묶었으나 CSV 조항대로 적었다. 메모 3절(광고 시간대·광고노래·할인·경고문구)은 [[광고심의규정 제37조]]에 이미 있어 반영하지 않았다. 캠페인 메모 6건 중 구 제45조·구 제14조 사례 2건은 제외했다
- 한계: 주류 상품 광고효과 사례의 전체 행 수는 세지 않았다. 2022·2025 연계편성 점검의 비교 가능성(기간·대상)은 확인하지 않았다
- 검증: 수정·신설 13쪽 위키링크 깨짐 0(분석/_index.md의 [[페이지 이름]]은 기존 형식 예시), YAML 머리말 파싱, U+FFFD 0, sources 로컬 경로 모두 존재
- 커밋 대상 파일: 0 wiki/쟁점/국가보안법 위반정보(통신심의).md, 0 wiki/조문/통신심의규정 제18조.md, 0 wiki/쟁점/지식재산권 침해정보(통신심의).md, 0 wiki/조문/방송심의규정 제56조.md, 0 wiki/조문/협찬고지규칙 제7조.md, 0 wiki/분석/2026-11-23 2022 심의규정 개정 수요와 2026 제정 규칙 반영 여부.md, 0 wiki/분석/_index.md, 0 wiki/조문/방송심의규정 제50조.md, 0 wiki/조문/방송심의규정 제27조.md, 0 wiki/조문/방송심의규정 제16조.md, 0 wiki/조문/방송심의규정 제60조.md, 0 wiki/조문/방송심의규정 제79조.md, 0 wiki/조문/등급분류규칙 제5조.md, 0 wiki/log.md (source_raw는 .gitignore 대상)
- 커밋 메시지 초안: ingest: 원노트 보류 2~10번 반영(판례 2건, 주류·캠페인 광고효과 사례, 연계편성 점검, 개정 수요 분석)

## [2026-11-23] fix | 원노트 내보내기 폴더 _처리완료 이동과 위키 경로 치환 | Claude Opus 5.5
- 지시·승인: 보류 10건 처리가 끝난 뒤 이동 대상·목적지를 보고하고 사용자 "진행해줘"
- 이동(2.2절): 1 documents_md/검토_md/원노트_2026-11-22/ → 1 documents_md/검토_md/_처리완료/2026-11-22 원노트/ (폴더째 이름 변경, 파일 496개 수 일치, 내용 변경 없음). 목적지에 같은 이름 없음
- 치환: 0 wiki의 위키 페이지 22쪽에서 경로 접두어 65곳을 새 경로로 바꿈(스크립트 치환, 재입력 없음). log.md와 log/ 폴더의 지난 항목은 기록 보존 원칙에 따라 고치지 않음. SOURCE_REGISTRY.yaml에는 이 폴더 항목이 없어 변경 없음(registry review_md 경로 그대로)
- 검증: 위키 페이지(log 제외)에서 옛 경로 "원노트_2026-11-22" 0건, 새 경로 65곳 모두 실제 파일·폴더와 일치, YAML 파싱 오류 0, U+FFFD 0
- 커밋 대상 파일: 0 wiki/분석/2026-11-23 2022 심의규정 개정 수요와 2026 제정 규칙 반영 여부.md, 0 wiki/분석/기사 반영 기록.md, 0 wiki/쟁점/SO 지역채널 보도 범위.md, 0 wiki/쟁점/국가보안법 위반정보(통신심의).md, 0 wiki/쟁점/미디어권과 스포츠 보도 영상 사용.md, 0 wiki/쟁점/방송평가와 재허가·재승인의 심의제재 반영.md, 0 wiki/쟁점/방통위 2인 체제 의결의 적법성.md, 0 wiki/쟁점/선거방송심의 대상인 선거방송의 범위.md, 0 wiki/쟁점/재난방송.md, 0 wiki/쟁점/지식재산권 침해정보(통신심의).md, 0 wiki/쟁점/통신심의 절차와 소속 위원회.md, 0 wiki/조문/광고심의규정 제56조.md, 0 wiki/조문/방송심의규정 제16조.md, 0 wiki/조문/방송심의규정 제26조.md, 0 wiki/조문/방송심의규정 제47조.md, 0 wiki/조문/방송심의규정 제50조.md, 0 wiki/조문/방송심의규정 제56조.md, 0 wiki/조문/방송심의규정 제66조.md, 0 wiki/조문/선거방송특별규정 제18조.md, 0 wiki/조문/선거방송특별규정 제21조.md, 0 wiki/조문/선거방송특별규정 제6조.md, 0 wiki/조문/협찬고지규칙 제7조.md, 0 wiki/log.md (documents_md는 .gitignore 대상)
- 커밋 메시지 초안: fix: 원노트 내보내기 폴더를 _처리완료로 옮기고 위키 sources 경로 치환(22쪽)

## [2026-11-23] ingest | 사무처 세칙·지침 2건(감사세칙 제6호, 모니터요원 지침 제9호) 반영 | Claude Opus 5.5
- 승인: 3 source_raw/_검토대기/ 한글 원본 2건 검토 보고(반영 목록 1~6) 뒤 사용자 "반영해줘"(목록 전체 승인)
- 변환(6.7절·6.7.1절, 목록 1): 1 documents_md/법령_md/일반_md/에 원본 파일명 그대로 .md 2개 추가. 도구 kordoc 4.25.2(한글 직접 변환, 그림 없음, 쪽 주석 없음). 점검: U+FFFD 0, 조문 연속성 감사세칙 제1조~제31조·부칙 2개 조, 모니터요원 지침 제1조~제13조·부칙, 별표·별지 표 모두 있음. 변환 오류(고치지 않음): 일부 조문이 `###` 제목 줄로 변환(감사세칙 제3·5·6·8·11·14·24·29·31조와 부칙 제1·2조, 지침 제2·6·7·12조), 지침 별지 제6·7·8·9호의 날짜·수신자·제목 문구가 제목 줄로 변환
- 원본 이동(2.2절, 목록 2): 3 source_raw/_검토대기/ → 3 source_raw/법령 등_raw/일반_raw/ (hwp 2개, 목적지에 같은 이름 없음, 내용 변경 없음). _검토대기는 비어 있음
- 생성(목록 3): [[방송미디어통신심의위원회 감사세칙(세칙 제6호, 2026. 11. 23. 시행)]], [[모니터요원 선발 및 운영 지침(지침 제9호, 2026. 11. 24. 시행)]]
- 갱신: 문서/_index.md(두 페이지 등재), [[방송통신심의위원회 규정집(2024)]] 4절(후속 제정 세칙·지침 연결, 목록 4), [[방송심의 유권해석 등 모음(AI용)]] p.218~220 행(지침 제9호 제4조 제2항 1년 공백 명시 연결, 목록 5)
- 근거: 새 변환본 2건, 규정집(2024) 변환본 11513~11960행(종전 감사세칙 제045호)·19824행 이하(종전 지침 제044호), 유권해석 모음 변환본 5572~5621행. 종전 판과의 차이는 조문별 글자 대조 스크립트(띄어쓰기·기관명 정규화)로 추출
- 검토 보고와 달라진 점: 보고에서 감사세칙 부칙 제2조 제2항을 "신설"이라고 적었으나 종전 세칙에도 같은 구조의 조항(방송위원회·정보통신윤리위원회 경력 포함)이 있었다. 문서 페이지에는 "대상 기관을 종전 방송통신심의위원회로 바꾸고 제31조(특전)를 추가"로 적었다
- 문서 안 확인 사항(고치지 않음): 지침 별지 제9호 포상확인서의 근거 조문 없음(종전과 같음), 위임계약서 해지 사유 "사업 폐지·축소"가 본문 제12조에 없음(종전과 같음), 지침에 경과조치·종전 지침 폐지 조항 없음
- 검증: 수정·신설 5쪽 위키링크 깨짐 0, YAML 머리말 파싱, U+FFFD 0, sources 로컬 경로 모두 존재
- 커밋 대상 파일: 0 wiki/문서/방송미디어통신심의위원회 감사세칙(세칙 제6호, 2026. 11. 23. 시행).md, 0 wiki/문서/모니터요원 선발 및 운영 지침(지침 제9호, 2026. 11. 24. 시행).md, 0 wiki/문서/_index.md, 0 wiki/문서/방송통신심의위원회 규정집(2024).md, 0 wiki/문서/방송심의 유권해석 등 모음(AI용).md, 0 wiki/log.md, 1 documents_md/법령_md/일반_md/방송미디어통신심의위원회 감사세칙(세칙 제6호, 2026. 11. 23. 시행).md, 1 documents_md/법령_md/일반_md/모니터요원 선발 및 운영 지침(지침 제9호, 2026. 11. 24. 시행).md, 3 source_raw/법령 등_raw/일반_raw/방송미디어통신심의위원회 감사세칙(세칙 제6호, 2026. 11. 23. 시행).hwp, 3 source_raw/법령 등_raw/일반_raw/모니터요원 선발 및 운영 지침(지침 제9호, 2026. 11. 24. 시행).hwp
- 커밋 메시지 초안: ingest: 감사세칙(세칙 제6호)·모니터요원 선발 및 운영 지침(지침 제9호) 변환·원본 이동·문서 페이지 생성
- 색인 요청: 이 세션에서 J:\MCP\ai-vault-mcp\data 폴더 접근이 거부되어 reindex.request를 만들지 못함. 다음 세션(Claude Code 커밋 때 포함)에서 요청 파일을 만들거나 사용자가 직접 만들어야 함

## [2026-11-24] fix | 스킬 버전 관리 시범 적용(broadcast-review-ppt) | Claude Opus 5.5
- 승인: 구조 제안 뒤 사용자 "시범 적용". 범위는 broadcast-review-ppt와 카탈로그
- 생성: 4 스킬, 프로젝트/broadcast-review-ppt/SKILL.md(설치본 사본), CHANGELOG.md, 양식_구조.md, 4 스킬, 프로젝트/_스킬_카탈로그.md, Claude outputs/skill_catalog.py
- 검증: 버전 2026-11-19, 설치본 1/1 일치, 부록 스크립트 2/2 일치, 템플릿 4장. 복사본에서 스크립트·양식·버전 불일치 검출 확인
- 비고: 기존 미커밋 파일 4개(템플릿, README.txt, build_deck.py, extract_report.py)는 커밋하지 않음. AGENTS.md 2절 권한은 고치지 않았고 개정은 사용자 승인 대기

## [2026-11-24] fix | broadcast-review-ppt 2026-11-19판 기준점 커밋·태그 | Claude Opus 5.5
- 승인: 사용자 "커밋하고 태그"
- 커밋: 6da32b2 (템플릿, README.txt, build_deck.py, extract_report.py), 태그 broadcast-review-ppt/v2026-11-19
- 갱신: 4 스킬, 프로젝트/_스킬_카탈로그.md
- 비고: push하지 않음. AGENTS.md 2절 권한 개정은 사용자 승인 대기

## [2026-11-24] schema | AGENTS v1.51: 4 스킬, 프로젝트 쓰기 예외 추가 | Claude Opus 5.5
- 등급: ②. 승인: 수정 전후 문안 제시 뒤 사용자 "AGENTS.md 개정안 반영해줘"(2026-11-24)
- 변경: 2절 권한표 `4 스킬, 프로젝트/` 행의 Claude 권한에 지정 스킬의 SKILL.md 사본·CHANGELOG.md·양식_구조.md와 _스킬_카탈로그.md 추가·갱신 예외를 넣음. 판 번호·개정일 갱신
- 백업: Claude outputs/schema_backup/AGENTS_v1.50_20261124.md
- 비고: 승인 범위 밖이라 AGENTS.md 2절 본문의 수정 금지 문장, 쓰기 경로 문장과 CLAUDE.md의 쓰기 범위 문장은 고치지 않음

## [2026-11-24] schema | AGENTS v1.52·CLAUDE.md: 4 스킬, 프로젝트 쓰기 예외 문장 정합 | Claude Opus 5.5
- 등급: ②. 승인: 수정 내용 제시 뒤 사용자 "세 문장 수정"(2026-11-24)
- 변경: AGENTS.md 2절 수정 금지 문장과 쓰기 경로 문장, CLAUDE.md 쓰기 범위 문장에 v1.51 권한표의 지정 파일 예외를 반영. 수정 금지 문장의 괄호는 "그 지정 파일 외의 기존 파일 내용은 고치지 않는다"로 맞춤. 판 번호 갱신
- 백업: Claude outputs/schema_backup/AGENTS_v1.51_20261124.md, Claude outputs/schema_backup/CLAUDE_v1.51_20261124.md

## [2026-11-24] schema | SOURCE_REGISTRY v1.67·CLAUDE.md: 스킬 카탈로그 조회 연결 | Claude Opus 5.5
- 등급: ②. 승인: 수정 전후 문안 제시 뒤 사용자 "1단계 반영"(2026-11-24)
- 변경: SOURCE_REGISTRY에 skill_catalog 항목 추가(파일 단위, searchable: true, classification: internal, 원격 차단 기본값 유지). CLAUDE.md에 최신 지침 확인 규칙 추가
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.66_20261124.yaml, Claude outputs/schema_backup/CLAUDE_v1.52_20261124.md
- 검증: YAML 파싱, id 중복 없음, 새 path 존재, 기존 항목 불변

## [2026-11-24] fix | 스킬 카탈로그 2단계 등록 | Claude Opus 5.5
- 승인: 연결안 제시 뒤 사용자 "2단계 진행"(2026-11-24)
- 등록: hwpx-autofill-conversion, kocsc-meeting-minutes-crawler, youtube-script-extractor, broadcast-content-draft, 합평회 자료 작성 양식. 기존 파일은 옮기거나 고치지 않음
- 스크립트: Claude outputs/skill_catalog.py에 엑셀·HWPX 구조 추출, 스킬명 판별, 양식 전용 항목, 부속 파일 표시 추가
- 검증: 6개 항목 정상, 복사본에서 설치본·엑셀·HWPX 불일치 검출 확인
- 보류: 민원답변 정본, 안건지침 v4.8 최종 여부, docs-to-md-merge 정본은 사용자 판단 대기. broadcast-content-draft의 references/서술규칙.md는 권한 범위 밖이라 정본에 복사하지 않음
- 미해결: skill_catalog 항목이 검색 DB에 들어가지 않음(원인 확인 내용은 이 세션 보고 참조)

## [2026-11-24] fix | 스킬 카탈로그 정본 3건 등록(민원답변·안건 지침·docs-to-md-merge) | Claude Opus 5.5
- 근거: 사용자가 민원 현행 지시문 제공, 안건 지침 v4.8을 최신으로 확인, docs-to-md-merge는 내용 비교 요청(2026-11-24)
- 민원답변: 프로젝트 지침 파일 00~06을 정본으로 등록. 00에 현행 §7이 없어 CHANGELOG에 문구 기록. 민원답변/ 6개는 내용 동일, 입력템플릿만 글자 깨짐. 기존 파일은 고치지 않음
- 안건 지침: 안건지침_v4.8_통합본 등록·커밋
- docs-to-md-merge: 플러그인판을 정본으로 등록. 사용자 스킬 이전 판은 고치지 않음

## [2026-11-24] schema | SOURCE_REGISTRY v1.68: 카탈로그 색인 대상 추가, 민원 지시문·docs-to-md-merge 정리 | Claude Opus 5.5
- 등급: ②(scan_dirs). 승인: 수정 전후 문안 제시 뒤 사용자 "3건 모두 반영"(2026-11-24)
- 변경: scan_dirs에 기본 3개 폴더와 _스킬_카탈로그.md 지정. 기존 항목 불변
- 민원: 00_프로젝트_지시문.md에 현행 §7 전제 추가
- docs-to-md-merge: 사용자 스킬 이전 판을 플러그인판으로 교체. 이전 판 백업 ~/.claude/backups/docs-to-md-merge_SKILL_20261029.md
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.67_20261124.yaml

## [2026-11-24] fix | 스킬 카탈로그 갱신 시 색인 자동 요청 | Claude Opus 5.5
- 승인: 사용자 "자동 요청 추가"(2026-11-24)
- 변경: Claude outputs/skill_catalog.py가 카탈로그 내용이 바뀔 때만 reindex.request를 만든다. reindex.failed가 있으면 요청하지 않고 알린다
- 검증: 임시 복사본에서 첫 생성·변경 없음·내용 변경·failed 상태·색인 폴더 없음 5가지 확인

## [2026-11-24] fix | skill_catalog.py --check 누락 수정, youtube-script-extractor 불일치 검출 | Claude Opus 5.5
- 수정: 양식이 없는 항목의 문제를 --check 종료 코드에 반영하지 못하던 오류 수정
- 검출: youtube-script-extractor 설치본이 2026-11-24 11:44에 갱신되어 등록본과 다름(설명문 수정, 경로 안내 추가). 정본은 사용자 확인 전이라 고치지 않음

## [2026-11-24] fix | youtube-script-extractor 새 설치본 정본 반영 | Claude Opus 5.5
- 승인: 사용자 "새 설치본 반영"(2026-11-24)
- 변경: 4 스킬, 프로젝트/유튜브스크립트/youtube-script-extractor/SKILL.md를 11:44 설치본으로 교체, CHANGELOG 기록
- 검증: 카탈로그 9개 항목 정상, --check 통과

## [2026-11-24] fix | 안건 초안 경로 안내를 사용자 선택 기준으로 수정 | Claude Opus 5.5
- 근거: 사용자 결정(2026-11-24). 짧은 영상·원할 때는 ① broadcast-content-draft, 긴 영상·대본 보유 등 원할 때는 ② '안건 작성' 프로젝트. 긴 영상·대본 보유인데 경로를 말하지 않으면 먼저 묻는다
- 변경: broadcast-content-draft SKILL.md(설치본·정본) 경로 안내, 긴 영상 안내 2곳. 노션 '작업 라우팅표' 0·1·3·4절과 변경 이력
- 미반영: claude.ai '안건 작성' 프로젝트 지침은 사용자가 직접 붙여 넣어야 함(라우팅표 4절 문구)

## [2026-11-24] fix | 안건 서술 규칙 기준 표기 v3.1 → v4.8 | Claude Opus 5.5
- 근거: 사용자 확인 "v4.8로 바뀐 게 맞아"(2026-11-24)
- 변경: broadcast-content-draft SKILL.md(설치본·정본) 경로 안내의 지침 표기, 노션 '작업 라우팅표' 1절·4절과 변경 이력

## [2026-11-25] schema | AGENTS v1.53: 4 스킬, 프로젝트에 도구 폴더 쓰기 허용, hwp-to-pdf 등록 | Claude Opus 5.5
- 등급: ②(권한 변경). 승인: 개정 방향·영향 제시 뒤 사용자 "제안대로 진행"(2026-11-25)
- 변경: AGENTS.md 2절 권한표 `4 스킬, 프로젝트/` 행(사용자 지시 시 도구 폴더 생성·수정 허용, 사용자 지침·프롬프트는 읽기만), 2절 쓰기 예외 문장·쓰기 경로 문장. CLAUDE.md 쓰기 권한 문장 정합
- 함께: .gitignore에 `HWP_PDF변환/SOURCE/`·`OUTPUT/` 제외 추가. 새 도구 `4 스킬, 프로젝트/HWP_PDF변환`(한글→PDF 일괄 변환, 스킬 hwp-to-pdf) 등록, 카탈로그 갱신
- 미처리: J:\검증_kordoc(10-29 kordoc 비교 시험 잔여물) 삭제와 옛 빈 폴더 J:\HWP_PDF변환 삭제는 Claude Code 안전장치로 막혀 사용자에게 맡김
- 백업: Claude outputs/schema_backup/AGENTS_v1.52_20261125.md, CLAUDE_v1.52_20261125.md

## [2026-11-25] ingest | 「방송심의 관련 업무처리 예규」 제정안(2026.11.25. 제52차 보고안건) | Claude Opus 5.5
- 승인: 검토 보고(①~⑧) 뒤 사용자 "반영해줘"(2026-11-25, ⑧ 1~7번 전체)
- 변환(6.7절): 3 source_raw/_검토대기/[보고안건] 방송심의 관련 업무처리 예규 제정(안)에 관한 사항.pdf → 1 documents_md/법령_md/방송_md/[보고안건] 방송심의 관련 업무처리 예규 제정(안)에 관한 사항.md. 도구 PyMuPDF 1.28.2 get_text(pdftotext는 글꼴 문제로 한글이 모두 빠져 쓰지 않음), 쪽 주석 p.1~p.10. 점검: 10쪽, 193행, 한글 2,919자, 깨진 글자 0, 조문 제1조~제12조 연속. 변환 오류(고치지 않음): 별지 p.5~10 본문의 띄어쓰기가 추출되지 않음. 한글 원본은 받지 못함
- 이동(2.2절, fix): 3 source_raw/_검토대기/[보고안건] 방송심의 관련 업무처리 예규 제정(안)에 관한 사항.pdf → 3 source_raw/법령 등_raw/방송_raw/ (같은 이름 없음). registry는 폴더 단위 law_broadcast에 포함되어 변경 없음. 보안등급 public(표지 "공개")
- 생성: 문서/안_「방송심의 관련 업무처리 예규」 제정안(문서 정보·경과, 2013 지침 대비 조별 변경표, 추가 확인 4건). 문서/_index.md 등재
- 갱신: 문서/130821_방송심의 업무처리지침(최종분) 1절(대체 예정, 2013 이후 미개정 〔추론〕), 조문/방송법 제100조 3.3절(제정안도 위원장 위임 유지, 〔확인 필요〕), 3.3.1절(재심 조항 변경), 4절 관련 문서, 7절 열린 항목
- 커밋 대상 파일: 0 wiki/문서/안_「방송심의 관련 업무처리 예규」 제정안.md, 0 wiki/문서/130821_방송심의 업무처리지침(최종분).md, 0 wiki/조문/방송법 제100조.md, 0 wiki/문서/_index.md(이 세션의 한 줄만. 같은 파일의 2026-11-23 미커밋 변경 2줄은 제외), 0 wiki/log.md

## [2026-11-26] ingest | 「협찬고지 등에 관한 규칙」 일부개정안 전문(행정예고 공고 제2026-252호) | Claude Opus 5.5
- 세션: 채팅(원격 기기 셸·내장 브라우저). 사용자 요청 "3 source_raw\_검토대기에 규정 새로 넣었어. 검토 후 반영해줘" → 검토 보고(①~⑧, 반영 목록 1~7) → 사용자 "반영해줘"(2026-11-26, 전체). 7번(행정예고 공고문 추가)은 방미통위 누리집 입법예고 게시판에 2026년 게시물이 없고 국민참여입법센터 상세 페이지가 404여서 찾던 중 사용자 지시 "공고문은 생략"으로 생략
- 자료 성격: 개정 후 전체 조문을 담은 개정안(규칙 번호·날짜 없음, 바뀐 곳은 원본에 파란 글씨·음영). 행정예고 공고 제2026-252호(의견 2026.9.16.~10.7., 국민참여입법센터 목록), 2026.11.25. 제52차 위원회 의결 보도(아이뉴스24). 이 파일이 행정예고 첨부본인지 의결 안건 첨부본인지는 확인 불가
- 변환(6.7절·6.7.1절, 반영 목록 1번): 3 source_raw/_검토대기/협찬고지 등에 관한 규칙 일부개정규칙안(전문).hwpx → 1 documents_md/법령_md/방송_md/협찬고지 등에 관한 규칙 일부개정규칙안(전문).md. 도구 npx kordoc@4.25.2(Node v22.23.5). 점검: 190행, 한글 음절 3,982자로 hwpx XML 직접 추출본과 같음, 제1조~제14조 연속, 새 부칙 2개 조와 종전 부칙 7개, 표·그림 없음(images 폴더 생기지 않음), 깨진 글자 없음. 변환 오류(고치지 않음): 제목 수준이 들쭉날쭉함(제2조·새 부칙 제1조 등 일부만 ### 제목)
- 이동(2.2절, 반영 목록 2번): 위 원본 → 3 source_raw/법령 등_raw/방송_raw/협찬고지 등에 관한 규칙 일부개정규칙안(전문).hwpx(같은 이름 없음 확인, 50,449B). _검토대기는 비었음. registry는 폴더 단위 law_broadcast에 포함되어 수정 없음
- 대조: 제56호 변환본과 공백·따옴표를 지우고 기계 대조. 실질 변경 6곳(제2조 제5호 바목·제13조 기관 명칭, 제7조 제1항 제2호 심의위원회 명칭, 제2조 제6호 '수개의'→'여러 개의', 제13조 근거를 「행정규제기본법」만 남기고 제14조(재검토기한, 훈령 근거, 2024.8.1. 기준) 신설, 새 부칙). 원본의 파란 글씨 위치와 일치. 협찬고지 기준(시간·횟수·자막 크기 등)은 변경 없음
- 생성(반영 목록 3번): 문서/안_「협찬고지 등에 관한 규칙」 일부개정안(2026. 9. 행정예고)(문서 정보·경과, 핵심 요지, 신구 대비표, 추가 확인 2건). 파일명은 검토 보고의 안(낫표 없음) 대신 선례 [[안_「방송평가에 관한 규칙」 일부개정안(2026. 9. 행정예고)]]에 맞춰 낫표를 넣음. 문서/_index.md 등재(updated 2026-11-26)
- 갱신(반영 목록 4번, 현행 문언·verified_at 유지, status draft 유지): 문서/협찬고지 등에 관한 규칙(방송통신위원회규칙)(제56호)(20210916) 1절, 조문/협찬고지규칙 제2조·제7조·제13조의 현행 원문 대조 문단 아래에 "개정 동향(2026-11-26)" 한 문단과 sources 1개(개정안 변환본) 추가, updated 2026-11-26
- 확인 항목 등록(반영 목록 5번): 분석/외부 확인 대기 '자료창고에 없는 원본·의결서'에 발령본 대조·조문 갱신·제14조 페이지 생성 1건 추가(30→31, 총 71개·52쪽). 법령 원문 항목은 원래 옮기지 않지만 발령본이 미공표라 원본 미입수 항목으로 분류. 새 페이지 5절은 `[→]` 줄로 바꿈
- 색인 요청(반영 목록 6번) 미완료: J:\MCP\ai-vault-mcp\data 폴더 접근 요청이 이 세션에서 거부되어 reindex.request를 만들지 못했고 reindex.failed 여부도 확인하지 못함. 다음 세션(Claude Code 등)이나 사용자가 요청 파일을 만들어야 함
- 임시 변환본(검토용)은 자료창고 밖 작업 폴더에만 둠
- 커밋 대상 파일: 0 wiki/문서/안_「협찬고지 등에 관한 규칙」 일부개정안(2026. 9. 행정예고).md, 0 wiki/문서/_index.md, 0 wiki/문서/협찬고지 등에 관한 규칙(방송통신위원회규칙)(제56호)(20210916).md, 0 wiki/조문/협찬고지규칙 제2조.md, 0 wiki/조문/협찬고지규칙 제7조.md, 0 wiki/조문/협찬고지규칙 제13조.md, 0 wiki/분석/외부 확인 대기.md, 0 wiki/log.md (1 documents_md·3 source_raw의 새 파일은 저장소 관리 대상이면 함께 add)
- 커밋 메시지 초안: ingest: 협찬고지 규칙 일부개정안(행정예고 제2026-252호) 원본·변환본·문서 페이지 추가, 제56호 문서·조문 3개에 개정 동향 연결

## [2026-11-26] schema | registry v1.69·AGENTS v1.54: 통계·회의록 폴더 이름 변경(제미나이·쳇지피팅 표기 제거) | Claude Opus 5.5
- 세션: 채팅(원격 기기 셸). 사용자 요청: 쳇지피팅용 병합_csv를 '클로드용 폴더_csv'로 바꾸고 하위 폴더 하나를 없앴으니 반영, 실제 제미나이용이 아닌 '제미나이 노트북용 분할_csv'도 혼동 방지를 위해 이름 변경, "검토/일괄 변경/반영해줘"
- 등급: ②(registry 기존 항목 path 변경). 승인: 이름 후보 질문에 사용자 선택(2026-11-26) "기준본_분할_csv", "투입·병합본_csv로 변경", "회의록도 함께 변경"
- 이름 변경(2.2절, 사용자 지시): 2 data_csv/통계_csv/방송/제미나이 노트북용 분할_csv → 기준본_분할_csv(27개 파일) / 클로드용 폴더_csv(사용자가 쳇지피팅용 병합_csv에서 바꾼 이름) → 투입·병합본_csv(5개). 회의록 1 documents_md/회의록_md/{방송소위_md·전체회의_md·선방위_md}/제미나이 노트북용 분할본_md → 기준본_분할_md(39·25·19개). 회의록 폴더 이름은 사용자가 따로 정하지 않아 통계와 같은 규칙으로 정함
- 사용자가 없앤 하위 폴더는 '총 병합'(방송심의_전체통합(120101-260622).csv가 투입·병합본_csv 바로 아래로 옮겨져 있음)으로 확인
- 참조 치환(치환 스크립트, log.md·log/ 이력 제외): 쳇지피팅용 병합_csv/총 병합/ 2곳, 쳇지피팅용 병합_csv 55곳, 제미나이 노트북용 분할_csv 521곳, 제미나이 노트북용 분할본_md 64곳. 파일 318개(위키 300쪽, SOURCE_REGISTRY.yaml, AGENTS_절차.md, AGENTS_통계기준.md, .claude/skills/stats-monthly-update/SKILL.md, Claude outputs 스크립트 14개)
- registry: version 1.69. stats·stats_merged·stats_merged_all·stats_election_recent·minutes_broadcast·minutes_plenary·minutes_election notes에 옛 이름과 변경일 기록. AGENTS.md 머리말 v1.54(본문 변경은 AGENTS_절차.md 1곳·AGENTS_통계기준.md 1곳의 경로 표기)
- 추가(같은 세션, 사용자 "함께 정리하고" 2026-11-26): 1 documents_md/회의록_md/광고소위_md/챗지피티용_md → 병합본_md(2026년 제1~21차 모음 1개 파일). registry minutes_ad_2026 path·notes(v1.69에 포함), 위키 분석/2026-10-05 건강기능식품 기능성 인정 범위를 넘는 표현 sources 1곳
- 함께 고침: wiki_lint.py·maintenance_check.py가 registry의 첫 번째 목록을 자료 목록으로 읽어, v1.68(2026-11-24)에서 scan_dirs가 sources 앞에 생긴 뒤 lint가 예외로 끝나던 문제. reg['sources']로 고름
- 검증: YAML 파싱·id 중복 없음, 새 path 17개 존재. py_compile 전체 통과. stats_articles.py --verify 모두 일치. update_stats_2026.py dry-run(투입·병합본_csv/△26.01-10.csv) 누락 0·추가 0·변경 0. election_articles.py 정상 실행. wiki_lint exit=0(broken_sources 0, broken_links 0, sources_bad 0, yaml_error 0). query_decisions 이름 변경 전후 동일(기본 범위 12,560행, 2026-07-01 이후 208행)
- 미처리: J:\MCP\ai-vault-mcp 폴더 접근이 이 세션에서 거부되어 reindex.request를 만들지 못했고, 색인기·MCP 서버 코드에 옛 폴더명이 하드코딩되어 있는지도 확인하지 못함. 재색인 전까지 search 결과의 path는 옛 이름으로 나올 수 있음
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.68_20261126.yaml, AGENTS_v1.53_20261126.md, AGENTS_절차_v1.53_20261126.md, AGENTS_통계기준_v1.53_20261126.md
- 커밋 대상 파일: SOURCE_REGISTRY.yaml, AGENTS.md, AGENTS_절차.md, AGENTS_통계기준.md, .claude/skills/stats-monthly-update/SKILL.md, Claude outputs/*.py(14개+wiki_lint·maintenance_check), 0 wiki/ 300쪽, 0 wiki/log.md, 백업 4개. 1 documents_md·2 data_csv는 .gitignore 대상
- 커밋 메시지 초안: schema: 통계·회의록 폴더명 변경(기준본_분할_csv·투입·병합본_csv·기준본_분할_md) 참조 일괄 치환, registry v1.69, lint의 registry 읽기 수정

## [2026-11-26] fix | 안_「방송심의 관련 업무처리 예규」 제정안: 신구조문대비표 대조 결과 보충 | Claude Opus 5.5
- 세션: 채팅(원격 기기 셸). 사용자가 대화에 '「방송심의 관련 업무처리 예규」 제정(안) 신구조문대비표'(hwp, 첨부 파일명 깨짐, 작성 주체·작성일 미확인)를 첨부하며 "신구조문 대비표를 추가로 찾았어" → 사용자 "추가 반영필요 내용 있는지에 대한 검토 요청" → 검토 보고(협찬고지 규칙이 아니라 예규 제정안 대비표임을 알림, 반영 후보 1~4) → 사용자 "3,4번만 해줘"(2026-11-26). 원본·변환본 추가(1·2번)는 하지 않음
- 대조: 대화 첨부 파일을 자료창고 밖에서 kordoc@4.25.2로 변환(34행, 표 1개)해 위 페이지 3절 변경표와 조별 대조. 실질 변경은 모두 일치. 대비표에만 있는 것은 제3조 제3항 "위원회 위원장"→"위원장" 자구 정비. 대비표에 빠진 것은 제8조 제1항 번호 추가(지침 변환본 137행, 예규안 변환본 158행)와 제9조 제1항(예규안 160행)
- 갱신: 문서/안_「방송심의 관련 업무처리 예규」 제정안 3절 제3조 행 보충, 표 아래 대조 결과 한 문단 추가, updated 2026-11-26. status draft 유지
- 승인 문안과 다른 점: 반영 목록 3번은 "sources에 대비표 추가"였으나, 대비표가 자료창고에 없어 AGENTS_절차.md 4.1절의 세 가지 형식(로컬 경로·script·web)에 맞지 않으므로 sources에는 넣지 않고 본문 대조 문단에 대화 첨부 자료임을 밝힘
- 색인 요청: 앞 항목과 같이 J:\MCP\ai-vault-mcp\data 접근이 없어 reindex.request를 만들지 못함
- 커밋 대상 파일: 0 wiki/문서/안_「방송심의 관련 업무처리 예규」 제정안.md, 0 wiki/log.md
- 커밋 메시지 초안: fix: 업무처리 예규 제정안 문서에 신구조문대비표 대조 결과 보충(제3조 제3항 자구 정비)

## [2026-11-26] schema | SOURCE_REGISTRY.yaml v1.70: 삭제된 백업_보정 전_csv의 stats_root_dup 항목 삭제 | Claude Opus 5.5
- 세션: 채팅(원격 기기 셸). 사용자 질문 "백업_보정 전_csv 이 폴더 사용하는 곳 없으면 지워도 될까?" → 사용처·중복 확인 보고 → 사용자가 직접 폴더 삭제 후 "함께 고칠 곳 등 처리해줘"(2026-11-26)
- 확인(삭제 전): 스크립트·AGENTS·스킬 참조 없음, registry stats_root_dup(canonical false, searchable false)만 등록. 파일 `2012-2017 방송심의 통계.csv`와 기준본 12-17_part01~09를 대조해 의결번호 있는 6,134행이 같음(31행은 줄바꿈 표기 `\r\n`↔`_x000D_` 차이만). 원본 xlsx는 3 source_raw/통계_raw/에 있음
- 등급: ②(id 삭제). 승인: 위 보고 뒤 사용자 "처리해줘"(2026-11-26)
- 변경: stats_root_dup 항목 삭제(id 88개, 중복 없음). 위키 분석/2026-09-22 해설집 사례와 통계 활용 원칙 144행에 삭제 사실 덧붙임
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.69_20261126.yaml
- 커밋 대상 파일: SOURCE_REGISTRY.yaml, 0 wiki/분석/2026-09-22 해설집 사례와 통계 활용 원칙.md, 0 wiki/log.md, 위 백업 1개
- 커밋 메시지 초안: schema: 삭제된 백업_보정 전_csv 중복본의 registry 항목(stats_root_dup) 삭제, registry v1.70

## [2026-11-26] fix | 폴더 이름 변경 후속: MCP 코드 점검·재색인·정기 점검·밀린 커밋 | Claude Opus 5.5
- 세션: Claude Code(PC 셸). 채팅 세션 인계 메모(registry v1.69 폴더 이름 변경 후속 작업 1~4)
- MCP 점검: J:\MCP\ai-vault-mcp 아래 *.py·*.bat·README에서 "제미나이"·"쳇지피팅"·"클로드용 폴더"·"총 병합"·"챗지피티용" 0건. 색인기(build_index.py Registry)·MCP 서버·decision_query는 경로를 SOURCE_REGISTRY.yaml의 sources에서 읽고 폴더명을 코드에 적지 않음. 옛 이름은 생성 보고서 data/md_quality_report.md(2026-09-21 작성)에만 남음. 코드 수정 없음
- 재색인: reindex.failed 없음 확인 뒤 reindex.request 생성 → 2026-11-26 15:38 exit=0(추가 105·갱신 303·삭제 103·실패 0, 세대 114). DB 경로에 옛 이름 0건. 2026_잠정.csv는 기준본_분할_csv(stats_2026_recent), 회의록 기준본_분할_md 83개(방송소위 39·전체회의 25·선방위 19), 광고소위 병합본_md 1개. search 결과 path도 새 이름. query_decisions 기본 범위 12,560행·2026-07-01 이후 208행, 검증값 모두 일치
- 정기 점검: maintenance_check.py 실행 exit=0, lint 종료 0(깨진 출처 0·깨진 링크 0·머리말 오류 0), 경고 없음. 결과 J:\MCP\ai-vault-mcp\data\maintenance\2026-11-26_요약.md
- 커밋(방식A): 미커밋 log 항목을 나눠 커밋. ① 2026-11-22~23 원노트 4개 항목(같은 페이지를 함께 고쳐 한 커밋) ② 2026-11-23 세칙·지침 2건 ③ 2026-11-26 협찬고지 개정안 ingest ④ 2026-11-26 폴더 이름 변경 schema와 이 항목. ①~③은 폴더명 치환을 되돌린 내용으로 넣고 치환은 ④에 모음(협찬고지규칙 제7조·문서/_index.md는 항목별 중간본)
- 같은 시각 다른 채팅 세션이 남긴 2026-11-26 항목 2개(예규 제정안 신구조문대비표 보충, registry v1.70)도 그 항목의 커밋 대상 파일대로 따로 커밋. registry는 ④에 v1.69 백업본(SOURCE_REGISTRY_v1.69_20261126.yaml)을 넣고 v1.70은 그 항목 커밋에 넣음
- 커밋하지 않음(해당 log 항목 없음): 4 스킬, 프로젝트/ 아래 broadcast-review-ppt·합평회 CHANGELOG·_스킬_카탈로그.md 변경과 새 폴더, 0 wiki/Untitled.md, @clippings 새 파일. J:\MCP\ai-vault-mcp의 build_index.py v1.17(2026-11-24 수정, PARSER_VERSION 2.2) 미커밋 변경도 log 항목이 없어 그대로 둠
- 별건(처리하지 않음): 광고소위 △2026년 회의록 모음_01-21.md가 연도별 광고소위 회의록 md파일 원본_md(minutes_ad)와 병합본_md(minutes_ad_2026)에 같은 내용(sha1 동일)으로 있어 두 번 색인됨

## [2026-11-26] schema | SOURCE_REGISTRY.yaml v1.71: 광고소위 △2026 회의록 모음 중복본(minutes_ad_2026) 삭제 | Claude Opus 5.5
- 근거: 사용자 요청 "메인으로 쓰는 것 제외하고 중복본은 지워줘(중복으로 둘 필요가 없다면)"(2026-11-26). 등급 ②. 승인: 정리안 ①~④ 제시 뒤 사용자 선택 "휴지통으로 보내고 진행"(2026-11-26)
- 판단: 메인은 연도별 광고소위 회의록 md파일 원본_md(minutes_ad, 전 연도, 2026 제22차 이후도 이 폴더에 추가). 병합본_md 사본은 sha1 동일. link_ad_ranges.py(ad_range_links.csv)는 메인 폴더만 읽어 영향 없음. 원본은 3 source_raw/회의록_raw/광고소위/
- 삭제(휴지통, 복구 가능): 1 documents_md/회의록_md/광고소위_md/병합본_md/△2026년 광고소위 회의록 모음_01-21.md, 빈 병합본_md 폴더
- registry: minutes_ad_2026 항목 삭제(id 87개, 중복 없음), minutes_ad notes에 기준본·삭제 사실 기록, version 1.71
- 위키: 분석/2026-10-05 건강기능식품 기능성 인정 범위를 넘는 표현 sources 1곳을 메인 경로로 변경
- 검증: wiki_lint exit=0(깨진 출처·링크·머리말 0), 재색인 16:05 exit=0, 색인에 이 파일은 minutes_ad 1건만, minutes_ad_2026 0건
- 처리하지 않음(참고): 같은 폴더의 2013·2014년 파일이 공백·밑줄 이름 두 벌로 있고, 2021~2023년은 연도 통합 파일과 차수별 파일이 함께 있음(registry notes에 기존 기록)
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.70_20261126.yaml

## [2026-11-26] schema | SOURCE_REGISTRY.yaml v1.72: 광고소위 연도별 폴더 중복본 26개 삭제(2013·2014 사본, 2021~2023 차수별 파일) | Claude Opus 5.5
- 근거: 사용자 요청 "2013·2014년, 2021~2023년 중복도 확인해줘" → 확인 보고 → 사용자 "휴지통으로 정리"(2026-11-26). 등급 ②
- 확인: 2013·2014년 밑줄 이름 사본은 1행 제목(공백↔밑줄)만 다르고 본문 같음. 2021·2022년 연도 통합 파일과 차수별 파일은 줄(공백 제거, 15자 이상) 겹침 양방향 100%. 2023년은 통합 파일 줄의 99.0%가 차수별 파일에 있고, 차수별에만 있는 81줄은 깨진 글자, 통합본에만 있는 35줄은 같은 문장의 제목 변환 차이. 2023 차수별 중 6개(1-2·3-4·10-13·14-15·16-17·18-20차)는 표지만 있는 빈 변환본, _14-44차는 다른 차수별 파일과도 겹침
- 삭제(휴지통, 복구 가능): 1 documents_md/회의록_md/광고소위_md/연도별 광고소위 회의록 md파일 원본_md/의 2013년_·2014년_ 밑줄 이름 2개, 2021년 차수별 5개(-1.1·-1.2·-2.11·-2.12·-2.2), 2022년 6개(-1·-2.1·-2.211·-2.212·-2.221·-2.222), 2023년 13개(_1-2차~_40-44차). 남긴 파일: 2013·2014 공백 이름 파일, 2021·2022·2023년 광고소위 회의록.md
- registry: minutes_ad notes의 "중복 가능성" 문구를 삭제 사실로 바꿈, version 1.72(id 87개 그대로)
- 위키: sources 7쪽을 연도 통합 파일로 바꿈(조문/상품판매방송규정 제5·19·20·21·34·47조, 분석/2026-10-05 건강기능식품 기능성 인정 범위를 넘는 표현)
- 범위 연결표: link_ad_ranges.py 다시 실행 → J:\MCP\ai-vault-mcp\data\ad_range_links.csv 425행 → 263행. 삭제 전 실행 결과가 기존 표와 같음을 먼저 확인했고, 남긴 파일의 행은 그대로이며 고유 범위 175개(confirmed 121·none 54)와 사용자 결정 68개 범위 반영은 변화 없음
- 검증: wiki_lint exit=0(깨진 출처·링크·머리말 0), 재색인 exit=0(삭제 26·갱신 7·실패 0), 색인에 2013·2014·2021~2023년은 연도당 1개 파일만 남음
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.71_20261126.yaml. 옛 연결표는 세션 임시 폴더에만 둠

## [2026-11-27] schema | AGENTS.md v1.55: 절차 3.2절에 기관 명칭 한 줄 추가, 그릴 스킬 신설 | Claude Opus 5.5
- 근거: 매트 포콕 AI 코딩 워크플로 검토(2026-11-27) 인계메모의 작업 1~3. 작업 1 검토 보고(파일 수정 없음) 뒤 사용자가 작업 4 축소("Yes, shrink it")와 작업 2·3 초안("Approve both")을 승인(2026-11-27). 등급 ②
- AGENTS_절차.md 3.2절 표 아래: "기관 명칭(v1.55)" 한 줄(현행은 방미심위·방미통위, 출범 전 사안·당시 규칙 제호·인용문은 당시 명칭). 폴더 옛 이름 4개는 현재 0건이라 문서에 넣지 않고 이후 검사 스크립트로 잡기로 함. 출범일은 확인하지 못해 문안에 넣지 않음
- AGENTS.md: 개정일·판 번호만 갱신(v1.54 → v1.55)
- 스킬: 4 스킬, 프로젝트/grill/SKILL.md·CHANGELOG.md 신설, 설치본 C:\Users\user\.claude\skills\grill\SKILL.md(정본과 같음). skill_catalog.py 실행 결과 grill 정상(exit 1은 기존 broadcast-review-ppt 불일치 때문)
- 검토 결과 요지: 기존 wiki_lint.py·maintenance_check.py가 메모의 기본 후보 대부분을 이미 점검함. 빠진 것은 registry 전체 검증, 기준본 CSV 지문, 집계 검증값 회귀 테스트(작업 4에서 기존 스크립트 보강으로 진행 예정)
- 백업: Claude outputs/schema_backup/AGENTS_v1.54_20261127.md, AGENTS_절차_v1.54_20261127.md

## [2026-11-27] setup | 자료 점검 스크립트 vault_check.py 신설, wiki_lint v1.8·maintenance_check v1.3 | Claude Opus 5.5
- 근거: 인계메모 작업 4. grill 스킬로 요구사항 질문 → 사용자 "Use the defaults" → 합의 요약 승인 "Approve, start"(2026-11-27)
- 신설 Claude outputs/vault_check.py v1.0(읽기 전용): 레지스트리 검증, 기준본 CSV 지문(49개 파일, 기준값 J:\MCP\ai-vault-mcp\data\maintenance\csv_baseline.json, 2026-11-27 13:25 생성), 검증값 스크립트 6개 실행, 옛 폴더명 4개 검색
- 수정: wiki_lint.py v1.8(fm_missing·fm_bad_value·old_article_alias_links 출력 추가, 종료 코드 조건 그대로), maintenance_check.py v1.3(vault_check 호출·요약 추가), sangpan_articles.py·grade_articles.py v1.1(--verify 불일치 때 종료 코드 1, 집계 로직 그대로), README.md
- 검증: vault_check 전체 실행 exit=0(레지스트리 위반 0, CSV 변동 0/49, 검증 스크립트 6/6 일치, 옛 폴더명 0, 52초). 임시 폴더의 가짜 기준값·옛 이름 파일로 바뀜·새 파일·사라짐·옛 이름 검출 확인. maintenance_check exit=0(54초). wiki_lint exit=0, 새 항목은 fm_missing 1쪽(Untitled.md, stray와 같음) 외 0
- 처리하지 않음: 선방위 election_articles.py 검증 추가, AGENTS_절차.md 6.8절 A 행의 점검 목록 갱신(제안 예정, 승인 후 반영)

## [2026-11-27] schema | AGENTS.md v1.56: 기계 점검 규칙을 스크립트 참조로 줄임(절차 2.1 4단계, 6.6, 6.8 A행) | Claude Opus 5.5
- 근거: 작업 4 완료 보고의 문서 줄이기 제안 3건에 사용자 "Apply all 3"(2026-11-27). 등급 ②
- 2.1 반영 4단계: YAML 파싱·id 중복·path 존재 → vault_check.py --skip-verify로 레지스트리 위반 0 확인
- 6.6: 기계 점검 4개 항목(verified_at 없는 "현행 조문", sources 경로·중복본, 고립·끊긴 링크·_index 누락과 broken_links_log 설명)을 "wiki_lint.py가 한다" 한 줄로. 종료 코드 규정(v1.40)은 wiki_lint.py 첫머리, log 링크를 당시 이름으로 두는 규칙은 10절에 그대로 있음
- 6.8 A행 '하는 일': 점검 목록을 maintenance_check.py 첫머리 참조로(vault_check 추가로 목록이 실제와 어긋나던 문제 해소). 일정·실행 수단·쓰기 범위는 그대로
- 백업: Claude outputs/schema_backup/AGENTS_v1.55_20261127.md, AGENTS_절차_v1.55_20261127.md

## [2026-11-27] schema | CLAUDE.md: 일괄 작업 전 커밋 규칙 추가 | Claude Opus 5.5
- 근거: 인계메모 작업 5. 문안 제시 뒤 사용자 "Approve, add it"(2026-11-27). 등급 ②
- 내용: "git 커밋(방식A)" 항목 바로 아래에 한 줄. 링크 일괄 치환·파일 일괄 이동·잠정본 덮어쓰기·폴더 이름 변경 직전에 git 커밋을 하나 만든다(방식A와 같은 대상·add 범위·메시지 규칙). 코워크는 작업 전 Claude Code 커밋을 권한다
- 판 번호: CLAUDE.md에는 판 번호 칸이 없어 AGENTS.md(v1.56)는 그대로 둠
- 백업: Claude outputs/schema_backup/CLAUDE_v1.56_20261127.md

## [2026-11-27] setup | 선방위 election_articles.py --verify 추가, vault_check v1.1 | Claude Opus 5.5
- 근거: 사용자 "선방위 검증 추가해줘" → grill로 확인한 사실·질문 2개 제시 → 사용자 "Use the defaults"(2026-11-27)
- election_articles.py v1.1: --verify(검증값 8개: 02-25 1,467행, 2026 원 행 56·고유 51, 제5조 232, 제18조 193, 제10조 157, 제17조(여론조사의 보도) 150, 제17조(출처명시) 4. AGENTS_통계기준.md·스크립트 머리말의 기존 값 그대로), 불일치면 종료 코드 1. 집계 로직 그대로(옵션 없는 기본 출력이 이전 판과 바이트 단위로 같음을 확인)
- vault_check.py v1.1: 검증 목록에 election_articles 추가(7개). 전체 실행 exit=0, 7개 모두 통과
- README.md 설명 갱신. 주의: 선방위 투입본을 새 파일로 바꾸면 스크립트의 RECENT 경로와 2026년 검증값을 함께 고친다

## [2026-11-27] fix | broadcast-review-ppt 2026-11-25판 커밋, skill_catalog.py 오경고 수정 | Claude Opus 5.5
- 근거: 사용자 "Do both"(2026-11-27. (가) 미커밋 11-25 변경 커밋, (나) 카탈로그 오경고 수정)
- (가) 다른 세션에서 고치고 log 항목 없이 남아 있던 broadcast-review-ppt 2026-11-25판(쪽 번호 자동 삽입, 제목 폭 798pt, CHANGELOG 기재)의 CHANGELOG.md·SKILL.md·자체심의PPT_도구/build_deck.py·extract_report.py를 커밋. 내용은 고치지 않음. _to_delete/·_백업_2026-11-19판/은 넣지 않음
- (나) 원인: 카탈로그가 SKILL.md 부록 코드를 폴더에서 처음 찾은 같은 이름의 파일과 비교했는데, 그것이 _백업_2026-11-19판의 옛 스크립트였음(처음 보고한 '줄 끝 공백 차이'는 잘못된 진단). 수정: '_'로 시작하는 폴더(_백업_…, _to_delete) 안의 사본은 비교 대상 뒤로 보내고, 별도 스킬·양식으로도 세지 않음
- 결과: skill_catalog.py --check exit=0. broadcast-review-ppt 부록 스크립트 2/2 일치·정상, 백업 폴더 행 사라짐, 양식은 템플릿 1개만(양식_구조.md 재생성, _to_delete 시험 pptx 2개 제외)
- 커밋하지 않음: 합평회 자료 작성/CHANGELOG.md(다른 작업, log 항목 없음), 유튜브스크립트 output 등 사용자 파일

## [2026-11-27] setup | 스킬·도구 보관 폴더 4 스킬, 프로젝트/_보관 신설, vault_check v1.2 | Claude Opus 5.5
- 근거: 사용자 "백업이나 삭제 예정 파일을 둘 적절한 곳을 만들어줘"(2026-11-27)
- 신설: 4 스킬, 프로젝트/_보관/README.md, 하위 폴더 백업/(이전판, {폴더명}_{날짜}판/)·삭제예정/({날짜} {설명}/, 사용자가 확인 후 지움). 빈 하위 폴더는 git에 기록되지 않음
- vault_check.py v1.2: 옛 폴더명 검색에서 '_'로 시작하는 폴더 제외(시험 파일로 확인 후 삭제). skill_catalog.py는 이미 '_' 폴더를 제외함(--check exit=0)
- 옮기지 않음: broadcast-review-ppt/_백업_2026-11-19판·_to_delete(CHANGELOG가 옛 위치를 가리킴. 사용자 확인 후 이동)

## [2026-11-27] fix | broadcast-review-ppt 이전판·시험 결과물을 _보관으로 이동 | Claude Opus 5.5
- 근거: 사용자 "Yes, move them"(2026-11-27, 두 폴더를 _보관으로 옮기는 제안에 대한 답)
- 이동(파일 수 대조 4/4, 9/9, 내용 변경 없음): 4 스킬, 프로젝트/broadcast-review-ppt/_백업_2026-11-19판/ → 4 스킬, 프로젝트/_보관/백업/broadcast-review-ppt_2026-11-19판/, broadcast-review-ppt/_to_delete/ → _보관/삭제예정/2026-11-25 broadcast-review-ppt 쪽번호 시험/
- broadcast-review-ppt/CHANGELOG.md 2026-11-25 항목의 이전판 위치를 새 경로로 고침. skill_catalog.py 재실행 --check exit=0
- 커밋: 백업(텍스트 4개, 80KB)은 커밋, 삭제예정(pptx·png 6.7MB)은 커밋하지 않음(사용자가 확인 후 지울 예정). 그대로 둔 것: broadcast-review-ppt/자체심의PPT_테스트결과_1.pptx(옮기라는 대상에 없음)

## [2026-11-27] setup | 삭제예정 폴더 커밋 제외·주간 알림, maintenance_check v1.4 | Claude Opus 5.5
- 근거: 사용자 "큰 파일은 커밋하지 말라는 식으로 니가 안내를 띄워 주는 걸로 바꿔줘. 내가 확인하고 처리하기는 어려울 것 같아"(2026-11-27)
- .gitignore: 4 스킬, 프로젝트/_보관/삭제예정/ 추가(사용자 지시로 고침). 넣은 파일은 커밋되지 않음(check-ignore 확인)
- maintenance_check.py v1.4: 주간 요약에 삭제예정 항목 수·크기·가장 오래된 일수(14일 이상 강조, "삭제예정 비워줘" 안내)와 git 미추적·미무시 5MB 이상 파일("커밋하지 않을 큰 파일") 줄 추가. 지우거나 옮기지 않음. 실행 exit=0(삭제예정 1개 6.7MB 2일, 큰 파일 0). 6MB 시험 파일로 감지·삭제예정 제외를 확인한 뒤 시험 파일 삭제
- _보관/README.md, Claude outputs/README.md 설명 갱신

## [2026-11-27] schema | AGENTS.md v1.57: 기관 명칭 줄에 방미심위 설립일 보충, 빈 파일·시험 결과 삭제예정으로 이동, 합평회 CHANGELOG 커밋 | Claude Opus 5.5
- 근거: 사용자 "1·3번은 삭제예정으로 옮기고 2번은 커밋해줘", "방미심위 설립일: 2025년 10월 1일 / 제1기 위원회 9인 구성 완료 및 첫 전체회의: 2026년 3월 12일"(2026-11-27). 스키마는 등급 ②(사용자가 날짜를 주며 반영을 지시)
- AGENTS_절차.md 3.2절 기관 명칭 줄: 설립일 2025. 10. 1.과 제1기 첫 전체회의 2026. 3. 12.을 적고, "출범 전"을 "설립(2025. 10. 1.) 전"으로 바꿈. 날짜는 사용자 제공이며 공식 원문과 대조하지 않음. AGENTS.md 판 번호 v1.57
- 이동(2.2절, 내용 변경 없음): 0 wiki/Untitled.md(빈 머리말만 있는 70바이트 파일, 링크 없음, git 미추적)와 4 스킬, 프로젝트/broadcast-review-ppt/자체심의PPT_테스트결과_1.pptx(1.5MB, git 추적 해제) → 4 스킬, 프로젝트/_보관/삭제예정/2026-11-27 빈 위키 파일·PPT 시험 결과/
- 커밋: 합평회 자료 작성/CHANGELOG.md(2026-11-24 Project 지침 v4.4·v4.5 백업 기록, 다른 세션 작업을 내용 그대로). 그 기록이 가리키는 Project 백업/ 폴더는 커밋하지 않음
- 검증: wiki_lint exit=0(stray 0, 머리말 누락 0), vault_check exit=0, skill_catalog --check exit=0
- 백업: Claude outputs/schema_backup/AGENTS_v1.56_20261127.md, AGENTS_절차_v1.56_20261127.md

## [2026-11-27] ingest | 분쟁조정 절차 등에 관한 규칙(규칙 제16호) 변환·원본 이동·위키 반영, 수신함 메모(출장 이동시간) 반영 | Claude Opus 5.5
- 근거: 사용자 "검토 후 반영해줘"(2026-11-27) 뒤 검토 보고의 반영 목록에 대해 "1~7·9번 반영"(8번 단협 제60조 인용은 제외)
- 변환(6.7절·6.7.1절, 목록 1): 3 source_raw/_검토대기/분쟁조정 절차 등에 관한 규칙(규칙 제16호, 2026. 11. 27. 시행).hwp → 1 documents_md/법령_md/일반_md/ 같은 이름 .md. 도구 kordoc 4.25.2(한글 직접 변환, 그림 없음, 쪽 주석 없음). 점검: U+FFFD 0, 조문 제1조~제32조 연속, 부칙 1개, 별지 서식 9종 표 변환. 일부 조문이 ### 제목 줄로 변환된 오류는 고치지 않음
- 이동(2.2절, 목록 2): 같은 파일을 3 source_raw/법령 등_raw/일반_raw/로 이동(내용 변경 없음, 같은 이름 파일 없음 확인). registry는 폴더 단위 항목 law_general에 해당해 변경 없음
- 생성(목록 3·5): [[분쟁조정 절차 등에 관한 규칙(규칙 제16호, 2026. 11. 27. 시행)]](종전 제148호와 주요 조문 대조), [[출장 이동시간과 근로시간]]
- 갱신(목록 4): [[정보통신망법 제44조의20]](3.2절 신설, 7절 1건 해소), [[정보통신망법 제44조의6]](3절 현행 청구 절차, 7절 1건 해소), [[정보통신망법 제44조의18]](3.2절, 7절 1건 부분 해소), [[정보통신망법 제44조의12]](3절 분쟁조정 절차). 조건부 대상 가운데 실질 영향이 있어 갱신: [[정보통신망법 제44조의19]](재조정 사유), [[정보통신망법 제44조의21]](사실조사·조정기일, 7절 1건 해소), [[정보통신망법 제44조의22]](3.2절 신설, 7절 1건 해소), [[정보통신망법 제44조의23]](거부·중지·각하·기각, 7절 1건 부분 해소)
- 갱신(목록 7): [[안_「방송미디어통신심의위원회 사무처 취업세칙」 제정안]], [[방송미디어통신심의위원회 여비세칙(세칙 제3호, 2026. 10. 19. 시행)]] 관련 링크. 문서/_index·쟁점/_index 등재
- 수신함: 0 wiki/@Inbox/출장 이동시간·근로시간·공무원 및 공직유관단체 적용기준 정리.md status 대기 → 완료(본문 수정 없음, 보안등급 public)
- 근거 대조(목록 5): 근로기준법 제50·56·58조(2026.10.8. 시행본), 고용노동부 근기 68207-1909·68207-2650·68207-2955, 근로기준과-5441, 대법원 2014다74254를 법령 MCP로 원문 확인. 메모의 "근로기준과-4182, 2004.8.12."는 같은 내용의 해석이 근로기준과-5441, 2004.8.7.로 등록되어 있어 쟁점 페이지 4절에 병기. 수원지법 2016가단505758과 인사혁신처 기준은 미확인(메모에 근거로 표시). 메모의 지역별 도착 예상 시각은 옮기지 않음
- 하지 않은 것: [[방송통신심의위원회 규정집(2024)]] 4절 후속 규칙 연결 줄(반영 목록에 없음), 「분쟁조정부 구성 및 운영에 관한 규칙」(규칙 제13호) 문서 페이지와 대조, 「분석/2026-11-13 인용 법령·시행령 현행 대조 점검」(당시 기록이라 고치지 않음)
- 검색 DB: reindex.request 생성

## [2026-11-27] fix | 규정집(2024) 문서 페이지에 후속 분쟁조정 절차 규칙 연결 | Claude Opus 5.5
- 근거: 사용자 "네, 추가해줘"(2026-11-27, 규정집 페이지에 후속 규칙 연결 줄을 추가할지 물은 데 대한 답)
- 갱신: [[방송통신심의위원회 규정집(2024)]] 4절에 "후속 제정 규칙 연결(2026-11-27)" 줄 추가(제148호 → [[분쟁조정 절차 등에 관한 규칙(규칙 제16호, 2026. 11. 27. 시행)]], 구성·운영 규칙 제13호는 미대조로 표시)
- 검색 DB: reindex.request 생성

## [2026-11-27] query | 출장 이동시간과 근로시간: 근무 뒤 장거리 이동 적용 예 반영 | Claude Opus 5.5
- 근거: 사용자 "이 답변까지 추가해서 정리해줘"(2026-11-27, 같은 대화의 여비세칙·출장 이동시간 질의 답변을 쟁점 페이지에 반영 요청)
- 갱신: [[출장 이동시간과 근로시간]] 2.1절(근로기준과-5441의 적용 범위, 업무 기인성은 근로시간 판단 기준이 아니라는 점), 2.2절(1909 질의 구조, 1909와 2650·2955의 관계, 제58조 적용 범위), 2.6절 신설(대구→서울 다음 날 09시 회의: 여비세칙 제4·6조와 별표 1, 근무시간 중 출발과 출장명령, 18시 이후 이동의 구간별 판단), 6절 확인 항목 2개 추가, sources에 04_여비세칙.md 추가. 쟁점/_index 한 줄 요약 갱신
- 근거 대조: 고용노동부 근기 68207-1909·68207-2650·68207-2955, 근로기준과-5441을 법령 MCP(search_decisions·get_decision_text, domain moel)로 원문 확인. 국가법령정보센터 웹 화면과의 동일성은 따로 확인하지 않음. 여비세칙은 변환본(04_여비세칙.md) 확인, 원본 PDF는 다시 대조하지 않음
- 바로잡음: 같은 대화의 앞선 답변에서 근로기준과-5441(출장지 숙소 이동)의 자유 이용 기준을 대구→서울 장거리 이동에 적용한 것을 2.1절에서 바로잡아 적음
- 검증: wiki_lint exit=0(broken_links 0)
- 검색 DB: reindex.request 만들지 못함(J:\MCP\ai-vault-mcp\data 폴더 접근 거부). 사용자가 직접 만들거나 다음 세션에서 요청 필요
- 커밋 대상 파일(코워크 방식, 커밋하지 않음): 0 wiki/쟁점/출장 이동시간과 근로시간.md, 0 wiki/쟁점/_index.md, 0 wiki/log.md
- 커밋 메시지 초안: "wiki: 출장 이동시간과 근로시간 쟁점에 장거리 이동 적용 예·행정해석 관계 반영" + Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

## [2026-11-27] review | 출장 이동시간과 근로시간 reviewed 전환, 앞 항목 색인·커밋 후속 | Claude Opus 5.5
- 근거: 사용자 "페이지는 reviewed로 변경"(2026-11-27, 내용을 확인한 뒤 Claude Code에서 지시)
- 갱신: [[출장 이동시간과 근로시간]] 머리말 status draft → reviewed, reviewed_at 2026-11-27. 본문 변경 없음
- 앞 query 항목 후속: reindex.request를 Claude Code에서 생성(16:15), 커밋 대상 3개 파일 커밋(abd627a)
- 검색 DB: reindex.request 생성

## [2026-11-29] schema | CLAUDE.md 노션 범위 제한 검색 규칙 추가 | Claude Opus 5.5
- 등급: ②(규칙 추가). 승인: 사용자 "둘 다 반영"(2026-11-29, 메모리와 CLAUDE.md에 노션 범위 제한 검색 방안을 반영할지 물은 데 대한 답)
- 변경: "Claude에 추가로 적용되는 사항" 끝에 '노션 범위 제한 검색' 항목 추가. 업무 질문 시 자료창고 다음에 노션 「심의기준,해석,사례 등」·「자료(업무,개인)」 아래만 검색(개인자료(지식,정보,단어,경제,신앙) 제외), 2차 자료 표시, notion_notes 사본(9-23)과 겹치면 노션 최신본, 큰 페이지 전체 fetch 금지 등 효율 조건, 위키 자동 반영 없음
- 같은 규칙을 Claude Code 전역 메모리(notion-scoped-search)에도 저장
- 백업: Claude outputs/schema_backup/CLAUDE_v1.57_20261129.md
- 검증: vault_check.py --skip-verify 위반 0

## [2026-11-30] schema | SOURCE_REGISTRY v1.73: 2 data_csv/기타 자료 폴더 신설, 재심 자료 3건 등록 | Claude Opus 5.5
- 등급: ①(새 id 추가). 근거: 사용자 "이런 기타 자료 넣을 수 있는 폴더 하나 만들어줘"(2026-11-30). 폴더는 Claude가 만들고 파일 3개는 사용자가 직접 넣음("직접 넣을게"). 넣은 파일이 앞서 검토한 파일과 같음을 SHA-256 앞 16자리로 확인
- 추가 id(파일 단위): retrial_status(01 방송심의 재심 현황.xlsx), retrial_kcc_decisions(방송심의_재심_의결현황.xlsx), retrial_comparison(재심_전체취합_비교결과.xlsx). classification: public은 사용자 기본값(public)에 따름, classification_confirmed·remote_allowed는 설정하지 않음, xlsx는 색인 대상이 아니어서 searchable: false
- 확인한 점: 통계 시트의 인용 19건에 각하 2건·취하 1건 포함(이를 빼면 16건: 인용 10, 제재 변경 6). 재심 의결일이 두 칸에서 다른 건은 순번 23(2013.10.11./10.1.)과 순번 114(2026.5.17./5.11.)이며 어느 쪽이 맞는지는 미확인. 순번 20·21은 취합본 '각하', 방통위 회의록(39383~39389행) '기각'이며 심의위원회 회의록과는 미대조
- 하지 않은 것(사용자 승인 전): 검색용 CSV 추가, 문서 페이지 작성, [[방송법 제100조]] 3.3.1절 보완, csv_baseline.json 갱신
- 검증: vault_check.py --skip-verify 레지스트리 위반 0, exit=1(새 파일 3개가 CSV 기준값에 없음. 기존 파일의 변경은 없음)
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.72_20261130.yaml

## [2026-11-30] schema | SOURCE_REGISTRY v1.74: 재심 자료 3건의 출처·점검 방침 주석 추가 | Claude Opus 5.5
- 등급: ②(사용자가 직접 알린 내용과 방침을 기재). 근거: 사용자 "이 자료들 방통위 회의록 바탕으로 가공한 자료야. 검증까지 할 필요는 없고, 나중에 관련 질문하면 답해줘. 필요하면 그 때 점검"(2026-11-30)
- 변경: 기타 자료 구역에 주석 2줄 추가(minutes_kcc를 바탕으로 가공, 필요할 때 점검). 등록 항목의 필드는 바꾸지 않음
- 앞 항목에서 하지 않은 것 가운데 문서 페이지 작성과 [[방송법 제100조]] 보완은 이 방침에 따라 진행하지 않음. 재심 자료의 위치는 Claude Code 전역 메모리(retrial-data)에 저장
- 검증: vault_check.py --skip-verify 레지스트리 위반 0(새 파일 3개의 CSV 기준값 알림은 그대로)
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.73_20261130.yaml

## [2026-11-30] fix | CSV 점검 기준값 갱신: 재심 자료 3건 추가 | Claude Opus 5.5
- 근거: 사용자 "기준값 갱신해줘"(2026-11-30). 갱신 이유는 2 data_csv/기타 자료의 새 파일 3개 등록(v1.73)
- 실행: vault_check.py --baseline --skip-verify. J:\MCP\ai-vault-mcp\data\maintenance\csv_baseline.json의 파일 수 49 → 52
- 검증: 이전 기준값과 비교해 추가 3(재심 자료), 삭제 0, 변경 0. 다시 점검한 결과 exit=0, 위반 0(--skip-verify라 검증값 스크립트는 실행하지 않음)
- 이전 기준값: 같은 폴더의 csv_baseline_20261130-135522.json

## [2026-12-02] lint | 월간 정비(B, 예약 작업) | Claude Opus 5.5
- 생성: [[2026-12-02 lint 보고]]
- 갱신: 분석/_index.md 등재
- 근거: A 결과 2026-12-02_요약.md·2026-12-02_check.json(J:\MCP\ai-vault-mcp\data\maintenance), 법령 MCP search_law·execute_tool(compare_old_new) 조회(방송법 MST 285487·시행예정 291333(2027-04-21), 정보통신망법 MST 290001(2026-10-02)·시행예정 285199(2027-04-01), 위원회 규칙 제8~12호 행정규칙일련번호 2200000108985·108989·108991·108993·108987(시행 2026-09-29), 선거방송특별규정 2200000078415, 협찬고지규칙 2100000204626). 국가법령정보센터 웹 화면과의 동일성은 확인하지 않았음
- 주요 발견: 법령·규칙 9개 모두 위키 기준 판이 현행(방송법 제22111호는 제92조의4 신설뿐이라 조문 페이지 영향 없음), 시행일 지난 "시행 예정" 열린 항목 0, 〔충돌〕 62곳·26쪽(+1곳·+1쪽), 열린 항목 584(280쪽). 방송법 제73조에 시행일이 지난 시행령 "개정 예정" 표기 1곳. 직전 제안 ④⑤⑧ 미처리, ⑦ 확인 불가
- 세션: 예약 작업(원격 셸, 삭제 제한)이므로 커밋하지 않음
- 커밋 대상 파일: 0 wiki/분석/2026-12-02 lint 보고.md, 0 wiki/분석/_index.md, 0 wiki/log.md
- 커밋 메시지 초안: lint: 2026-12-02 월간 정비 보고

## [2026-12-03] ingest | 실행 예산서 2025·2026 (기타 자료 CSV 2건) | Claude Sonnet 5.5
- 근거: 사용자 "2 data_csv\기타 자료에 예산자료 추가했어. 위키 반영해줘"에 이어 반영 목록 전체 승인(2026-12-03). 보안등급은 따로 알리지 않아 사용자 기본값 public 적용
- 생성: [[실행 예산서 2025·2026 비교]](문서/). 내역사업·목별 합계와 전년 대비 증감만 담고 세목 이하 산출내역은 옮기지 않음
- 갱신: 문서/_index.md 등재. [[방송미디어통신심의위원회 회계세칙(세칙 제2호, 2026. 10. 19. 시행)]]·[[방송미디어통신심의위원회 여비세칙(세칙 제3호, 2026. 10. 19. 시행)]]·[[방송미디어통신심의위원회 감사세칙(세칙 제6호, 2026. 11. 23. 시행)]]에 "관련 자료" 링크만 추가(본문 변경 없음, updated 갱신)
- registry: SOURCE_REGISTRY v1.75(① 새 id): budget_2025, budget_2026 등록(searchable false, ingest search_only, public). 백업 Claude outputs/schema_backup/SOURCE_REGISTRY_v1.74_20261203.yaml
- 검증: 두 해 모두 목 합계 = 내역사업 금액, 내역사업 합계 = 세부사업 [1000] 금액(33,040,000 / 34,751,000천원). 세목 이하 산식은 검증하지 않음. 원본 없는 편집본
- 하지 않은 것: CSV 점검 기준값(csv_baseline.json) 갱신(사용자 지시 시에만), 검색 색인 대상 지정(searchable false 유지)
- 커밋 대상 파일: 0 wiki/문서/실행 예산서 2025·2026 비교.md, 0 wiki/문서/_index.md, 회계세칙·여비세칙·감사세칙 문서 3건, 0 wiki/log.md(이 항목), SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.74_20261203.yaml

## [2026-12-03] fix | CSV 점검 기준값 갱신: 예산서 2건 추가 | Claude Sonnet 5.5
- 근거: 사용자 "CSV 기준값 갱신해줘"(2026-12-03). 갱신 이유는 2 data_csv/기타 자료의 예산서 CSV 2개 등록(registry v1.75)
- 실행: vault_check.py --baseline --skip-verify. csv_baseline.json의 파일 수 52 → 54. 이전 기준값은 csv_baseline_20261203-111448.json로 보존
- 검증: 다시 점검한 결과 위반 0, exit_reasons 없음(--skip-verify라 검증값 스크립트는 실행하지 않음)
- 커밋 대상 파일: 0 wiki/log.md(이 항목)

## [2026-12-03] ingest | 방송통신위원회 예산 및 기금사업 관리지침(HWP) | Claude Sonnet 5.5
- 근거: 사용자 "방송통신위원회 예산 및 기금사업 관리지침 추가했어. 검토 후 위키 반영하고 답해줘"(2026-12-03)에 이어 검토 보고의 반영 목록 1~3번 전체 승인
- 원본: 3 source_raw/법령 등_raw/예산_raw/방송통신위원회 예산 및 기금사업 관리지침.hwp(이미 대응 폴더에 있어 이동 없음). 변환본: 1 documents_md/법령_md/예산_md/방송통신위원회 예산 및 기금사업 관리지침.md(새 파일). 도구 kordoc 4.25.2(HWP 직접 변환, 쪽 주석 없음)
- 변환 점검: 22개 구간 모두 성공, 깨진 글자 0, 제1~30조 연속, 제1~7장, 부칙 4개 조, HTML 표 28개. 표 구조는 육안 대조 전. 개정 이력과 현행 여부는 확인하지 못함(부칙 시행일 2018.1.11.)
- 생성: [[방송통신위원회 예산 및 기금사업 관리지침]](문서/, classification: internal). 적용 대상이 수행기관(외부 보조사업자)임을 명시, 제15조 전문과 위원회 매뉴얼 Ⅲ-1 비교표
- 갱신: 문서/_index.md 등재. [[방송미디어통신심의위원회 회계세칙(세칙 제2호, 2026. 10. 19. 시행)]]·[[실행 예산서 2025·2026 비교]]에 관련 링크만 추가(본문 변경 없음)
- 보안등급 정정: 검토 보고에서는 public으로 보았으나 저장 폴더가 registry law_budget(classification: internal, ingest: none, "방송심의 위키 대상 아님")에 속해 문서 페이지에 classification: internal을 적음. 이 사용자 지시 ingest는 law_budget의 ingest: none과 어긋나나 registry는 바꾸지 않음(②등급, 승인 필요). 앞서 등록한 budget_2025·budget_2026은 public으로 두었으며 예산 자료라 internal 여부 확인 필요
- 질문 답변: 같은 세목 내 세부내역 조정(연봉↔초과근무수당)은 매뉴얼 Ⅲ-1의 "동일 예산세목 내 세부내역"에 해당해 보임. 내부결재 여부는 문서에 명시 없음(query 답변으로 위키에는 저장하지 않음)
- 커밋 대상 파일: 0 wiki/문서/방송통신위원회 예산 및 기금사업 관리지침.md, 0 wiki/문서/_index.md, 회계세칙 문서, 실행 예산서 2025·2026 비교.md, 0 wiki/log.md(이 항목), 1 documents_md/법령_md/예산_md/방송통신위원회 예산 및 기금사업 관리지침.md

## [2026-12-03] schema | SOURCE_REGISTRY v1.76: 관리지침 파일 단위 ingest 등록, 예산서 2건 internal 변경 | Claude Sonnet 5.5
- 등급: ②(승인 후 반영). 근거: 사용자 "1·2번 승인"(2026-12-03), 제안은 직전 검토 보고의 1번(파일 단위 항목 추가)과 2번(예산서 보안등급 변경)
- 변경 1: `law_budget_bro_guideline` 추가(파일 단위, ingest: wiki, classification: internal, raw_source: 관리지침 HWP). 폴더 항목 `law_budget`은 ingest: none 유지. 위키 문서 페이지 [[방송통신위원회 예산 및 기금사업 관리지침]]의 registry_id를 `law_budget_bro_guideline`으로 정정
- 변경 2: `budget_2025`·`budget_2026`의 classification을 public에서 internal로 변경(더 폐쇄적인 방향). 원격은 이전부터 허용하지 않음. [[실행 예산서 2025·2026 비교]]는 집계 수치만 담아 classification 미표시로 유지(AGENTS.md 8절, 예산 합계 자체를 비공개로 보면 internal 표시 필요)
- 검증: yaml 구문 읽기 통과, 항목 값 확인, vault_check.py --skip-verify 위반 0·exit_reasons 없음
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.75_20261203.yaml
- 커밋 대상 파일: SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.75_20261203.yaml, 0 wiki/문서/방송통신위원회 예산 및 기금사업 관리지침.md, 0 wiki/log.md(이 항목)

## [2026-12-08] ingest | 사무처 세칙 5건(물품관리 제7호, 취업 제8호, 인사 제9호, 계약직 제10호, 임금피크제 제11호) 반영 | Claude Opus 5.5
- 승인: 3 source_raw/법령 등_raw/방송_raw/에 사용자가 넣은 한글 원본 5건 검토 보고(반영 목록 1~9) 뒤 사용자 "전체 반영"(2026-12-08). 사용자는 "개정규칙"이라 했으나 5건 모두 2026.12.7. 제정 세칙임을 보고함
- 변환(6.7절·6.7.1절, 목록 1): 1 documents_md/법령_md/일반_md/에 원본 파일명 그대로 .md 5개 추가. 도구 kordoc 4.25.2(한글 직접 변환, 그림 없음, 쪽 주석 없음). 점검: U+FFFD 0, 조문 연속성 물품관리 제1~38조, 취업 제1~62조·부칙 3개 조, 인사 제1~68조·부칙 3개 조, 계약직 제1~21조·부칙 3개 조, 임금피크제 제1~13조·부칙 2개 조, 별표·별지 표 있음. 변환 오류(고치지 않음): 다수 조문이 `###` 제목 줄로 변환
- 원본 이동(2.2절, 목록 2): 3 source_raw/법령 등_raw/방송_raw/ → 3 source_raw/법령 등_raw/일반_raw/ (hwp 5개, 목적지에 같은 이름 없음, 내용 변경 없음). 사무처 세칙을 일반_raw에 두어 온 선례(감사세칙 등)에 맞춤. registry는 폴더 항목 law_general(public)에 포함되어 변경 없음
- 생성(목록 3): [[방송미디어통신심의위원회 물품관리세칙(세칙 제7호, 2026. 12. 7. 시행)]], [[방송미디어통신심의위원회 사무처 취업세칙(세칙 제8호, 2027. 1. 1. 시행)]], [[방송미디어통신심의위원회 사무처 인사세칙(세칙 제9호, 2027. 1. 1. 시행)]], [[방송미디어통신심의위원회 사무처 계약직세칙(세칙 제10호, 2027. 1. 1. 시행)]], [[방송미디어통신심의위원회 임금피크제 운영세칙(세칙 제11호, 2027. 1. 1. 시행)]]
- 갱신: 문서/_index.md(5건 등재, 제정안 2건 요약 갱신), [[방송통신심의위원회 규정집(2024)]] 4절(목록 4), 인사·취업·보수규칙 제정안 3건 2절·4절(목록 5), [[지각·조퇴·외출 휴가 반영 기준 관련 세부내용]] 3절·5절·6절(목록 6, 확인 항목 처리, 2027년 병가 미사용 가산 판단 확인 항목 새로 둠), [[출장 이동시간과 근로시간]] 2.4절 〔추론〕·추가 확인 필요·sources(목록 7), [[방송미디어통신심의위원회 임직원 이해충돌 방지 규칙(규칙 제15호)]] 4절·5절과 [[외부 확인 대기]] 해당 항목 [x](목록 8)
- reviewed 페이지 수정: [[출장 이동시간과 근로시간]](reviewed 2026-11-27)의 2.4절 〔추론〕(제정안 시행 여부 미확인 → 세칙 제8호 제정·2027.1.1. 시행, 인용 조문이 종전·확정본과 같음)과 추가 확인 필요 절을 고쳐 status를 draft로 되돌림(reviewed_at 유지)
- 근거: 새 변환본 5건, 규정집(2024) 변환본 9985~10312행(종전 취업 제043호)·10313~11177행(인사 제050호)·11178~11330행(계약직 제032호)·14402~14982행(물품관리 제030호)·14983~15097행(임금피크제 제038호), 인사·취업 제정안 변환본. 종전 판·제정안과의 차이는 조문별 글자 대조 스크립트(띄어쓰기·기관명 정규화, 작업 폴더에서 실행, 저장하지 않음)로 추출
- 문서 안 확인 사항(고치지 않음): 물품관리세칙 제20조 제2항에 취득금액 100만 원 이상 300만 원 미만 물품을 물품관리자를 거쳐 구매할 때의 검수담당이 명시되지 않음(문서 페이지 6절). 다섯 세칙 모두 종전 세칙 폐지 조항 없음. 보수규칙은 아직 제정되지 않아 네 세칙 부칙이 종전 규칙 적용 경과조치를 둠
- 검증: wiki_lint.py exit 0(broken_sources·broken_links·yaml_error·sources_bad·fm_missing·fm_bad_value 모두 0)
- 커밋 대상 파일: 0 wiki/문서/(새 문서 5건, _index.md, 규정집(2024), 제정안 3건, 지각·조퇴·외출 기준, 이해충돌 방지 규칙), 0 wiki/쟁점/출장 이동시간과 근로시간.md, 0 wiki/분석/외부 확인 대기.md, 0 wiki/log.md(이 항목), 1 documents_md/법령_md/일반_md/ 새 변환본 5건, 3 source_raw/법령 등_raw/일반_raw/ 원본 5건

## [2026-12-09] schema | AGENTS.md v1.58: 앤트로픽 knowledge-wiki 예제 벤치마킹 반영(현재 요지·사실 단위 출처·부재 주장·독립 검증·열린 항목 해소·평가 질문 세트) | Claude Opus 5.5
- 등급: ②(규칙 추가). 승인: 사용자 "니가 벤치마킹 추천한 내용들 반영할께. 순서는 니가 정해"(2026-12-09). 제안은 직전 비교 보고의 벤치마킹 후보 1~6번
- AGENTS.md: 판 v1.58·개정일 2026-12-09, 3절에 `index.md` "어디서 시작" 절 예외(40줄 이내), 작업별 대응표에 6.9·6.10 행
- AGENTS_절차.md: 4.3 사실 단위 출처(새로 쓰는 수치·날짜·인용·번호 줄), 부재 주장은 확인 범위를 적음 / 5절 "현재 요지"(본문 10,000자 이상, 15줄 이내, 기준일, 첫 번호 절 앞) / 6.2 9단계 독립 검증(작성 맥락 없는 서브에이전트가 원문 대조) / 6.8 C 단계에 6.9·6.10 추가, A 쓰기 범위에 `data\eval\results\` / 6.9 열린 항목 해소 신설 / 6.10 평가 질문 세트 신설
- 기존 페이지는 일괄로 고치지 않음(9절). 현재 요지는 본문 15,000자 이상인 4쪽에만 먼저 적용
- 검증: vault_check.py --skip-verify 레지스트리 위반 0, exit_reasons 없음
- 백업: Claude outputs/schema_backup/AGENTS_v1.57_20261209.md, Claude outputs/schema_backup/AGENTS_절차_v1.57_20261209.md
- 커밋 대상 파일: AGENTS.md, AGENTS_절차.md, 백업 2개, 0 wiki/log.md(이 항목)

## [2026-12-09] lint | 읽기 구조 보강: wiki_lint v1.9, 현재 요지 4쪽, 어디서 시작 지도, 평가 질문 세트 | Claude Opus 5.5
- 근거: 위 schema 항목과 같은 사용자 승인(2026-12-09)
- 스크립트: `Claude outputs/wiki_lint.py` v1.9(출력 추가 alias_conflicts·summary_missing·summary_stale·absence_unscoped, 종료 코드 조건 그대로. 기존 항목 출력은 v1.8과 같음을 대조, 순서만 다름), `Claude outputs/maintenance_check.py` v1.5(요약에 읽기 구조 한 줄, ⑪ 검색 평가 호출), `Claude outputs/eval_wiki.py` v1.0 신설(--questions·--retrieval·--grade)
- lint 첫 결과: 별칭 충돌 0, 현재 요지 없는 긴 페이지 37쪽(요지 작성 뒤 33쪽), 범위 없는 부재 주장 1쪽(연감 분석 페이지, "-" 표기를 옮긴 것이라 수정 불필요로 봄). 위키는 부재 주장을 이미 범위와 함께 쓰고 있었음
- 현재 요지 작성: [[방송심의규정 제56조]], [[방송법 제100조]], [[광고심의규정 제39조]], [[방송내용 서술 방식]](updated 2026-12-09). 독립 검증(6.2절 9단계): 서브에이전트가 요지 35줄을 본문·조문 원문과 대조, 수치 불일치 0, 문구 보완 4건 반영(방송법 제100조 결과 분포에 문제없음 추가·확정 여부 문구·절 포인터, 제39조 "조 번호 포함 5곳")
- 검증 중 발견한 본문 불일치(고치지 않음, 사용자 확인 필요): ① 제56조·제39조 1절 출처 주석이 "국가법령정보센터 등재 전"으로 남아 7절(2026-11-11 대조 해소)과 어긋남 ② 제39조 제101호 개정 날짜가 6절 표 2014.1.15.과 본문·종전 조문 주석 2014.1.9.로 섞임 ③ 방송법 제100조 1절 조문 주석의 위헌결정일 "2012. 8. 3."과 6·7절 2012.8.23.의 차이(조문 원문 주석 그대로일 수 있음)
- index.md: 맨 위 "어디서 시작" 표(질문 영역 12개, 중심 페이지 1~3개), 첫머리 문장을 3절 예외에 맞춤
- 평가 질문 세트: `J:\MCP\ai-vault-mcp\data\eval\questions.yaml` 20문항(단일 6·교차 4·통계 3·시점 5·함정 2, 초안·사용자 확인 전). 통계 정답은 query_decisions로 확인(제46조 1,351행·주의 이상 806행, 광고 제35조 16행, 과징금 73행, 기본 범위 2012.01~2026.06)
- 검색 평가 첫 실행(색인 갱신 전): 16/18 적중. 놓친 것: Q08 "의견제시 처분성 항고소송"(쟁점 페이지 대신 원노트 판례 메모·다른 쟁점이 상위), Q09 "고지방송명령 처분성 대법원"(쟁점 페이지가 상위 10개 밖). Q14·Q17은 검색어 설계 오류라 고침(청크를 넘는 단어 조합, 통계 질문)
- 답변 평가(서브에이전트 답변 + --grade)는 아직 하지 않음
- 커밋 대상 파일: Claude outputs/wiki_lint.py, Claude outputs/maintenance_check.py, Claude outputs/eval_wiki.py, 0 wiki/index.md, 요지 4쪽, 0 wiki/log.md(이 항목)

## [2026-12-09] lint | 본문 불일치 3건 정정, 답변 평가 첫 실행 20/20, eval_wiki v1.1(검색 범위) | Claude Opus 5.5
- 승인: 직전 lint 항목의 "검증 중 발견한 본문 불일치" ①~③과 평가 스크립트 수정안 ④를 보고한 뒤 사용자 "전부 반영"(2026-12-09)
- ① [[방송심의규정 제56조]] 1절·[[광고심의규정 제39조]] 1절 출처 주석: "국가법령정보센터 등재 전이며, 등재 뒤 대조할 예정이다"를 등재본(2200000108985 / 2200000108989) 대조 완료(2026-11-11, 7절)로 고침
- ② [[광고심의규정 제39조]]: 본문(제2항 단서 경위) 개정일을 2014.1.15. 제101호로 고치고 제151호본 주석 표기 2014.1.9.를 병기. 6절 표 아래에 날짜 표기 차이 한 줄(〔추론〕 2014.1.9.는 의결일로 보이나 미확인), sources에 제101호 연혁본 web 항목 추가. 근거: 법령 MCP search_admin_rule 연혁(제101호 발령·시행 2014.01.15), get_admin_rule 2000000118505·2200000078419 제35조 개정 주석. 종전 조문 인용(제151호 원문)의 2014.1.9.는 그대로 둠
- ③ [[방송법 제100조]] 1절 출처 주석에 조문 끝 주석 "2012. 8. 3."은 원문 표기이며 결정일은 2012.8.23.이라는 문장 추가(인용문은 그대로). 3단 비교 변환본 1634행 대조. 법령 MCP 조문 본문은 이 대괄호 주석을 돌려주지 않음
- 독립 검증(6.2절 9단계): 서브에이전트가 바뀐 6줄을 법령 MCP·변환본·같은 페이지 6·7절과 대조, 불일치 0. 참고로 알린 띄어쓰기 차이(제56조 1절 "상품 등"·"상품 등에", 제39조 1절 "분양 자", 변환본 줄바꿈 흔적)는 이번 범위 밖이라 고치지 않음. 연혁 PDF·3단 비교 원본 PDF는 변환본으로 대신 확인
- ④ `Claude outputs/eval_wiki.py` v1.1: 검색 평가를 AIVAULT_SCOPE=all로 실행. v1.0은 mcp_server 기본 범위(remote)로 불러 classification: internal인 [[권고·의견제시의 처분성]]·[[고지방송명령의 처분성]]이 빠졌고, 이것이 Q08·Q09 놓침의 원인이었음(순위 문제 아님). 재실행 결과 검색 평가 18/18(Q08 2위, Q09 1위)
- 답변 평가 첫 실행(6.10): 정답 파일을 보지 않은 서브에이전트가 ai-vault MCP만으로 20문항 답변, eval_wiki.py --grade 20/20(single 7/7, cross 3/3, stat 3/3, time 5/5, trap 2/2). 직전 결과 없음. 기계 채점과 다르게 볼 답 없음. 참고: Q18 답은 CSV 범위를 도구 기본 범위(2012.1~2026.6)로 적음(실제 CSV는 2026.9 잠정본까지, 결론 영향 없음). 결과: J:\MCP\ai-vault-mcp\data\eval\results\2026-12-09_{retrieval,grade}.json. 평가 질문 세트는 아직 사용자 확인 전(초안)
- 검증: wiki_lint.py exit 0(yaml_error·broken_links·broken_sources·fm_missing·fm_bad_value·summary_stale 0)
- 커밋 대상 파일: 0 wiki/조문/방송심의규정 제56조.md, 0 wiki/조문/광고심의규정 제39조.md, 0 wiki/조문/방송법 제100조.md, Claude outputs/eval_wiki.py, 0 wiki/log.md(이 항목)

## [2026-12-09] lint | 제56조·광고 제39조 1절 인용문 띄어쓰기 3곳을 등재본에 맞춤 | Claude Opus 5.5
- 승인: 직전 항목의 독립 검증에서 참고로 알린 띄어쓰기 차이를 보고한 뒤 사용자 "4는 승인"(2026-12-09)
- [[방송심의규정 제56조]] 1절: 제1항 "이하 “상품 등”이라 한다" → "상품등", 제3항 제4호 "특정기업의 상품 등에" → "상품등에". [[광고심의규정 제39조]] 1절 제3항: "분양 자" → "분양자". 모두 변환본의 PDF 줄바꿈 띄어쓰기 흔적. 근거: 법령 MCP get_admin_rule 2200000108985 제56조·2200000108989 제39조(확인일 2026-12-09). 6절의 종전 문언(제150호 등)은 고치지 않음
- 독립 검증(6.2절 9단계): 서브에이전트가 바뀐 3줄을 등재본과 글자 단위로 대조, 불일치 0(인용부호·가운뎃점 모양 차이는 대조 제외)
- 검증: wiki_lint.py exit 0
- 커밋 대상 파일: 0 wiki/조문/방송심의규정 제56조.md, 0 wiki/조문/광고심의규정 제39조.md, 0 wiki/log.md(이 항목)

## [2026-12-09] schema | CLAUDE.md 노션 범위 제한 검색 문구를 2026-12-03 노션 개편에 맞춤(기록 보완) | Claude Opus 5.5
- 변경 시점: 2026-12-03 다른 세션이 고쳤으나 커밋과 log 항목이 없었음. 이 항목은 12-09에 기록을 보완한 것
- 승인: 문구 안 "사용자 확인 12-03"(「자료(업무)」 이름 변경·개인자료 분리). 12-09 사용자에게 변경 내용을 보고한 뒤 커밋 진행 승인("진행")
- 내용: 노션 검색 범위를 「자료(업무)」 하나로 정리(「심의기준,해석,사례 등」은 개편으로 그 하위가 됨), 하위 「기타자료」는 자동 검색에서 제외, 「★IT 자료, 매뉴얼 등」은 스킬·지침·도구 갱신 작업에서 직접 확인, 「자료(개인)」·구 「개인자료」 경로 결과는 버림. 나머지(2차 자료 표시, 노션_md 사본과의 관계, 효율 규칙, 자동 반영 금지)는 그대로
- 백업: Claude outputs/schema_backup/CLAUDE_20261203_notion.md(직전 커밋본과 같음), CLAUDE_20261203_notion2.md(중간 수정본)
- 커밋 대상 파일: CLAUDE.md, 백업 2개, 0 wiki/log.md(이 항목). 같은 폴더의 CLAUDE_v1.57_20261129.md(미추적)는 이 변경과 무관해 넣지 않음

## [2026-12-09] lint | 평가 질문 세트 사용자 확인: Q02·Q14·Q15 수정 | Claude Opus 5.5
- 승인: 판단이 필요한 3문항의 정답 요지·선택지를 보고한 뒤 사용자 "모두 니 제안대로 처리해"(2026-12-09). 파일 머리의 상태를 "사용자 확인 2026-12-09"로 바꿈
- Q02: 정답을 질문 범위(2012.1~2026.6) 값 1,351행·806행만으로 좁힘(must_all). 2026.9까지 넓힌 1,361행·810행은 범위를 벗어난 값으로 봄
- Q14: 질문에 "2026년 9월(잠정본)까지의 의결 가운데"를 넣어 범위를 밝힘. 정답 요지에 잠정 CSV 근거이므로 확정본이 나오면 다시 확인한다는 메모 추가
- Q15: 채점 기준은 그대로 두고 정답 요지에 상급심 결과가 나오면 다시 확인한다는 메모 추가
- 재채점(같은 답변 파일): 답변 평가 20/20, 검색 평가 18/18. Q14 답변은 수정 전 질문으로 받은 것이나 답 내용이 새 범위 안에 있음
- 파일: J:\MCP\ai-vault-mcp\data\eval\questions.yaml(git 제외 폴더), 수정 전 사본 같은 폴더 questions_20261209_before_confirm.yaml
- 커밋 대상 파일: 0 wiki/log.md(이 항목)

## [2026-12-09] lint | 조문 15쪽 본문 서술의 개정일 표기를 발령·시행일로 정정(16줄) | Claude Opus 5.5
- 점검: 조문 페이지에서 인용문(> 줄)이 아닌 줄 가운데 "2014.1.9."가 나오는 109줄을 분류. 연혁 표·통신 연혁 문단처럼 이미 두 날짜를 구분한 줄, 출처 판 표기, 주석 인용, 종전 조문 표는 그대로 둠
- 근거: 법령 MCP search_admin_rule 연혁(확인일 2026-12-09)에서 방송 제100호·광고 제101호·상품판매 제102호·선거 제104호·통신 제106호의 발령·시행일이 모두 2014.1.15. 상품판매 제111호 2014.12.30.(주석 2014.12.24.), 제115호 2015.10.15.(주석 2015.10.8.), 제143호 2019.9.27.(주석 2019.9.23.). 방송 구 제13조 제5항 주석 "<신설 2014. 1. 9.>"는 제150호 변환본 144행
- 승인: 줄별 정정안 표를 보고한 뒤 사용자 "정정안대로 모두 반영"(2026-12-09)
- 표기: "발령일(제N호, 주석 표기 원문 날짜)". 광고 페이지는 기존 연혁 표에 맞춰 "연혁 표기"
- 대상: 상품판매 제2·6·11·31·32·40·42·70·71조, 광고 제4·59조(2줄), 선거 제10·14·19조, 방송 제21조
- 남긴 것: 열린 항목 줄(방송 제16조, 선거 제4·5·14조)은 다음 갱신 때 정리. 2014.1.9.가 의결일인지는 확인하지 못함
- 독립 검증: git diff 16줄, 바뀐 부분이 정정안과 일치
- 커밋 대상 파일: 위 15쪽, 0 wiki/log.md(이 항목)

## [2026-12-09] lint | 선거방송특별규정 제23호 제정일 표기를 2008.6.24.로 정정(1차, 정형 63줄) | Claude Opus 5.5
- 발견: 주석 날짜 점검(인계 작업 2) 중 선거 페이지가 제23호 제정·시행일을 2008.6.18.로 적은 것을 확인. 법령 MCP 연혁본(행정규칙 2000000102346, 확인일 2026-12-09)은 "공포일 2008.06.24 (제23호) 제정, 시행일 2008.06.24", 부칙 <제23호, 2008. 6. 24.> "공포한 날부터 시행". 같은 날 제정된 방송 제19호·광고 제20호·상품판매 제21호도 2008.6.24. 제149호 현행본 부칙 목록은 2008.6.18.로 적음(2026-09-26 ingest가 이를 따름, log/2026-09.md 1058행)
- 판단: 2026-12-09 표기 원칙(본문에는 발령·시행일, 주석 표기 날짜는 괄호)에 따라 정정. 방송 제55호(2010.2.17.)는 2026-09-23 사용자 확정 사항이라 대상에서 뺌
- 승인: 정정안 3유형을 보고한 뒤 사용자 "A안 진행", "정정안대로 반영"(2026-12-09)
- 내용: frontmatter effective_from 2008-06-18→2008-06-24(19쪽), effective_from 설명 문장 근거를 연혁본 부칙으로 교체(19줄), 연혁 표 첫 칸 "2008.6.24. 제정(…제23호, 현행본 부칙 목록 표기 2008.6.18.)~"(25행). 스크립트 Claude outputs/fix_sungeo23_date.py(파일마다 1회 출현 확인 후 --apply)
- 대상: 선거 제1·2·7·8·9·11·12·13·15·16·17·20·21·22·23·24·25·26·27조(3유형), 제3·5·10·14·18·19조(표만)
- 검증: git diff 63줄 추가·63줄 삭제가 승인 문구와 일치, 예상 밖 변경 0. wiki_lint.py exit 0
- 남은 것(2차): 요지(> 줄) 19줄, 앞 판 끝 날짜 "~2008.6.17." 등 본문 약 36줄, [[조문 시기 대응표]] 약 23줄. 주석 날짜 점검(작업 2) 결과 약 80줄은 > 줄을 빼고 셌으므로 다시 점검 필요
- 커밋 대상 파일: 위 25쪽, Claude outputs/fix_sungeo23_date.py, 0 wiki/log.md(이 항목)

## [2026-12-10] ingest | 방송광고 협찬고지 모니터링 기준(2021.9 개정 반영) 팸플릿, 협찬고지규칙 제77호 발령 반영 | Claude Opus 5.5
- 승인: 사용자가 검토 보고 반영 목록 1~6번을 "1~6번 반영"으로 승인(2026-12-10)
- 원본 추가(2.4절): 3 source_raw/법령 등_raw/방송_raw/방송광고 협찬고지 모니터링 기준(2021.9 개정 반영)_팸플릿_시청자미디어재단.pdf (대화 첨부 「붙임 3) 방송광고 협찬고지 모니터링 기준 설명자료」, 이름만 바꿈, sha256 b1f7016b…). 기존 2021.6 판(sha256 3b2d924f…)과 다른 판임을 확인
- 변환(6.7절): 1 documents_md/법령_md/방송_md/같은 이름.md, PyMuPDF(쪽 주석), 2쪽·189행·깨진 글자 0. pdftotext는 한글 글꼴이 깨져 쓰지 않음. 3단 접지라 읽는 순서·표가 흩어짐(문서 페이지 1절에 적음)
- 생성: [[방송광고 협찬고지 모니터링 기준(2021.9 개정 반영)_팸플릿_시청자미디어재단]]
- 갱신: [[협찬고지규칙 제8조]](제77호 기준·현재 요지 신설, "협찬주명 등" 정의 변천, 팸플릿 〔충돌〕 이미지 금지, 6절 제43호·제51호 행을 연혁본으로 교체, effective_from 2021-09-16), [[협찬고지규칙 제9조]](제77호 기준, 2절·6절·7절 정정: 기업표어·위치 택일 요건과 시상품 1회 한정은 제56호가 아니라 제43호(2016.3.16.)에서 삭제, effective_from 2021-09-16), [[안_「협찬고지 등에 관한 규칙」 일부개정안(2026. 9. 행정예고)]](제77호 2026.12.2. 발령 확인, 제4조의 구 조 번호), [[협찬고지 등에 관한 규칙(방송통신위원회규칙)(제56호)(20210916)]](현행판 아님 표시), 문서/_index.md
- 근거: 국가법령정보센터 제38호·제43호·제51호·제56호·제77호 본문(법령 MCP get_admin_rule, 2026-12-10), 팸플릿 2개 판 변환본
- 독립 검증: 서브에이전트가 16개 항목 대조, 불일치 0. 지적 1건(팸플릿 "9월 10일자 개정"과 공식 발령일 9.16. 차이)은 문서 페이지 1절에 반영
- lint: wiki_lint.py exit 0, 깨진 링크 없음. 제8조 summary_missing은 요지 신설로 해소
- 남은 것: 제77호 기준 [[협찬고지규칙 제2조]]·[[협찬고지규칙 제7조]]·[[협찬고지규칙 제13조]] 갱신, [[협찬고지규칙 제14조]] 페이지 생성, 제77호 문서 페이지 생성 여부(로컬 원본 없음)

## [2026-12-10] schema | SOURCE_REGISTRY v1.77: notion_notes(노션_md) 스냅숏 처리, 색인 제외 | Claude Opus 5.5
- 등급: ②(기존 항목의 searchable·ingest 변경). 승인: 사용자가 "노션_md 스냅숏 표시 또는 색인 제외" 제안에 "모두 진행"(2026-12-10)
- 변경: notion_notes에 searchable: false, ingest: search_only → none, notes에 스냅숏 사유 추가. version 1.76 → 1.77, updated 2026-12-10
- 사유: 노션_md는 위키 반영용 1회 내보내기본이며 다시 내보내지 않는다(사용자 확인). Notion 원본을 직접 검색할 수 있고, 사본이 원본과 어긋난다(12-10에 고친 노션 「주류(술) 관련 심의사례(26.05.)」의 오류 4건이 사본에 남아 있음)
- 영향: 위키 페이지 중 노션_md를 sources로 쓴 페이지 없음(grep, log 파일만 일치). 다음 색인부터 검색 결과에서 빠짐
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.76_20261210.yaml
- 검증: vault_check.py --skip-verify, registry 위반 0
- 관련(자료창고 밖): 통합 지침 v8(8-1절, 심의사례는 위키·노션 동시 검색, Claude 조사 정리는 위키에 둠). 전역 CLAUDE.md와 노션 '클로드 통합 지침' 반영, 파일 Claude outputs/사용자지침_v8.md
- 커밋 대상 파일: SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.76_20261210.yaml, Claude outputs/사용자지침_v8.md, 0 wiki/log.md(이 항목)

## [2026-12-10] setup | 통합 지침 v9 파일 추가(8-1절 노션 검색 방식·위키 페이지 생성 조건) | Claude Opus 5.5
- 승인: 사용자가 v9 개정 문안에 "문안대로 반영"(2026-12-10)
- 변경(8-1절): ① 노션 검색은 발췌 길이 0으로 제목·경로만 먼저 보고 본문 조회는 필요한 한 건만 한다(종전 「자료(개인)」 항목에만 있던 규칙을 일반화, 해당 문장은 삭제) ② Claude 조사 사례 정리라도 일회성 조사는 답변으로 끝내고, 보관 요청이나 반복 조회 주제만 위키 페이지로 만든다
- 사유: 토큰 절약(사용자 결정 2026-12-10)
- 영향: 자료창고 스키마·위키 페이지 변경 없음. 전역 CLAUDE.md의 '# 통합 개인 지침' 이하와 v9 파일 diff 일치
- 커밋 대상 파일: Claude outputs/사용자지침_v9.md, 0 wiki/log.md(이 항목)

## [2026-12-10] schema | 2026년 방송심의 잠정본 월별 갱신(△26.01-11.csv, 463행, 기준일 2026-11-30), SOURCE_REGISTRY.yaml v1.77 → v1.78 | Claude Opus 5.5
- 실행: update_stats_2026.py v1.1 --apply. 입력 `투입·병합본_csv/△26.01-11.csv`, 결과 `기준본_분할_csv/2026_잠정.csv`
- 검사: 누락 0, 추가 41, 내용 변경 2, 순번 변경 30행. 월별 26.04 30, 26.05 49, 26.06 135, 26.07 46, 26.08 73, 26.09 43, 26.10 46, 26.11 41
- SOURCE_REGISTRY.yaml: stats_2026_recent의 period(기준일·행 수)와 notes 이력만 갱신, 보안 필드는 바꾸지 않음. 백업 Claude outputs/schema_backup/SOURCE_REGISTRY_v1.77_20261210.yaml
- 무결성: 새 파일 sha256 91e21677beb8b99edfbc0005367a0ebdff3f6fe003e87da0d22759f2f89f5700, 기준일 2026-11-30, 실행 옵션 --apply
- 위키 페이지의 기존 수치는 다시 계산하지 않음(AGENTS_통계기준.md 7.1). 검색 DB는 reindex.request로만 요청
- 사용자 지시 2026-12-10: "위키에 방송통계 업데이트분 추가했어. △26.01-11.csv 검토 및 반영해줘"(stats-monthly-update 절차, ①등급)
- 변경 2건 검토: ① 2026-08-0014(KBS 뉴스 9, 주의) 비고 "재심 (기각)", 재심/판결일 2026-11-09, 참고 "제18차 전체회의(재심)" 추가, 다른 칸은 같음 ② 2024-30-0216(MBC 뉴스데스크 2024.09.27., 문제없음(각하)) 의결 내용이 2020.12.13. 다른 방송분 문안에서 해당 방송일의 <MBC 징계 시도 백전백패> 보도 문안으로 정정됨. 두 건 모두 위키 인용 없음
- 순번 변경 30행은 종전 순번 392 이후 구간. 위키가 순번으로 인용한 2026_잠정.csv 행(1·3·32·80·107·125)은 영향 없음
- 이전 투입본 △26.01-10.csv: 사용자 선택 "휴지통으로 보내기"(2026-12-10)에 따라 휴지통으로 보냄(복구 가능). registry 902·928행과 update_stats_2026.py 19행의 해당 파일명은 이력·예시 문구라 고치지 않음
- 재색인: 2026-12-10 13:40 exit=0 확인

## [2026-12-10] ingest | 방미통위 「방송 분야 AI 활용 윤리원칙」(2026.12.9. 제정), 한국신문윤리위원회 「자살보도 체크리스트」(2026.12.8. 확정) | Claude Opus 5.5
- 승인: 검토 보고의 반영 목록 1~8번에 사용자가 "전부 반영해줘"(2026-12-10)
- 원본 추가(AGENTS_절차.md 2.4): `3 source_raw/법령 등_raw/방송_raw/기타 지침, 가이드 등/`에 방미통위_방송 분야 AI 활용 윤리원칙(2026.12.9. 제정).pdf(사용자가 옮긴 D:\1_자료(data)\법령자료\4.1 심의관련 지침, 가이드, 해설 등\2 심의지침, 고시, 가이드\방미통위\「방송 분야 AI 활용 윤리 원칙」.pdf를 복사, sha256 앞 16자리 307ccbc70bb94aa4 일치), 신문윤리위_자살보도 체크리스트(2026.12.8. 확정)_1.png·_2.png(대화 첨부 이미지, 사용자 확인: 원본 자료 따로 없음)
- 변환(6.7): 윤리원칙은 pdftotext -layout 쪽 단위(8쪽, 쪽 주석, 깨진 글자 0, 제1~15조 연속, 원본의 ➃ 표기 3곳 그대로, 제14조 예시 테두리 상자 소실). 체크리스트는 이미지라 Claude가 판독 전사(도구 OCR 아님, 체크박스·화살표가 섞여 OCR 품질이 낮기 때문). 변환본 위치 `1 documents_md/법령_md/방송_md/`
- 생성: [[방미통위_방송 분야 AI 활용 윤리원칙(2026.12.9. 제정)]], [[신문윤리위_자살보도 체크리스트(2026.12.8. 확정)]]
- 갱신: [[방송심의규정 제46조]](2절 참고 기준, 관련 문서), [[방송심의규정 제47조]](관련 문서), 문서/_index.md
- 확인: 원칙이 인용한 방송법 제2조제3호·IPTV법 제2조제5호는 현행과 일치. AI 기본법 제2조제3호는 제13조제2항 인용이 맞고, Ⅰ.1은 제2조제3호(인공지능기술)와 제31조제3항 문구를 결합해 인용 범위가 불명확(검토 보고에서 "제13조제2항도 오류"라고 한 것은 Claude의 오판이라 정정함). 체크리스트 항목 12 "마들렌"은 공식 명칭 "마들랜"의 오기로 보임(복지로)
- 독립 검증(6.2 9단계): 서브에이전트가 4개 페이지 60줄을 변환본·이미지·제8호 변환본과 대조, 불일치 0건. 외부 자료 근거 줄(제정·확정 날짜)은 대조 생략
- lint: wiki_lint.py 실행, 새 페이지 깨진 링크·YAML 오류 없음. 비상호 링크 1건(윤리원칙 → [[방송심의규정 제14조]], 제14조 쪽 역링크 없음, 승인 범위 밖이라 두었음)
- 커밋 대상 파일: 위 원본 3개·변환본 2개·위키 페이지 4개, 0 wiki/문서/_index.md, SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.78_20261210.yaml, 0 wiki/log.md

## [2026-12-10] schema | SOURCE_REGISTRY v1.78 → v1.79: guide_ai_ethics_2026, guide_suicide_checklist_2026 추가 | Claude Opus 5.5
- 등급: ①(새 id 추가, 기존 항목 변경 없음, 파일 단위 항목). 보안: 사용자 기본값(public)에 따름(classification_confirmed·remote_allowed true)
- 비고: 언론단체 준칙은 지침_md(search_only)에 두는 것이 원칙(2026-10-01 결정)이나, 체크리스트는 사용자가 위키 문서 페이지 반영을 승인해 law_broadcast 폴더 안 파일 단위 항목(ingest: wiki)으로 둠
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.78_20261210.yaml
- 검증: vault_check.py --skip-verify, registry 위반 0(ids 95)

## [2026-12-11] ingest | 협찬고지규칙 제77호(2026.12.2.) 기준 남은 조문 갱신(제2·7·13조, 제14조 생성) | Claude Opus 5.5
- 이어받은 작업: 2026-12-10 ingest 항목의 "남은 것". 12-10 오후 세션이 커밋하지 않고 남긴 제2·13조 변경과 새 제14조를 git diff로 확인한 뒤 이어서 함
- 갱신: [[협찬고지규칙 제7조]](1절 제77호 문언, 6절 판별 행을 제43호(2016.3.16.)·제77호로 확정, 제56호 문언 6절 이동, 〔추론〕 "제43호로 보임" 해소, effective_from 2026-12-02), [[협찬고지규칙 제2조]]·[[협찬고지규칙 제13조]](12-10 변경 확인, 6절 출처 문단 표현 통일)
- 생성: [[협찬고지규칙 제14조]](12-10 작성분), 조문/_index.md 등재, 제13조 요약 갱신
- 해소 표시(사용자 승인 2026-12-11 "①~④ 모두 반영"): [[안_「협찬고지 등에 관한 규칙」 일부개정안(2026. 9. 행정예고)]] 3절 제14조 비고, 4절 갱신 목록, 5절 [→]→[x]. [[외부 확인 대기]]의 해당 항목 [x]
- 근거: 국가법령정보센터 제77호(2100000289148)·제51호(2100000158909)·제43호(2100000042761) 제7조(법령 MCP get_admin_rule, 2026-12-11)
- 독립 검증(6.2 9단계): 서브에이전트가 7개 파일 약 90줄을 법령 MCP 원문·제56호 변환본·개정안 변환본·연혁 쪽 표지와 대조. 불일치 2건을 고침: ① 제56호 변환본 행 번호(제2조 13~37행→25~69행, 제7조 55~69행→106~142행, 제13조 149행→299~303행) ② 제7조 6절 "제51호는 따옴표만 바꿈"을 "따옴표와 띄어쓰기 등 표기만"으로. 대조 못 한 줄: 보도자료(2021.9.10.)·통계 CSV 서술·공고 번호(지정 출처 밖)
- lint 대상: [[협찬고지규칙 제8조]]의 "71~117행", [[협찬고지규칙 제9조]]의 "119~127행"도 제56호 변환본 실제 행(제8조 145행~)과 어긋남(승인 범위 밖이라 고치지 않음)
- lint: wiki_lint.py exit 0. 제14조의 비상호 링크(제1·12조, 제56호 문서 페이지)는 두었음
- 커밋 대상 파일: 0 wiki/조문/협찬고지규칙 제2조.md·제7조.md·제13조.md·제14조.md, 0 wiki/조문/_index.md, 0 wiki/문서/안_「협찬고지 등에 관한 규칙」 일부개정안(2026. 9. 행정예고).md, 0 wiki/분석/외부 확인 대기.md, 0 wiki/log.md(이 항목)

## [2026-12-11] lint | 선거 제23호 정정 2차(77줄), 제123호·상품판매 제53조 표기, 제141호 시행일 열린 항목 해소(8쪽), 협찬고지 제8·9조 행 번호 | Claude Opus 5.5
- 이어받은 작업: 2026-12-09 선거 제23호 정정 1차 항목의 "남은 것(2차)"과 2026-12-11 협찬고지 항목의 lint 대상
- 승인: 줄별 정정안 표(작업 1·3·4·5)를 보고한 뒤 사용자 "정정안대로 반영"(2026-12-11)
- 작업 1(77줄): 선거 요지(> 줄) 19줄 2008.6.18.→2008.6.24., 앞 판 끝 날짜 29줄 ~2008.6.17.→~2008.6.23., 본문 6줄(제4·6조는 "현행본 부칙 목록 표기 2008.6.18." 괄호 추가), 제3조 108행 근거 문장 교체, [[조문 시기 대응표]] 245·249~262·266~272행. 고치지 않은 것: effective_from 설명 19줄(1차 정정), 대응표 276행 "2008.6.18. 판"(연혁 PDF 판 표기)
- 작업 3: 방송 제14~18조 표 5줄 "제123호(2016.12.28., 해설집 표기 2016.12.22.)", 제16조 177행. 근거: 해설집 일러두기(책 2쪽)가 "2016.12.22. 방송통신심의위원회규칙 제123호"로 적음, 제123호 발령 2016.12.28.(법령 MCP 연혁, 대응표 52행). 상품판매 제53조 91행: 제111호 연혁본(2200000025842) 구 제51조 제3항 주석도 <개정 2014.12.14>이며, 제102호(2000000118522)의 "식품의약품안전청"이 제111호에서 "식품의약품안전처"로 바뀜 → "2014.12.30. 개정(제111호, …원문 주석 표기 2014.12.14.)"로 정정. 2012.12.6.·2015.10.8.도 제92호·제115호 발령일로 바꾸고 주석 날짜를 괄호로 둠
- 작업 4(6.9절, 고른 항목 1건 유형·8쪽, 해결 8·해결 불가 0·보류 0): 방송 제11·19·24·26·29조의2·46·54·66조의 "제141호 시행일" 열린 항목을 [x]로. 근거: 제정·개정문 모음 932행 "[시행 2019. 9. 27.] [방송통신심의위원회규칙 제141호, 2019. 9. 27., 일부개정.]", 대응표 제141호 행(2026-11-13 법령 MCP 확인)
- 작업 5: [[협찬고지규칙 제8조]] 출처 71~117행→145~239행, [[협찬고지규칙 제9조]] 119~127행→242~262행("제2항과 제3항이 한 행에 붙어 있다" 삭제, 지금 변환본은 246·248행으로 나뉨)
- 스크립트: Claude outputs/fix_dates_20261211.py(원래 줄 전체가 파일에서 1회, 바꿀 문자열이 줄에서 1회일 때만 치환, --apply). git diff 42개 파일 +94 -94, 예상 밖 변경 0
- 독립 검증(6.2 9단계): 서브에이전트가 25줄(결론을 좌우하는 C·D·대응표 245행·작업 3~5 전부와 A·B 표본)을 법령 MCP 연혁(제23호 2000000102346 부칙 <제23호, 2008. 6. 24.>, 현행본 2200000078415 부칙 목록 2008.6.18.), 선거 구 판 연혁 변환본, 개정문 모음, 해설집 문서 페이지, 제56호 변환본과 대조. 불일치 0. 일부 대조 불가 4줄(통계 CSV 집계값, 1995 제정 판 미수록)
- lint 대상(기존 내용, 승인 범위 밖이라 고치지 않음): 선거 제21조 요지·대응표 253행은 1997년 판도 제19조인데 "1996년 판 제19조"로만 적음. 선거 제10조 105행·대응표 253행의 "연혁 PDF 1~…쪽"에서 1쪽은 표지
- 확인(작업 2 준비, 법령 MCP 연혁 2026-12-11): 통신 제116호 발령·시행 2015.12.16.(위키 다수가 2015.12.10.), 선거 제127호 발령 2016.12.28.·시행 2017.2.11., 방송 제109호는 MCP 2014.12.30.이나 2026-09-23 사용자 확정 2014.12.31.을 유지. 작업 2(주석 날짜 재점검) 후보는 > 줄 포함 약 213줄(개정일 용법 158, 기타 55)이며 다음 세션에서 규정별 정정안으로 보고
- lint: wiki_lint.py exit 0
- 커밋 대상 파일: 위 42쪽, Claude outputs/fix_dates_20261211.py, 0 wiki/log.md(이 항목)

## [2026-12-11] lint | 방송소위 2026 정제본 24-0144 적용조항 항 번호 오류(원본 대조) | Claude Opus 5.5
- 발견 경위: `J:\Antigravity-Workspace\시험기록.md` 3절 ③(2026-12-09). Antigravity·Codex·Claude 단독 세 경로가 모두 회의록대로 적어 정제본과 어긋남
- 원본 대조: `3 source_raw/회의록_raw/방송소위/추가분(26.9월~)/2026년 제24차 방송심의소위원회 회의록.pdf` 4쪽 사무처 보고는 「방송심의에 관한 규정」제46조(광고효과)제1항제1호 및 제2호. 9~10쪽 재의결(의견진술 → 권고 3:2)에서 조항 변경 언급 없음. PDF는 글자층이 있는 문서라 OCR 오독 가능성 없음(pymupdf 추출)
- 변환본 `1 documents_md/회의록_md/방송소위_md/기준본_분할_md/2026년 제24차 방송심의소위원회 회의록.md` 187~189줄: 원본과 같음
- lint 대상: `1 documents_md/회의록_md/방송소위_md/연도별_방송소위_회의결과_정제본/방송소위_회의결과_2026_정제.md` 4355줄(24-0144)의 적용조항 "제46조(광고효과)제2항제1호, 제46조(광고효과)제2항제2호" → 원본은 제1항제1호·제2호. 표결 분포(권고 3인, 의견진술 2인)는 원본과 일치. 수정은 사용자 확인 후
- 참고(미확인): 같은 정제본 3946줄(22차 20-0124)의 적용조항에 등급분류 규칙 제4조(등급분류기준)제1항이 함께 적혀 있으나, 제22차 원본 PDF 안건 보고에는 제27조(품위유지)제4호만 나오고 "제20차에서 등급조정요구를 결정"했다고만 보고함. 20차 항목(3713줄)에서 이어 적은 것으로 보이나, 제20차 회의록 원본·변환본이 저장소에 없어 확정하지 못함
- 수정한 파일: 없음(이 항목만 추가, 커밋하지 않음)

## [2026-12-11] ingest | 소송위임 및 법률고문 운영 등에 관한 지침(지침 제10호, 2026.12.10. 시행) | Claude Opus 5.5
- 사용자 지시: "J:\AI 자료\3 source_raw\법령 등_raw\일반_raw 에 규정 1건 새로 추가했어. 확인 후 위키 반영해줘". 사용자가 대응 폴더에 직접 넣은 원본이라 이동 없음. 2026-10-30·11-01 선례처럼 변환을 포함해 바로 처리
- 원본: 3 source_raw/법령 등_raw/일반_raw/방송미디어통신심의위원회 소송위임 및 법률고문 운영 등에 관한 지침(제10호).hwp(2026-12-10 추가). 방송미디어통신심의위원회지침 제10호, 2026.12.10. 제정, 공표일 시행
- 변환(6.7절·6.7.1절): 1 documents_md/법령_md/일반_md/ 같은 이름 .md. 도구 kordoc 4.25.2(한글 직접 변환, 그림 없음, 쪽 주석 없음). 점검: U+FFFD 0, 조문 제1~15조 연속, 부칙 1개, 별지 서식 3종(제2·3호 표). 변환 오류(고치지 않음): 제2·3·4·8·9·10·14조가 `###` 제목 줄로 변환
- 생성: [[방송미디어통신심의위원회 소송위임 및 법률고문 운영 등에 관한 지침(제10호)]](종전 지침 제022호와 조문별 대조, 3절 차이표 12행)
- 갱신: [[방송통신심의위원회 규정집(2024)]] 4절(후속 제정 지침 연결 한 줄, updated), 문서/_index.md 등재
- registry: 폴더 단위 항목 law_general(public)에 포함되어 변경 없음
- 독립 검증(6.2 9단계): 서브에이전트가 2개 페이지 32줄을 새 변환본·규정집(2024) 변환본 21094~21352행과 대조. 불일치 3건 중 2건 고침: ① 제11조 제2항 인용 축약("선임되거나 위촉될 수 없다" → 원문 전체) ② 청렴서약서 비밀유지를 "추가"로 적은 것을 종전 "미공개 정보이용 금지"를 넓힌 것으로 정정. 1건 유지: 규정집 페이지의 "대체되었다"는 기존 후속 연결 줄들과 같은 표현이고 같은 줄에 폐지 조항이 없음을 적었기 때문
- lint: wiki_lint.py exit 0. 새 페이지의 비상호 링크 1건(→ 이해충돌 방지 규칙 제15호, 관련 자료 링크라 역링크 추가하지 않음)
- 재색인: reindex.request 생성
- 커밋 대상 파일: 1 documents_md/법령_md/일반_md/방송미디어통신심의위원회 소송위임 및 법률고문 운영 등에 관한 지침(제10호).md, 0 wiki/문서/(새 문서 페이지, _index.md, 방송통신심의위원회 규정집(2024).md), 0 wiki/log.md(이 항목), 3 source_raw/법령 등_raw/일반_raw/ 원본(.gitignore 대상이면 제외)

## [2026-12-11] lint | 주석 날짜 재점검: 개정일로 쓴 주석 날짜 109줄을 "발령일(제N호, 주석 날짜)"로 정정 | Claude Opus 5.5
- 사용자 지시: 인계 작업 2(주석 날짜 재점검). 규정별 정정안 표 제시 뒤 사용자 승인 "정정안대로 반영"(2026-12-11)
- 대상 주석 날짜: 2012.12.6.·2014.12.24.·2015.10.8.·2015.12.10.·2016.12.22.·2019.9.23.·2020.12.21.. 후보 추출 411줄(0 wiki/, log 제외) → 원문 주석·열린 항목·판 표기·이미 구분한 줄·사례 일자·주석 날짜를 가리키는 줄·제목·인용 제외 → 정정 109줄(68파일): 방송 1, 광고 24, 상품판매 28, 통신 4, 선거 13, 등급분류 11, 문서·분석·쟁점·_index 28
- 근거: 발령일은 법령 MCP search_admin_rule(history:true, 2026-12-11). 새로 확인한 것: 통신 제116호 발령·시행 2015.12.16.(부칙 주석 <제116호, 2015.12.10.>), 등급분류규칙 제126호 발령 2016.12.28.·시행 2017.3.1.. 방송 제109호는 2014.12.31.(2026-09-23 사용자 확정)
- 고치지 않은 줄 45줄: 판 표기, 주석 날짜 언급, 사례 의결일(방송 제31·39·44조 사례표), 제목(광고 구 제26조 머리말·H1), 안건 문구 인용, 방송 제36조 112행("2016.12.22. 의결"은 의결일로 맞음)
- 경계일 집계 3줄은 바꾸지 않음(재집계 여부 판단 필요): 광고 제24조 123행("2019.9.23. 전 의결 38행"), 분석/2026-11-13 통계 대조 열린 항목 점검 60행, 분석/2026-11-13 의결 내용 칸 검색 열린 항목 점검 33행
- 방법: Claude outputs/date_annot_20261211/(extract.py → gen.py·overrides.json → 정정안.md → apply.py). 원래 줄 전체 1회 출현 확인 뒤 치환, 시험 실행 후 --apply
- 독립 검증(6.2 9단계): 서브에이전트가 109줄 전부를 법령 MCP 연혁·제149~152호 변환본·규정집(2024)·2023 통신 규정집과 대조, 불일치 0. 참고 4건(고치지 않음): ① 광고 제59조 74행 제113호는 방송심의규정 개정을 가리킴(광고 같은 날 개정은 제114호) ② 분석/2026-10-06 신구 대조 36행 "2014.1.9. 삭제" ③ 통신 워크샵 문서 66행 "제106호(개정 2014.1.9.)"(발령 2014.1.15.) ④ 선거 제10조 50행 "2014.1.15. 신설"은 주석이 전문개정이라 신설 여부 미확인
- 남은 일: 2014.1.9.(제100·101·104·106호 등, 발령 2014.1.15.) 주석 날짜도 같은 방식 점검 필요
- lint: wiki_lint.py exit 0
- 재색인: reindex.request 생성

## [2026-12-11] lint | 주석 날짜 재점검(2014.1.9.): 개정일로 쓴 주석 날짜 30줄을 "2014.1.15.(제N호, 주석 2014.1.9.)"로 정정 | Claude Opus 5.5
- 사용자 지시: 앞 항목의 남은 일(2014.1.9.) 점검. 정정안 표 제시 뒤 사용자 승인 "정정안대로 반영"(2026-12-11)
- 근거: 법령 MCP search_admin_rule(history:true, 2026-12-11). 2014.1.15. 발령: 방송 제100호, 광고 제101호, 상품판매 제102호, 선거 제104호, 등급분류 제105호, 통신 제106호
- 후보 142줄(0 wiki/, log 제외) → 정정 30줄(27파일): 통신 조문 개정 이력표 22줄(제2~24조), 문서·분석·쟁점 8줄. 고치지 않은 줄 5줄: 방송 제41조 사례 의결일, 조문 시기 대응표 58행(경계 기간 예시), 주석 날짜를 가리키거나 인용한 줄(광고 제10조, 상품판매 제11조, 선거 제5조)
- 방법: Claude outputs/date_annot_20261211/(extract2.py → gen2.py·overrides2.json → 정정안2.md → apply2.py)
- 독립 검증(6.2 9단계): 서브에이전트가 30줄을 법령 MCP 연혁·본문, 제150~152호 변환본, 규정집(2024), 2023 통신 규정집과 대조. 불일치 1건 고침: 분석/2026-10-22 라디오 부동산 분양 광고의 상정 실무 기준 53행은 제2항·제4항 단서가 모두 2014년에 들어간 것으로 읽혔으나, 제4항(수익률 산출방법)과 그 단서는 <신설 2019. 9. 23.>(제142호)이므로 문장을 나누고 출처(제151호 변환본 427·439행)를 달았다. 참고(고치지 않음): 통신 제12·20·22·23조 개정 이력표의 "각 호 외 부분"은 각 호가 없는 조라 "조 전체"가 정확함
- 남은 일: 다른 주석 날짜(선거 제118호 주석 2016.2.25.·발령 2016.3.3. 등)는 점검하지 않음
- lint: wiki_lint.py exit 0
- 재색인: reindex.request 생성

## [2026-12-13] lint | 선거방송특별규정 제10·21조, 조문 시기 대응표 253행: 연혁 PDF 조 번호·쪽 표기 정정(3줄) | Claude Opus 5.5
- 사용자 지시: 2026-12-11 인계 작업 2(선거 lint 2건). 정정안 표 제시 뒤 사용자 승인 "정정안대로 반영"(2026-12-13)
- 원문 대조: 3 source_raw/법령 등_raw/방송_raw/규정 연혁/구 규정 연혁_3. '선거방송심의에 관한 특별규정' 연혁(1996년~2015년).pdf(19장, 한 장에 인쇄 2쪽). 인쇄 쪽별 판: 1~5 1996.1.25., 6~10 1997.9.10., 11~14 2000.3.17., 15~19 2006.1.31., 20~23 2008 제정
- 고친 줄: ① 제21조 36행 "1996년 판 제19조" → "1996·1997년 판 제19조(인쇄 4·8쪽, PDF p.2·4)" ② 대응표 253행 "(1996년 판은 제19조)" → "(1996·1997년 판은 제19조)", "연혁 PDF 1~23쪽" → "인쇄 4·8쪽(제19조), 13·17쪽(제20조)(PDF p.2·4·7·9)" ③ 제10조 105행 "연혁 PDF 1~19쪽" → "인쇄 3·7·12·16쪽(1996·1997·2000·2006년 판의 제9조, PDF p.2·4·6·8)"
- 인계 메모의 "1쪽은 표지"는 부정확: 인쇄 1쪽에 표지 제목과 1996년 판 제1~7조가 함께 있어 "1~19쪽"은 판 범위로는 틀리지 않았다. 조문 위치를 판별로 적는 쪽으로 고쳤다
- 독립 검증(6.2 9단계): 서브에이전트가 36항목(조 번호·판·인쇄 쪽·PDF 장)을 pymupdf 추출본과 대조, 불일치 0. 참고: PDF 머리글의 2008 제정 판 날짜는 2008.6.18.이나 위키의 2008.6.24.는 2026-12-09·11 정정(제23호 부칙 <제23호, 2008. 6. 24.>)에 따른 것이라 그대로 둠
- 수정 스크립트: Claude outputs/date_annot_20261211/fix_sungeo_lint_20261213.py
- lint: wiki_lint.py exit 0
- 재색인: reindex.request 생성

## [2026-12-13] lint | 경계일 집계 3줄 판단: 기준일 2019.9.23.→2019.9.27.(제142호)로 바꿔도 집계 불변, 광고 제24조 123행만 정정 | Claude Opus 5.5
- 사용자 지시: 2026-12-11 주석 날짜 재점검에서 남긴 경계일 집계 3줄 판단. 정정안 제시 뒤 사용자 승인 "정정안대로 반영"(2026-12-13)
- 근거: 2 data_csv/통계_csv/방송/2018-2025 방송심의 통계.csv에서 2019-09-23~26 의결은 12행(9.24 6행: 방송 제46조 1, 광고 제4조 제10호 3, 상품판매 제14·48조 2 / 9.25 6행: 방송심의규정·문제없음). 광고 구 제19조의2·구 제4조 제5호·구 제11조의2 적용 행과 외모·신체 조롱 사안 없음
- 고친 줄: [[광고심의규정 제24조]] 123행 "2019.9.23. 전 의결 38행" → "2019.9.27.(제142호, 주석 2019.9.23.) 전 의결 38행"과 불변 근거·출처 덧붙임
- 그대로 둔 줄: 분석/2026-11-13 통계 대조 열린 항목 점검 60행, 분석/2026-11-13 의결 내용 칸 검색 열린 항목 점검 33행. 2026-11-13 점검 당시의 항목 문구와 실제 실행한 검색 조건("2019-09-23~")을 적은 기록이고, 위 12행에 해당 사안이 없어 결론이 같다
- 독립 검증(6.2 9단계): 서브에이전트가 제142호(법령 MCP 발령·시행 2019.9.27., 규정집(2024) 3558~3560행 부칙 <제142호, 2019.9.23.>), 12행·적용 0행, 38행을 대조, 불일치 0. 38행 재집계: 2018-2025 27행 + 2012-2017(보정) 11행. 보정본 11행 가운데 5행(2016-광고-43-0651, 0653~0656)은 의결일 칸이 비어 의결번호 연도로 셌다(의결일 칸만으로는 33행). 기준일 뒤 첫 적용 행은 2020-07-14
- 수정 스크립트: Claude outputs/date_annot_20261211/fix_boundary_20261213.py
- lint: wiki_lint.py exit 0
- 재색인: reindex.request 생성

## [2026-12-13] lint | 남은 주석 날짜 점검: 6개 규정 발령 연혁 대조, 선거 제18조·상품판매 제72조 3줄 정정 | Claude Opus 5.5
- 사용자 지시: 2026-12-13 인계 작업 1(이미 끝낸 8종을 뺀 주석 날짜 점검). 정정안 표 제시 뒤 사용자 승인 "정정안대로 반영"(2026-12-13)
- 대조: 법령 MCP search_admin_rule(history:true) 6개 규정(방송·광고·상품판매·선거·통신·등급분류) 발령 연혁과 규정집(2024)·제149~152호·2023 통신 규정집 변환본의 개정 주석·부칙 날짜. 남은 차이 날짜 6종: 2008.6.18.(제19·20·23호, 발령 2008.6.24.), 2016.7.28.(방송 제121호, 2016.8.3.), 2018.9.17.(상품판매 제135호, 2018.9.21.), 2016.2.25.(선거 제118호, 2016.3.3.), 2012.12.24.(광고, 같은 날짜의 발령 없음), 2014.12.14.(상품판매 제152호 변환본 1곳, 같은 날짜의 발령 없음)
- 위키 후보 87줄 가운데 84줄은 그대로 둠: 이미 두 날짜를 구분한 줄 59, 원문 주석 인용 15, 열린 항목 3, 사례 의결일·헌재 결정일 6, 판 표기 1. 방송 제71·73·74조의 "개정 표기 날짜만 2016.7.28." 3줄은 주석 날짜 자체를 설명하는 줄이라 유지
- 고친 줄: ① [[선거방송특별규정 제18조]] 123행 "2016.2.25. 개정(제118호〔추론〕, 2016.3.3. 공표·시행)" → "2016.3.3.(제118호, 주석 2016.2.25.) 공표·시행", 출처 칸에 법령 MCP 추가 ② [[상품판매방송규정 제72조]] 91행 구 규정 제65조의4 시행 기간 "~2026.9.28." → "2018.9.21.~2026.9.28." ③ 같은 페이지 94행 구 문언 시행 시작일 "미확인" → "2018.9.21.(제135호 신설, 주석 2018.9.17.)"과 출처(규정집(2024) 4240·4273행, 법령 MCP)
- 독립 검증(6.2 9단계): 서브에이전트가 3줄 18항목을 법령 MCP 연혁, 규정집(2024), 제149호 변환본, 해설집(2016) 재변환본과 대조, 불일치 0. 참고(고치지 않음): 해설집(2016) 재변환본 2628행의 선거 부칙 "<제112호, 2016.12.22>"는 제127호 부칙의 오기로 보임. 규정집(2024) 선거·상품판매 부칙 영역은 일부 부칙의 머리글 <제N호, 날짜>가 빠지고 시행 문장만 남아 있음
- 방법: Claude outputs/date_annot_20261211/(extract3.py → candidates3.tsv → proposals3.tsv·정정안3.md → apply3.py)
- 남은 일: 주석 날짜 점검 작업은 이것으로 끝남
- lint: wiki_lint.py exit 0
- 재색인: reindex.request 생성

## [2026-12-13] lint | 방송소위 2026 정제본 24-0144 항 번호 오류: 정제본은 고치지 않고 기록만 유지(사용자 결정) | Claude Opus 5.5
- 대상: 2026-12-11 lint 항목의 정제본 4355줄(24-0144) "제46조(광고효과)제2항제1·2호"(원본 회의록 PDF는 제1항제1·2호)
- 확인: 정제 전 회의결과 변환본(`1 documents_md/회의록_md/방송소위_md/연도별_방송소위_회의결과/방송소위_회의결과_2026년.md`)도 "제2항"이라 정제 스크립트가 아니라 회의결과 자료에서 온 표기로 보임. 회의결과 원본 PDF는 `3 source_raw/`에 없어 확인하지 못함. 위키(log 제외)에 24-0144 인용 없음
- 결정(사용자, 2026-12-13): 기존 변환본은 고치지 않는다(AGENTS.md 2절, AGENTS_절차.md 6.7절 2항). 이 기록만 유지하고, 24-0144 적용조항은 원본 회의록(제24차 PDF 4쪽)을 따른다. 다시 정정을 제안하지 않는다
- 수정한 파일: 없음(이 항목만 추가)

## [2026-12-13] lint | 방송소위 2026 정제본 20-0124 적용조항 원본 대조: 오류 아님(2026-12-11 참고 항목 해소) | Claude Opus 5.5
- 대상: 2026-12-11 lint 항목의 "참고(미확인)": 정제본 3946줄(제22차 20-0124)의 적용조항에 등급분류 규칙 제4조(등급분류기준)제1항이 함께 적힌 점
- 대조: ① 제20차 회의록 변환본 `1 documents_md/회의록_md/방송소위_md/기준본_분할_md/방송심의소위원회_회의록_2026년_01-21.md` 19237행 부근(제20차 회의발언내용 11쪽) 안건 보고 "적용조항은 「방송심의에 관한 규정」제27조(품위유지)제4호, 「방송프로그램의 등급분류 및 표시 등에 관한 규칙」제4조(등급분류기준)제1항" ② `3 source_raw/회의록_raw/방송소위/추가분(26.9월~)/2026년 제22차 방송심의소위원회 회의록.pdf` 3쪽 안건 보고는 제27조 제4호만 말하고 "제20차에서 의견진술 결정, 등급조정요구 결정"이라고 보고함 ③ 통계 CSV `2 data_csv/통계_csv/방송/투입·병합본_csv/△26.01-11.csv` 358행 관련조항도 두 조항(의결 권고)
- 판단: 정제본 3713줄(제20차)·3946줄(제22차)의 두 조항 표기는 제20차 안건 보고·통계 CSV와 일치하므로 오류가 아니다. 〔추론〕 제22차 보고는 제20차에서 끝난 등급조정요구를 빼고 남은 제재 근거만 말한 것으로 보인다
- 한계: 제20차 회의록 원본 PDF는 `3 source_raw/`에 없어 변환본으로만 대조했다
- 수정한 파일: 없음(이 항목만 추가)

## [2026-12-14] schema | CLAUDE.md: 위키 법령 전체 대조는 지시 작업에 꼭 필요하거나 사용자가 요청할 때만 한다는 규칙 추가 | Claude Opus 5.5
- 등급: ②(규칙 추가). 사용자 지시 2026-12-14 "위키 법령과 현행 법령이 일치하는지 전체 점검하거나 대조하는 작업은 내가 지시한 작업 수행 위해 꼭 필요할 때나 내가 별도로 요청할 때만 진행해줘. 급하지 않은 게 대부분이야", CLAUDE.md 반영 제안에 "넣어줘"
- 변경: 「Claude에 추가로 적용되는 사항」 끝에 한 줄 추가. 지시받은 작업에서 인용 조문의 현행 여부 확인(AGENTS.md 1.1절)은 제한 대상이 아님을 함께 적음
- 백업: Claude outputs/schema_backup/CLAUDE_v1.58_20261214.md
- 검증: vault_check.py --skip-verify 실패 0
- 같은 날 확인: 12-09·12-10 인계 알림의 묶음 1(위키 날짜 정정)·3(24-0144 원본 대조)·4(협찬고지규칙 제77호)는 12-11·12-13 커밋으로 모두 끝나 있음. 묶음 2(국회 법안 모니터 처리 상태 지연)는 사용자 지시로 보류
- 커밋 대상 파일: CLAUDE.md, 0 wiki/log.md(이 항목)

## [2026-12-14] schema | CLAUDE.md: 노션 범위 제한 검색의 효율 문장을 전역 지침 8-1절(발췌 길이 0)에 맞춤 | Claude Opus 5.5
- 등급: ②(규칙 변경). 사용자 지시 2026-12-14 "발췌 문장도 전역 규칙에 맞춰 고쳐줘"
- 변경: '노션 범위 제한 검색' 항목의 "검색은 page_size 5~10건과 검색 결과 발췌로 판단하고"를 "검색은 page_size 5~10건, 발췌 길이 0으로 제목과 경로만 먼저 확인하고(전역 지침 8-1절과 같음, 2026-12-14)"로 바꿈. 노션 검색 순서(자료창고 다음 노션도 검색)는 바꾸지 않음
- 백업: Claude outputs/schema_backup/CLAUDE_v1.58_20261214_2.md
- 검증: vault_check.py --skip-verify 위반 0
- 커밋 대상 파일: CLAUDE.md, 0 wiki/log.md(이 항목)

## [2026-12-14] ingest | 사무처 지침 4건(공로연수제 제11호, 성과연봉 제12호, 시간외근무 제13호, 유연근무제 제14호) 반영 | Claude Opus 5.5
- 승인: 사용자 "검토 후 반영해줘" → 검토 보고(반영 목록 1~8) 뒤 사용자 "전체 반영"(2026-12-14). 원본은 사용자가 3 source_raw/법령 등_raw/일반_raw/에 직접 넣어 이동 없음
- 변환(6.7절·6.7.1절, 목록 1): 1 documents_md/법령_md/일반_md/에 원본 파일명 그대로 .md 4개 추가. 도구 kordoc 4.25.2(한글 직접 변환, 그림 없음, 쪽 주석 없음). 점검: U+FFFD 0, 조문 연속성 공로연수 제1~12조·부칙 3개 조·별지 4, 성과연봉 제1~6조·부칙 2개 조·별표, 시간외근무 제1~7조·부칙·별지 1, 유연근무 제1~10조·부칙 2개 조·별지 1. 변환 오류(고치지 않음): 일부 조문이 `###` 제목 줄로 변환, 시간외근무·유연근무 별지 일부 칸이 일반 줄로 풀림
- 생성(목록 2): [[방송미디어통신심의위원회 공로연수제 운영지침(지침 제11호, 2026. 12. 14. 시행)]](종전 지침 없음, 신설), [[방송미디어통신심의위원회 성과연봉 지급지침(지침 제12호, 2027. 1. 1. 시행)]](종전 제040호 대조), [[방송미디어통신심의위원회 시간외근무 운영지침(지침 제13호, 2027. 1. 1. 시행)]](종전 제039호 대조), [[방송미디어통신심의위원회 유연근무제 운영지침(지침 제14호, 2027. 1. 1. 시행)]](종전 제045호 대조)
- 갱신: [[방송통신심의위원회 규정집(2024)]] 4절(목록 3), [[방송미디어통신심의위원회 임금피크제 운영세칙(세칙 제11호, 2027. 1. 1. 시행)]] 5절(목록 4), [[방송미디어통신심의위원회 사무처 취업세칙(세칙 제8호, 2027. 1. 1. 시행)]] 5절(목록 5), [[안_「방송미디어통신심의위원회 사무처 보수규칙」 제정안]] 4절과 [[외부 확인 대기]] 내부 문서·공문 절 1항목 등재(11→12, 총 72개)(목록 6), [[출장 이동시간과 근로시간]] 추가 확인 필요 절(운영지침 부분 해소, 운영안 부분 유지, status draft 유지)(목록 7), 문서/_index.md 등재(목록 8). 각 페이지 sources에 새 변환본 추가
- 근거: 새 변환본 4건, 규정집(2024) 변환본 23713~23783행(시간외근무 제039호)·23788~23906행(유연근무 제045호)·23913~23984행(성과연봉 제040호)·15028~15030행(종전 임금피크제 세칙 제8조), 취업세칙 제8호·인사세칙 제9호·임금피크제 세칙 제11호·기본규칙 제1호 변환본(인용 조문 대조), 보수규칙 제정안 제18조
- 문서 안 확인 사항(고치지 않음): 성과연봉 지침 "책임보직자으로"·"별표과" 오탈자, 공로연수 지침 부칙 제2조 제2항 "이 규정에 따라", 같은 지침 제9조 제목(취소)과 본문(중단·복귀) 불일치. 성과연봉·시간외근무 지침이 인용하는 「사무처 보수규칙」은 자료창고에 제정안만 있고 두 지침에 다른 규정 제정 전 경과조치 없음(외부 확인 대기 등재)
- 독립 검증(6.2 9단계): 서브에이전트가 새 페이지 4건과 갱신 줄 5건, 약 103줄을 변환본·규정집(2024)·인용 세칙 변환본과 대조. 불일치 0건. 누락 지적 1건 반영: 시간외근무 지침 제4조 제목과 제3호 문언 변경을 3절 차이표에 한 행 추가
- lint: wiki_lint.py exit 0(broken_sources·broken_links·yaml_error·sources_bad·fm_missing·fm_bad_value·index_missing·orphans 모두 0). wiki_lint.py는 콘솔 인코딩(cp949) 때문에 출력 단계에서 멈추므로 `python -X utf8`로 실행함
- 재색인: reindex.request 생성
- 커밋 대상 파일: 0 wiki/문서/(새 문서 4건, _index.md, 규정집(2024), 임금피크제 세칙 제11호, 취업세칙 제8호, 보수규칙 제정안), 0 wiki/분석/외부 확인 대기.md, 0 wiki/쟁점/출장 이동시간과 근로시간.md, 0 wiki/log.md(이 항목). 1 documents_md·3 source_raw는 .gitignore 대상이라 제외

## [2026-12-15] ingest | 지역채널 커머스(ICT 규제샌드박스 임시허가) 쟁점 페이지 신설 | Claude Opus 5.5
- 승인: 사용자가 붙여 넣은 AI 작성 종합 보고서와 샌드박스 지정사례(bdSeq=1153)를 "검토하고, 위키 추가해줘" → 검토 보고(반영 목록 1~5, 1안) 뒤 사용자 "1~5번 반영"(2026-12-15)
- 원본 추가(2.4절, 목록 1): 3 source_raw/기타_raw/지역채널 커머스_raw/에 웹 게시물 HTML 2건(ICT 규제샌드박스 승인사례 딜라이브·씨엠비 2026.5.14. 게시, KCTV 제주방송 이용자 고지 2026.9.21. 게시)을 curl로 저장(내용 수정 없음, 내려받은 사본과 바이트 동일 확인). 첨부 PDF(임시허가증 2026-2호·이용자고지문)는 내려받지 않음
- 변환(6.7절): 1 documents_md/조직_md/지역채널 커머스/에 같은 이름의 .md 2건. 도구 BeautifulSoup get_text(본문 영역만, 줄 정리 외 수정 없음). 점검: 부가조건 1~9 연속, 깨진 글자 0
- schema(①등급): SOURCE_REGISTRY.yaml v1.79→v1.80, 새 id regional_commerce_md·raw_regional_commerce 추가(classification: public, 사용자 기본값(public)에 따름, classification_confirmed 적지 않음). 백업 Claude outputs/schema_backup/SOURCE_REGISTRY_1.79_20261215.yaml. vault_check.py --skip-verify 위반 0
- 생성(목록 2): [[지역채널 커머스]](정의·근거, 임시허가 부가조건 9개, 실증특례·임시허가 조건 비교, 상품판매방송규정 적용 범위 〔추론〕, 제도 경과, 쟁점 5개, 추가 확인 필요 7항목)
- 갱신: [[SO 지역채널 보도 범위]] 5절 링크 1줄(목록 3), [[상품판매방송규정 제2조]] 4절 관련 쟁점 1줄(목록 4), 쟁점/_index.md 등재(목록 5)
- 근거: 새 변환본 2건, 상품판매방송규정 제11호 기준본 변환본(제2조·제3조), 〔외부 자료〕 정책브리핑 2021.6.23., 서울경제 2023.5.31., 전자신문 2024.12.10.·2025.4.16.·2025.6.10., 뉴스핌 2025.4.14., 아시아경제 2026.5.6.·뉴시스 2026.5.22.(검색 결과 요약), 노션 「정리대기 > 지역 채널 커머스」 사용자 메모(2차 자료). 연합뉴스 3건은 접근 불가로 미확인
- 붙여 넣은 보고서에서 정정한 내용(위키에 반영하지 않음): 2024.12. 중재안을 4억 원 유지로 쓴 것(실제 10억 원·교환송출 허용), 실증특례 매출 기준을 "제한"으로 쓴 것("우선"), 2023년 이후 매출 자료가 없다고 쓴 것, 개인정보보호배상책임보험을 부가조건으로 쓴 것(KCTV 고지사항). 나무위키 출처는 쓰지 않음
- 독립 검증(6.2 9단계): 서브에이전트가 17개 항목(로컬 변환본 11, 웹 원문 6)을 대조. 불일치 0건, 문구 보충 4건(모두 본문 표현과 어긋나지 않아 수정 없음)
- lint: wiki_lint.py에서 sources_bad 1건(상품판매방송규정 중복본 경로) 지적 → 기준본 경로로 교체 후 재실행에서 이 페이지 관련 지적 0
- 재색인: reindex.request 생성
- 커밋 대상 파일: SOURCE_REGISTRY.yaml, 0 wiki/쟁점/지역채널 커머스.md, 0 wiki/쟁점/SO 지역채널 보도 범위.md, 0 wiki/쟁점/_index.md, 0 wiki/조문/상품판매방송규정 제2조.md, 0 wiki/log.md(이 항목). 1 documents_md·3 source_raw는 .gitignore 대상이라 제외

## [2026-12-15] fix | [[지역채널 커머스]] 7.3절에 CJ 전국 동일방송 추가 | Claude Opus 5.5
- 근거: 사용자 대화 "cj 도 전국 동일방송이야"(2026-12-15). 노션 메모의 CJ "회신 대기중"을 대신하는 사용자 제공 사실로 한 줄 추가. 'CJ'가 현 LG헬로비전을 가리킨다는 점은 〔추론〕으로 표시
- 독립 검증: 대조할 문서 출처가 없는 사용자 제공 한 줄이어서 하지 않음
- 재색인: reindex.request 생성
- 커밋 대상 파일: 0 wiki/쟁점/지역채널 커머스.md, 0 wiki/log.md(이 항목)

## [2026-12-16] update | [[지역채널 커머스]]에 방미통위 월별 연계 행사 인정 실무 추가 | Claude Opus 5.5
- 근거: 사용자가 대화에 첨부한 방미통위 공문 「2026년 12월 케이블TV 지역채널 커머스 방송서비스 연계 행사 인정 회신」 1쪽 화면 사진과 사용자 설명("매월 요청·승인, 사실상 연중 방송"), 요청 "위키 추가해줘"(2026-12-16). 사진은 자료창고에 저장하지 않았고, lint가 파일 경로 외 출처를 받지 않아 sources 머리말에는 넣지 않고 본문에 출처를 적음(12-15 CJ 항목과 같은 방식)
- 갱신: 2.4절 신설(월별 인정 절차, 회신 본문 2·3항 인용, 관련 근거 문서 5건), 요약 1줄, 6절 경과 4행(2023.8.24., 2025.3.31., 2025.7.9., 2026.11.24.~12.)과 2023.5. 행 보충(공문 5.25. vs 기사 5.26.), 7.4절 보완, 8절 확인 항목 1개(붙임 내용, 임시허가 전환 뒤에도 실증특례를 근거로 든 이유)
- 독립 검증: 출처가 대화 첨부 사진 1건이어서 하지 않음. 사진 판독값(문서번호·날짜)은 본문과 직접 대조함
- lint: wiki_lint.py에서 이 페이지 관련 지적 0(머리말 출처 제외 후)
- 재색인: reindex.request 생성
- 커밋 대상 파일: 0 wiki/쟁점/지역채널 커머스.md, 0 wiki/log.md(이 항목)

## [2026-12-17] ingest | 지역채널 커머스 임시허가증 16건 반영, 위반 시 적용 규정·법정제재 검토 | Claude Opus 5.5
- 승인: 사용자 "허가증 파일 모두 넣었어. 검토 후 반영하고, PDF 파일은 불필요하면 삭제하거나 적당한 곳으로 옮겨줘" → 검토 보고(반영 목록 1~6, PDF 16건 모두 보관안) 뒤 사용자 "전부 반영해줘"(2026-12-17)
- 변환(6.7절, 목록 2): 1 documents_md/조직_md/지역채널 커머스/임시허가증(2026-1호, 한국케이블TV방송협회).md, 임시허가증(2026-2호, (주)딜라이브).md. 스캔 PDF(텍스트 없음)라 PyMuPDF 300dpi → Tesseract OCR(kor, psm 6). 쪽 주석 p.1·p.2. 점검: 2쪽 모두 변환, 부가조건 1~9 연속. 고치지 않은 OCR 오류: MSO→'450'·'750', 커머스→'커매스', 매출→'매줄'(1호), 직인 부분 잡음
- 원본 이동(2.2절, 목록 1): 3 source_raw/_검토대기/ → 3 source_raw/기타_raw/지역채널 커머스_raw/임시허가증(2026-05-06)/ 16건(2026-1호 12, 2026-2호 4). 이동 전후 sha256 일치, 삭제 없음. 16건 부가조건 쪽 OCR 글자 일치율 98.6~100%(기준본 협회)
- 갱신(목록 3): [[지역채널 커머스]] 현재 요지 절 신설(본문 10,000자 초과, 5절 규칙), 요약문, 1절(발급 근거·발급자), 2.1절(유효기간 기산, 신청기업 16곳, 책임보험을 "조건이 아닌 고지사항"으로 쓴 줄 정정), 2.3절을 2.3.1~2.3.5로 재구성(심의 대상, 상품판매방송규정 근거 법정제재의 위법 소지, 방송심의규정 제63조 적용 구분, 정보통신융합법 제38조, 개선 방향, 판단은 〔추론〕), 2.4절(제38조와 제38조의3 차이), 3절(통계 대조), 4절(일반 법리), 5절(링크 3개), 6절(2026.5.6. 행), 8절(해소 2, 추가 4)
- 갱신(목록 4): [[방송심의규정 제63조]] 4절 관련 쟁점에 [[지역채널 커머스]] 추가. 쟁점/_index.md 한 줄 요약 수정
- 근거: 새 변환본 2건과 원본 이미지, 법령 MCP get_law_text(정보통신융합법 lawId 011902 제37조·제38조·제38조의3·제38조의4·제40조의2·제41조, 방송법 제32조·제33조·제100조, 모두 시행 2026.4.21. 판), 판례 get_decision_text 대법원 2025두33025, 방송심의규정 제8호 변환본(제3조·제14조·제50조·제63조), 의결서 제2019-04-0040호. 국가법령정보센터 웹 화면과의 동일성은 따로 확인하지 않음
- 통계(MCP query_decisions, 단위 CSV 행, 기본 범위 12,560행·제46조 1,351행 검증값 일치): content '지역채널 판매' 0행, 방송심의규정 제50조(csv 기준) 44행 중 SO 지역채널 안건 없음, 상품판매방송규정 2018~ '에스케이브로드밴드' 13행(확인한 1건은 SK스토아)
- 독립 검증(6.2 9단계): 서브에이전트가 새로 쓰거나 바꾼 줄 14개를 변환본·원본 이미지(4건)·법령 MCP·판례·의결서와 대조. 불일치 0건
- lint: wiki_lint.py(-X utf8) exit 0. 이 페이지들 관련 broken_links·broken_sources·sources_bad·summary_missing·summary_stale 0(처음 실행 때 summary_missing 1건 → 현재 요지 절 추가로 해소)
- 재색인: reindex.request 생성
- 커밋 대상 파일: 0 wiki/쟁점/지역채널 커머스.md, 0 wiki/쟁점/_index.md, 0 wiki/조문/방송심의규정 제63조.md, SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.80_20261217.yaml, 0 wiki/log.md(이 항목과 아래 schema 항목)

## [2026-12-17] schema | SOURCE_REGISTRY.yaml v1.80→v1.81: 지역채널 커머스 항목 notes 보완 | Claude Opus 5.5
- 등급: ②(기존 항목 notes 변경). 승인: 위 ingest 항목의 반영 목록 5번, 사용자 "전부 반영해줘"(2026-12-17)
- 변경: regional_commerce_md notes에 임시허가증 OCR 변환본 2건과 OCR 오류 안내, raw_regional_commerce notes에 하위 폴더 임시허가증(2026-05-06)/ 16건과 이동·대조 결과 추가. path·보안 필드 변경 없음. version·updated 갱신
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.80_20261217.yaml
- 검증: vault_check.py --skip-verify registry·csv 위반 0

## [2026-12-17] ingest | 사용자 제공 표 2건으로 문서 페이지 2개 신설(관할 사업자 연락처, 라디오 채널명) | Claude Opus 5.5
- 요청: 사용자 "이 내용 위키저장해줘"(대구사무소 관할 방송사업자별 실무자 연락처, 2026년 말 기준), "이 내용도 위키 추가"(지상파 라디오 채널명 허가 명칭·라디오심의팀 표기)(2026-12-17)
- 신설: [[대구사무소 관할 방송사업자 실무자 연락처]](classification: internal. 방송사 실무자 개인 휴대전화·이메일 포함, 8절 개인정보 규정의 민원인·출연자·제보자에는 해당하지 않으나 원격 제공을 막기 위해 internal), [[지상파 라디오 채널명(허가 명칭과 라디오심의팀 표기)]](KBS 76개 채널, 행 수 스크립트로 확인)
- 갱신: 문서/_index.md 2줄, [[심의안건 작성 방식]] 9절 관련 항목에 채널명 페이지 연결
- 원표에서 줄이 어긋난 곳(LG헬로·HCN 담당자와 번호 대응)은 〔추론〕으로 표시, 철자·이메일은 원표 그대로
- lint: wiki_lint.py에서 두 페이지의 sources_bad·broken_sources 2건(출처가 대화 붙여넣기라 로컬 경로 없음). 원문 보관 방식은 사용자 승인 대기
- 재색인: reindex.request 생성
- 커밋 대상 파일: 0 wiki/문서/대구사무소 관할 방송사업자 실무자 연락처.md, 0 wiki/문서/지상파 라디오 채널명(허가 명칭과 라디오심의팀 표기).md, 0 wiki/문서/_index.md, 0 wiki/쟁점/심의안건 작성 방식.md, 0 wiki/log.md(이 항목)

## [2026-12-17] ingest | 관할 사업자 대표자 표 점검·반영, 사용자 제공 표 3건 원문 보관 | Claude Opus 5.5
- 승인: 점검 보고의 반영안 1~3번에 사용자 "1~3번 모두 반영"(2026-12-17)
- 변환본 추가(6.7절, 반영안 3번): 1 documents_md/조직_md/대구사무소 관할 사업자/ 에 3건. 연락처·대표자 원표는 대화 붙여넣기 원문을 그대로 저장, 라디오 채널명 원표는 위키 표 76행에서 원표 형식(탭 구분, 행 순서, "한국방송공사 " 뒤 공백)으로 재구성. 내용 수정 없음, 원본 파일 없음
- 신설(반영안 1·2번): [[대구사무소 관할 방송사업자 방송국명·대표자]]. 공문 수신 명칭 줄 어긋남 9행 교정(KBS안동·포항, 안동·포항MBC, 라디오 5개사), 대표자 변경 확인 10곳(KBS 3, 대구CBS, 대구불교, 대구교통방송, SK브로드밴드), 확인 필요(LG헬로비전·HCN·포항극동·TBC), 미확인 나머지
- 근거: 경북매일 KBS 인사(2026-12-14, 원문 열람), 한국기자협회 대구CBS 인사, 불교신문, 이코노믹포스트(TBN), 뉴데일리(SK 인사), 네이트·데일리안(LG헬로비전), 비즈워치(HCN), 대구·포항극동방송 홈페이지(직접 열람), 매일신문(대구MBC 2024 취임). 웹 검색 요약만 본 기사는 본문에 근거 수준을 표시
- 갱신: [[대구사무소 관할 방송사업자 실무자 연락처]]·[[지상파 라디오 채널명(허가 명칭과 라디오심의팀 표기)]] sources를 새 변환본으로 교체, registry_id 기재, 대표자 페이지 링크. 문서/_index.md 1줄
- lint: wiki_lint.py exit 0(앞 항목의 sources_bad·broken_sources 2건 해소)
- 재색인: reindex.request 생성
- 커밋 대상 파일: 위 변환본 3건, 0 wiki/문서/대구사무소 관할 방송사업자 방송국명·대표자.md, 0 wiki/문서/대구사무소 관할 방송사업자 실무자 연락처.md, 0 wiki/문서/지상파 라디오 채널명(허가 명칭과 라디오심의팀 표기).md, 0 wiki/문서/_index.md, SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.81_20261217.yaml, 0 wiki/log.md(이 항목과 아래 schema 항목)

## [2026-12-17] schema | SOURCE_REGISTRY.yaml v1.81→v1.82: 대구사무소 관할 사업자 자료 3개 id 추가 | Claude Opus 5.5
- 등급: ①(새 id 추가). 폴더 항목 daegu_office_operators_md는 classification: internal(실무자 개인 연락처), classification_confirmed 미기재. 파일 단위 daegu_office_ceo_table_md·radio_channel_names_md는 public·confirmed·remote_allowed true로, 사용자 기본값(public)에 따름(개인정보 없음). 승인 발언: "1~3번 모두 반영"(2026-12-17)
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.81_20261217.yaml
- 검증: vault_check.py --skip-verify exit_reasons 없음

## [2026-12-18] update | [[지역채널 커머스]] 2.3.2절에 부관 설명 추가 | Claude Opus 5.5
- 근거: 사용자 "위 내용도 위키 반영해줘"(2026-12-18). 붙여 넣은 내용은 12-17 대화 답변(위반 시 적용 규정 검토, 허가증 검토 보고)으로, 12-17 ingest 때 2.3.1~2.3.5절·2.4절·현재 요지에 이미 반영되어 있음을 대조로 확인. 새로 더한 것은 부가조건의 행정법상 성격(부관) 한 줄뿐
- 갱신: 2.3.2절 2번에 「행정기본법」 제17조 제1항·제4항 인용과 〔추론〕(내용상 부담에 가까움), sources에 법령 MCP 행정기본법 제17조(시행 2026.3.19. 판, 조회일 2026-12-18), updated·현재 요지 기준일 12-18
- 독립 검증: 바꾼 줄이 1줄이고 법령 MCP 원문과 직접 대조했으므로 하지 않음
- 재색인: reindex.request 생성
- 커밋 대상 파일: 0 wiki/쟁점/지역채널 커머스.md, 0 wiki/log.md(이 항목)

## [2026-12-18] ingest | 한국기자협회 보도준칙·윤리강령 17건 재수집본으로 지침_md 교체 | Claude Opus 5.5
- 승인: 사용자 "검토/반영해줘"를 모호한 표현으로 보고 검토 보고(반영 목록 1~4)를 먼저 함 → 사용자 "1~4번 모두 반영"(2026-12-18). 2번(구본 이동)은 반영 중 `검토_md/_처리완료/`도 검색 대상(review_md)임을 확인해 다시 물었고, 사용자 "옮기고 중복본 등록"(2026-12-18)
- 자료: 바탕화면 `2026-12-18_한국기자협회_보도준칙_윤리강령_모음.md`(Antigravity/Gemini가 협회 웹페이지 17건 본문을 옮긴 2차 자료, public). 구본 `한국기자협회_보도준칙_자료목록 261001.md`와 단어 단위 비교 일치율 95.9%
- 원문 대조(web-fetch, journalist.or.kr p_num=20·26·11·12·25·5): 새 파일 쪽이 맞음. 국가아동권리보장원, 신용회복위원회 ☎1375, 성평등가족부, 자살예방 보도준칙 4.0 원칙1-3)·4) 설명문, 아동학대 기준 가.~마. 번호. 장애인 기준 전문의 "보호하고자 을 마련하였고"는 웹페이지 원문의 누락. 구본은 마약류 기준 본문이 두 번 들어 있었음. 17건 전체 줄 단위 대조는 하지 않음
- 추가(목록 1): 1 documents_md/지침_md/한국기자협회_보도준칙_윤리강령_모음 261218.md. 본문은 원본과 같고 머리말에 자료 성격·대조 범위·언론인 트라우마 가이드북 1.0 PDF 링크(구본에만 있던 항목) 3줄 추가
- 이동(목록 2, 2.2절): 구본 → 1 documents_md/검토_md/_처리완료/2026-12-18 한국기자협회 보도준칙/. 내용 변경·삭제 없음. 중복본 등록은 아래 schema 항목
- 갱신(목록 3): [[재난방송]] sources에 새 파일 추가, 6절 재난보도준칙 제11조 인용 괄호에 새 파일과 문언이 같다고 적음(제11조 대조 확인), updated 12-18
- lint: wiki_lint.py(-X utf8) exit 0. [[재난방송]] 관련 항목은 기존 비대칭 링크(_nonrecip)뿐
- 재색인: reindex.request 생성
- 커밋 대상 파일: 0 wiki/쟁점/재난방송.md, SOURCE_REGISTRY.yaml, Claude outputs/schema_backup/SOURCE_REGISTRY_v1.82_20261218.yaml, 0 wiki/log.md(이 항목과 아래 schema 항목). 1 documents_md/는 git 제외 폴더

## [2026-12-18] schema | SOURCE_REGISTRY.yaml v1.82→v1.83: 한국기자협회 보도준칙 구본 중복본 지정 | Claude Opus 5.5
- 등급: ②(review_md 경로 안의 파일 단위 중복본 지정, canonical: false·duplicate_of: guidelines·searchable: false). 승인: 사용자 "옮기고 중복본 등록"(2026-12-18)
- 변경: 새 id review_md_kja_codes_261001_dup 추가. ①등급 정정으로 guidelines notes의 웹페이지 본문 예시 파일명을 새 파일명으로 바꿈(구본이 지침_md에서 옮겨졌기 때문). version·updated 갱신
- 백업: Claude outputs/schema_backup/SOURCE_REGISTRY_v1.82_20261218.yaml
- 검증: vault_check.py --skip-verify registry·csv 위반 0, exit_reasons 없음
