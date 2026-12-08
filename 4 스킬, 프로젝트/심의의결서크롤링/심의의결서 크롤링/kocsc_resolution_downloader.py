"""방송미디어통신심의위원회 심의의결서 정기 수집.

Python 3.11 이상이 필요합니다.
최초 설치: python -m pip install requests beautifulsoup4 pymupdf
실행: python kocsc_resolution_downloader.py
선택 사항: --start YYYY-MM-DD --end YYYY-MM-DD --list
날짜 범위는 게시글 등록일 기준이며 시작일과 종료일을 모두 포함합니다.
수집 폴더와 상태 파일은 이 스크립트가 놓인 폴더를 기준으로 저장합니다.
"""

import argparse
from contextlib import contextmanager
import filecmp
import shutil
import sys
import tempfile
import zipfile
from datetime import date, datetime, timedelta
import json
import os
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import quote, unquote
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent
DEST = ROOT / "심의의결서"
STATE = ROOT / ".심의의결서_수집상태.json"
REPORT = ROOT / "심의의결서 OCR 자동 점검.md"
LOCK = ROOT / ".심의의결서_실행.lock"
BASE = "https://www.kocsc.or.kr"
LIST = BASE + "/cop/bbs/selectBoardList.do"
ARTICLE = BASE + "/cop/bbs/selectBoardArticle.do"
FILE = BASE + "/cmm/fms/FileDown.do"
BOARD = "ResoultionLetter_main"
POST = re.compile(r"""fn_inqire_notice\(\s*['"](\d+)['"]\s*,\s*['"]ResoultionLetter_main['"]\s*\)""")
ATTACH = re.compile(r"""fn_downFile\(\s*['"]([A-Za-z0-9_-]+)['"]\s*,\s*['"](\d+)['"]\s*\)""")
FILENAME = re.compile(r"""(?:^|;)\s*filename(\*)?\s*=\s*(?:"([^"]+)"|([^;]+))""", re.I)
RETRY_STATUS = {429, 500, 502, 503, 504}
LOCAL = threading.local()
REQUEST_LOCK = threading.Lock()
NEXT_REQUEST = 0.0


def session():
    if not hasattr(LOCAL, "session"):
        LOCAL.session = requests.Session()
        LOCAL.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) "
                          "Chrome/125.0.0.0 Safari/537.36",
            "Referer": BASE,
            "Accept-Encoding": "identity",
        })
    return LOCAL.session


def request(url, params, stream=False):
    global NEXT_REQUEST
    with REQUEST_LOCK:
        time.sleep(max(0, NEXT_REQUEST - time.monotonic()))
        NEXT_REQUEST = time.monotonic() + 0.20
    response = session().get(url, params=params, timeout=(12, 40), stream=stream)
    if response.status_code == 429:
        retry_after = response.headers.get("Retry-After", "")
        with REQUEST_LOCK:
            NEXT_REQUEST = max(NEXT_REQUEST, time.monotonic() + (int(retry_after) if retry_after.isdecimal() else 20))
    return response


def retry(action):
    for attempt in range(3):
        try:
            return action()
        except (requests.ConnectionError, requests.Timeout, requests.exceptions.ChunkedEncodingError):
            if attempt == 2:
                raise
        except requests.HTTPError as exc:
            if exc.response.status_code not in RETRY_STATUS or attempt == 2:
                raise
        time.sleep(2 ** attempt)


def html(url, params):
    def fetch():
        with request(url, params) as response:
            response.raise_for_status()
            if "/block.html" in response.url:
                raise RuntimeError("Site returned block.html")
            return BeautifulSoup(response.content, "html.parser", from_encoding="utf-8")
    return retry(fetch)


def attachment_links(scope):
    links = {}
    for link in scope.find_all("a", onclick=ATTACH):
        pair = ATTACH.search(link["onclick"]).groups()
        links[pair] = link.get_text(" ", strip=True)
    return links


def board_page(page):
    doc = html(LIST, {"bbsId": BOARD, "pageIndex": page})
    info = doc.select_one(".page-info-item")
    counts = re.search(r"총\s*(\d[\d,]*)\s*건\s*\[\s*(\d+)\s*/\s*(\d+)", info.get_text(" ", strip=True)) if info else None
    if not counts or int(counts[2]) != page:
        raise RuntimeError(f"Could not verify board page {page}")
    posts = []
    for link in doc.find_all("a", onclick=POST):
        row = link.find_parent("tr")
        number = row.find("td").get_text(strip=True)
        if not number.isdecimal():
            raise RuntimeError(f"Unexpected post number on page {page}: {number!r}")
        post_id = POST.search(link["onclick"])[1]
        cell = row.select_one("td.atta")
        attachments = attachment_links(cell) if cell else {}
        count_input = cell.select_one('input[name="fileListCnt"]') if cell else None
        dates = [td.get_text(strip=True) for td in row.find_all("td", recursive=False)
                 if re.fullmatch(r"\d{4}-\d{2}-\d{2}", td.get_text(strip=True))]
        if len(dates) != 1:
            raise RuntimeError(f"게시글 {post_id}의 등록일을 확인하지 못했습니다.")
        count = int(count_input["value"]) if count_input else len(attachments)
        if count != len(attachments) or not attachments:
            detail = html(ARTICLE, {"bbsId": BOARD, "nttId": post_id})
            detail_links = attachment_links(detail)
            if not detail.select_one("h1, h2, h3") or not set(attachments) <= set(detail_links) or len(detail_links) < count:
                raise RuntimeError(f"Attachment count differs for post {post_id}")
            attachments = detail_links
        posts.append({
            "number": int(number),
            "id": post_id,
            "date": date.fromisoformat(dates[0]),
            "title": link.get_text(" ", strip=True),
            "files": [{"id": pair[0], "seq": pair[1], "name": name} for pair, name in attachments.items()],
        })
    return int(counts[1].replace(",", "")), int(counts[3]), posts


def discover(pool):
    total, pages, posts = board_page(1)
    pending = [pool.submit(board_page, page) for page in range(2, pages + 1)]
    for i, future in enumerate(as_completed(pending), 2):
        found_total, found_pages, found = future.result()
        if (found_total, found_pages) != (total, pages):
            raise RuntimeError("Board counts changed while crawling")
        posts.extend(found)
        if i % 10 == 0 or i == pages:
            print(f"게시판 {i}/{pages}페이지 확인", flush=True)
    if len(posts) != total or len({post["id"] for post in posts}) != total or {post["number"] for post in posts} != set(range(1, total + 1)):
        raise RuntimeError(f"Post count mismatch: expected {total}, parsed {len(posts)}")
    posts.sort(key=lambda post: post["number"], reverse=True)
    return posts


def safe_name(header, fallback):
    fields = list(FILENAME.finditer(header))
    field = next((field for field in fields if field[1]), fields[0] if fields else None)
    if field:
        name = field[2] or field[3]
        if field[1] and "'" in name:
            encoding, _, name = name.split("'", 2)
            name = unquote(name, encoding=encoding or "utf-8")
        else:
            name = unquote(name)
    else:
        name = fallback
    name = re.sub(r'[\x00-\x1f<>:"/\\|?*]', "_", name).strip(" .")
    stem, suffix = os.path.splitext(name)
    return stem[:110].rstrip(" .") + suffix[:15]


YR=r"20\d\d"
YEARROUND=re.compile(rf"({YR})\s*(?:[-_–−.]\s*(?:제\s*)?|\s*년\s*(?:제\s*)?)(\d{{1,2}})(?=\s*(?:차\b|[-_,~～)]|\s|$))")
ROUND=re.compile(r"(?:제\s*)?(\d{1,2})\s*차")
cats=[("지상파텔레비전",r"지상파\s*(?:텔레비[전젼]|TV|티브이)"),("지상파라디오",r"지상파\s*(?:라디오|R\b)"),("지상파방송",r"지상파(?:\s*방송)?"),("유료방송1",r"유료방송\s*(?:심의\s*)?1"),("유료방송2",r"유료방송\s*(?:심의\s*)?2"),("유료방송",r"유료\s*방송"),("방송광고",r"방송\s*광고"),("상품판매방송",r"상품\s*판매\s*방송|홈쇼핑"),("종합편성채널",r"종합\s*편성\s*채널"),("종편보도채널",r"종편\s*(?:[·ㆍ/]\s*)?보도\s*채널"),("전문편성채널",r"전문\s*편성\s*채널"),("연예오락채널",r"연예\s*오락\s*채널"),("정보교양채널",r"정보\s*교양\s*채널"),("통신",r"통신"),("보도채널",r"보도\s*채널")]
def categories(text):
    text=re.sub(r"방송광고심의팀\s*[_-]\s*상품판매방송","상품판매방송",text)
    found=[]
    for label,pattern in cats:
        if re.search(pattern,text,re.I):
            text=re.sub(pattern," ",text,flags=re.I)
            found.append(label)
    return found

# 최초 정리본의 게시글 번호와 고유 ID 대응. 사이트의 게시글 번호가 바뀌어도 기존 파일을 찾습니다.
LEGACY_POST_IDS = """
3125 3145 3194 3195 3196 3197 3237 3265 3266 3287 3288 3290 3292 3293 3294 3295 3296 3297 3298 3299 3300
3301 3317 3318 3402 3403 3404 3405 3419 3420 3436 3449 3478 3490 3493 3494 3526 3530 3531 3532 3533 3537
3538 3539 3547 3548 3563 3564 3590 3591 3609 3733 3752 3807 3828 3888 3889 3903 4179 4180 4181 4182 4183
4184 4185 4186 4187 4253 4254 4255 4387 4388 4389 4390 4391 4440 4666 4667 4680 4681 4682 4683 4706 4707
4792 4793 4794 5018 5019 5020 5021 5025 5028 5029 5040 5041 5042 5043 5045 5046 5047 5250 5251 5257 5275
5276 5304 5305 5306 5307 5330 5350 5363 5370 5371 5372 5387 5404 5408 5430 5431 5443 5444 5463 5468 5506
5507 5510 5512 5539 5540 5541 5556 5557 5588 5592 5612 5620 5621 5622 5630 5663 5664 5665 5667 5746 5760
5761 5762 5763 5765 5767 5768 5769 5810 5835 5836 5868 5869 5870 5871 5872 5873 5876 5926 5927 5931 5989
6011 6016 6036 6040 6081 6092 6163 6189 6190 6191 6192 6204 6205 6206 6207 6208 6209 6210 6233 6234 6243
6274 6300 6321 6353 6354 6355 6356 6357 6360 6361 6362 6377 6388 6389 6390 6391 6393 6408 6430 6445 6459
6461 6503 6504 6526 6527 6528 6535 6548 6549 6550 6551 6614 6625 6626 6628 6629 6632 6633 6638 6654 6655
6656 6657 6668 6677 6680 6701 6737 6743 6745 6759 6769 6770 6771 6779 6781 6784 6810 6813 6826 6827 6930
6951 6953 7019 7086 7092 7093 7100 7101 7102 7103 7125 7138 7139 7155 7183 7229 7249 7250 7276 7311 7318
7321 7343 7365 7383 7384 7395 7396 7468 7476 7479 7487 7499 7502 7518 7536 7537 7538 7577 7644 7645 7646
7647 7724 7729 7730 7746 7747 7755 7817 7878 7879 7985 7997 8000 8001 8003 8004 8005 8006 8007 8008 8009
8077 8128 8142 8164 8201 8313 8316 8466 8577 8673 8715 8739 8751 8773 8787 8789 8790 8817 8818 8824 8825
8826 8849 8874 8879 8888 8914 8915 8916 8936 8938 8961 8962 8964 8979 8993 8994 8997 9015 9016 9064 9086
9087 9088 9100 9109 9150 9162 9192 9230 9247 9248 9249 9252 9253 9254 9255 9274 9276 9277 9285 9286 9287
9288 9290 9330 9347 9363 9391 9393 9428 9429 9430 9431 9432 9433 9434 9437 9438 9440 9451 9513 9514 9515
9526 9527 9581 9594 9595 9596 9598 9599 9600 9642 9644 9658 9688 9707 9719 9748 9749 9750 9788 9831 9832
9853 9857 9892 9912 9937 9943 9944 9945 9946 9947 9958 9959 9977 9978 9989 10000 10014 10015 10034 10035
10036 10040 10047 10063 10069 10079 10080 10115 10125 10126 10151 10172 10198 10205 10206 10207 10216
10223 10225 10256 10285 10302 10332 10338 10348 10349 11198 11199 11202 11222 11223 11224 11226 11228
11231 11232 11233 11234 11284 11288 11310 11332 11341 11352 11367 11406 11407 11408 11409 11410 11411
11412 11413 11414 11415 11416 11417 11418 11419 11426 11427 11428 11429 11514 11515 11571 11572 11578
11579 11580 11645 11689 11690 11733 11734 11735 11736 11737 11738 11739 12166 12167 12168 12169 12170
12172 12181 12242 12243 12244 12272 12273 12274 12275 12276 12285 12423 12424 12528 12529 12530 12531
12532 12566 12567 12568 12583 12584 12587 12588 12589 12639 12640 12649 12650 12651 12652 12653 12717
12725 12727 12762 12765 12766 12767 12768 12769 12786 12827 12867 12876 12890 12892 12928 12929 12930
12935 13007 13129 13130 13131 13132 13146 13147 13148 13149 13150 13161 13164 13165 13169 13170 13247
13253 13287 13288 13363 13379 13423 13436 13437 13515 13519 13520 13522 13642 13643 13681 13687 13695
13699 13700 13710 13711 13712 13728 13821 13837 13838 13906 13907 13929 13930 13931 13932 13933 13934
13985 14015 14027 14131 14132 14147 14148 14149 14150 14151 14207 14279 14280 14300 14312 14313 14316
14352 14389 14392 14393 14469 14470 14471 14522 14523 14530 14531 14543 14551 14575 14576 14609 14696
14697 14744 14758 14780 14802 14850 14867 14868 14869 14915 14919 14920 14963 14974 14975 15027 15028
15029 15068 15100 15119 15120 15121 15122 15140 15141 15149 15150 15170 15171 15254 15255 15282 15283
15284 15289 15411 15412 15416 15423 15450 15451 15452 15494 15495 15498 15503 15521 15522 15523 15525
15581 15587 15590 15607 15608 15652 15654 15655 15656 15657 15709 15710 15712 15734 15765 15766 15767
16273 16317 16321 16323 16440 16449 16475 16478 16482 16496 16522 16570 16571 16582 16633 16639 16640
16652 16654 16657 16666 16686 16719 16763 16773 16774 17799 17890 17891 17892 17895 17915 17944 17959
18022 18024 18026 18074 18075 18077 18078 18079 18102 18155 18159 18218 18220 18229 18232 18272 18273
18285 18309 18310 18381 18382 18383 18421 18422 18423 18424 18469 18475 18476 18477 18478 18506 18507
18510 18554 18594 18647 18693 18703 18704 18707 18710 18714 18743 18817 18823 18843 18905 18906 18911
18920 18971 19025 19029 19065 19066 19068 19080 19081 19083 19095 19109 19158 19194 19196 19268 19269
19270 19336 19408 19514 19562 19563 19607 19618 19619 19622 19627 19632 19672 19673 19676 19677 19745
19746 19749 20031 20078 20093 20100 20101 20131 20724 20777 20799 20869 20870 20871 20971 21285
""".split()
LEGACY_NUMBERS = {post_id: number for number, post_id in enumerate(LEGACY_POST_IDS, 1)}
LEGACY_ZIP_MEMBERS = {'7817:0': 3, '7502:0': 11, '8993:0': 3, '8994:0': 11}


def korea_today():
    try:
        return datetime.now(ZoneInfo("Asia/Seoul")).date()
    except ZoneInfoNotFoundError:
        from datetime import timezone
        return datetime.now(timezone(timedelta(hours=9))).date()


def read_date(label, supplied, default):
    if supplied:
        return date.fromisoformat(supplied)
    while True:
        entered = input(f"{label} (YYYY-MM-DD, 기본값 {default}): ").strip()
        try:
            return date.fromisoformat(entered) if entered else default
        except ValueError:
            print("날짜를 YYYY-MM-DD 형식으로 입력하세요.")


def attachment_key(post, attachment):
    return f"{post['id']}:{attachment['id']}:{attachment['seq']}"


def existing_legacy_files(post, attachment, known_names):
    number = LEGACY_NUMBERS.get(post["id"])
    if number is None:
        return []
    seq = attachment["seq"]
    suffix = f"{number:04d}-{seq}"
    archive_size = LEGACY_ZIP_MEMBERS.get(f"{post['id']}:{seq}")
    if archive_size:
        members = [known_names.get(f"{suffix}-{member:02d}", []) for member in range(1, archive_size + 1)]
        return [path for paths in members for path in paths] if all(len(paths) == 1 for paths in members) else []
    return known_names.get(suffix, []) or known_names.get(f"{number:04d}", [])


def normalize_name(source, post, attachment, member=None):
    source = safe_name("", source)
    stem, ext = os.path.splitext(source)
    label = stem or "첨부파일"
    title = post["title"]
    source_round = YEARROUND.search(stem)
    title_round = YEARROUND.search(title)
    original_round = ROUND.search(stem)
    title_round_only = ROUND.search(title)
    notes = []
    when = source_round or title_round
    if source_round and title_round and source_round.groups() != title_round.groups():
        a = (source_round[1], int(source_round[2]))
        b = (title_round[1], int(title_round[2]))
        if a != b and member is None and len(post["files"]) == 1:
            notes.append("기존 파일명과 게시글 제목의 회차가 다릅니다. 기존 파일명 회차를 적용했습니다.")
    if when:
        year, round_number = when[1], int(when[2])
        if not source_round and original_round and (member is not None or len(post["files"]) > 1):
            round_number = int(original_round[1])
    elif original_round or title_round_only:
        year = str(post["date"].year)
        round_number = int((original_round or title_round_only)[1])
        notes.append("연도는 게시글 등록연도를 적용했습니다.")
    else:
        year = str(post["date"].year)
        round_number = None
        notes.append("회의 회차를 확인해 주세요. 파일명 연도는 게시글 등록연도입니다.")
    name = f"{year}년 제{round_number:02d}차" if round_number is not None else f"{year}년 회차미상"
    name += " 전체회의 의결서"
    from_title, from_file = categories(title), categories(stem)
    topics = from_title or from_file
    if from_file and from_title and set(from_file).isdisjoint(from_title):
        topics = from_file
        notes.append("기존 파일명과 게시글 제목의 부문이 다릅니다. 기존 파일명 부문을 적용했습니다.")
    elif from_file and set(from_file) < set(from_title) and (len(post["files"]) > 1 or member is not None):
        if "방송광고심의팀)" not in stem:
            topics = from_file
    if topics:
        name += " - " + "·".join(topics)
    else:
        notes.append("심의 부문을 확인해 주세요.")
    if not topics or round_number is None:
        name += f" ({label[:65]})"
    elif "과징금" in stem:
        name += " (과징금)"
    case = re.search(rf"{YR}\s*-\s*\d{{1,2}}\s*-\s*\d{{3,4}}(?:\s*~\s*\d{{3,4}})?\s*호", stem)
    if case:
        name += f" (의결번호 {re.sub(r' +', '', case[0])})"
    number = LEGACY_NUMBERS.get(post["id"], post["number"])
    tag = f"{number:04d}-{attachment['seq']}"
    if member is not None:
        tag += f"-{member:02d}"
    return f"{name} [{tag}]{ext.lower() or '.bin'}", notes


def fetch_attachment(attachment, staged):
    def fetch():
        with request(FILE, {"atchFileId": attachment["id"], "fileSn": attachment["seq"]}, stream=True) as response:
            response.raise_for_status()
            disposition = response.headers.get("Content-Disposition", "")
            if "/block.html" in response.url or not disposition or "text/html" in response.headers.get("Content-Type", "").lower():
                raise RuntimeError("파일 대신 사이트 안내 페이지가 반환되었습니다.")
            name = safe_name(disposition, attachment["name"] or f"첨부파일_{attachment['seq']}")
            with staged.open("wb") as out:
                for chunk in response.iter_content(chunk_size=256 * 1024):
                    out.write(chunk)
                size = out.tell()
            expected = response.headers.get("Content-Length")
            if not size or (expected and size != int(expected)):
                raise requests.exceptions.ChunkedEncodingError("수신한 파일 크기가 예상과 다릅니다.")
            return name
    return retry(fetch)


def page_ranges(pages):
    ranges = []
    for page in pages:
        if ranges and ranges[-1][1] == page - 1:
            ranges[-1][1] = page
        else:
            ranges.append([page,page])
    return ", ".join(str(a) if a == b else f"{a}~{b}" for a,b in ranges)


def inspect_pdf(path):
    import pymupdf
    try:
        with pymupdf.open(path) as pdf:
            if pdf.needs_pass or not len(pdf):
                return "추출 실패", "암호로 보호되었거나 페이지가 없습니다."
            total = len(pdf)
            short = []
            for n, page in enumerate(pdf, 1):
                if sum(ch.isalnum() for ch in page.get_text()) < 20:
                    short.append(n)
            if len(short) == total:
                return "전체 본문 추출 어려움", f"전체 {total}쪽"
            dense, visible = [], []
            for n in short:
                page = pdf[n-1]
                largest = max(((pymupdf.Rect(image["bbox"]) & page.rect).get_area()
                               for image in page.get_image_info()), default=0)
                if largest >= page.rect.get_area() * 0.35:
                    dense.append(n)
                    continue
                pix = page.get_pixmap(matrix=pymupdf.Matrix(.22, .22), colorspace=pymupdf.csGRAY, alpha=False)
                pixels = pix.samples
                dark = sum(value < 235 for value in pixels)
                if dark < max(5, len(pixels) * .00015):
                    continue
                rows = (pixels[y * pix.width:(y + 1) * pix.width] for y in range(pix.height // 8, 7 * pix.height // 8))
                text_rows = sum(sum(value < 205 for value in row) >= max(3, pix.width // 45) for row in rows)
                if text_rows >= 12 and dark >= len(pixels) * .006:
                    dense.append(n)
                else:
                    visible.append(n)
            if dense:
                note = f"{page_ranges(dense)}쪽 / 전체 {total}쪽"
                if visible:
                    note += f" (추가 육안 확인 {page_ranges(visible)}쪽)"
                return "일부 본문 추출 어려움", note
            if visible:
                return "육안 확인", f"{page_ranges(visible)}쪽 / 전체 {total}쪽"
    except Exception as exc:
        return "추출 실패", str(exc)
    return "", ""


def stage_files(raw, filename, scratch):
    if Path(filename).suffix.lower() != ".zip":
        return [(None, filename, raw)]
    with zipfile.ZipFile(raw, metadata_encoding="cp949") as archive:
        members = [item for item in archive.infolist() if not item.is_dir()]
        if not members:
            return [(None, filename, raw)]
        staged = []
        for member, item in enumerate(members, 1):
            path = scratch / f"member-{member}"
            name = item.filename.replace("\\", "/").rsplit("/", 1)[-1]
            with archive.open(item) as source, path.open("xb") as output:
                shutil.copyfileobj(source, output)
            staged.append((member, name, path))
        return staged


def collect_attachment(post, attachment):
    with tempfile.TemporaryDirectory(prefix=".심의의결서-", dir=ROOT) as staging:
        scratch = Path(staging)
        raw = scratch / "download"
        original_name = fetch_attachment(attachment, raw)
        records = []
        moves = []
        for member, source, stage in stage_files(raw, original_name, scratch):
            name, notes = normalize_name(source, post, attachment, member)
            destination = DEST / name
            if destination.exists() and not filecmp.cmp(destination, stage, shallow=False):
                destination = destination.with_name(f"{destination.stem} (게시글 ID {post['id']}){destination.suffix}")
            present = destination.exists()
            if present and not filecmp.cmp(destination, stage, shallow=False):
                raise FileExistsError(f"내용이 다른 파일이 이미 있습니다: {destination.name}")
            suffix = destination.suffix.lower()
            if suffix == ".pdf":
                with stage.open("rb") as stream:
                    if b"%PDF-" not in stream.read(1024):
                        raise ValueError(f"PDF 헤더가 없습니다: {source}")
                    stream.seek(max(0, stage.stat().st_size - 65536))
                    if b"%%EOF" not in stream.read():
                        raise ValueError(f"PDF 끝 표시가 없습니다: {source}")
                status, pages = inspect_pdf(stage)
            elif suffix in {".hwp", ".hwpx"}:
                status, pages = "별도 확인", "한글 문서"
            else:
                status, pages = "별도 확인", f"파일 형식 {suffix}"
            records.append({"name": destination.name, "size": stage.stat().st_size,
                            "status": status, "pages": pages, "notes": notes, "source": source})
            if not present:
                moves.append((stage, destination))
        moved = []
        try:
            for source, destination in moves:
                # Staging and the destination are on the same drive.
                if os.name == "nt":
                    source.rename(destination)
                else:
                    os.link(source, destination)
                moved.append(destination)
        except BaseException:
            for destination in reversed(moved):
                destination.unlink()
            raise
    return records


def replace_text(path, text):
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as out:
        staged = Path(out.name)
        out.write(text)
    try:
        staged.replace(path)
    finally:
        staged.unlink(missing_ok=True)


def matching_file(record):
    path = DEST / record["name"]
    return path.parent == DEST and path.is_file() and path.stat().st_size == record["size"]


def write_report(state, failures):
    records = sorted((r for group in state.values() for r in group if matching_file(r)), key=lambda r: r["name"])
    notes = [r for r in records if r.get("status") or r.get("notes")]
    lines = [
        "# 심의의결서 OCR 자동 점검", "",
        f"최근 실행일 {korea_today()} / 이 스크립트로 점검한 파일 {len(records)}개", "",
        "추출된 문자·숫자가 20개 미만인 페이지를 기준으로 본문 추출이 어려운 자료를 표시했습니다.",
        "육안 확인 항목에는 도장이나 서명만 있는 페이지가 포함될 수 있습니다.",
        "최초 정리본의 점검 결과는 기존 OCR 및 파일명 확인 목록에서 확인할 수 있습니다.", "",
        "| 파일 | 점검 결과 | 해당 페이지 및 메모 |", "| --- | --- | --- |",
    ]
    for record in notes:
        name = record["name"]
        label = name.replace("[", r"\[").replace("]", r"\]")
        link = f"[{label}](./{quote(DEST.name)}/{quote(name)})"
        details = " / ".join(filter(None, [record.get("pages"), *record.get("notes", [])]))
        lines.append(f"| {link} | {record.get('status') or '파일명 확인'} | {details.replace('|', '/').replace(chr(10), ' ')} |")
    if not notes:
        lines.extend(["", "확인 항목이 없습니다."])
    if failures:
        lines.extend(["", "## 이번 실행에서 저장하지 못한 첨부", ""])
        lines.extend(f"- {failure}" for failure in failures)
    replace_text(REPORT, "\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser(description="심의의결서 첨부파일을 등록일 범위로 수집합니다.")
    parser.add_argument("--start", help="등록 시작일 YYYY-MM-DD")
    parser.add_argument("--end", help="등록 종료일 YYYY-MM-DD")
    parser.add_argument("--list", action="store_true", help="저장 없이 대상 게시글과 첨부 수만 표시")
    args = parser.parse_args()
    today = korea_today()
    start = read_date("시작일", args.start, today - timedelta(days=30))
    end = read_date("종료일", args.end, today)
    if start > end:
        parser.error("시작일은 종료일보다 늦을 수 없습니다.")
    if not args.list:
        import pymupdf  # Check availability before downloading.

    with ThreadPoolExecutor(max_workers=6) as pool:
        posts = [post for post in discover(pool) if start <= post["date"] <= end]
    tasks = [(post, attachment) for post in posts for attachment in post["files"]]
    print(f"{start}~{end} 등록 게시글 {len(posts)}건, 첨부 {len(tasks)}개")
    if args.list:
        for post in posts:
            print(f"{post['date']}  {post['title']}  (첨부 {len(post['files'])}개)")
        return 0
    if not tasks:
        return 0

    with collection_lock():
        return save_tasks(tasks)


@contextmanager
def collection_lock():
    # The OS releases this lock even if the script is stopped.
    with LOCK.open("a+b") as lock:
        lock.seek(0)
        if os.name == "nt":
            import msvcrt
            try:
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            except OSError as exc:
                raise RuntimeError("이미 다른 수집 작업이 실행 중입니다.") from exc
        else:
            import fcntl
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as exc:
                raise RuntimeError("이미 다른 수집 작업이 실행 중입니다.") from exc
        yield


def save_tasks(tasks):
    DEST.mkdir(exist_ok=True)
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    known_names = {}
    tracked_names = {record["name"] for records in state.values() for record in records}
    for path in DEST.iterdir():
        match = re.search(r"\[(\d{4,}(?:-\d+){0,2})\]$", path.stem)
        if path.is_file() and path.stat().st_size and match and path.name not in tracked_names:
            known_names.setdefault(match[1], []).append(path)
    saved = skipped = 0
    failures = []
    for post, attachment in tasks:
        key = attachment_key(post, attachment)
        old_records = state.get(key, [])
        if old_records and all(map(matching_file, old_records)):
            skipped += 1
            continue
        if not old_records and existing_legacy_files(post, attachment, known_names):
            skipped += 1
            continue
        try:
            records = collect_attachment(post, attachment)
        except (OSError, ValueError, RuntimeError, requests.RequestException, zipfile.BadZipFile) as exc:
            failure = f"게시글 {post['id']} / 첨부 {attachment['seq']} / {exc}"
            failures.append(failure)
            print(f"오류: {failure}", flush=True)
            continue
        state[key] = records
        replace_text(STATE, json.dumps(state, ensure_ascii=False, indent=2))
        saved += 1
        for record in records:
            print(f"저장: {record['name']}", flush=True)
    if saved or failures or state:
        write_report(state, failures)
    print(f"첨부 저장 {saved}개, 기존 첨부 {skipped}개, 실패 {len(failures)}개")
    return int(bool(failures))


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (RuntimeError, ValueError, requests.RequestException, OSError) as exc:
        print(f"실행 오류: {exc}", file=sys.stderr)
        raise SystemExit(1)
    except KeyboardInterrupt:
        print("\n중단했습니다. 다음 실행에서 완료한 첨부는 건너뜁니다.", file=sys.stderr)
        raise SystemExit(130)


