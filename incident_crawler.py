# -*- coding: utf-8 -*-
"""보안사고 최근 공시 일일 수집기(incident_crawler.py).

수집 원칙
  1) 기관·규제기관의 공식 공시를 1차 근거로 삼는다(개인정보위·KISA 보도자료, FTC 보도자료,
     SEC EDGAR 8-K 중대 사이버 사고(Item 1.05), EDPB 뉴스, ICO 집행 목록).
  2) 언론 RSS(The Hacker News·BleepingComputer·Dark Reading)는 '발견'과 '원문 링크 연결'
     용도로만 쓴다. 본문을 저장하거나 화면에 옮기지 않고 제목·링크·발행일만 남긴다.
     재사용·AI 처리 허용 출처는 NEWS_REUSE_ALLOWED 로 따로 관리한다.
  3) KISA 의 일반 취약점·보안업데이트 경보, 벤더 보안 공지, 패치 공지는 '사고'가 아니므로
     수집 대상에서 제외한다(ADVISORY_PATTERN). 실제 침해사고·과징금·공식 처분만 남긴다.
  4) 최초 공개일(first_seen_at)과 후속 갱신(updated_at)을 구분하고, 사건번호·공식 URL
     기준으로 중복을 제거한다.
  5) EXAONE 은 근거가 있는 필드의 문장 다듬기에만 쓰고, 캐시 키에 문서 내용 해시를 넣는다.
     429/수집 실패 시 기존 검증본과 정형 요약을 유지하고 마지막 성공 시각을 기록한다.

산출물: incidents_feed.json (build_incidents_html.py 가 읽는다)

실행:
  python3 incident_crawler.py                 # 수집 + 요약 다듬기(최대 4회 호출)
  python3 incident_crawler.py --no-ai         # 수집만
  python3 incident_crawler.py --max-ai 2 --window-days 45
  python3 incident_crawler.py --dry-run       # 파일을 쓰지 않고 결과만 출력
"""
import argparse
import csv
import email.utils
import hashlib
import html
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

import ai_usage  # 호출·토큰 계측 및 일일 예산/서킷 브레이커
import exaone_client

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FEED_PATH = os.path.join(BASE_DIR, "incidents_feed.json")
CACHE_PATH = os.path.join(BASE_DIR, "incidents_ai_cache.json")
ENV_FILE = os.path.join(BASE_DIR, ".env")

KST = timezone(timedelta(hours=9))
MODEL = "k-exaone_v2.5"
MAX_ITEMS = 40

# 기관 사이트는 봇 차단이 잦아, 연락처가 담긴 식별 가능한 UA 를 쓴다(SEC·FTC 둘 다 요구).
UA = "InfosecArchiveBot/1.0 (contact@bling9513.example)"

# 언론사 중 본문 재사용·AI 처리를 허용한 곳만 별도 표시한다. 나머지는 제목·링크만 쓴다.
NEWS_REUSE_ALLOWED = {
    "thehackernews": False,
    "bleepingcomputer": False,
    "darkreading": False,
    "boannews": False,
    "dailysecu": False,
}

SOURCES = [
    {"id": "pipc", "label": "개인정보보호위원회 보도자료", "kind": "official", "country": "KR"},
    {"id": "kisa", "label": "한국인터넷진흥원(KISA) 보도자료", "kind": "official", "country": "KR"},
    {"id": "ftc", "label": "미국 FTC 보도자료", "kind": "official", "country": "US"},
    {"id": "sec8k", "label": "SEC EDGAR 8-K 중대 사이버 사고", "kind": "official", "country": "US"},
    {"id": "edpb", "label": "유럽 개인정보보호위원회(EDPB) 뉴스", "kind": "official", "country": "EU"},
    {"id": "ico", "label": "영국 ICO 집행(과징금) 목록", "kind": "official", "country": "GB"},
    {"id": "thehackernews", "label": "The Hacker News", "kind": "news", "country": "US"},
    {"id": "bleepingcomputer", "label": "BleepingComputer", "kind": "news", "country": "US"},
    {"id": "darkreading", "label": "Dark Reading", "kind": "news", "country": "US"},
    {"id": "boannews", "label": "보안뉴스", "kind": "news", "country": "KR"},
    {"id": "dailysecu", "label": "데일리시큐", "kind": "news", "country": "KR"},
]

SOURCE_LABEL = {s["id"]: s["label"] for s in SOURCES}
SOURCE_KIND = {s["id"]: s["kind"] for s in SOURCES}

# 사고·처분으로 볼 수 있는 신호 / 사고가 아닌 공지(경보·패치·취약점 목록) 신호
#   가격 투명성·표시광고 같은 일반 소비자 집행은 '보안·개인정보 사고'가 아니므로,
#   보안·개인정보 맥락어가 제목에 있을 때만 싣는다.
INCIDENT_TERMS = re.compile(
    r"(유출|침해|해킹|랜섬|과징금|제재|처분|breach|hack|ransom|cyber|leak|expos|"
    r"unlawful access|data security|security incident|intrusion|compromise|stolen|"
    r"phishing|privacy|personal data|gdpr)", re.I)
ADVISORY_PATTERN = re.compile(
    r"(보안\s*업데이트|보안업데이트|취약점\s*경보|긴급\s*보안\s*공지|패치\s*공지|"
    r"patch tuesday|security update|vulnerability (?:advisory|notice)|"
    r"CVE-\d{4}-\d{4,}\b|정기\s*점검\s*안내|서비스\s*점검|"
    r"사칭|주의\s*안내|당부|예방조치|캠페인|교육|공모|포럼|간담회|협약|MOU|"
    r"체계\s*가동|점검지원|실태점검\s*결과|워크숍|컨퍼런스|세미나|"
    r"series\s+[a-c]|pre-series|funding round|raises?\s+\$|appoints|partnership|"
    r"acquires?|acquisition|webinar|whitepaper|sponsored|모의훈련|훈련|대회|우승|"
    r"주년|기념|개최|모집|참관|"
    # 국내 매체에 흔한 기획·행사·정책 기사는 사고가 아니다.
    r"결산|칼럼|카드뉴스|인터뷰|특집|기획기사|리포트|신간|세미나|컨퍼런스|포럼|"
    r"학술대회|발표회|워크숍|공모전|표창|협약|맞손|징계)", re.I)

# 같은 사건의 후속 공시(정정·추가 공시)를 묶기 위한 표기 정규화
FOLLOWUP_PATTERN = re.compile(r"(\s*[-–—:]\s*(?:update|정정|추가|후속|amendment).*)$", re.I)


# ---------------------------------------------------------------------------
# 공통 유틸
# ---------------------------------------------------------------------------
def now_kst():
    return datetime.now(KST)


def stamp(dt=None):
    return (dt or now_kst()).strftime("%Y-%m-%d %H:%M:%S KST")


def read_text(url, timeout=25, headers=None):
    hdrs = {"User-Agent": UA, "Accept": "application/xml,text/xml,application/atom+xml,text/html,*/*"}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, headers=hdrs)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read(2_000_000)
    return raw.decode("utf-8", "replace")


def clean(text):
    text = html.unescape(re.sub(r"<[^>]+>", " ", text or ""))
    return re.sub(r"\s+", " ", text).strip()


def parse_date(value):
    """문자열에서 날짜를 뽑아 YYYY-MM-DD 로 표준화한다. 실패하면 None."""
    if not value:
        return None
    value = str(value).strip()
    if re.match(r"^\d{4}-\d{2}-\d{2}$", value):
        return value
    # RFC 822 (RSS pubDate: 'Sun, 29 Nov 2026 02:30:50 GMT')
    try:
        return email.utils.parsedate_to_datetime(value).date().isoformat()
    except (TypeError, ValueError):
        pass
    m = re.search(r"(\d{4})[-./](\d{2})[-./](\d{2})", value)
    if m:
        return "%s-%s-%s" % m.groups()
    # 영국 ICO CSV 표기(DD/MM/YYYY)
    m = re.search(r"^(\d{1,2})/(\d{1,2})/(\d{4})$", value)
    if m:
        return "%s-%02d-%02d" % (m.group(3), int(m.group(2)), int(m.group(1)))
    m = re.search(r"(\d{4})\s*년\s*(\d{1,2})\s*월\s*(\d{1,2})\s*일", value)
    if m:
        return "%s-%02d-%02d" % (m.group(1), int(m.group(2)), int(m.group(3)))
    return None


def clean_title(title):
    """목록에서 딸려 오는 'N'(새 글) 배지 등 꼬리표를 뗀다."""
    return re.sub(r"\s+N$", "", clean(title)).strip()


def item_id(source_id, url):
    return hashlib.sha256(("%s|%s" % (source_id, canonical_url(url))).encode("utf-8")).hexdigest()[:16]


def canonical_url(url):
    """추적 파라미터·조각을 떼고 중복 판정용으로 정규화한다."""
    url = (url or "").strip()
    if not url:
        return ""
    parts = urllib.parse.urlsplit(url)
    query = [(k, v) for k, v in urllib.parse.parse_qsl(parts.query)
             if not k.lower().startswith(("utm_", "fbclid", "gclid"))]
    path = parts.path.rstrip("/") or "/"
    return urllib.parse.urlunsplit((parts.scheme.lower(), parts.netloc.lower(),
                                    path, urllib.parse.urlencode(query), ""))


def is_incident(text):
    text = text or ""
    return bool(INCIDENT_TERMS.search(text)) and not ADVISORY_PATTERN.search(text)


def find_incident_duplicates(incidents):
    """아카이브 항목에서 incident_id·(기관, 헤드라인)·정규화 원문 URL 중복을 찾는다.

    일일 추가 스크립트(add_incidents_*.py)와 품질 검사(check_data_quality.py)가 같은 기준을
    쓰도록 여기 한 곳에 둔다. 반환: {"ids": [...], "headlines": [...], "urls": [...]}
    """
    seen_ids, seen_headlines, seen_urls = set(), set(), set()
    dup_ids, dup_headlines, dup_urls = [], [], []
    for item in incidents or []:
        cid = (item.get("incident_id") or "").strip()
        if cid:
            if cid in seen_ids:
                dup_ids.append(cid)
            seen_ids.add(cid)
        org = (item.get("org") or "").strip().lower()
        headline = re.sub(r"\s+", "", (item.get("headline") or "")).lower()
        if headline:
            key = (org, headline)
            if key in seen_headlines:
                dup_headlines.append("%s | %s" % (item.get("incident_id"), (item.get("headline") or "")[:50]))
            seen_headlines.add(key)
        url = canonical_url(item.get("source_url") or item.get("url") or "")
        if url:
            if url in seen_urls:
                dup_urls.append("%s | %s" % (item.get("incident_id"), url[:70]))
            seen_urls.add(url)
    return {"ids": dup_ids, "headlines": dup_headlines, "urls": dup_urls}


# 소스별 추가 조건: 정책 동향·일반 소비자 집행을 사고 목록에서 걸러낸다.
SOURCE_FILTERS = {
    "kisa": re.compile(r"(유출|침해사고|랜섬|과징금|제재|피해\s*신고|해킹\s*피해)", re.I),
    "edpb": re.compile(r"(fines?|penalt|breach|hack|unlawful access|expos|security incident)", re.I),
    "ftc": re.compile(r"(breach|hack|cyber|data security|privacy|personal information)", re.I),
}


def passes_source_filter(source_id, text):
    rule = SOURCE_FILTERS.get(source_id)
    return True if rule is None else bool(rule.search(text or ""))


def source_org(item):
    """사건번호를 발급한 기관(수집 소스) 표기. 같은 번호라도 기관이 다르면 다른 사건이다."""
    return (item.get("source_org") or item.get("source_id") or "unknown").strip().lower()


def case_key(item):
    """중복 판정 키.

    1) 여러 기관에 걸친 같은 사건은 명시적 사건 ID(event_id)로만 묶는다.
    2) 사건번호는 (발급 기관, 사건번호) 쌍으로 본다 — 서로 다른 기관이 같은 번호를
       쓰더라도 한 건으로 합쳐지지 않는다.
    3) 사건번호가 없으면 정규화한 공식 URL(공식 공시는 출처+제목 앞부분)을 쓴다.
    """
    event = (item.get("event_id") or "").strip()
    if event:
        return "event:%s" % re.sub(r"\s+", "", event.upper())
    if item.get("case_number"):
        return "case:%s:%s" % (source_org(item),
                               re.sub(r"\s+", "", str(item["case_number"]).upper()))
    title = FOLLOWUP_PATTERN.sub("", item.get("title") or "").strip().lower()
    if item.get("kind") == "official" and title:
        # 정정·추가 공시는 같은 제목 앞부분을 공유하는 경우가 많다.
        return "official:%s:%s" % (item.get("source_id"), title[:60])
    return "url:%s" % canonical_url(item.get("url"))


def fallback_summary(item):
    """근거 없는 문장을 만들지 않는 정형 요약."""
    date = item.get("published_at") or "날짜 미확인"
    label = item.get("source_label") or SOURCE_LABEL.get(item.get("source_id"), "공식")
    kind = "공식 공시" if item.get("kind") == "official" else "언론 보도(원문 확인 필요)"
    body = item.get("title") or "(제목 없음)"
    return "%s · %s · %s — %s" % (label, date, kind, body)


def merge_items(previous, new_items):
    """기존 수집본과 새 수집본을 합친다. 같은 사건의 후속 공시는 한 항목으로 묶고
    first_seen_at(최초 공개일)과 updated_at(후속 갱신일)을 나눠 기록한다."""
    by_key = {}
    order = []
    for item in list(previous or []) + list(new_items or []):
        key = case_key(item)
        if key not in by_key:
            by_key[key] = dict(item)
            by_key[key]["case_key"] = key
            by_key[key].setdefault("first_seen_at", item.get("first_seen_at") or stamp())
            by_key[key].setdefault("updates", 0)
            order.append(key)
            continue
        kept = by_key[key]
        # 더 최근 발행본을 대표로 두되, 최초 수집 시각은 유지한다.
        old_date = kept.get("published_at") or ""
        new_date = item.get("published_at") or ""
        if new_date > old_date:
            kept.update({k: v for k, v in item.items() if k not in ("first_seen_at", "updates", "case_key")})
            kept["updated_at"] = new_date
            kept["updates"] = int(kept.get("updates") or 0) + 1
        else:
            # 같은 발행본을 다시 본 경우다. 갱신으로 세지 않는다(최초 공개일만 유지).
            kept["updates"] = int(kept.get("updates") or 0)
        kept["case_key"] = key
        kept["first_seen_at"] = min(filter(None, [kept.get("first_seen_at"), item.get("first_seen_at")])) \
            if kept.get("first_seen_at") else item.get("first_seen_at")
    merged = [by_key[k] for k in order]
    merged.sort(key=lambda x: (x.get("published_at") or "", x.get("title") or ""), reverse=True)
    return merged


# ---------------------------------------------------------------------------
# 수집기 — 공식
# ---------------------------------------------------------------------------
def collect_pipc(limit=10):
    url = "https://pipc.go.kr/np/cop/bbs/selectBoardList.do?bbsId=BS074&mCode=C020010000&type=rss"
    text = read_text(url)
    rows = re.findall(r"<tr>(.*?)</tr>", text, re.S)
    items = []
    for row in rows:
        link = re.search(r'href="(/np/cop/bbs/selectBoardArticle\.do\?[^"]*nttId=(\d+)[^"]*)"[^>]*>(.*?)</a>', row, re.S)
        if not link:
            continue
        title = clean_title(link.group(3))
        date = re.search(r"<td>\s*(\d{4}-\d{2}-\d{2})\s*</td>", row)
        if not title or not is_incident(title):
            continue
        items.append({
            "source_id": "pipc",
            "source_label": SOURCE_LABEL["pipc"],
            "kind": "official",
            "title": title,
            "url": urllib.parse.urljoin("https://pipc.go.kr", html.unescape(link.group(1))),
            "published_at": date.group(1) if date else None,
            "published_precision": "day" if date else "unknown",
        })
        if len(items) >= limit:
            break
    return items


def collect_kisa(limit=6):
    """KISA 보도자료(/402)만 본다. 보안공지·취약점·보안업데이트 경보(/401 자료실 포함)는
    '사고'가 아니므로 수집 대상에서 제외한다."""
    text = read_text("https://www.kisa.or.kr/402")
    rows = re.findall(
        r'<td class="sbj[^"]*">\s*<a href="([^"]+)">(.*?)</a>.*?<td class="date">(\d{4}-\d{2}-\d{2})</td>',
        text, re.S)
    items = []
    for href, title, date in rows:
        title = clean_title(title)
        if not title or not is_incident(title):
            continue
        if not passes_source_filter("kisa", title):
            continue
        items.append({
            "source_id": "kisa",
            "source_label": SOURCE_LABEL["kisa"],
            "kind": "official",
            "title": title,
            "url": urllib.parse.urljoin("https://www.kisa.or.kr", html.unescape(href)),
            "published_at": date,
            "published_precision": "day",
        })
        if len(items) >= limit:
            break
    return items


def collect_ftc(limit=12):
    text = read_text("https://www.ftc.gov/feeds/press-release.xml")
    root = ET.fromstring(text.encode("utf-8"))
    items = []
    for node in root.iter("item"):
        title = clean(node.findtext("title"))
        link = (node.findtext("link") or "").strip()
        date = parse_date(node.findtext("pubDate")) or parse_date(node.findtext("{http://purl.org/dc/elements/1.1/}date"))
        desc = clean(node.findtext("description"))
        if not title or not link:
            continue
        if not is_incident("%s %s" % (title, desc)):
            continue
        if not passes_source_filter("ftc", "%s %s" % (title, desc)):
            continue
        items.append({
            "source_id": "ftc",
            "source_label": SOURCE_LABEL["ftc"],
            "kind": "official",
            "title": title,
            "url": link,
            "published_at": date,
            "published_precision": "day" if date else "unknown",
        })
        if len(items) >= limit:
            break
    return items


def collect_sec_8k(window_days=45, limit=15):
    end = now_kst().date()
    start = end - timedelta(days=window_days)
    query = urllib.parse.urlencode({
        "q": '"Item 1.05"',
        "forms": "8-K",
        "dateRange": "custom",
        "startdt": start.isoformat(),
        "enddt": end.isoformat(),
    })
    data = json.loads(read_text("https://efts.sec.gov/LATEST/search-index?" + query,
                                headers={"Accept": "application/json"}))
    items = []
    seen = set()
    for hit in (data.get("hits", {}).get("hits") or []):
        src = hit.get("_source") or {}
        if "1.05" not in (src.get("items") or []):
            continue
        adsh = src.get("adsh") or ""
        if not adsh or adsh in seen:
            continue
        cik = str((src.get("ciks") or ["0"])[0])
        acc_no = adsh.replace("-", "")
        filename = (hit.get("_id") or "").split(":", 1)[-1]
        if not filename:
            continue
        org = clean((src.get("display_names") or ["(회사명 없음)"])[0]).split("(CIK")[0].strip()
        seen.add(adsh)
        items.append({
            "source_id": "sec8k",
            "source_label": SOURCE_LABEL["sec8k"],
            "kind": "official",
            "title": "%s — 8-K Item 1.05 중대 사이버 사고 공시" % org,
            "url": "https://www.sec.gov/Archives/edgar/data/%s/%s/%s" % (cik, acc_no, filename),
            "published_at": src.get("file_date"),
            "published_precision": "day",
            "case_number": adsh,
        })
        if len(items) >= limit:
            break
    return items


def collect_edpb(limit=12):
    text = read_text("https://www.edpb.europa.eu/feed/news_en")
    root = ET.fromstring(text.encode("utf-8"))
    items = []
    for node in root.iter("item"):
        title = clean(node.findtext("title"))
        link = (node.findtext("link") or "").strip()
        date = parse_date(node.findtext("pubDate"))
        desc = clean(node.findtext("description"))
        if not title or not link or not is_incident("%s %s" % (title, desc)):
            continue
        if not passes_source_filter("edpb", "%s %s" % (title, desc)):
            continue
        items.append({
            "source_id": "edpb",
            "source_label": SOURCE_LABEL["edpb"],
            "kind": "official",
            "title": title,
            "url": link,
            "published_at": date,
            "published_precision": "day" if date else "unknown",
        })
        if len(items) >= limit:
            break
    return items


ICO_ENFORCEMENT_PAGES = (
    "https://ico.org.uk/action-weve-taken/enforcement/",
)
# 집행 목록 페이지는 스크립트로 그려져 HTML 만으로는 행을 읽을 수 없다(2026-12-11 확인).
# 페이지가 실제로 쓰는 데이터 링크가 POST /api/search 이므로 이를 공식 데이터 원본으로 쓴다.
ICO_SEARCH_API = "https://ico.org.uk/api/search"
ICO_MONETARY_FILTER = [{"key": "entype", "values": ["monetary-penalties"]}]
ICO_CSV_HREF_RE = re.compile(r'href="([^"]+\.csv)"')
ICO_MONTHS = {name: i for i, name in enumerate(
    ("january", "february", "march", "april", "may", "june", "july", "august",
     "september", "october", "november", "december"), 1)}
ICO_FINE_RE = re.compile(r"£\s?([\d,]+(?:\.\d+)?)(?:\s*(million|m|thousand|k)\b)?", re.I)


def post_json(url, payload, timeout=25):
    """JSON POST(ICO 검색 API). 실패는 호출한 쪽에서 소스 상태로 기록한다."""
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url, data=data, method="POST",
        headers={"User-Agent": UA, "Content-Type": "application/json", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read(4_000_000).decode("utf-8", "replace"))


def discover_ico_csv_urls():
    """ICO 집행 페이지에서 CSV 데이터 링크를 **동적으로** 찾는다(고정 파일명 금지).

    페이지가 개편되어 CSV 링크가 사라지면 빈 목록을 돌려주고, 호출한 쪽이 검색 API 로
    넘어간다. 그래서 파일명이 바뀌어도 수집이 멈추지 않는다.
    """
    found = []
    for page in ICO_ENFORCEMENT_PAGES:
        try:
            text = read_text(page)
        except Exception:  # noqa: BLE001 - 페이지 하나가 막혀도 계속
            continue
        for href in ICO_CSV_HREF_RE.findall(text):
            url = urllib.parse.urljoin(page, html.unescape(href))
            if url not in found:
                found.append(url)
    return found


def ico_item(org, nature, published, url, case_number, fine=""):
    nature = clean(nature)
    short = nature[:160] + ("…" if len(nature) > 160 else "")
    title = "%s — %s" % (org, short) if short else org
    return {
        "source_id": "ico",
        "source_label": SOURCE_LABEL["ico"],
        "kind": "official",
        "title": title,
        "url": url,
        "published_at": published,
        "published_precision": "day",
        "case_number": case_number,
        "amount_text": fine,
    }


def parse_ico_meta_date(meta):
    """'4 November 2026, Monetary penalties' 에서 날짜를 뽑는다."""
    m = re.search(r"(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})", meta or "")
    if not m:
        return None
    month = ICO_MONTHS.get(m.group(2).lower())
    if not month:
        return None
    return "%s-%02d-%02d" % (m.group(3), month, int(m.group(1)))


def collect_ico_csv(window_days=365):
    """사이트에서 찾은 CSV(있으면)를 읽는다. 표기: DD/MM/YYYY · DPA/PECR 과징금."""
    cutoff = (now_kst().date() - timedelta(days=window_days)).isoformat()
    items = []
    errors = []
    for url in discover_ico_csv_urls():
        try:
            text = read_text(url)
        except Exception as exc:  # noqa: BLE001 - 소스별 실패는 상태로 기록
            errors.append(exc)
            continue
        reader = csv.reader(io.StringIO(text))
        next(reader, None)
        for cols in reader:
            if len(cols) < 5:
                continue
            org = (cols[0] or "").strip()
            nature = (cols[2] or "").strip()
            date = (cols[3] or "").strip()
            fine = (cols[4] or "").strip() or ((cols[5] or "").strip() if len(cols) > 5 else "")
            if not org or not is_incident(nature) or not fine or fine == ",":
                continue
            published = parse_date(date)
            if not published or published < cutoff:
                continue
            items.append(ico_item(org, nature, published, url,
                                  "%s|%s" % (org.lower(), published), fine))
    return items, errors


def collect_ico_search(window_days=365, limit=10, max_pages=4):
    """ICO 집행 목록이 실제로 쓰는 검색 API 에서 과징금(형사·과징금) 집행을 읽는다.

    2026-12-11 확인: 공개 CSV 는 2025-10-15 이후가 비어 있고, 2026년 과징금은 이 API 에만
    있다(Bluon Energy £105,000 · 2026-11-03 등). 그래서 CSV 가 오래됐으면 이 경로로 채운다.
    """
    cutoff = (now_kst().date() - timedelta(days=window_days)).isoformat()
    items = []
    for page in range(1, max_pages + 1):
        data = post_json(ICO_SEARCH_API, {
            "filters": ICO_MONETARY_FILTER, "pageNumber": page, "order": "newest"})
        results = data.get("results") or []
        if not results:
            break
        stop = False
        for entry in results:
            url_path = entry.get("url") or ""
            org = clean(entry.get("title") or "")
            nature = clean(entry.get("description") or "")
            published = parse_ico_meta_date(entry.get("filterItemMetaData")) \
                or parse_date(entry.get("createdDateTime"))
            if not org or not published:
                continue
            if published < cutoff:
                stop = True
                continue
            if "/testing/" in url_path:
                continue
            if not is_incident(nature):
                continue
            m = ICO_FINE_RE.search(nature)
            fine = ""
            if m:
                amount = m.group(1)
                unit = (m.group(2) or "").lower()
                fine = "£" + amount
                if unit in ("million", "m"):
                    fine += " million"
                elif unit in ("thousand", "k"):
                    fine += " thousand"
            items.append(ico_item(org, nature, published,
                                  urllib.parse.urljoin("https://ico.org.uk", url_path),
                                  url_path.strip("/").split("/")[-1] or org, fine))
            if len(items) >= limit:
                return items
        if stop:
            break
    return items


def collect_ico(limit=8, window_days=365):
    """ICO 과징금(집행) 수집 — 고정 CSV 파일명 없이 매번 최신 데이터 경로를 찾아 쓴다.

    1) 집행 페이지에서 CSV 링크를 동적으로 찾아 읽는다(최신 파일명이어도 그대로 동작).
    2) CSV 가 없거나 오래됐으면(최근 창에 행이 없으면) 페이지가 실제로 쓰는 검색 API 로 채운다.
    3) 두 경로를 합쳐 (기관, 날짜) 기준으로 중복을 없애고 최신순으로 limit 건을 돌려준다.
    """
    merged = {}
    errors = []
    try:
        csv_items, errors = collect_ico_csv(window_days=window_days)
    except Exception as exc:  # noqa: BLE001
        csv_items, errors = [], [exc]
    for item in csv_items:
        merged[(item["title"].split(" — ")[0].lower(), item["published_at"])] = item
    if len(merged) < limit:
        try:
            for item in collect_ico_search(window_days=window_days, limit=limit):
                key = (item["title"].split(" — ")[0].lower(), item["published_at"])
                merged.setdefault(key, item)
        except Exception as exc:  # noqa: BLE001
            errors.append(exc)
    items = sorted(merged.values(), key=lambda i: (i.get("published_at") or "", i["title"]), reverse=True)
    if items:
        return items[:limit]
    if errors and not merged:
        raise errors[-1]
    return []


# 국내 보안 매체는 취약점·패치·제품·행사 기사가 많아, 사고와 무관한 제목을 한 번 더 거른다.
DOMESTIC_NEWS_NOISE = re.compile(
    r"(취약점|제로데이|패치|보안\s*업데이트|보안\s*권고|권고|악용\s*가능|"
    r"일시\s*중단|체계\s*가동|점검\s*결과|실태\s*점검|인증\s*심사|"
    r"출시|인증|지정|수상|개최|모집|채용|교육|캠페인|당부|예방|주의|사칭)", re.I)


def is_domestic_noise(title):
    return bool(DOMESTIC_NEWS_NOISE.search(title or ""))


# ---------------------------------------------------------------------------
# 수집기 — 언론(발견용, 제목·링크만)
# ---------------------------------------------------------------------------
# (소스 id, RSS 주소, 국가, 회차당 최대 건수)
NEWS_FEEDS = [
    ("thehackernews", "https://feeds.feedburner.com/TheHackersNews", "US", 6),
    ("bleepingcomputer", "https://www.bleepingcomputer.com/feed/", "US", 6),
    ("darkreading", "https://www.darkreading.com/rss.xml", "US", 6),
    # 보안뉴스는 본사 RSS 주소가 CDN 으로 옮겨졌다(www 는 홈으로 리다이렉트).
    ("boannews", "https://cdn.boannews.com/rss/gn_rss_allArticle.xml", "KR", 6),
    ("dailysecu", "https://www.dailysecu.com/rss/allArticle.xml", "KR", 6),
]


def collect_news(limit_each=6):
    """언론 RSS 는 제목·링크·발행일만 모은다. 피드별 실패는 errors 로 돌려준다.

    국내 매체(보안뉴스·데일리시큐)는 기획·제품·취약점 기사가 많아 is_domestic_noise 로
    한 번 더 거르고, 실제 침해사고·유출·랜섬웨어 보도만 남긴다.
    """
    items = []
    errors = {}
    # 일부 언론사는 식별 UA 를 막아 두어, 뉴스 피드에만 브라우저 UA 를 쓴다(본문은 받지 않음).
    news_headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36",
        "Accept": "application/rss+xml,application/xml;q=0.9,*/*;q=0.8",
    }
    for source_id, url, country, per_feed in NEWS_FEEDS:
        try:
            text = read_text(url, headers=news_headers)
            root = ET.fromstring(text.encode("utf-8"))
        except Exception as exc:  # noqa: BLE001 - 뉴스 소스 하나가 죽어도 수집은 계속
            errors[source_id] = "%s: %s" % (type(exc).__name__, str(exc)[:140])
            continue
        count = 0
        for node in root.iter("item"):
            title = clean(node.findtext("title"))
            link = (node.findtext("link") or "").strip()
            date = parse_date(node.findtext("pubDate"))
            if not title or not link or not is_incident(title):
                continue
            if country == "KR" and is_domestic_noise(title):
                continue
            items.append({
                "source_id": source_id,
                "source_label": SOURCE_LABEL.get(source_id, source_id),
                "kind": "news",
                "country": country,
                "title": title,
                "url": link,
                "published_at": date,
                "published_precision": "day" if date else "unknown",
                "body_stored": False,
                "reuse_allowed": NEWS_REUSE_ALLOWED.get(source_id, False),
            })
            count += 1
            if count >= min(limit_each, per_feed):
                break
    return items, errors


# ---------------------------------------------------------------------------
# EXAONE — 근거 있는 필드의 문장 다듬기만
# ---------------------------------------------------------------------------
SYSTEM_PROMPT = "주어진 정보 밖의 내용은 쓰지 마세요."
USAGE_SCRIPT = "incidents"


def get_api_key():
    key = os.environ.get("EXAONE_API_KEY")
    if key:
        return key.strip()
    if os.path.exists(ENV_FILE):
        with open(ENV_FILE, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip().startswith("EXAONE_API_KEY="):
                    return line.strip().split("=", 1)[1].strip()
    return None


def load_cache():
    if os.path.exists(CACHE_PATH):
        try:
            with open(CACHE_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return {}
    return {}


def save_cache(cache):
    tmp = CACHE_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False, indent=1, sort_keys=True)
    os.replace(tmp, CACHE_PATH)


def prompt_for(item):
    return (
        "아래 공시를 한국어 한 문장(60자 이내)으로 요약하세요. %s\n"
        "설명이나 추론 과정을 쓰지 말고 최종 문장만 출력하세요.\n"
        "출처: %s\n공개일: %s\n제목: %s"
        % (SYSTEM_PROMPT, item.get("source_label"), item.get("published_at") or "미확인", item.get("title"))
    )


def cache_key(item):
    blob = "|".join([MODEL, item.get("source_id", ""), item.get("published_at") or "",
                     item.get("title") or "", canonical_url(item.get("url"))])
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()[:32]


def call_exaone(prompt, api_key, timeout=60):
    # 한 문장 요약이라도 생각 과정(reasoning_content)이 예산을 다 쓰면 본문이 비므로
    # exaone_client 가 예산(최소 8192)과 재요청을 맡는다.
    content, _finish = exaone_client.complete(
        prompt, api_key, max_tokens=700, temperature=0.1, timeout=timeout,
        usage_script=USAGE_SCRIPT, model=MODEL,
    )
    return content.strip()


def ai_polish(items, api_key=None, max_calls=4, cache=None, caller=call_exaone, sleep_s=1.8):
    """공식 항목의 요약 문장만 다듬는다. 캐시 적중은 호출로 세지 않고,
    429가 나면 즉시 멈춰 나머지는 정형 요약으로 남긴다."""
    cache = {} if cache is None else cache
    stats = {"calls": 0, "cached": 0, "polished": 0, "fallback": 0, "stopped": None}
    for item in items:
        if item.get("kind") != "official":
            continue
        key = cache_key(item)
        if key in cache:
            item["summary"] = cache[key]
            item["summary_source"] = "ai-cache"
            stats["cached"] += 1
            continue
        if not api_key or stats["calls"] >= max_calls or stats["stopped"]:
            item["summary"] = fallback_summary(item)
            item["summary_source"] = "extract"
            stats["fallback"] += 1
            continue
        if not ai_usage.can_call(USAGE_SCRIPT):
            # 일일 예산 소진·서킷 열림 — 호출 없이 정형 요약으로 마감
            stats["stopped"] = ai_usage.blocked_reason(USAGE_SCRIPT)
            item["summary"] = fallback_summary(item)
            item["summary_source"] = "extract"
            stats["fallback"] += 1
            continue
        try:
            summary = clean(caller(prompt_for(item), api_key))
            if not summary:
                raise ValueError("empty")
            item["summary"] = summary[:240]
            item["summary_source"] = "ai"
            cache[key] = item["summary"]
            stats["calls"] += 1
            stats["polished"] += 1
            time.sleep(sleep_s)
        except urllib.error.HTTPError as exc:
            ai_usage.note_http(USAGE_SCRIPT, exc.code)
            if exc.code in (429, 503):
                stats["stopped"] = "HTTP %d" % exc.code
            item["summary"] = fallback_summary(item)
            item["summary_source"] = "extract"
            stats["fallback"] += 1
        except Exception as exc:  # noqa: BLE001 - 요약 실패는 치명적이지 않다
            item["summary"] = fallback_summary(item)
            item["summary_source"] = "extract"
            stats["fallback"] += 1
            stats.setdefault("last_error", "%s: %s" % (type(exc).__name__, str(exc)[:100]))
    if stats["cached"]:
        ai_usage.note_cache_hit(USAGE_SCRIPT, stats["cached"])
    if stats["fallback"]:
        ai_usage.note_fallback(USAGE_SCRIPT, stats["fallback"])
    ai_usage.report(USAGE_SCRIPT)
    return stats


# ---------------------------------------------------------------------------
# 실행
# ---------------------------------------------------------------------------
COLLECTORS = {
    "pipc": collect_pipc,
    "kisa": collect_kisa,
    "ftc": collect_ftc,
    "sec8k": collect_sec_8k,
    "edpb": collect_edpb,
    "ico": collect_ico,
}


def load_feed():
    if os.path.exists(FEED_PATH):
        try:
            with open(FEED_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return {}
    return {}


def collect(window_days=45):
    """소스별 수집 상태를 남기고 (items, statuses) 를 돌려준다."""
    statuses = []
    items = []
    news_items = None
    news_errors = {}
    for source in SOURCES:
        sid = source["id"]
        entry = {"id": sid, "label": source["label"], "kind": source["kind"], "status": "ok",
                 "count": 0, "error": None, "checked_at": stamp()}
        try:
            if sid in COLLECTORS:
                got = COLLECTORS[sid](window_days) if sid == "sec8k" else COLLECTORS[sid]()
            else:
                if news_items is None:
                    news_items, news_errors = collect_news()
                got = [g for g in news_items if g.get("source_id") == sid]
                if sid in news_errors:
                    entry["status"] = "error"
                    entry["error"] = news_errors[sid]
            if not got and entry["status"] != "error":
                entry["status"] = "empty"
            items.extend(got)
            entry["count"] = len(got)
        except Exception as exc:  # noqa: BLE001 - 소스 하나가 죽어도 나머지는 계속
            entry["status"] = "error"
            entry["error"] = "%s: %s" % (type(exc).__name__, str(exc)[:160])
        statuses.append(entry)
    # 창(window) 밖 항목 제거
    cutoff = (now_kst().date() - timedelta(days=window_days)).isoformat()
    items = [i for i in items if not i.get("published_at") or i["published_at"] >= cutoff]
    return items, statuses


def main(argv=None):
    parser = argparse.ArgumentParser(description="보안사고 최근 공시 수집")
    parser.add_argument("--window-days", type=int, default=45, help="수집 창(일). 기본 45")
    parser.add_argument("--max-ai", type=int, default=4, help="EXAONE 호출 상한. 기본 4")
    parser.add_argument("--no-ai", action="store_true", help="요약 다듬기 생략")
    parser.add_argument("--dry-run", action="store_true", help="파일을 쓰지 않음")
    args = parser.parse_args(argv)

    previous = load_feed()
    prev_items = previous.get("items") or []
    print("[incident] 공시 수집 시작 (%s)" % stamp())
    new_items, statuses = collect(window_days=args.window_days)
    print("[incident] 새로 수집: %d건" % len(new_items))

    merged = merge_items(prev_items, new_items)
    merged = merged[:MAX_ITEMS]

    api_key = None if args.no_ai else get_api_key()
    cache = load_cache()
    ai_stats = ai_polish(merged, api_key=api_key, max_calls=max(0, args.max_ai), cache=cache)
    for item in merged:
        item.setdefault("summary", fallback_summary(item))
        item.setdefault("summary_source", "extract")

    official_count = sum(1 for i in merged if i.get("kind") == "official")
    news_count = len(merged) - official_count
    domestic_news = sum(1 for i in merged if i.get("kind") != "official" and i.get("country") == "KR")
    overseas_news = news_count - domestic_news
    # 마지막 성공 시각: 공식 소스 중 하나라도 항목을 받아왔을 때만 갱신한다.
    # 최초 실행에서 모든 공식 소스가 실패했다면 성공 시각은 비운다(null) —
    # 한 번도 성공하지 않은 수집에 '성공 시각'을 적지 않는다.
    official_ok = any(s["status"] == "ok" and s["count"] > 0 and s["kind"] == "official" for s in statuses)
    previous_success = previous.get("meta", {}).get("last_success_at")
    last_success = stamp() if official_ok else previous_success

    feed = {
        "meta": {
            "collected_at": stamp(),
            "last_success_at": last_success,
            "official_success": official_ok,
            "window_days": args.window_days,
            "total": len(merged),
            "official": official_count,
            "news": news_count,
            "news_domestic": domestic_news,
            "news_overseas": overseas_news,
            "sources": statuses,
            "ai": ai_stats,
            "policy": {
                "official_first": True,
                "news_usage": "제목·링크·발행일만 저장(발견·원문 연결용)",
                "domestic_news": "보안뉴스·데일리시큐 RSS에서 실제 침해사고·유출·랜섬웨어 보도만 수집(기획·제품·취약점 기사 제외)",
                "excluded": "취약점·보안업데이트 경보, 벤더 패치 공지는 사고 목록에서 제외",
                "dedupe": "(발급 기관, 사건번호) 쌍 또는 정규화한 공식 URL 기준 · 기관 간 연결은 event_id", 
            },
        },
        "items": merged,
    }

    if args.dry_run:
        print(json.dumps(feed["meta"], ensure_ascii=False, indent=2))
        for item in merged[:8]:
            print(" -", item.get("published_at"), item.get("source_id"), item.get("title")[:70])
        return 0

    tmp = FEED_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(feed, f, ensure_ascii=False, indent=1)
    os.replace(tmp, FEED_PATH)
    save_cache(cache)

    print("[incident] 저장 완료: %s" % FEED_PATH)
    print("  공식 %d건 / 언론 %d건 / 총 %d건" % (official_count, news_count, len(merged)))
    for s in statuses:
        mark = {"ok": "OK", "empty": "0건", "error": "실패"}.get(s["status"], s["status"])
        print("  [%s] %s (%d건)%s" % (mark, s["label"], s["count"],
                                      (" — " + s["error"]) if s["error"] else ""))
    print("  AI: 호출 %d · 캐시 %d · 정형 %d%s" % (
        ai_stats["calls"], ai_stats["cached"], ai_stats["fallback"],
        (" · 중단 " + ai_stats["stopped"]) if ai_stats["stopped"] else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
