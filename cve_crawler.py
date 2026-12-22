#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
cve_crawler.py — CVE 취약점 수집·분석 파이프라인

수집 소스
  1) CISA KEV  : https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
                 (실제 공격에 악용된 취약점, 최근 추가분 우선 25건)
  2) CIRCL CVE : https://vulnerability.circl.lu/api/vulnerability/?source=cvelistv5&light=1
                 (경량 색인에서 새 CVE 식별자만 — 목록 피드 59MB 다운로드 제거, 2026-12-08)
  3) NVD       : https://services.nvd.nist.gov/rest/json/cves/2.0 (최근 공개 CVE, CVSS·CPE·CWE·참고 링크)
  4) FIRST EPSS: https://api.first.org/data/v1/epss (배치 100건 단위 악용 확률)
  5) GitHub    : https://api.github.com/search/repositories (공개 PoC 저장소, gh CLI 인증 사용)
  6) CISA 경보  : https://www.cisa.gov/cybersecurity-advisories/all.xml (최근 경보·권고에 언급된 CVE)
  7) 보안 뉴스  : The Hacker News · BleepingComputer · Dark Reading RSS 에 언급된 CVE
  8) 보안기업   : Microsoft MSRC(업데이트 가이드) · Qualys · Wiz · Sophos · Palo Alto Unit 42 ·
                 Google Cloud 위협 인텔리전스 RSS (2026-11-19 접근 확인)
  9) 국내 기관   : KISA 보호나라·KrCERT/CC 게시판(취약점 정보·보안공지, HTML) — RSS/JSON 없음
       ↳ 2026-12-17 실시간 공식 스트림 4종 합류 (사용자 승인 1번)
          · MITRE CVEListV5 delta.json — CNA 가 신규 등록·수정한 최신 CVE 원문(설명·CVSS·CWE·제품)
          · ENISA EUVD lastvulnerabilities — EU 취약점 DB 최근 공개분(별칭의 CVE ID 로 편입)
          · Google OSV(생태계 색인) — PyPI·npm·Maven·Go·Debian 최근 수정 권고의 CVE
          · NVD lastModStartDate 1일 창 — 방금 CVSS·CWE 가 붙은 CVE 로 카드 빈 칸 보강
       · CWE 식별자의 공식 이름·설명은 MITRE CWE 사전(cwe_dict.py, 14일 캐시)을 빌드에서 붙인다
 10) 제품·런타임·OS·DB 공식 보안 공지 1차 17곳 (2026-12-17, PRODUCT_ADVISORY_SOURCES)
     · WEB/WAS  : Apache HTTP Server · Apache Tomcat 9/10/11 · NGINX
     · 라이브러리: GitHub Security Advisories(npm·pip·maven·go·rust·nuget·composer) · PHP ·
                 OpenSSL · Node.js · Python · Kubernetes · OpenJDK
     · OS       : Ubuntu USN · Red Hat CVE · Debian DSA
     · DB       : PostgreSQL · Oracle Critical Patch Update(DB·MySQL·Java SE)
 11) 공식 보안 공지 2차 11곳 (2026-12-17 사용자 승인)
     · 네트워크·방화벽·VPN : Cisco PSIRT · Fortinet FortiGuard · Palo Alto Networks PSIRT
     · 가상화·CI/CD·형상관리: GitLab · Jenkins · VMware/Broadcom(VMSA)
     · 브라우저·모바일 OS   : Google Chrome · Android Security Bulletin · Apple Security Releases
     · DB                   : Redis(저장소 GHSA) · MariaDB
     → 6·7 에서만 확인된 CVE 는 NVD 단건 → CIRCL 일괄 조회(/vulnerability/bulk) → 경보 메타데이터 순으로 보강해 수집 후보로 편입
     → 단서는 cve_alerts 테이블에 보관되어 cve.html 카드에 '긴급 권고'로 표시된다

분석
  EXAONE(k-exaone_v2.5)이 CVE별 한국어 제목·요약·영향·조치 방안을 생성한다.
  429/타임아웃 등으로 실패한 항목은 CISA 권고·제품·취약점 유형을 근거로 한국어 폴백 문구를
  生成해 영문 원문이 그대로 노출되지 않도록 한다.

보안
  EXAONE_API_KEY 는 .env(로컬) 또는 환경변수에서만 읽고, 로그·DB·JSON·HTML·git 어디에도 기록하지 않는다.
  분석 캐시(cve_cache.json)는 .gitignore 에 등록되어 있다.

실행
  python3 cve_crawler.py                 # 수집 + 분석 + DB 적재
  python3 cve_crawler.py --collect-only  # 수집만 (cve_run_items.json 보관)
  python3 cve_crawler.py --enrich         # KEV 등 CVSS·제품 미상 항목을 CIRCL 일괄 조회(/vulnerability/bulk)로 보강
  python3 cve_crawler.py --analyze --limit-ai 12  # 보관된 수집본을 제한 시간·건수만큼 분석
  python3 cve_crawler.py --finish         # 분석 결과를 DB에 적재
  python3 cve_crawler.py --ai-only        # DB에 적재된 항목 중 폴백 항목만 재분석
  python3 cve_crawler.py --streams        # 실시간 공식 스트림(CVEListV5·EUVD·OSV)과 NVD 수정분만 확인
  python3 cve_crawler.py --curated-sync    # cve_curated.json 에만 있는 CVE 를 DB 에 적재
  python3 cve_crawler.py --kev-sync        # KEV 카탈로그 전체로 is_kev·조치기한 동기화(유실 복구)
  python3 cve_crawler.py --kev-sync --since 2026-10-01  # 색인에만 있던 최근 KEV 도 DB 에 보충
"""
import os
import re
import sys
import json
import time
import hashlib
import html
import urllib.parse
import urllib.request
import urllib.error
import subprocess
from datetime import datetime, timezone, timedelta
from net_guard import MAX_HTML_BYTES, read_limited, safe_xml_fromstring
import ai_usage  # 호출·토큰 계측 및 일일 예산/서킷 브레이커
import exaone_client

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_FILE = os.path.join(BASE_DIR, ".env")
CACHE_FILE = os.path.join(BASE_DIR, "cve_cache.json")
RUN_ITEMS_FILE = os.path.join(BASE_DIR, "cve_run_items.json")
CURATED_FILE = os.path.join(BASE_DIR, "cve_curated.json")

if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

from db_manager import (init_db, upsert_cve_reports, get_cve_reports,  # noqa: E402
                          upsert_cve_alerts, get_cve_ids)

KST = timezone(timedelta(hours=9))
UA = "InfosecArchive-CVE/1.0 (+https://github.com/bling9513-ship-it/project-1)"

KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
# CIRCL(취약점 목록) — 목록 피드(/api/last/{n})는 CSAF 권고까지 담아 59MB까지 커져 8MB 상한에 걸렸다.
#   경량 색인(light=1)은 ID·출처만 돌려주고(하루치 수 KB), 상세는 일괄 조회(bulk)로 한 번에 받는다.
CIRCL_API_BASE = "https://vulnerability.circl.lu/api"
CIRCL_LIGHT_URL = CIRCL_API_BASE + "/vulnerability/?source=cvelistv5&since={since}&light=1&per_page={n}"
CIRCL_BULK_URL = CIRCL_API_BASE + "/vulnerability/bulk"
CIRCL_CVE_URL = CIRCL_API_BASE + "/cve/{cve_id}"
CIRCL_MAX_BYTES = 20 * 1024 * 1024   # 일괄 응답 상한(서버 16MiB 보관 한도 + 여유)
CIRCL_MIN_INTERVAL = 4.2             # 익명 20회/분 제한 → 호출 간 4초 이상(≈14회/분)
NVD_URL = ("https://services.nvd.nist.gov/rest/json/cves/2.0"
           "?pubStartDate={start}&pubEndDate={end}&resultsPerPage=2000")
EPSS_URL = "https://api.first.org/data/v1/epss?cve={ids}"
GH_SEARCH_URL = ("https://api.github.com/search/repositories"
                 "?q={q}+in:name,description&sort=stars&per_page=3")
NVD_CVE_URL = "https://services.nvd.nist.gov/rest/json/cves/2.0?cveId={cve_id}"
# NVD 수정분(lastMod) — 방금 CVSS·CWE·CPE 가 붙은 CVE 보강용(2026-12-17 실시간 스트림 4번째)
NVD_MOD_URL = ("https://services.nvd.nist.gov/rest/json/cves/2.0"
               "?lastModStartDate={start}&lastModEndDate={end}&resultsPerPage={limit}")

# 경보·보안 뉴스에서 CVE 를 캐내는 소스 (NVD/CIRCL/KEV 반영보다 빠른 경우가 있다)
CISA_ADVISORY_FEED = "https://www.cisa.gov/cybersecurity-advisories/all.xml"
NEWS_CVE_FEEDS = [
    {"name": "The Hacker News", "url": "https://feeds.feedburner.com/TheHackersNews", "days": 7},
    {"name": "BleepingComputer", "url": "https://www.bleepingcomputer.com/feed/", "days": 7},
    {"name": "Dark Reading", "url": "https://www.darkreading.com/rss.xml", "days": 7},
]

# 해외 주요 보안기업 피드 (RSS, 2026-11-19 접근 확인)
#  rank: 2 = 벤더 보안 권고/업데이트(기관 공지급), 3 = 보안 블로그·뉴스
VENDOR_CVE_FEEDS = [
    {"name": "Microsoft MSRC", "url": "https://api.msrc.microsoft.com/update-guide/rss", "days": 10, "rank": 2, "cap": 400},
    {"name": "Qualys Blog", "url": "https://blog.qualys.com/feed", "days": 21, "rank": 3, "cap": 40},
    {"name": "Wiz Blog", "url": "https://www.wiz.io/feed/rss.xml", "days": 21, "rank": 3, "cap": 60},
    {"name": "Sophos News", "url": "https://news.sophos.com/feed/", "days": 21, "rank": 3, "cap": 40},
    {"name": "Palo Alto Unit 42", "url": "https://unit42.paloaltonetworks.com/feed/", "days": 21, "rank": 3, "cap": 40},
    {"name": "Google Cloud Threat Intelligence", "url": "https://cloudblog.withgoogle.com/topics/threat-intelligence/rss/", "days": 21, "rank": 3, "cap": 40},
    {"name": "Rapid7 Blog", "url": "https://www.rapid7.com/blog/rss/", "days": 21, "rank": 3, "cap": 40},
]

# 국내 기관: RSS/JSON 이 없어 공개 게시판 HTML 을 직접 읽는다(2026-11-19 확인).
#  · KISA 보호나라 & KrCERT/CC (boho.or.kr = krcert.or.kr 동일 사이트) 서버렌더링 게시판
#  · 취약점 정보(B0000302)는 제목이 'CVE-XXXX-XXXXX | 제품 취약점' 형식이라 CVE 단서로 바로 쓸 수 있다.
KR_INSTITUTION_BOARDS = [
    {"name": "KISA 취약점 정보", "url": "https://www.boho.or.kr/kr/bbs/list.do?menuNo=205023&bbsId=B0000302", "days": 120, "rank": 2},
    {"name": "KISA 보안공지", "url": "https://www.boho.or.kr/kr/bbs/list.do?menuNo=205020&bbsId=B0000133", "days": 30, "rank": 3},
]

# 제품·런타임·OS·DB 공식 보안 공지 (2026-12-17 사용자 승인으로 확장)
#   kind  : 어떤 파서로 읽을지(_PRODUCT_FETCHERS 키)
#   days  : 최근 발행 범위(일). 0 = 게시판에 날짜가 없어 목록 앞쪽 최신분만 본다(cap)
#   rank  : 2 = 벤더 공식 공지(기관 공지급), 3 = 생태계 색인·보조 자료
#   cap   : 한 출처에서 이번 수집에 볼 최대 항목 수(과거 공지까지 긁지 않도록)
PRODUCT_ADVISORY_SOURCES = [
    # ── WEB / WAS ──
    {"name": "Apache HTTP Server", "kind": "httpd",
     "url": "https://httpd.apache.org/security/vulnerabilities_24.html", "days": 180, "rank": 2, "cap": 40},
    {"name": "Apache Tomcat 11", "kind": "tomcat",
     "url": "https://tomcat.apache.org/security-11.html", "days": 120, "rank": 2, "cap": 30},
    {"name": "Apache Tomcat 10", "kind": "tomcat",
     "url": "https://tomcat.apache.org/security-10.html", "days": 120, "rank": 2, "cap": 30},
    {"name": "Apache Tomcat 9", "kind": "tomcat",
     "url": "https://tomcat.apache.org/security-9.html", "days": 120, "rank": 2, "cap": 30},
    {"name": "NGINX", "kind": "nginx",
     "url": "https://nginx.org/en/security_advisories.html", "days": 0, "rank": 2, "cap": 12},
    # ── 라이브러리·런타임·인프라 ──
    {"name": "GitHub Security Advisories", "kind": "gh_advisories",
     "url": "https://api.github.com/advisories?sort=published&direction=desc&per_page=100",
     "days": 14, "rank": 3, "cap": 100},
    {"name": "PHP", "kind": "gh_advisories",
     "url": "https://api.github.com/repos/php/php-src/security-advisories?per_page=50",
     "days": 365, "rank": 2, "cap": 20},
    {"name": "OpenSSL", "kind": "openssl",
     "url": "https://openssl-library.org/news/vulnerabilities/", "days": 365, "rank": 2, "cap": 40},
    {"name": "Node.js", "kind": "node",
     "url": "https://nodejs.org/en/feed/vulnerability.xml", "days": 120, "rank": 2, "pages": 2, "cap": 30},
    {"name": "Python", "kind": "python",
     "url": "https://python-security.readthedocs.io/", "days": 0, "rank": 3, "cap": 10},
    {"name": "Kubernetes", "kind": "kubernetes",
     "url": "https://kubernetes.io/docs/reference/issues-security/official-cve-feed/index.json",
     "days": 180, "rank": 2, "cap": 50},
    {"name": "OpenJDK", "kind": "openjdk",
     "url": "https://openjdk.org/groups/vulnerability/advisories/", "days": 365, "rank": 2, "pages": 2, "cap": 30},
    # ── OS ──
    #  Ubuntu: 보안 공지 RSS(/security/notices/rss.xml)와 같은 목록의 JSON 판을 읽는다 —
    #  RSS 에는 CVE ID 가 없고 공지 본문을 40번 더 열어야 하는데, notices.json 은 한 응답에 cves 까지 준다.
    #  limit 은 20 을 넘기면 422 Unprocessable Content 라 20 으로 고정한다.
    {"name": "Ubuntu USN", "kind": "ubuntu",
     "url": "https://ubuntu.com/security/notices.json?limit=20", "days": 10, "rank": 2, "cap": 40},
    {"name": "Red Hat", "kind": "redhat",
     "url": "https://access.redhat.com/hydra/rest/securitydata/cve.json?per_page=100&after={after}",
     "days": 7, "rank": 2, "cap": 60},
    {"name": "Debian DSA", "kind": "debian",
     "url": "https://www.debian.org/security/dsa-long", "days": 14, "rank": 2, "pages": 5, "cap": 30},
    # ── DB ──
    {"name": "PostgreSQL", "kind": "postgres",
     "url": "https://www.postgresql.org/support/security/", "days": 0, "rank": 2, "cap": 10},
    {"name": "Oracle CPU", "kind": "oracle",
     "url": "https://www.oracle.com/security-alerts/", "days": 0, "rank": 2, "per_section": 15, "cap": 40},

    # ── 2차 확장 11곳 (2026-12-17 사용자 승인 "이대로 전체 추가해 줘") ──
    #  각 출처의 실제 응답 형식은 2026-12-17 에 접속해 확인했다(주석의 형식 표기 참고).
    # ── 네트워크 · 방화벽 · VPN ──
    #  Cisco PSIRT: RSS 2.0. pubDate 가 RFC822 가 아니라 'YYYY-MM-DD HH:MM:SS.x' 이고
    #  CVE 는 요약문(description) 안에만 있다.
    {"name": "Cisco PSIRT", "kind": "rss_advisory",
     "url": "https://sec.cloudapps.cisco.com/security/center/psirtrss20/CiscoSecurityAdvisory.xml",
     "days": 45, "rank": 2, "cap": 40},
    #  Fortinet FortiGuard: RSS 2.0 (요청 시 filestore.fortiguard.com 으로 302, urllib 가 따라간다).
    #  요약문에 'CVSSv3 Score: 7.5' 와 CWE 가 있고, CVE 는 제목 또는 요약문에 있다(없는 공지도 있다).
    {"name": "Fortinet FortiGuard", "kind": "rss_advisory",
     "url": "https://www.fortiguard.com/rss/ir.xml",
     "days": 60, "rank": 2, "cap": 40, "cvss_from_summary": True},
    #  Palo Alto Networks PSIRT: RSS 2.0. 제목이 'CVE-… 제품: 설명 (Severity: HIGH)' 형식이고 요약문은 없다.
    {"name": "Palo Alto PSIRT", "kind": "paloalto",
     "url": "https://security.paloaltonetworks.com/rss.xml", "days": 60, "rank": 2, "cap": 40},
    # ── 가상화 · CI/CD · 형상관리 ──
    #  GitLab: Atom 1.9MB. 패치 릴리스 1편 본문에 CVE 가 수십 건이라 편당 상한을 둔다.
    {"name": "GitLab", "kind": "gitlab",
     "url": "https://about.gitlab.com/security-releases.xml",
     "days": 120, "rank": 2, "cap": 30, "per_entry": 25},
    #  Jenkins: 색인 HTML 에는 CVE 가 없어 최근 권고 페이지를 열어 읽는다(권고 1편에 CVE 10~20건).
    {"name": "Jenkins", "kind": "jenkins",
     "url": "https://www.jenkins.io/security/advisories/",
     "days": 180, "rank": 2, "pages": 3, "cap": 40},
    #  VMware/Broadcom: 공개 목록 화면은 Liferay SPA 라 정적 HTML 에 항목이 없다.
    #  화면이 쓰는 무인증 JSON API(POST getSecurityAdvisoryList)를 그대로 호출한다 — 로그인·쿠키 불필요.
    #  segment: VC = VMware Cloud Foundation, VA = Application Networking and Security(Avi 등).
    {"name": "VMware/Broadcom", "kind": "broadcom",
     "url": "https://support.broadcom.com/web/ecx/security-advisory",
     "api": "https://support.broadcom.com/web/ecx/security-advisory/-/securityadvisory/getSecurityAdvisoryList",
     "segments": ["VC", "VA"], "page_size": 50,
     "days": 120, "rank": 2, "cap": 40},
    # ── 브라우저 · 모바일 OS ──
    #  Google Chrome: Blogger Atom 피드. 기본 UA 로는 캡차 페이지가 오므로 브라우저 UA 로 읽는다.
    #  Stable/Extended Stable 글에 CVE 가 수십 건씩 실린다(편당 상한).
    {"name": "Google Chrome", "kind": "chrome",
     "url": "https://chromereleases.googleblog.com/feeds/posts/default",
     "days": 30, "rank": 2, "cap": 30, "per_entry": 40},
    #  Android Security Bulletin: 개요 HTML 에서 최신 월간 공지 링크를 찾아 2편을 열고 표에서 CVE 를 읽는다.
    {"name": "Android Bulletin", "kind": "android",
     "url": "https://source.android.com/docs/security/bulletin/asb-overview",
     "days": 120, "rank": 2, "pages": 2, "cap": 40},
    #  Apple: 릴리스 표(/en-us/100100)에서 최신 3편을 골라 상세 공지의 컴포넌트별 CVE 를 읽는다.
    {"name": "Apple Security", "kind": "apple",
     "url": "https://support.apple.com/en-us/100100",
     "days": 120, "rank": 2, "pages": 3, "cap": 40, "per_page": 30},
    # ── 추가 DB · 캐시 ──
    #  Redis: 저장소 보안 권고(GitHub Security Advisories API, 무인증) — GHSA 파서를 그대로 쓴다.
    {"name": "Redis", "kind": "gh_advisories",
     "url": "https://api.github.com/repos/redis/redis/security-advisories?per_page=100",
     "days": 365, "rank": 2, "cap": 30},
    #  MariaDB: KB 가 GitBook 으로 바뀌어 HTML 에 목록이 없지만, 문서 사이트가 .md 원문을 공개한다.
    #  community-server CVE 표(CVE·게시일·CVSS·수정 릴리스)를 그대로 읽는다.
    {"name": "MariaDB", "kind": "mariadb",
     "url": "https://mariadb.com/docs/server/security/cve/community-server.md",
     "days": 120, "rank": 2, "cap": 40},
]

# '제품·OS·DB 공식 공지' 로 묶어 세는 출처 이름 (cve.html 레일·요약 문구가 같은 기준을 쓴다)
OFFICIAL_SOURCE_NAMES = {s["name"] for s in PRODUCT_ADVISORY_SOURCES}
# 공식 공지에서 새로 편입할 CVE 의 발급연도 범위(올해 포함 몇 년).
#  Python 보안 색인처럼 최신 글이 없는 아카이브 페이지에서 2013~2015년 항목이 들어오는 것을 막는다.
ADVISORY_CVE_YEAR_SPAN = 3

# 별칭으로 더 잘 검색되는 CVE (GitHub PoC 검색 보강)
POC_ALIASES = {
    "CVE-2026-123007": ["nginx2root"],
    "CVE-2026-123633": ["nginx2root"],
    "CVE-2026-123634": ["nginx2root"],
    "CVE-2026-121810": ["nginx2root"],
    "CVE-2026-113425": ["nginx2root"],
    "CVE-2026-114938": ["java4shell"],
}
CVE_ID_RE = re.compile(r"CVE-\d{4}-\d{4,7}")
ALERT_FEED_DAYS = 14        # CISA 피드에서 볼 최근 발행 범위(일)
NEWS_CVE_DAYS = 7           # 뉴스 RSS 에서 볼 최근 발행 범위(일)
# 경보·공식 공지에서만 확인된 CVE 를 새로 수집할 최대 건수.
#  출처가 17곳 늘어(2026-12-17) 10건으로는 공식 공지가 하루에 소화되지 못해 30건으로 올렸다.
#  이 상한은 '하루에 새로 편입하는 양'만 제한하고, 남은 단서는 cve_alerts 에 남아 다음 회차에 이어진다.
#  밀린 후보를 한 번에 따라잡을 때는 CVE_ALERT_CANDIDATE_LIMIT=90 처럼 환경변수로 올린다.
ALERT_CANDIDATE_LIMIT = int(os.environ.get("CVE_ALERT_CANDIDATE_LIMIT", "30"))
# 경보 후보는 CIRCL 일괄 조회로 먼저 채우고, CIRCL 에 없는 소수만 NVD 단건 조회(45초×2회)로 보완한다.
#  상한을 두지 않으면 회차 시간이 300초를 넘어 공지 수집이 잘린다.
ALERT_NVD_LOOKUP_LIMIT = int(os.environ.get("CVE_ALERT_NVD_LOOKUP_LIMIT", "10"))
# 한 회차에 한 출처에서 새로 편입할 최대 건수.
#  Red Hat·Ubuntu·Debian 은 하루에도 수십 건이 올라와, 이 제한이 없으면 경보 후보 상한을
#  OS 패키지 CVE 가 모두 차지해 같은 날 들어온 WEB/WAS·DB 공지가 순서에서 밀린다.
#  (2026-12-17 첫 수집에서 Red Hat 59·Ubuntu 21·Debian 9 가 125건 중 89건을 차지했다.)
ALERT_CANDIDATE_PER_SOURCE = int(os.environ.get("CVE_ALERT_PER_SOURCE", "4"))

KEV_LIMIT = 25          # KEV 최근 추가분 (신규 카드로 세울 건수)
KEV_INDEX_MAX_AGE_H = 6 # KEV 전체 카탈로그 색인 재사용 시간(시간)
KEV_IMPORT_DAYS = 90    # 색인에만 있고 DB에 없는 KEV 항목을 보충할 최근 등재 범위(일)
KEV_FIELDS = ("kev_date_added", "kev_due_date", "kev_required_action", "kev_ransomware")
NVD_DAYS = 3            # NVD 최근 공개 범위(일)
NVD_LIMIT = 25          # NVD 신규 CVE 최대 건수

# ── 실시간 CVE 공식 스트림 4종 (2026-12-17 사용자 승인) ──
#  매일 08:00 자동 수집에 합류한다(별도 1~2시간 감시 스케줄 없음).
CVE_DELTA_URL = "https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/delta.json"
CVE_DELTA_LIMIT = 12      # delta 에서 원문(CVE JSON)을 받아 카드로 세울 최대 건수
EUVD_LAST_URL = "https://euvdservices.enisa.europa.eu/api/lastvulnerabilities"
EUVD_VULN_URL = "https://euvd.enisa.europa.eu/vulnerability/{id}"
OSV_MODIFIED_URL = "https://osv-vulnerabilities.storage.googleapis.com/{eco}/modified_id.csv"
OSV_VULN_URL = "https://api.osv.dev/v1/vulns/{id}"
OSV_ECOSYSTEMS = ("PyPI", "npm", "Maven", "Go", "Debian")
# 생태계 색인은 최신 수정순 CSV(전체는 npm 8.9MB) — 앞부분 64KB 만 읽어 최근 권고만 고른다.
OSV_CSV_BYTES = 64 * 1024
OSV_INDEX_SCAN = 400      # 색인에서 볼 최대 줄 수(악성 패키지 MAL- 항목이 앞을 차지한다)
OSV_INDEX_KEEP = 8        # 생태계별로 고를 최근 권고 수
OSV_LOOKUP_LIMIT = 15     # 상세(/v1/vulns) 조회 최대 건수
OSV_SEVERITY_MAP = {"CRITICAL": "CRITICAL", "HIGH": "HIGH", "MODERATE": "MEDIUM",
                    "MEDIUM": "MEDIUM", "LOW": "LOW"}
# NVD lastModStartDate 창 — 방금 CVSS·CWE·CPE 가 붙거나 수정된 CVE 를 '카드 보강'에 쓴다.
#  1일 창은 2,000건 상한(resultsPerPage) 안에 들어와 응답이 8MB 가드를 넘지 않는다.
NVD_MOD_DAYS = 1
NVD_MOD_LIMIT = 2000
CIRCL_EXTRA_LIMIT = 10  # CIRCL 경량 색인에서 새로 편입할 CVE 최대 건수
CIRCL_DISCOVER_DAYS = 2 # CIRCL 경량 색인 조회 범위(일) — NVD 3일 창과 겹쳐 신규만 추림
POC_QUERY_LIMIT = 38    # GitHub PoC 조회 최대 CVE 수
AI_BATCH = int(os.environ.get("CVE_AI_BATCH", "4"))     # EXAONE 1회 호출당 CVE 수
AI_TIME_BUDGET = int(os.environ.get("CVE_AI_TIME_BUDGET", "1500"))
AI_DESC_CHARS = int(os.environ.get("CVE_AI_DESC_CHARS", "650"))   # 프롬프트에 넣는 원문 설명 상한
USAGE_SCRIPT = "cve"

SEVERITY_KO = {"CRITICAL": "치명적", "HIGH": "높음", "MEDIUM": "보통", "LOW": "낮음", "UNKNOWN": "미평가"}


# ---------------------------------------------------------------------------
# 공통 유틸
# ---------------------------------------------------------------------------

def now_kst():
    return datetime.now(KST)


def now_str():
    return now_kst().strftime("%Y-%m-%d %H:%M:%S KST")


def parse_cache_time(value):
    """캐시 시각 파싱 — now_str()의 ' KST' 접미사가 붙은 값도 받아들인다.

    (strptime "%Y-%m-%d %H:%M:%S" 는 ' KST' 때문에 매번 ValueError 가 났고,
     그래서 12시간 PoC 캐시가 한 번도 재사용되지 못했다.)
    반환값은 KST 기준 naive datetime.
    """
    if not value:
        return None
    s = str(value).replace("KST", "").strip()
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d"):
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            continue
    return None


def clean(text, limit=None):
    s = "" if text is None else str(text)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    if limit and len(s) > limit:
        s = s[:limit].rstrip() + "…"
    return s


def http_json(url, timeout=40, retries=2, headers=None):
    hdrs = {"User-Agent": UA, "Accept": "application/json"}
    if headers:
        hdrs.update(headers)
    last_err = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=hdrs)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(read_limited(resp).decode("utf-8"))
        except urllib.error.HTTPError as e:
            last_err = e
            if e.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(8 * (attempt + 1))
                continue
            raise
        except Exception as e:  # noqa: BLE001  (타임아웃·연결 오류)
            last_err = e
            if attempt < retries:
                time.sleep(5 * (attempt + 1))
                continue
            raise
    raise last_err


_CIRCL_LAST_CALL = [0.0]


def circl_json(url, data=None, timeout=60, retries=3):
    """CIRCL(취약점 목록) API 전용 호출.

    익명 호출은 20회/분으로 제한되므로(/.well-known/api-policy.json) 호출 간격을 벌리고,
    429 면 Retry-After(없으면 20초)만큼 쉼 뒤 재시도한다. 여러 CVE 를 다룰 때는
    개별 조회를 반복하지 말고 /vulnerability/bulk 로 묶어 호출 수를 줄인다.
    """
    payload = json.dumps(data).encode("utf-8") if data is not None else None
    last_err = None
    for attempt in range(retries):
        gap = time.time() - _CIRCL_LAST_CALL[0]
        if gap < CIRCL_MIN_INTERVAL:
            time.sleep(CIRCL_MIN_INTERVAL - gap)
        headers = {"User-Agent": UA, "Accept": "application/json"}
        if payload is not None:
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=payload, headers=headers)
        _CIRCL_LAST_CALL[0] = time.time()
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = read_limited(resp, max_bytes=CIRCL_MAX_BYTES)
                return json.loads(raw.decode("utf-8"))
        except urllib.error.HTTPError as e:
            last_err = e
            if e.code == 429 and attempt < retries - 1:
                try:
                    wait = int(e.headers.get("Retry-After") or 0)
                except (TypeError, ValueError):
                    wait = 0
                time.sleep(min(max(wait + 2, 20), 46))
                continue
            if e.code in (500, 502, 503, 504) and attempt < retries - 1:
                time.sleep(5 * (attempt + 1))
                continue
            raise
        except Exception as e:  # noqa: BLE001  (타임아웃·연결 오류·크기 초과)
            last_err = e
            if attempt < retries - 1:
                time.sleep(5 * (attempt + 1))
                continue
            raise
    raise last_err


def load_cache():
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict):
                data.setdefault("analysis", {})
                data.setdefault("poc", {})
                return data
        except Exception:  # noqa: BLE001
            pass
    return {"analysis": {}, "poc": {}}


def save_cache(cache):
    tmp = CACHE_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False, indent=1)
    os.replace(tmp, CACHE_FILE)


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


# ---------------------------------------------------------------------------
# 1) 수집
# ---------------------------------------------------------------------------

def classify_severity(score):
    try:
        s = float(score)
    except (TypeError, ValueError):
        return "UNKNOWN"
    if s >= 9.0:
        return "CRITICAL"
    if s >= 7.0:
        return "HIGH"
    if s >= 4.0:
        return "MEDIUM"
    if s > 0:
        return "LOW"
    return "UNKNOWN"


def fetch_kev_catalog(timeout=90):
    """CISA KEV 카탈로그 **전체**를 받아 cve_id → KEV 메타 색인으로 만든다.

    기존 fetch_kev() 는 '최근 추가 25건'만 레코드로 세웠기 때문에, 등재 후 25건 밖으로
    밀려난 KEV 항목은 NVD·CIRCL·경보 경로로 다시 수집될 때 is_kev=False 로 들어왔고,
    --finish 의 upsert 가 그 값을 그대로 덮어써 KEV 표기·조치기한이 사라졌다
    (2026-12-02 CVE-2026-40217 · 기한 2026-12-02 유실 사례).
    수집 건수와 무관하게 전체 카탈로그(2026-12 기준 1,810건)를 대조 기준으로 둔다.
    """
    data = http_json(KEV_URL, timeout=timeout, retries=1)
    entries = {}
    for v in data.get("vulnerabilities") or []:
        cid = v.get("cveID")
        if not cid:
            continue
        entries[cid] = {
            "kev_date_added": v.get("dateAdded") or "",
            "kev_due_date": v.get("dueDate") or "",
            "kev_required_action": clean(v.get("requiredAction")),
            "kev_ransomware": clean(v.get("knownRansomwareCampaignUse")),
            "vendor": clean(v.get("vendorProject")),
            "product": clean(v.get("product")),
            "kev_description": clean(v.get("shortDescription")),
        }
    print(f"  [KEV] 카탈로그 {data.get('catalogVersion', '?')} · {len(entries)}건 색인")
    return {"catalog_version": data.get("catalogVersion", ""),
            "fetched_at": now_str(), "entries": entries}


def kev_index(cache=None, max_age_h=KEV_INDEX_MAX_AGE_H, force=False):
    """KEV 전체 색인을 돌려준다. cve_cache.json 의 'kev' 항목을 max_age_h 동안 재사용한다.

    --collect-only → --finish 처럼 나눠 실행해도 같은 날은 한 번만 내려받고,
    수집이 실패하면 보관된 색인으로 계속 진행한다(빈 색인보다 직전 색인이 낫다).
    """
    cache = cache if cache is not None else load_cache()
    cached = cache.get("kev") if isinstance(cache, dict) else None
    if not force and isinstance(cached, dict) and cached.get("entries"):
        ts = parse_cache_time(cached.get("fetched_at"))
        if ts is not None and (now_kst().replace(tzinfo=None) - ts) < timedelta(hours=max_age_h):
            return cached
    try:
        fresh = fetch_kev_catalog()
    except Exception as e:  # noqa: BLE001
        print(f"  [KEV] 카탈로그 수집 실패({type(e).__name__}) — 보관된 색인으로 대체")
        if isinstance(cached, dict) and cached.get("entries"):
            return cached
        return {"entries": {}, "fetched_at": ""}
    if isinstance(cache, dict):
        cache["kev"] = fresh
        save_cache(cache)
    return fresh


def apply_kev_index(records, index):
    """수집·DB 레코드를 KEV 카탈로그 전체와 대조해 is_kev·조치 정보를 맞춘다.

    · 카탈로그에 있는 CVE → is_kev=1, kev_date_added/due_date/required_action/ransomware 동기화
    · 카탈로그에 없는 CVE → 기존 값을 **지우지 않고** 그대로 둔다(카탈로그 일시 장애 대비)
    반환값: 실제로 바뀐 cve_id 목록
    """
    entries = (index or {}).get("entries") or {}
    changed = []
    matched = 0
    for r in records:
        e = entries.get(r.get("cve_id"))
        if not e:
            continue
        matched += 1
        touched = False
        if not r.get("is_kev"):
            r["is_kev"] = True
            touched = True
        for k in KEV_FIELDS:
            if e.get(k) and r.get(k) != e[k]:
                r[k] = e[k]
                touched = True
        for k in ("vendor", "product"):
            if not r.get(k) and e.get(k):
                r[k] = e[k]
                touched = True
        if not (r.get("description_orig") or "").strip() and e.get("kev_description"):
            r["description_orig"] = e["kev_description"]
            touched = True
        if touched:
            changed.append(r["cve_id"])
    print(f"  [KEV] 카탈로그 대조 — 대상 {len(records)}건 중 KEV {matched}건 · 표기 복구·갱신 {len(changed)}건")
    return changed


def fetch_kev(limit=KEV_LIMIT, index=None):
    """KEV 최근 추가분을 '신규 카드'용 레코드로 만든다(전체 표기는 apply_kev_index 담당)."""
    index = index if index is not None else kev_index()
    entries = index.get("entries") or {}
    vulns = sorted(entries.items(),
                   key=lambda kv: (kv[1].get("kev_date_added") or "", kv[0]), reverse=True)
    picked = []
    for cid, e in vulns[:limit]:
        picked.append({
            "cve_id": cid,
            "source": "CISA KEV",
            "vendor": e.get("vendor", ""),
            "product": e.get("product", ""),
            "published_at": e.get("kev_date_added") or "",
            "is_kev": True,
            "kev_date_added": e.get("kev_date_added", ""),
            "kev_due_date": e.get("kev_due_date", ""),
            "kev_required_action": e.get("kev_required_action", ""),
            "kev_ransomware": e.get("kev_ransomware", ""),
            "description_orig": e.get("kev_description", ""),
            "affected_products": [],
            "references": [],
            "cwe": [],
        })
    print(f"  [KEV] 최근 추가 {len(picked)}건 수집 (카탈로그 전체 {len(entries)}건)")
    return picked


def _circl_id(row):
    """경량 색인 응답 한 줄에서 CVE 식별자를 꺼낸다 (["cve-…", "cvelistv5"] 또는 {"id": …})."""
    if isinstance(row, (list, tuple)):
        return str(row[0]) if row else ""
    if isinstance(row, dict):
        return str(row.get("id") or row.get("vulnerability_id") or row.get("vuln_id") or "")
    return ""


def fetch_circl(max_cve=CIRCL_EXTRA_LIMIT, since_days=CIRCL_DISCOVER_DAYS,
                page_size=100, exclude=None):
    """CIRCL 경량 색인에서 다른 소스(KEV·NVD)에 아직 없는 새 CVE 만 후보로 받는다.

    기존 `/api/last/{n}` 목록 피드는 CSAF 권고·생태계 권고까지 통째로 실려 하루치가
    59MB까지 커졌고(2026-12-01·12-05·12-08 동일) 8MB 응답 상한에 걸려 수집이 실패했다.
    light=1 응답은 (ID, 출처)만 담아 수 KB 이므로 통째 다운로드 문제가 사라진다.
    제품·CVSS·CWE 같은 상세는 enrich_records 가 /vulnerability/bulk 로 한 번에 채운다.
    """
    since = (now_kst().date() - timedelta(days=since_days)).isoformat()
    url = CIRCL_LIGHT_URL.format(since=since, n=page_size)
    try:
        rows = circl_json(url, timeout=40, retries=2)
    except Exception as e:  # noqa: BLE001
        print(f"  [CIRCL] 수집 실패: {e}")
        return []
    if isinstance(rows, dict):  # {"metadata": …, "data": […]} 봉투 형태도 받아준다
        rows = rows.get("data") or []
    if not isinstance(rows, list):
        print(f"  [CIRCL] 예상 밖 응답 형식: {type(rows).__name__}")
        return []
    known = {str(x).upper() for x in (exclude or ())}
    ids, seen = [], set()
    for row in rows:
        cve_id = _circl_id(row).upper()
        if not CVE_ID_RE.fullmatch(cve_id):
            continue  # 생태계 권고 ID(PYSEC·GHSA 등)는 제외 — CVE 식별자만
        if cve_id in known or cve_id in seen:
            continue
        seen.add(cve_id)
        ids.append(cve_id)
    # 같은 해 안에서는 일련번호가 클수록 최근 발급 → 최신 우선으로 추린다
    ids.sort(key=lambda c: (c.split("-")[1], int(c.split("-")[2])), reverse=True)
    out = []
    for cve_id in ids[:max_cve]:
        out.append({
            "cve_id": cve_id,
            "source": "CIRCL CVE",
            "vendor": "",
            "product": "",
            "published_at": "",
            "is_kev": False,
            "description_orig": "",
            "affected_products": [],
            "references": [],
            "cwe": [],
        })
    print(f"  [CIRCL] 경량 색인(최근 {since_days}일) CVE {len(ids)}건 중 신규 {len(out)}건 확보")
    return out


def parse_cpe(criteria):
    """cpe:2.3:a:vendor:product:version:... → (vendor, product, version)"""
    parts = (criteria or "").split(":")
    if len(parts) < 6:
        return None
    vendor, product, version = parts[3], parts[4], parts[5]
    if vendor in ("*", "-") and product in ("*", "-"):
        return None
    return (vendor, product, version)


def extract_product_from_desc(desc):
    """NVD 분석 전(CPE 없음) CVE 설명에서 제품명·영향 버전을 추출한다.
    예: 'A security flaw has been discovered in yangzongzhuan RuoYi up to 4.8.3.' → ('yangzongzhuan RuoYi', '4.8.3')
    """
    d = clean(desc)
    if not d:
        return "", ""
    patterns = [
        r"\bin ([A-Za-z][\w:.+\-/]*(?: [A-Za-z0-9_.+\-/]+){0,4}?) (?:up to|before|prior to|through) ([0-9][\w.\-]*)",
        r"^([A-Za-z][\w:.+\-]{1,40}) versions? (?:from [\w.\-]+ )?before ([\w.\-]+)",
        r"\b(?:in|for|of) ([A-Za-z][\w:.+\-/]*(?: [A-Za-z0-9_.+\-/]+){0,4}?) versions? ([0-9][\w.\-]*)",
        r"\bin ([A-Za-z][\w:.+\-/]*(?: [A-Za-z0-9_.+\-/]+){0,4}) version ([vV]?[0-9][\w.\-]*)",
    ]
    for pat in patterns:
        m = re.search(pat, d, re.I)
        if m:
            name, ver = _clean_product_name(m.group(1), m.group(2))
            if len(name) >= 2:
                return name, ver
    # 보조: "A vulnerability in X" / "X < 2.0 allows"
    m = re.search(r"\b(?:vulnerability|flaw|weakness|issue)\s+(?:has been\s+\w+\s+)?in ([A-Za-z][\w:.+\-/]*(?: [A-Za-z0-9_.+\-/]+){0,4})", d, re.I)
    if m:
        name, ver = _clean_product_name(m.group(1), "")
        return name, ver
    return "", ""


def _clean_product_name(name, ver):
    name = (name or "").strip(" .,'\"")
    name = re.split(r"\.\s", name)[0].strip(" .,'\"")
    name = re.sub(r"^(?:the|a|an)\s+", "", name, flags=re.I)
    if not ver:
        m = re.match(r"(.+?)\s+([vV]?[0-9][\w.\-]*)$", name)
        if m:
            name, ver = m.group(1), m.group(2)
    return name, (ver or "").strip(" .,'\"")


def parse_nvd_cve(cve):
    """NVD 응답의 cve 객체 하나를 파이프라인 레코드로 바꾼다 (fetch_nvd·단건 조회 공용)."""
    cve_id = cve.get("id")
    if not cve_id:
        return None
    desc = ""
    for d in cve.get("descriptions") or []:
        if d.get("lang") == "en":
            desc = clean(d.get("value"))
            break
    metrics = cve.get("metrics") or {}
    score, severity = None, "UNKNOWN"
    for key in ("cvssMetricV31", "cvssMetricV40", "cvssMetricV30", "cvssMetricV2"):
        for m in metrics.get(key) or []:
            cd = m.get("cvssData") or {}
            if cd.get("baseScore") is not None:
                score = float(cd["baseScore"])
                severity = (cd.get("baseSeverity") or m.get("baseSeverity") or "").upper() or classify_severity(score)
                break
        if score is not None:
            break
    cwe = []
    for w in cve.get("weaknesses") or []:
        for d in w.get("description") or []:
            v = d.get("value") or ""
            if v.startswith("CWE-") and v not in cwe:
                cwe.append(v)
    vendors, products = {}, []
    for conf in cve.get("configurations") or []:
        for node in conf.get("nodes") or []:
            for cm in node.get("cpeMatch") or []:
                if not cm.get("vulnerable", True):
                    continue
                parsed = parse_cpe(cm.get("criteria"))
                if not parsed:
                    continue
                vendor, product, version = parsed
                key = (vendor, product)
                vendors.setdefault(key, set())
                if version not in ("*", "-"):
                    vendors[key].add(version)
    for (vendor, product), versions in vendors.items():
        vs = sorted(versions)
        label = f"{vendor.title()} {product}"
        if vs:
            shown = ", ".join(vs[:3]) + (" 외" if len(vs) > 3 else "")
            label = f"{label} ({shown})"
        products.append(label)
    if not products:
        # NVD 신규 CVE는 CPE 분석 전(configurations=null)이므로 설명에서 제품·버전을 도출
        name, ver = extract_product_from_desc(desc)
        if name:
            products.append(f"{name} ({ver})" if ver else name)
    refs = []
    for r in (cve.get("references") or [])[:8]:
        url_r = r.get("url")
        if not url_r:
            continue
        tags = r.get("tags") or []
        title = ", ".join(tags[:2]) if tags else ""
        refs.append({"url": url_r, "title": title})
    first = products[0] if products else ""
    vendor = first.split(" ")[0] if first else ""
    return {
        "cve_id": cve_id,
        "source": "NVD",
        "vendor": vendor,
        "product": first,
        "published_at": (cve.get("published") or "")[:10],
        "cvss_score": score,
        "severity": severity,
        "is_kev": False,
        "description_orig": desc,
        "affected_products": products[:8],
        "references": refs,
        "cwe": cwe[:4],
    }


def fetch_nvd_cve(cve_id):
    """NVD 단건 조회 — 경보·기사에서만 확인된 CVE 의 상세를 채울 때 쓴다. 없으면 None."""
    try:
        data = http_json(NVD_CVE_URL.format(cve_id=urllib.parse.quote(cve_id)), timeout=45, retries=1)
    except Exception as e:  # noqa: BLE001
        print(f"  [NVD] {cve_id} 단건 조회 실패: {type(e).__name__}")
        return None
    vulns = data.get("vulnerabilities") or []
    if not vulns:
        return None
    return parse_nvd_cve((vulns[0] or {}).get("cve") or {})


def fetch_nvd(days=NVD_DAYS, limit=NVD_LIMIT):
    end = datetime.now(timezone.utc)
    start = end - timedelta(days=days)
    url = NVD_URL.format(
        start=start.strftime("%Y-%m-%dT%H:%M:%S.000"),
        end=end.strftime("%Y-%m-%dT%H:%M:%S.000"),
    )
    try:
        data = http_json(url, timeout=90, retries=2)
    except Exception as e:  # noqa: BLE001
        print(f"  [NVD] 수집 실패: {e}")
        return []
    records = []
    for wrap in data.get("vulnerabilities") or []:
        rec = parse_nvd_cve(wrap.get("cve") or {})
        if rec:
            records.append(rec)
    # 최신 공개 우선 + 고위험 우선 정렬 후 상한
    records.sort(key=lambda r: (r.get("severity") == "CRITICAL", r.get("cvss_score") or 0, r.get("published_at") or ""), reverse=True)
    picked = records[:limit]
    print(f"  [NVD] 최근 {days}일 공개 CVE {len(records)}건 중 {len(picked)}건 선별")
    return picked


# ---------------------------------------------------------------------------
# 1-a-2) 실시간 CVE 공식 스트림 4종 (2026-12-17 사용자 승인)
#   NVD·CIRCL 반영보다 빠르거나 다른 경로로 올라오는 공식 데이터를 매일 08:00 수집에 합류시킨다.
#   ① MITRE CVEListV5 delta — CNA 가 등록·수정한 최신 CVE 원문(설명·CVSS·CWE·제품·공개일)
#   ② ENISA EUVD lastvulnerabilities — EU 취약점 DB 가 마지막으로 공개·갱신한 항목
#   ③ Google OSV 생태계 색인 — PyPI·npm·Maven·Go·Debian 최근 수정 권고의 CVE 별칭
#   ④ NVD lastModStartDate 창 — 방금 CVSS·CWE·CPE 가 붙은 CVE(새 카드가 아니라 '빈 칸 보강')
#   각 스트림은 형식이 바뀌거나 호출이 실패해도 다른 스트림·기존 수집을 멈추지 않는다.
# ---------------------------------------------------------------------------

def _stream_year_ok(cve_id):
    """실시간 스트림도 오래된 CVE 는 싣지 않는다 — 제품 공지와 같은 3년 기준."""
    return _cve_year(cve_id) >= now_kst().year - ADVISORY_CVE_YEAR_SPAN


def _cvelist_link(cve_id):
    """delta 행에 githubLink 가 없을 때 쓰는 cvelistV5 원문 경로(저장소 경로 규칙)."""
    parts = str(cve_id or "").upper().split("-")
    if len(parts) < 3 or not parts[2].isdigit():
        return ""
    num = parts[2]
    series = num[:3] if len(num) > 3 else num
    return ("https://raw.githubusercontent.com/CVEProject/cvelistV5/main/"
            f"cves/{parts[1]}/{series}xxx/{parts[0]}-{parts[1]}-{num}.json")


def fetch_cvelistv5_delta(limit=CVE_DELTA_LIMIT):
    """MITRE CVEListV5 delta.json → (레코드, 경보 단서).

    delta.json 은 CNA 가 방금 등록(new)·수정(updated)한 CVE 의 식별자와 원문 링크만 준다
    (건수가 계속 바뀌는 짧은 수명 파일). 원문 JSON 은 CVE 5.x 형식이라 CIRCL 파서를
    그대로 쓴다 — 설명·CVSS·CWE·영향 제품을 같은 기준으로 읽는다.
    """
    records, clues = [], []
    try:
        delta = http_json(CVE_DELTA_URL, timeout=40, retries=2)
    except Exception as e:  # noqa: BLE001
        print(f"  [CVEListV5] delta 조회 실패: {type(e).__name__}")
        return records, clues
    if not isinstance(delta, dict):
        print(f"  [CVEListV5] 예상 밖 응답 형식: {type(delta).__name__}")
        return records, clues
    rows = []
    for state in ("new", "updated"):
        for row in delta.get(state) or []:
            if isinstance(row, dict) and row.get("cveId"):
                rows.append((state, row))
    rows.sort(key=lambda kv: kv[1].get("dateUpdated") or "", reverse=True)
    picked, seen, stale = [], set(), 0
    for state, row in rows:
        cid = str(row.get("cveId") or "").strip().upper()
        if not CVE_ID_RE.fullmatch(cid) or cid in seen:
            continue
        if not _stream_year_ok(cid):
            stale += 1
            continue
        seen.add(cid)
        picked.append((state, cid, row))
        if len(picked) >= limit:
            break
    failed = 0
    for state, cid, row in picked:
        link = row.get("githubLink") or _cvelist_link(cid)
        doc = None
        try:
            if link:
                doc = http_json(link, timeout=40, retries=1)
        except Exception as e:  # noqa: BLE001
            failed += 1
            print(f"  [CVEListV5] {cid} 원문 조회 실패: {type(e).__name__}")
        detail = None
        if doc:
            detail = parse_circl_record(doc)
            if not detail:  # REJECTED 이거나 비어 있는 레코드는 카드로 세우지 않는다
                print(f"  [CVEListV5] {cid} — 철회(REJECTED)·원문 비어 있음으로 제외")
                continue
        desc = (detail or {}).get("description_orig") or ""
        if detail:
            # 원문을 받은 건만 카드로 세운다. 원문이 없으면 경보 단서로만 남겨
            # 기존 경보 후보 경로(CIRCL 일괄 → NVD 단건 → 공지 메타데이터)가 상세를 채우게 한다.
            records.append({
                "cve_id": cid,
                "source": "CVEListV5",
                "vendor": detail.get("vendor") or "",
                "product": detail.get("product") or "",
                "published_at": detail.get("published_at") or (row.get("dateUpdated") or "")[:10],
                "cvss_score": detail.get("cvss_score"),
                "severity": detail.get("severity") or "UNKNOWN",
                "is_kev": False,
                "description_orig": desc,
                "affected_products": detail.get("affected_products") or [],
                "references": detail.get("references") or [],
                "cwe": detail.get("cwe") or [],
            })
        clues.append({
            "cve_id": cid,
            "source": "CVEListV5",
            "title": ("CNA 신규 등록 " if state == "new" else "CNA 레코드 갱신 ") + cid,
            "link": row.get("cveOrgLink") or f"https://www.cve.org/CVERecord?id={cid}",
            "published_at": (row.get("dateUpdated") or "")[:10],
            "summary": clean(desc, 400) or f"{cid} — MITRE CVEListV5 {'신규 등록' if state == 'new' else '갱신'}",
            "rank": 2,
            "cve_ids": [cid],
        })
        time.sleep(0.25)
    note = f" · {now_kst().year - ADVISORY_CVE_YEAR_SPAN}년 이전 {stale}건 제외" if stale else ""
    note += f" · 원문 실패 {failed}건" if failed else ""
    print(f"  [CVEListV5] delta {len(rows)}건 중 카드 편입 {len(records)}건{note}")
    return records, clues


_EUVD_MONTHS = {m: i + 1 for i, m in enumerate(
    ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"))}


def _euvd_date(value):
    """EUVD 의 'Dec 17, 2026, 10:23:15 AM' → 'YYYY-MM-DD' (로케일과 무관하게 직접 파싱)."""
    m = re.match(r"([A-Za-z]{3})[a-z]*\s+(\d{1,2}),\s*(\d{4})", str(value or "").strip())
    if not m:
        return ""
    month = _EUVD_MONTHS.get(m.group(1)[:1].upper() + m.group(1)[1:3].lower())
    if not month:
        return ""
    return f"{int(m.group(3)):04d}-{month:02d}-{int(m.group(2)):02d}"


def parse_euvd_item(item):
    """EUVD 응답 1건을 파이프라인 레코드로 바꾼다 (별칭에 CVE 가 없는 EUVD 단독 항목은 None)."""
    if not isinstance(item, dict):
        return None
    aliases = [a.strip().upper() for a in str(item.get("aliases") or "").split("\n") if a.strip()]
    cve_id = next((a for a in aliases if CVE_ID_RE.fullmatch(a)), "")
    if not cve_id:
        return None
    try:
        score = float(item["baseScore"]) if item.get("baseScore") is not None else None
    except (TypeError, ValueError):
        score = None
    vendors, products = [], []
    for row in item.get("enisaIdVendor") or []:
        name = clean(((row or {}).get("vendor") or {}).get("name"), 80)
        if name and name not in vendors:
            vendors.append(name)
    for row in item.get("enisaIdProduct") or []:
        name = clean(((row or {}).get("product") or {}).get("name"), 80)
        if name and name not in products:
            products.append(name)
    refs = [u.strip() for u in str(item.get("references") or "").split("\n")
            if u.strip().startswith("http")]
    vendor = vendors[0] if vendors else ""
    product = products[0] if products else ""
    label = " ".join(x for x in (vendor, product) if x)
    return {
        "cve_id": cve_id,
        "source": "ENISA EUVD",
        "vendor": vendor,
        "product": product,
        "published_at": _euvd_date(item.get("datePublished")),
        "cvss_score": score,
        "severity": classify_severity(score) if score is not None else "UNKNOWN",
        "is_kev": False,
        "description_orig": clean(item.get("description"), 1400),
        "affected_products": [label] if label else [],
        "references": [{"url": u, "title": ""} for u in refs[:6]],
        "cwe": [],
    }


def fetch_euvd():
    """ENISA EUVD lastvulnerabilities → (레코드, 경보 단서).

    이 엔드포인트는 최근 공개·갱신 항목을 8건까지만 준다(2026-12-17 확인 — 개수 파라미터 없음).
    별칭(aliases)에 CVE ID 가 있는 항목만 편입하고, EUVD 전용 ID 뿐이면 건너뛴다.
    """
    records, clues = [], []
    try:
        items = http_json(EUVD_LAST_URL, timeout=45, retries=2)
    except Exception as e:  # noqa: BLE001
        print(f"  [ENISA EUVD] 조회 실패: {type(e).__name__}")
        return records, clues
    if isinstance(items, dict):  # {"items": […]} 봉투 형태도 받아준다
        items = items.get("items") or items.get("data") or []
    if not isinstance(items, list):
        print(f"  [ENISA EUVD] 예상 밖 응답 형식: {type(items).__name__}")
        return records, clues
    no_cve, stale = 0, 0
    for item in items:
        rec = parse_euvd_item(item)
        if not rec:
            no_cve += 1
            continue
        if not _stream_year_ok(rec["cve_id"]):
            stale += 1
            continue
        records.append(rec)
        euvd_id = str((item or {}).get("id") or "")
        clue = {
            "cve_id": rec["cve_id"],
            "source": "ENISA EUVD",
            "title": clean((item or {}).get("description"), 110) or f"EUVD {euvd_id}",
            "link": EUVD_VULN_URL.format(id=euvd_id) if euvd_id else "",
            "published_at": rec["published_at"],
            "summary": clean((item or {}).get("description"), 400),
            "rank": 3,
            "cve_ids": [rec["cve_id"]],
        }
        if rec["cvss_score"] is not None:
            clue["cvss"] = rec["cvss_score"]
        if rec["severity"] not in ("", "UNKNOWN"):
            clue["severity"] = rec["severity"]
        clues.append(clue)
    note = f" · CVE 별칭 없음 {no_cve}건" if no_cve else ""
    note += f" · {now_kst().year - ADVISORY_CVE_YEAR_SPAN}년 이전 {stale}건 제외" if stale else ""
    print(f"  [ENISA EUVD] 최근 공개 {len(items)}건 중 카드 편입 {len(records)}건{note}")
    return records, clues


_OSV_ADVISORY_PREFIXES = ("GHSA-", "PYSEC-", "GO-", "RUSTSEC-", "OSV-", "DEBIAN-CVE-",
                          "UBUNTU-CVE-", "MAVEN-", "NPM-", "NUGET-", "PACKAGIST-",
                          "CRAN-", "SWIFT-", "HEX-", "PUB-")


def _osv_recent_ids(eco, scan=OSV_INDEX_SCAN, keep=OSV_INDEX_KEEP):
    """생태계 색인(modified_id.csv) 앞부분만 받아 최근 수정된 권고 ID 를 고른다.

    색인은 최신 수정순 CSV 이고 전체 크기가 npm 8.9MB·Debian 4.1MB 라 통째로 받지 않는다.
    앞 64KB 만 읽고(잘린 마지막 줄 버림) 악성 패키지(MAL-…)는 CVE 가 없어 건너뛴다.
    """
    url = OSV_MODIFIED_URL.format(eco=eco)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=45) as resp:
        raw = resp.read(OSV_CSV_BYTES)
    lines = raw.decode("utf-8", "ignore").splitlines()
    if lines:
        lines = lines[:-1]
    out = []
    for line in lines[:scan]:
        if "," not in line:
            continue
        stamp, vid = line.rsplit(",", 1)
        vid = vid.strip()
        if not vid or not vid.upper().startswith(_OSV_ADVISORY_PREFIXES):
            continue
        out.append((stamp.strip(), vid))
        if len(out) >= keep:
            break
    return out


def parse_osv_vuln(doc):
    """OSV 상세(/v1/vulns/{id}) 1건 → 레코드. CVE 별칭이 없으면 None.

    OSV 는 CVSS '벡터'만 주고 점수는 주지 않으므로 cvss_score 는 비워 두고
    (database_specific.severity 는 GitHub 가 매긴 등급 — 실제 공개값)
    수집 뒤 CIRCL·NVD 보강 단계에서 점수를 채운다.
    """
    if not isinstance(doc, dict):
        return None
    aliases = [str(a).strip().upper() for a in (doc.get("aliases") or []) if a]
    cve_id = next((a for a in aliases if CVE_ID_RE.fullmatch(a)), "")
    if not cve_id:
        return None
    db = doc.get("database_specific") or {}
    cwe = [str(c).strip().upper() for c in (db.get("cwe_ids") or [])
           if str(c).upper().startswith("CWE-")]
    if not cwe:  # 일부 생태계 권고는 affected 쪽 database_specific 에 CWE 를 둔다
        for aff in doc.get("affected") or []:
            for c in ((aff or {}).get("database_specific") or {}).get("cwe_ids") or []:
                if str(c).upper().startswith("CWE-") and str(c).upper() not in cwe:
                    cwe.append(str(c).upper())
    labels, eco, first_name = [], "", ""
    for aff in doc.get("affected") or []:
        pkg = (aff or {}).get("package") or {}
        name = clean(pkg.get("name"), 60)
        if not name:
            continue
        pkg_eco = clean(pkg.get("ecosystem"), 30)
        label = f"{pkg_eco} {name}".strip()
        if label not in labels:
            labels.append(label)
        if not eco:
            eco = pkg_eco
        if not first_name:
            first_name = name
    summary = clean(doc.get("summary"), 300)
    details = clean(doc.get("details"), 1100)
    desc = summary
    if details and details != summary:
        desc = (summary + ". " if summary else "") + details
    refs = []
    for r in doc.get("references") or []:
        u = (r or {}).get("url")
        if u:
            refs.append({"url": u, "title": ""})
    return {
        "cve_id": cve_id,
        "source": "Google OSV",
        "vendor": eco,
        "product": first_name,
        "published_at": (doc.get("published") or "")[:10],
        "cvss_score": None,
        "severity": OSV_SEVERITY_MAP.get(str(db.get("severity") or "").upper(), "UNKNOWN"),
        "is_kev": False,
        "description_orig": desc,
        "affected_products": labels[:4],
        "references": refs[:8],
        "cwe": cwe[:4],
    }


def fetch_osv(limit=OSV_LOOKUP_LIMIT):
    """Google OSV — 생태계 색인 → 상세 조회로 CVE 별칭이 있는 최근 권고만 편입한다."""
    records, clues = [], []
    candidates = []
    for eco in OSV_ECOSYSTEMS:
        try:
            rows = _osv_recent_ids(eco)
        except Exception as e:  # noqa: BLE001
            print(f"  [Google OSV] {eco} 색인 조회 실패: {type(e).__name__}")
            continue
        if rows:
            candidates.append((eco, rows))
    # 생태계를 번갈아 가며 상세를 조회한다 — 한 생태계가 조회 한도를 다 쓰지 않게
    order = []
    for i in range(max((len(rows) for _eco, rows in candidates), default=0)):
        for eco, rows in candidates:
            if i < len(rows):
                order.append((eco, rows[i][1]))
    looked, seen = 0, set()
    for eco, osv_id in order:
        if looked >= limit:
            break
        looked += 1
        try:
            doc = http_json(OSV_VULN_URL.format(id=urllib.parse.quote(osv_id)), timeout=40, retries=1)
        except Exception as e:  # noqa: BLE001
            print(f"  [Google OSV] {osv_id} 상세 조회 실패: {type(e).__name__}")
            continue
        rec = parse_osv_vuln(doc)
        if not rec:
            continue  # CVE 별칭 없는 권고(GHSA 단독 등)
        if not _stream_year_ok(rec["cve_id"]) or rec["cve_id"] in seen:
            continue
        seen.add(rec["cve_id"])
        records.append(rec)
        clues.append({
            "cve_id": rec["cve_id"],
            "source": "Google OSV",
            "title": clean(doc.get("summary"), 110) or osv_id,
            "link": f"https://osv.dev/vulnerability/{osv_id}",
            "published_at": rec["published_at"],
            "summary": clean(doc.get("details"), 400),
            "rank": 3,
            "cve_ids": [rec["cve_id"]],
        })
        time.sleep(0.2)
    print(f"  [Google OSV] 생태계 {len(OSV_ECOSYSTEMS)}곳 색인 · 상세 조회 {looked}건 중 카드 편입 {len(records)}건")
    return records, clues


def fetch_nvd_modified(days=NVD_MOD_DAYS, limit=NVD_MOD_LIMIT):
    """NVD lastModStartDate 창 — 방금 CVSS·CWE·CPE 가 붙거나 수정된 CVE 색인.

    최근 공개(pubStartDate)만 보면 몇 달 전 공개된 CVE 에 지금 점수·CWE 가 붙은 경우를 놓친다.
    한 번에 받을 건수를 2,000건(resultsPerPage 상한)으로 묶고 실패해도 수집은 계속한다.
    """
    end = datetime.now(timezone.utc)
    start = end - timedelta(days=days)
    url = NVD_MOD_URL.format(
        start=start.strftime("%Y-%m-%dT%H:%M:%S.000"),
        end=end.strftime("%Y-%m-%dT%H:%M:%S.000"),
        limit=limit,
    )
    try:
        data = http_json(url, timeout=120, retries=1)
    except Exception as e:  # noqa: BLE001
        print(f"  [NVD] 최근 {days}일 수정분 조회 실패: {type(e).__name__}")
        return {}
    index = {}
    for wrap in data.get("vulnerabilities") or []:
        rec = parse_nvd_cve((wrap or {}).get("cve") or {})
        if rec and rec.get("cve_id"):
            index[str(rec["cve_id"]).upper()] = rec
    print(f"  [NVD] 최근 {days}일 수정분 {len(index)}건 색인(보강용)")
    return index


def apply_nvd_mod_enrichment(records, index, only_empty=True):
    """NVD 수정분 색인으로 카드의 빈 칸(CVSS·CWE·제품·영향 제품)만 채운다.

    이미 있는 값은 건드리지 않는다 — KEV·CNA 가 준 제품명을 덮지 않기 위해서다.
    """
    if not index:
        return []
    filled = []
    for r in records:
        mod = index.get(str(r.get("cve_id") or "").upper())
        if not mod:
            continue
        changed = []
        if r.get("cvss_score") is None and mod.get("cvss_score") is not None:
            r["cvss_score"] = mod["cvss_score"]
            r["severity"] = mod.get("severity") or classify_severity(mod["cvss_score"])
            changed.append("CVSS")
        if not r.get("cwe") and mod.get("cwe"):
            r["cwe"] = mod["cwe"]
            changed.append("CWE")
        if only_empty and not (r.get("product") or "").strip() and (mod.get("product") or "").strip():
            r["vendor"] = mod.get("vendor") or r.get("vendor") or ""
            r["product"] = mod["product"]
            changed.append("제품")
        if not r.get("affected_products") and mod.get("affected_products"):
            r["affected_products"] = mod["affected_products"]
            changed.append("영향제품")
        if changed:
            refresh_stale_cvss_text(r)
            filled.append((r["cve_id"], changed))
    if filled:
        by_field = {}
        for _cid, fields in filled:
            for f in fields:
                by_field[f] = by_field.get(f, 0) + 1
        summary = " · ".join(f"{k} {v}건" for k, v in by_field.items())
        print(f"  [NVD] 수정분으로 카드 {len(filled)}건 보강 ({summary})")
    else:
        print("  [NVD] 수정분으로 보강할 빈 칸 없음")
    return filled


def collect_realtime_streams():
    """실시간 공식 스트림 3종(CVEListV5·EUVD·OSV)을 모아 (레코드, 단서, 통계) 로 돌려준다."""
    records, clues, stats = [], [], {}
    for name, fetcher in (("CVEListV5", fetch_cvelistv5_delta),
                          ("ENISA EUVD", fetch_euvd),
                          ("Google OSV", fetch_osv)):
        try:
            recs, items = fetcher()
        except Exception as e:  # noqa: BLE001  (한 스트림의 형식 변경이 배치를 멈추지 않게)
            print(f"  [{name}] 스트림 수집 실패: {type(e).__name__}")
            recs, items = [], []
        stats[name] = len(recs)
        records.extend(recs)
        clues.extend(items)
    total = len({r["cve_id"] for r in records})
    print(f"  [스트림] 실시간 공식 스트림 CVE {total}건 "
          + " / ".join(f"{k} {v}" for k, v in stats.items()))
    return records, clues, stats


# ---------------------------------------------------------------------------
# 1-b) 경보·보안 뉴스에서 CVE 캐내기
#   NVD·CIRCL 반영이 늦거나 CISA KEV 등재 전인 긴급 취약점은 피드만으로는 놓친다.
#   (2026-11-18 Java4Shell 사례: CISA 경보·보안 매체는 06:00 공개 직후 보도했지만
#    NVD 반영은 그 뒤였고 KEV 에는 아직 없어 수집 목록에 들어오지 못했다.)
# ---------------------------------------------------------------------------

def feed_date(value):
    """RSS pubDate(RFC822)·Atom(ISO8601) 문자열을 'YYYY-MM-DD' 로 바꾼다. 실패하면 ''."""
    from email.utils import parsedate_to_datetime
    raw = (value or "").strip()
    if not raw:
        return ""
    try:
        return parsedate_to_datetime(raw).astimezone(timezone.utc).strftime("%Y-%m-%d")
    except Exception:  # noqa: BLE001
        pass
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", raw)
    return m.group(0) if m else ""


def parse_feed_items(raw):
    """RSS 2.0·Atom 피드를 [{title, link, summary, published_at}] 로 파싱한다."""
    import xml.etree.ElementTree as ET
    try:
        root = safe_xml_fromstring(raw)
    except (ET.ParseError, ValueError):
        return []
    out = []
    for node in root.iter():
        tag = node.tag.split("}")[-1]
        if tag not in ("item", "entry"):
            continue
        title = link = summary = published = ""
        for child in list(node):
            ctag = child.tag.split("}")[-1]
            if ctag == "title" and not title:
                title = clean(child.text or "")
            elif ctag == "link":
                href = child.get("href")
                if href and child.get("rel") in (None, "alternate") and not link:
                    link = href.strip()
                elif not href and (child.text or "").strip() and not link:
                    link = child.text.strip()
            elif ctag in ("description", "summary", "content", "encoded") and not summary:
                summary = clean(child.text or "")
            elif ctag in ("pubDate", "published", "updated", "date") and not published:
                published = (child.text or "").strip()
        if title and link:
            out.append({"title": title, "link": link, "summary": summary, "published_at": feed_date(published)})
    return out


def _recent(date_str, days):
    if not date_str:
        return True
    try:
        d = datetime.strptime(date_str[:10], "%Y-%m-%d").date()
    except ValueError:
        return True
    return (now_kst().date() - d).days <= days


def cisa_source(url):
    """CISA 피드 항목 URL → (표시 이름, 우선순위). 낮을수록 먼저 수집한다."""
    u = url or ""
    if "/news-events/alerts/" in u:
        return "CISA Alert", 0
    if "/news-events/ics-advisories/" in u:
        return "CISA ICS Advisory", 2
    return "CISA Advisory", 1


def fetch_cisa_items(days=ALERT_FEED_DAYS):
    """CISA Cybersecurity Alerts/Advisories 피드의 최근 항목."""
    try:
        req = urllib.request.Request(CISA_ADVISORY_FEED, headers={"User-Agent": UA, "Accept": "application/rss+xml, application/xml"})
        with urllib.request.urlopen(req, timeout=45) as resp:
            raw = read_limited(resp, MAX_HTML_BYTES).decode("utf-8", errors="ignore")
    except Exception as e:  # noqa: BLE001
        print(f"  [CISA] 경보 피드 수집 실패: {type(e).__name__}")
        return []
    items = []
    for it in parse_feed_items(raw):
        if not _recent(it["published_at"], days):
            continue
        source, rank = cisa_source(it["link"])
        it["source"] = source
        it["rank"] = rank
        items.append(it)
    if items:
        alerts = sum(1 for i in items if i["rank"] == 0)
        print(f"  [CISA] 최근 {days}일 피드 {len(items)}건 (경보 {alerts}건)")
    return items


def fetch_news_items(feed):
    """주요 보안 매체 RSS 의 최근 항목."""
    try:
        req = urllib.request.Request(feed["url"], headers={"User-Agent": UA, "Accept": "application/rss+xml, application/xml"})
        with urllib.request.urlopen(req, timeout=35) as resp:
            raw = read_limited(resp, MAX_HTML_BYTES).decode("utf-8", errors="ignore")
    except Exception as e:  # noqa: BLE001
        print(f"  [{feed['name']}] 피드 수집 실패: {type(e).__name__}")
        return []
    items = [it for it in parse_feed_items(raw) if _recent(it["published_at"], feed.get("days", NEWS_CVE_DAYS))]
    for it in items:
        it["source"] = feed["name"]
        it["rank"] = 3
    return items


def fetch_vendor_items(feed):
    """보안기업 피드(RSS). 항목이 수천 건인 피드(MSRC 등)는 cap 으로 앞부분만 본다."""
    try:
        req = urllib.request.Request(feed["url"], headers={"User-Agent": UA, "Accept": "application/rss+xml, application/xml"})
        with urllib.request.urlopen(req, timeout=45) as resp:
            raw = read_limited(resp, MAX_HTML_BYTES).decode("utf-8", errors="ignore")
    except Exception as e:  # noqa: BLE001
        print(f"  [{feed['name']}] 피드 수집 실패: {type(e).__name__}")
        return []
    parsed = parse_feed_items(raw)
    cap = feed.get("cap")
    if cap:
        parsed = parsed[: int(cap)]
    items = [it for it in parsed if _recent(it["published_at"], feed.get("days", NEWS_CVE_DAYS))]
    for it in items:
        it["source"] = feed["name"]
        it["rank"] = feed.get("rank", 3)
    if items:
        print(f"  [{feed['name']}] 최근 {feed.get('days', NEWS_CVE_DAYS)}일 {len(items)}건")
    return items


def fetch_kr_board_items(board):
    """국내 기관 게시판(HTML 표)의 최근 글. 제목에 CVE ID 가 있으면 그대로 단서가 된다.

    KISA 보호나라 게시판은 서버렌더링 표(<td class="sbj"><a href="...view.do...">)로 내려온다.
    """
    try:
        req = urllib.request.Request(board["url"], headers={"User-Agent": UA, "Accept": "text/html"})
        with urllib.request.urlopen(req, timeout=35) as resp:
            raw = read_limited(resp, MAX_HTML_BYTES).decode("utf-8", errors="ignore")
    except Exception as e:  # noqa: BLE001
        print(f"  [{board['name']}] 게시판 수집 실패: {type(e).__name__}")
        return []

    items = []
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", raw, re.S):
        m = re.search(r'href="([^"]*view\.do[^"]*)"[^>]*>(.*?)</a>', row, re.S)
        if not m:
            continue
        title = clean(html.unescape(re.sub(r"<[^>]+>", "", m.group(2))))
        if not title:
            continue
        href = html.unescape(m.group(1))
        link = urllib.parse.urljoin(board["url"], href)
        dm = re.search(r'(\d{4}-\d{2}-\d{2})', row)
        published = dm.group(1) if dm else ""
        if not _recent(published, board.get("days", NEWS_CVE_DAYS)):
            continue
        items.append({"title": title, "link": link, "summary": title,
                      "published_at": published, "source": board["name"], "rank": board.get("rank", 3)})
    if items:
        print(f"  [{board['name']}] 최근 {board.get('days', NEWS_CVE_DAYS)}일 {len(items)}건")
    return items


# ---------------------------------------------------------------------------
# 1-c) 제품·런타임·OS·DB 공식 보안 공지 (2026-12-17 확장)
#   NVD·CIRCL·KEV 는 CVE 레코드가 등록된 뒤에야 잡히므로, 벤더가 먼저 공지하고
#   레코드 등록이 늦는 제품(HTTP 서버·WAS·런타임·OS·DB) 취약점을 공지 원문에서 바로 읽는다.
#   각 출처의 실제 응답 형식은 2026-12-17 에 접속해 확인했고, 파서는 그 구조만 가정한다.
#   형식이 바뀌어 파싱이 비면 그 출처만 0건으로 넘어가고 전체 수집은 계속된다.
# ---------------------------------------------------------------------------

def http_text(url, timeout=45, accept=None, ua=None):
    """HTML/XML 원문을 상한 안에서 받아 문자열로 돌려준다(목록 페이지·공지 본문용).

    ua: 브라우저 UA 를 요구하는 출처(Google Chrome 블로그 피드)에만 넘긴다.
    """
    req = urllib.request.Request(url, headers={
        "User-Agent": ua or UA,
        "Accept": accept or "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    })
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return read_limited(resp, MAX_HTML_BYTES).decode("utf-8", errors="ignore")


# Blogger(Google Chrome 릴리스 블로그)는 봇 UA 에 캡차 페이지를 돌려준다(2026-12-17 확인).
#  공개 피드 자체는 누구나 읽는 자료라, 그 출처에만 브라우저 UA 를 쓴다.
BROWSER_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def http_post_json(url, payload, timeout=45, retries=1, headers=None):
    """JSON 본문을 POST 하고 JSON 응답을 돌려준다(VMware/Broadcom 공개 목록 API).

    조회 조건만 보내는 읽기 요청이며 로그인·쿠키가 필요 없다. 실패는 호출한 파서가 출처 단위로 격리한다.
    """
    hdrs = {"User-Agent": UA, "Accept": "application/json, text/plain, */*",
            "Content-Type": "application/json"}
    if headers:
        hdrs.update(headers)
    body = json.dumps(payload).encode("utf-8")
    last_err = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, data=body, headers=hdrs, method="POST")
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(read_limited(resp).decode("utf-8"))
        except urllib.error.HTTPError as e:
            last_err = e
            if e.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(6 * (attempt + 1))
                continue
            raise
        except Exception as e:  # noqa: BLE001  (타임아웃·연결 오류)
            last_err = e
            if attempt < retries:
                time.sleep(4 * (attempt + 1))
                continue
            raise
    raise last_err


def _cve_year(cve_id):
    """CVE-YYYY-NNNNN → YYYY(정수). 형식이 아니면 0."""
    m = re.match(r"CVE-(\d{4})-", str(cve_id or ""))
    return int(m.group(1)) if m else 0


def strip_tags(value):
    """태그를 지우고 엔티티를 풀어 한 줄 문자열로 만든다."""
    return clean(html.unescape(re.sub(r"<[^>]+>", " ", value or "")))


def _long_date(value):
    """'1 December 2026' · 'December 2026' 같은 영문 표기를 'YYYY-MM-DD' 로 바꾼다(일자 없으면 '')."""
    s = clean(value)
    if not s:
        return ""
    for fmt in ("%d %B %Y", "%d %b %Y", "%B %d, %Y", "%b %d, %Y", "%d %B, %Y"):
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", s)
    return m.group(0) if m else ""


SEVERITY_WORDS = {
    "critical": "CRITICAL", "중요": "HIGH", "important": "HIGH", "high": "HIGH",
    "moderate": "MEDIUM", "medium": "MEDIUM", "low": "LOW", "negligible": "LOW",
}


def _advisory_item(title, link, summary, published="", cve_ids=None, severity=None, cvss=None):
    """공지 항목 하나 — severity·cvss 는 벤더가 공지에 적은 위험도(원본 값)만 담는다.

    NVD·CIRCL 에 CVSS 가 비어 있는 신규 CVE 가 '미평가' 로만 남지 않도록, 공지에 표기된
    위험도(critical/important/moderate/low 등)를 후보 단계에서 함께 넘긴다(추정값 아님).
    """
    # 제목은 카드·경보 단서에 그대로 실리므로 300자로 제한한다. CVE 목록이 긴 공지(예: USN-9892-1
    # Linux kernel 패키지 — CVE 3,000건 이상)에서 제목이 54KB 로 부풀어 cve_alerts 가 185MB 가 되고,
    # SQLite 정렬 임시 파일이 /tmp 상한을 넘어 'database or disk is full' 로 빌드가 멈추던 결함 방지.
    item = {"title": clean(title, 300), "link": link, "summary": clean(summary),
            "published_at": published or "",
            "cve_ids": list(dict.fromkeys(cve_ids or []))}
    sev = SEVERITY_WORDS.get(str(severity or "").strip().lower())
    if sev:
        item["severity"] = sev
    try:
        if cvss is not None and str(cvss).strip():
            item["cvss"] = float(str(cvss).strip())
    except (TypeError, ValueError):
        pass
    return item


def _fetch_httpd_advisories(src):
    """Apache HTTP Server 취약점 목록 — 릴리스('Fixed in … 2.4.66')별 CVE 블록."""
    raw = http_text(src["url"])
    heads = [(m.start(), m.group(1)) for m in
             re.finditer(r'<h1 id="([\d.]+)">Fixed in Apache HTTP Server [\d.]+</h1>', raw)]
    items = []
    for i, (pos, ver) in enumerate(heads):
        end = heads[i + 1][0] if i + 1 < len(heads) else len(raw)
        seg = raw[pos:end]
        dm = re.search(r'<time datetime="(\d{4}-\d{2}-\d{2})"', seg[:1500])
        published = dm.group(1) if dm else ""
        for m in re.finditer(r'<h3 id="(CVE-\d{4}-\d{4,7})">(.{0,600}?)</h3>', seg, re.S):
            cve, block = m.group(1), m.group(2)
            sev = re.search(r'\((critical|important|moderate|low)\)', block, re.I)
            name = re.search(r'<name name="[^"]*">(.*?)</name>', block, re.S)
            title = strip_tags(name.group(1)) if name else cve
            items.append(_advisory_item(
                f"Apache HTTP Server {ver}: {title}",
                f"{src['url']}#{cve}",
                f"[{sev.group(1) if sev else 'severity 미표기'}] {title} — {ver} 에서 수정",
                published, [cve], severity=sev.group(1) if sev else None))
    return items


def _fetch_tomcat_advisories(src):
    """Apache Tomcat 보안 페이지 — 'Fixed in Apache Tomcat 10.1.63'(날짜) + CVE 문단."""
    raw = http_text(src["url"])
    heads = [(m.start(), m.group(1), m.group(2)) for m in re.finditer(
        r'<h3 id="Fixed_in_Apache_Tomcat_[^"]*"><span class="pull-right">(\d{4}-\d{2}-\d{2})</span>'
        r'\s*Fixed in Apache Tomcat ([^<]*)</h3>', raw)]
    items = []
    for i, (pos, published, ver) in enumerate(heads):
        end = heads[i + 1][0] if i + 1 < len(heads) else len(raw)
        seg = raw[pos:end]
        for p in re.finditer(r'<p>(.*?)</p>', seg, re.S):
            block = p.group(1)
            cves = list(dict.fromkeys(CVE_ID_RE.findall(block)))
            if not cves:
                continue
            strong = re.search(r'<strong>(.*?)</strong>', block, re.S)
            title = strip_tags(strong.group(1)) if strong else ""
            sev = re.match(r'\s*(Critical|Important|Moderate|Low)\s*[:：]\s*', title, re.I)
            grade = sev.group(1) if sev else "severity 미표기"
            if sev:
                title = title[sev.end():]
            items.append(_advisory_item(
                f"Apache Tomcat {ver.strip()}: {title} ({', '.join(cves)})",
                src["url"] + "#" + re.sub(r"[^A-Za-z0-9]+", "_", ver.strip()),
                f"[{grade}] {title}",
                published, cves, severity=sev.group(1) if sev else None))
    return items


def _fetch_nginx_advisories(src):
    """NGINX 보안 공지 — 목록 항목(제목 + CVE 링크). 게시판에 날짜가 없어 앞쪽 최신분만 본다."""
    raw = http_text(src["url"])
    items = []
    for m in re.finditer(r'<li><p>(.*?)</p></li>', raw, re.S):
        body = m.group(1)
        cves = list(dict.fromkeys(CVE_ID_RE.findall(body)))
        if not cves:
            continue
        parts = re.split(r'<br\s*/?>', body)
        title = strip_tags(parts[0]) if parts else ""
        adv = re.search(r'href="([^"]+)"', body)
        items.append(_advisory_item(
            f"NGINX: {title} ({', '.join(cves)})",
            html.unescape(adv.group(1)) if adv else src["url"],
            strip_tags(body), "", cves))
    return items


def _fetch_gh_advisories(src):
    """GitHub Security Advisories API(전역 생태계 색인·PHP 저장소 권고 공통) — JSON 목록."""
    data = http_json(src["url"], timeout=45, retries=1,
                     headers={"Accept": "application/vnd.github+json"})
    if isinstance(data, dict):
        data = data.get("items") or []
    items = []
    for a in data or []:
        if not isinstance(a, dict):
            continue
        ids = [str(x.get("value") or "") for x in (a.get("identifiers") or [])
               if str(x.get("type") or "").upper() == "CVE"]
        if a.get("cve_id"):
            ids.append(str(a["cve_id"]))
        ids = list(dict.fromkeys([x for x in ids if CVE_ID_RE.fullmatch(x)]))
        if not ids:
            continue  # CVE 가 붙지 않은 GHSA 단독 권고는 이 리포트의 키가 없어 건너뛴다
        pkgs = []
        for v in (a.get("vulnerabilities") or [])[:3]:
            pkg = v.get("package") or {}
            if pkg.get("name"):
                pkgs.append(f"{pkg.get('ecosystem', '')}/{pkg['name']}".strip("/"))
        summary = strip_tags(a.get("summary") or "")
        items.append(_advisory_item(
            f"{summary} ({', '.join(ids)})",
            a.get("html_url") or src["url"],
            f"[{str(a.get('severity') or 'unknown').lower()}] {summary}"
            + (f" · 영향 패키지: {', '.join(pkgs)}" if pkgs else ""),
            (a.get("published_at") or "")[:10], ids, severity=a.get("severity")))
    return items


def _fetch_openssl_advisories(src):
    """OpenSSL 취약점 목록 — CVE 별 Severity/Published at/Title 격자."""
    raw = http_text(src["url"], timeout=60)
    items = []
    for m in re.finditer(r'<h3 id="(CVE-\d{4}-\d{4,7})">', raw):
        cve = m.group(1)
        seg = raw[m.start(): m.start() + 3000]

        def field(label):
            mm = re.search(r'>' + label + r'</span></div>\s*<div class="col-span-5">(.*?)</div>', seg, re.S)
            return strip_tags(mm.group(1)) if mm else ""

        items.append(_advisory_item(
            f"OpenSSL: {field('Title') or cve} ({cve})",
            src["url"] + "#" + cve,
            f"[{field('Severity') or 'severity 미표기'}] {field('Title')}",
            _long_date(field("Published at")), [cve], severity=field("Severity")))
    return items


def _fetch_node_advisories(src):
    """Node.js 취약점 RSS → 각 'Security Releases' 블로그 본문의 CVE 절."""
    raw = http_text(src["url"], accept="application/rss+xml, application/xml")
    feed = [it for it in parse_feed_items(raw) if _recent(it["published_at"], src.get("days") or 120)]
    items = []
    for it in feed[: int(src.get("pages") or 2)]:
        try:
            page = http_text(it["link"])
        except Exception as e:  # noqa: BLE001
            print(f"  [Node.js] {it['link']} 본문 실패: {type(e).__name__}")
            continue
        for m in re.finditer(r'<h3[^>]*>(.*?)</h3>\s*<p>(.*?)</p>', page, re.S):
            head, para = m.group(1), m.group(2)
            cves = list(dict.fromkeys(CVE_ID_RE.findall(head) or CVE_ID_RE.findall(para)))
            if not cves:
                continue
            head_text = strip_tags(head)
            grade = re.search(r'\(\s*(critical|high|medium|low)\s*\)\s*$', head_text, re.I)
            items.append(_advisory_item(
                f"Node.js: {head_text}",
                it["link"] + "#" + cves[0].lower(),
                strip_tags(para), it["published_at"], cves,
                severity=grade.group(1) if grade else None))
    return items


def _fetch_python_advisories(src):
    """Python 보안 취약점 색인 — 제목에 CVE 가 있는 항목만(문서 사이트라 최신 공지 피드는 없다)."""
    raw = http_text(src["url"])
    items = []
    for m in re.finditer(r'<a class="reference internal" href="(vuln/[^"]+)">(.*?)</a>', raw, re.S):
        title = strip_tags(m.group(2))
        cves = list(dict.fromkeys(CVE_ID_RE.findall(title)))
        if not cves:
            continue
        items.append(_advisory_item(
            f"Python: {title}", urllib.parse.urljoin(src["url"], html.unescape(m.group(1))),
            title, "", cves))
    return items


def _fetch_kubernetes_advisories(src):
    """Kubernetes 공식 CVE 피드(JSON Feed) — 항목 id 가 CVE ID."""
    data = http_json(src["url"], timeout=60, retries=1)
    items = []
    for it in (data or {}).get("items") or []:
        cid = str(it.get("id") or "")
        ids = [cid] if CVE_ID_RE.fullmatch(cid) else CVE_ID_RE.findall(it.get("content_text") or "")
        ids = list(dict.fromkeys(ids))
        if not ids:
            continue
        summary = strip_tags(it.get("summary") or "") or strip_tags(it.get("content_text") or "")
        body = strip_tags(it.get("content_text") or "")
        grade = re.search(r'rated\s+\*{0,2}(Critical|High|Medium|Low)', body, re.I)
        score = re.search(r'CVSS:[^)]*?,\s*([0-9]+(?:\.[0-9]+)?)\s*\)', body)
        items.append(_advisory_item(
            f"Kubernetes: {summary} ({', '.join(ids)})",
            it.get("url") or src["url"],
            body[:900], (it.get("date_published") or "")[:10], ids,
            severity=grade.group(1) if grade else None,
            cvss=score.group(1) if score else None))
    return items


def _fetch_openjdk_advisories(src):
    """OpenJDK 취약점 권고 — 색인에서 최근 권고 페이지를 열어 리스크 매트릭스(CVE·컴포넌트·CVSS)를 읽는다."""
    raw = http_text(src["url"])
    advs = [(m.group(1), urllib.parse.urljoin(src["url"], m.group(1)))
            for m in re.finditer(r'<li><a href="(\d{4}-\d{2}-\d{2})"', raw)]
    items = []
    for date, url in advs[: int(src.get("pages") or 2)]:
        if not _recent(date, src.get("days") or 365):
            continue
        try:
            page = http_text(url)
        except Exception as e:  # noqa: BLE001
            print(f"  [OpenJDK] {date} 권고 실패: {type(e).__name__}")
            continue
        for m in re.finditer(
                r'<tr><td[^>]*><a href="[^"]*(CVE-\d{4}-\d{4,7})"[^>]*>.*?</td>'
                r'<td[^>]*>(.*?)</td><td[^>]*>(.*?)</td>', page, re.S):
            cve, comp, cvss = m.group(1), strip_tags(m.group(2)), strip_tags(m.group(3))
            score = re.match(r'([\d.]+)', cvss)
            items.append(_advisory_item(
                f"OpenJDK: {comp} ({cve})",
                url, f"OpenJDK {date} 권고 · {comp} · CVSS {score.group(1) if score else '미표기'}",
                date, [cve], cvss=score.group(1) if score else None))
    return items


def _fetch_ubuntu_advisories(src):
    """Ubuntu 보안 공지(USN) — notices.json 한 응답에 공지별 CVE 목록(cves)까지 들어 있다."""
    data = http_json(src["url"], timeout=45, retries=1)
    items = []
    for n in (data or {}).get("notices") or []:
        if n.get("is_hidden"):
            continue
        ids = [str(c.get("id") or "") for c in (n.get("cves") or [])]
        ids = list(dict.fromkeys([x for x in ids if CVE_ID_RE.fullmatch(x)]))
        if not ids:
            continue
        pkgs = sorted({str(p.get("name")) for rel in (n.get("release_packages") or {}).values()
                       for p in (rel or []) if p.get("is_source") and p.get("name")})
        shown_ids = ", ".join(ids[:8]) + (f" 외 {len(ids) - 8}건" if len(ids) > 8 else "")
        items.append(_advisory_item(
            f"{n.get('id')}: {strip_tags(n.get('title'))} ({shown_ids})",
            f"https://ubuntu.com/security/notices/{n.get('id')}",
            strip_tags(n.get("description") or n.get("summary") or "")
            + (f" · 대상 패키지: {', '.join(pkgs[:6])}" if pkgs else ""),
            (n.get("published") or "")[:10], ids, severity=n.get("priority")))
    return items


def _fetch_redhat_advisories(src):
    """Red Hat 보안 데이터 API — 최근 공개된 CVE 목록(JSON)."""
    days = int(src.get("days") or 7)
    after = (now_kst().date() - timedelta(days=days)).isoformat()
    url = src["url"].format(after=after)
    data = http_json(url, timeout=60, retries=1)
    items = []
    for r in data or []:
        cid = str(r.get("CVE") or "")
        if not CVE_ID_RE.fullmatch(cid):
            continue
        desc = strip_tags(r.get("bugzilla_description") or "")
        items.append(_advisory_item(
            f"Red Hat: {desc or cid} ({cid})",
            f"https://access.redhat.com/security/cve/{cid}",
            f"[{str(r.get('severity') or 'unknown').lower()}] {desc}"
            + (f" · CVSS {r.get('cvss3_score')}" if r.get("cvss3_score") else ""),
            (r.get("public_date") or "")[:10], [cid],
            severity=r.get("severity"), cvss=r.get("cvss3_score")))
    return items


def _fetch_debian_advisories(src):
    """Debian 보안 권고(DSA) — RSS 1.0 목록. 항목 설명에 CVE 가 없으면 추적 페이지에서 읽는다."""
    raw = http_text(src["url"], accept="application/rss+xml, application/xml")
    rows = []
    for block in re.findall(r'<item\b.*?</item>', raw, re.S):
        title = strip_tags((re.search(r'<title>(.*?)</title>', block, re.S) or [None, ""])[1])
        link = (re.search(r'<link>(.*?)</link>', block, re.S) or [None, ""])[1].strip()
        date = strip_tags((re.search(r'<dc:date>(.*?)</dc:date>', block, re.S) or [None, ""])[1])[:10]
        if not title or not _recent(date, src.get("days") or 30):
            continue
        rows.append((title, link, date, block))
    items = []
    for title, link, date, block in rows[: int(src.get("pages") or 5)]:
        ids = list(dict.fromkeys(CVE_ID_RE.findall(block)))
        if not ids:
            m = re.search(r'(DSA-\d+-\d+)', title)
            if m:
                try:
                    page = http_text("https://security-tracker.debian.org/tracker/" + m.group(1), timeout=30)
                    ids = list(dict.fromkeys(CVE_ID_RE.findall(page)))
                except Exception as e:  # noqa: BLE001
                    print(f"  [Debian DSA] {m.group(1)} 추적 페이지 실패: {type(e).__name__}")
        if not ids:
            continue
        items.append(_advisory_item(
            f"{title} ({', '.join(ids)})", link or src["url"], title, date, ids))
    return items


def _fetch_postgres_advisories(src):
    """PostgreSQL 보안 페이지 — 지원 버전 표(CVE·영향 버전·수정 버전·CVSS·설명). 날짜 열은 없다."""
    raw = http_text(src["url"])
    items = []
    for m in re.finditer(r'<tr>(.*?)</tr>', raw, re.S):
        row = m.group(1)
        cm = re.search(r'/support/security/(CVE-\d{4}-\d{4,7})/', row)
        if not cm:
            continue
        cve = cm.group(1)
        cells = [strip_tags(c) for c in re.findall(r'<td[^>]*>(.*?)</td>', row, re.S)]
        desc = cells[-1] if cells else ""
        score = re.search(r'\b([0-9]\.[0-9])\b', cells[3]) if len(cells) > 3 else None
        items.append(_advisory_item(
            f"PostgreSQL: {desc} ({cve})", f"https://www.postgresql.org/support/security/{cve}/",
            f"영향 {cells[1]} · 수정 {cells[2]} · {cells[3] if len(cells) > 3 else ''} · {desc}"
            if len(cells) > 3 else desc, "", [cve],
            cvss=score.group(1) if score else None))
    return items


def _fetch_oracle_advisories(src):
    """Oracle Critical Patch Update — 최신 CPU 의 DB·MySQL·Java SE 부록에서 CVE 를 읽는다.

    1,400건이 넘는 CPU 전체 CVE 를 다 넣지 않고, 사용자가 요청한 DB·MySQL·Java 영역으로 좁힌다.
    """
    raw = http_text(src["url"], timeout=60)
    months = {"jan": 1, "apr": 4, "jul": 7, "oct": 10}
    latest = None
    for m in re.finditer(r'href="/security-alerts/cpu(jan|apr|jul|oct)(\d{4})\.html"', raw):
        key = (int(m.group(2)), months[m.group(1)])
        if latest is None or key > latest[0]:
            latest = (key, m.group(1), m.group(2))
    if latest is None:
        return []
    (year, month), token, year_s = latest
    label = f"CPU {token.upper()} {year_s}"
    page = http_text(f"https://www.oracle.com/security-alerts/cpu{token}{year_s}.html", timeout=90)
    anchors, seen = [], set()
    for m in re.finditer(r'id="(Appendix[A-Za-z0-9_]+)"', page):
        if m.group(1) in seen:
            continue
        seen.add(m.group(1))
        anchors.append((m.start(), m.group(1)))
    wanted = {"AppendixDB": "Oracle Database Server", "AppendixMSQL": "Oracle MySQL",
              "AppendixJAVA": "Oracle Java SE"}
    per_section = int(src.get("per_section") or 15)
    items = []
    for i, (pos, name) in enumerate(anchors):
        if name not in wanted:
            continue
        end = anchors[i + 1][0] if i + 1 < len(anchors) else len(page)
        ids = list(dict.fromkeys(CVE_ID_RE.findall(page[pos:end])))[:per_section]
        for cve in ids:
            items.append(_advisory_item(
                f"{wanted[name]}: {label} ({cve})", src["url"],
                f"{label} 부록({wanted[name]})에서 공지", "", [cve]))
    return items


def _fetch_rss_advisories(src):
    """RSS 2.0 공지 피드(Cisco PSIRT·Fortinet FortiGuard) — 제목·요약문의 CVE 를 단서로 쓴다.

    두 피드 모두 CVE 가 요약문(description) 안에만 있는 글이 많아 요약문을 그대로 넘기고,
    collect_cve_clues 가 제목+요약문에서 CVE 를 캐도록 둔다.
    """
    raw = http_text(src["url"], accept="application/rss+xml, application/xml", ua=src.get("ua"))
    items = []
    for it in parse_feed_items(raw):
        if not _recent(it["published_at"], src.get("days") or 30):
            continue
        cvss = None
        if src.get("cvss_from_summary"):
            # Fortinet 공지 요약문의 'CVSSv3 Score: 7.5' 는 벤더가 직접 밝힌 값이라 그대로 넘긴다.
            m = re.search(r"CVSSv?3(?:\.1)?\s*(?:Base\s+)?Score\s*:?\s*([0-9](?:\.[0-9])?)",
                          it["summary"], re.I)
            cvss = m.group(1) if m else None
        # CVE 가 요약문에만 있는 피드라 여기서 직접 뽑아 cve_ids 로 넘긴다(발급연도 필터가 이 값을 쓴다).
        cves = list(dict.fromkeys(CVE_ID_RE.findall(it["title"] + " " + it["summary"])))
        if not cves:
            continue  # CVE 가 없는 공지(Cisco의 일반 안내글·Fortinet의 CVE 미부여 공지)는 건너뛴다
        items.append(_advisory_item(it["title"], it["link"], it["summary"], it["published_at"],
                                    cves, cvss=cvss))
    return items


def _fetch_paloalto_advisories(src):
    """Palo Alto Networks PSIRT — 제목이 'CVE-… 제품: 설명 (Severity: HIGH)' 형식이고 요약문은 없다."""
    raw = http_text(src["url"], accept="application/rss+xml, application/xml", ua=src.get("ua"))
    items = []
    for it in parse_feed_items(raw):
        if not _recent(it["published_at"], src.get("days") or 60):
            continue
        cves = list(dict.fromkeys(CVE_ID_RE.findall(it["title"])))
        sev = re.search(r"\(\s*Severity\s*:\s*([A-Za-z]+)\s*\)", it["title"])
        name = clean(re.sub(r"\(\s*Severity\s*:\s*[A-Za-z]+\s*\)", "", it["title"]))
        if not cves:
            continue
        items.append(_advisory_item(
            f"Palo Alto Networks: {name}", it["link"],
            f"[{sev.group(1) if sev else 'severity 미표기'}] {name}",
            it["published_at"], cves, severity=sev.group(1) if sev else None))
    return items


def _fetch_gitlab_advisories(src):
    """GitLab 패치 릴리스(Atom) — 릴리스 글 본문에 실린 CVE 목록을 읽는다.

    Stable 채널과 마찬가지로 CVE 가 요약문에만 있고 건수가 많아(편당 수십 건) 편당 상한을 둔다.
    """
    raw = http_text(src["url"], accept="application/atom+xml, application/xml", ua=src.get("ua"))
    per = int(src.get("per_entry") or 25)
    items = []
    for it in parse_feed_items(raw):
        if not _recent(it["published_at"], src.get("days") or 120):
            continue
        cves = list(dict.fromkeys(CVE_ID_RE.findall(it["title"] + " " + it["summary"])))
        if not cves:
            continue
        keep = cves[:per]
        items.append(_advisory_item(
            f"{it['title']} (CVE {len(cves)}건)", it["link"],
            f"{it['summary'][:500]} · CVE {len(cves)}건 중 {len(keep)}건 표기",
            it["published_at"], keep))
    return items


def _fetch_jenkins_advisories(src):
    """Jenkins 보안 권고 — 색인 HTML 에는 CVE 가 없어 최근 권고 페이지를 열어 읽는다.

    색인: <a href='/security/advisory/YYYY-MM-DD/'>Jenkins Security Advisory YYYY-MM-DD</a>
    권고: <h3 id='SECURITY-4266'>제목</h3> … <strong> SECURITY-4266 / CVE-… </strong>
          <strong> Severity (CVSS): </strong> <a …>High</a>
    """
    base = src["url"]
    raw = http_text(base, ua=src.get("ua"))
    dates = []
    for m in re.finditer(r"href=[\'\"]/security/advisory/(\d{4}-\d{2}-\d{2})/?[\'\"]", raw):
        if m.group(1) not in dates:
            dates.append(m.group(1))
    dates.sort(reverse=True)
    items = []
    for date in dates[: int(src.get("pages") or 3)]:
        if not _recent(date, src.get("days") or 180):
            continue
        url = f"https://www.jenkins.io/security/advisory/{date}/"
        try:
            page = http_text(url, ua=src.get("ua"))
        except Exception as e:  # noqa: BLE001
            print(f"  [Jenkins] {date} 권고 실패: {type(e).__name__}")
            continue
        heads = [(m.start(), m.group(1), strip_tags(m.group(2)))
                 for m in re.finditer(r"<h3 id='(SECURITY-\d+)'>(.*?)</h3>", page, re.S)]
        for i, (pos, sid, title) in enumerate(heads):
            end = heads[i + 1][0] if i + 1 < len(heads) else len(page)
            seg = page[pos:end]
            cves = list(dict.fromkeys(CVE_ID_RE.findall(seg)))
            if not cves:
                continue
            sev = re.search(r"Severity \(CVSS\):\s*</strong>\s*<a[^>]*>(.*?)</a>", seg, re.S)
            grade = strip_tags(sev.group(1)) if sev else ""
            items.append(_advisory_item(
                f"Jenkins {date}: {title} ({', '.join(cves)})",
                url + "#" + sid,
                f"[{grade or 'severity 미표기'}] {title}",
                date, cves, severity=grade))
    return items


def _fetch_broadcom_advisories(src):
    """VMware/Broadcom 보안 공지 — 목록 화면이 쓰는 무인증 JSON API 를 그대로 호출한다.

    화면(https://support.broadcom.com/web/ecx/security-advisory)은 Liferay SPA 라 정적 HTML 에 항목이 없다.
    화면 스크립트가 POST 로 보내는 {pageNumber, pageSize, searchVal, segment, sortInfo} 를 그대로 쓰면
    로그인 없이 목록(documentId·title·severity·published·affectedCve·notificationUrl)을 받는다(2026-12-17 확인).
    """
    api = src.get("api")
    if not api:
        return []
    items = []
    for seg in (src.get("segments") or ["VC"]):
        payload = {"pageNumber": 0, "pageSize": int(src.get("page_size") or 25),
                   "searchVal": "", "segment": seg, "sortInfo": None}
        try:
            data = http_post_json(api, payload, timeout=45, retries=1,
                                  headers={"Referer": src["url"] + "?segment=" + seg})
        except Exception as e:  # noqa: BLE001
            print(f"  [VMware/Broadcom] {seg} 목록 실패: {type(e).__name__}")
            continue
        rows = ((data or {}).get("data") or {}).get("list") or []
        for r in rows:
            if not isinstance(r, dict):
                continue
            ids = [c for c in re.split(r"[,\s]+", str(r.get("affectedCve") or ""))
                   if CVE_ID_RE.fullmatch(c)]
            ids = list(dict.fromkeys(ids))
            if not ids:
                continue
            published = _long_date(r.get("published"))
            # VMSA 제목 끝의 '(CVE-…, CVE-…)' 는 CVE 목록과 겹쳐 지운다.
            title = clean(re.sub(r"\s*\((?:CVE-\d{4}-\d{4,7}[,\s]*){1,}\)\s*$", "",
                                 str(r.get("title") or "")))
            product = clean(r.get("supportProducts") or "")
            tail = f" ({', '.join(ids[:3])}{' 외 ' + str(len(ids) - 3) + '건' if len(ids) > 3 else ''})"
            items.append(_advisory_item(
                f"{r.get('documentId') or ''}: {title}{tail}",
                r.get("notificationUrl") or src["url"],
                f"[{str(r.get('severity') or '').lower()}] {title}"
                + (f" · 영향 제품: {product}" if product else ""),
                published, ids, severity=r.get("severity")))
    return items


def _fetch_chrome_advisories(src):
    """Google Chrome 릴리스 블로그 피드 — Stable/Extended Stable 글의 CVE 목록.

    Blogger 피드는 봇 UA 에 캡차 페이지를 주므로 이 출처만 브라우저 UA 로 읽는다.
    글 1편에 CVE 가 수십 건(12-15 Stable 236건)이라 편당 상한(per_entry)을 두고 그 수를 요약에 적는다.
    """
    raw = http_text(src["url"], accept="application/atom+xml, application/xml",
                    ua=src.get("ua") or BROWSER_UA)
    per = int(src.get("per_entry") or 40)
    items = []
    for it in parse_feed_items(raw):
        if not _recent(it["published_at"], src.get("days") or 30):
            continue
        cves = list(dict.fromkeys(CVE_ID_RE.findall(it["title"] + " " + it["summary"])))
        if not cves:
            continue
        keep = cves[:per]
        items.append(_advisory_item(
            f"Chrome: {it['title']} (CVE {len(cves)}건)", it["link"],
            f"{it['summary'][:400]} · CVE {len(cves)}건 중 {len(keep)}건 표기",
            it["published_at"], keep))
    return items


def _fetch_android_advisories(src):
    """Android Security Bulletin — 개요에서 최신 월간 공지를 찾아 표(CVE·유형·심각도·AOSP 버전)를 읽는다."""
    raw = http_text(src["url"], ua=src.get("ua"))
    dates = sorted({m.group(1) for m in
                    re.finditer(r"/docs/security/bulletin/\d{4}/(\d{4}-\d{2}-\d{2})", raw)},
                   reverse=True)
    items = []
    for date in dates[: int(src.get("pages") or 2)]:
        if not _recent(date, src.get("days") or 120):
            continue
        url = f"https://source.android.com/docs/security/bulletin/{date[:4]}/{date}"
        try:
            page = http_text(url, ua=src.get("ua"))
        except Exception as e:  # noqa: BLE001
            print(f"  [Android Bulletin] {date} 실패: {type(e).__name__}")
            continue
        heads = [(m.start(), strip_tags(m.group(1))) for m in
                 re.finditer(r'<h3 id="[^"]*"[^>]*>(.*?)</h3>', page, re.S)]
        for row in re.finditer(r"<tr>(.*?)</tr>", page, re.S):
            seg = row.group(1)
            cm = CVE_ID_RE.search(seg)
            if not cm:
                continue
            cells = [strip_tags(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", seg, re.S)]
            section = ""
            for pos, name in heads:
                if pos < row.start():
                    section = name
                else:
                    break
            vtype = cells[2] if len(cells) > 2 else ""
            sev = cells[3] if len(cells) > 3 else ""
            aosp = cells[4] if len(cells) > 4 else ""
            items.append(_advisory_item(
                f"Android {date}: {section + ' ' if section else ''}({cm.group(0)})",
                url + "#" + cm.group(0),
                f"{section} · {vtype} · 심각도 {sev}" + (f" · 영향 AOSP {aosp}" if aosp else ""),
                date, [cm.group(0)], severity=sev))
    return items


def _fetch_apple_advisories(src):
    """Apple 보안 업데이트 — 릴리스 표(/en-us/100100)에서 최신 몇 편을 골라 컴포넌트별 CVE 를 읽는다.

    상세 공지는 <h3>컴포넌트</h3> 아래 'Impact:' 문단과 'CVE-…: 연구자' 문단으로 구성된다.
    """
    raw = http_text(src["url"], ua=src.get("ua"))
    rows = []
    for m in re.finditer(r"<tr>(.*?)</tr>", raw, re.S):
        seg = m.group(1)
        a = re.search(r'href="(https://support\.apple\.com/en-us/(\d{6}))"[^>]*>(.*?)</a>', seg, re.S)
        if not a:
            continue
        cells = [strip_tags(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", seg, re.S)]
        rows.append((_long_date(cells[-1]) if cells else "", strip_tags(a.group(3)), a.group(1)))
    items = []
    per = int(src.get("per_page") or 30)
    seen, picked = set(), 0
    for date, name, url in rows:
        if url in seen or not _recent(date, src.get("days") or 120):
            continue
        seen.add(url)
        picked += 1
        if picked > int(src.get("pages") or 3):
            break
        try:
            page = http_text(url, ua=src.get("ua"))
        except Exception as e:  # noqa: BLE001
            print(f"  [Apple Security] {name} 실패: {type(e).__name__}")
            continue
        heads = [(m.start(), strip_tags(m.group(1))) for m in
                 re.finditer(r"<h3[^>]*>(.*?)</h3>", page, re.S)]
        got = 0
        for i, (pos, comp) in enumerate(heads):
            if got >= per:
                break
            end = heads[i + 1][0] if i + 1 < len(heads) else len(page)
            seg = page[pos:end]
            cves = list(dict.fromkeys(CVE_ID_RE.findall(seg)))
            if not cves:
                continue
            impact = re.search(r"Impact\s*:\s*([^<]{0,180})", seg)
            desc = strip_tags(impact.group(1)) if impact else ""
            for cve in cves[: per - got]:
                got += 1
                items.append(_advisory_item(
                    f"{name}: {comp} ({cve})", url, f"{comp} — {desc}".strip(" —"), date, [cve]))
    return items


def _fetch_mariadb_advisories(src):
    """MariaDB Community Server CVE 표 — KB 가 GitBook 이라 HTML 에 목록이 없고 .md 원문을 읽는다.

    표 행: | [CVE-2026-107823](cve.org) | 2026-10-09 | 7.2 | [12.3.3](…) (2026-08-24), … |
    """
    raw = http_text(src["url"], accept="text/markdown, text/plain, */*", ua=src.get("ua"))
    items = []
    for line in raw.splitlines():
        s = line.strip()
        if not s.startswith("| [CVE-"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if len(cells) < 2:
            continue
        cm = CVE_ID_RE.search(cells[0])
        if not cm:
            continue
        cve = cm.group(0)
        published = cells[1] if re.match(r"\d{4}-\d{2}-\d{2}", cells[1]) else ""
        score = cells[2] if len(cells) > 2 and re.match(r"\d+(\.\d+)?$", cells[2]) else ""
        rel = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", cells[3] if len(cells) > 3 else "")
        items.append(_advisory_item(
            f"MariaDB: {cve}" + (f" (CVSS {score})" if score else ""),
            f"https://www.cve.org/CVERecord?id={cve}",
            (f"MariaDB Community Server 수정 릴리스: {rel[:400]}" if rel
             else "MariaDB Community Server 보안 수정"),
            published, [cve], cvss=score or None))
    return items


_PRODUCT_FETCHERS = {
    "httpd": _fetch_httpd_advisories,
    "tomcat": _fetch_tomcat_advisories,
    "nginx": _fetch_nginx_advisories,
    "gh_advisories": _fetch_gh_advisories,
    "openssl": _fetch_openssl_advisories,
    "node": _fetch_node_advisories,
    "python": _fetch_python_advisories,
    "kubernetes": _fetch_kubernetes_advisories,
    "openjdk": _fetch_openjdk_advisories,
    "ubuntu": _fetch_ubuntu_advisories,
    "redhat": _fetch_redhat_advisories,
    "debian": _fetch_debian_advisories,
    "postgres": _fetch_postgres_advisories,
    "oracle": _fetch_oracle_advisories,
    # 2차 확장 (2026-12-17)
    "rss_advisory": _fetch_rss_advisories,
    "paloalto": _fetch_paloalto_advisories,
    "gitlab": _fetch_gitlab_advisories,
    "jenkins": _fetch_jenkins_advisories,
    "broadcom": _fetch_broadcom_advisories,
    "chrome": _fetch_chrome_advisories,
    "android": _fetch_android_advisories,
    "apple": _fetch_apple_advisories,
    "mariadb": _fetch_mariadb_advisories,
}


def fetch_product_advisories(src):
    """공식 보안 공지 한 곳을 읽어 경보 단서 항목으로 돌려준다(출처별 실패는 격리)."""
    fetcher = _PRODUCT_FETCHERS.get(src.get("kind"))
    if not fetcher:
        print(f"  [{src.get('name')}] 알 수 없는 수집 유형({src.get('kind')})")
        return []
    try:
        items = fetcher(src) or []
    except Exception as e:  # noqa: BLE001  (한 출처의 타임아웃·차단·형식 변경이 전체 배치를 멈추지 않게)
        print(f"  [{src.get('name')}] 공지 수집 실패: {type(e).__name__}")
        return []
    for it in items:
        it["source"] = src["name"]
        it["rank"] = src.get("rank", 2)
    days = int(src.get("days") or 0)
    if days:
        items = [it for it in items if _recent(it.get("published_at"), days)]
    # 날짜가 없는 게시판 목록(nginx·postgres·python)·CPU 부록은 오래된 항목까지 들어 있다.
    # 이 리포트는 최근 취약점 현황이므로 CVE 발급연도 기준 3년 안쪽만 싣는다.
    min_year = now_kst().year - ADVISORY_CVE_YEAR_SPAN
    stale = 0
    fresh = []
    for it in items:
        keep = [c for c in (it.get("cve_ids") or []) if _cve_year(c) >= min_year]
        stale += len(it.get("cve_ids") or []) - len(keep)
        if keep:
            it["cve_ids"] = keep
            fresh.append(it)
    items = fresh
    cap = src.get("cap")
    if cap:
        items = items[: int(cap)]
    cve_n = len({c for it in items for c in (it.get("cve_ids") or [])})
    stale_note = f" · {min_year}년 이전 CVE {stale}건 제외" if stale else ""
    if items:
        print(f"  [{src['name']}] 공지 {len(items)}건 · CVE {cve_n}건{stale_note}")
    else:
        print(f"  [{src['name']}] 최근 {days or '목록'} 범위에서 쓸 CVE 없음{stale_note}")
    return items


def collect_cve_clues(extra_items=()):
    """경보·보안 뉴스·기관/기업/제품 공식 공지에서 '이 CVE 가 어디서 언급됐는가'를 모아 cve_id 별로 묶는다.

    extra_items: 실시간 공식 스트림(CVEListV5·EUVD·OSV)이 만들어 준 단서 — 같은 형식이므로 함께 묶는다.
    """
    items = fetch_cisa_items()
    for feed in NEWS_CVE_FEEDS:
        items.extend(fetch_news_items(feed))
    for feed in VENDOR_CVE_FEEDS:
        items.extend(fetch_vendor_items(feed))
    for board in KR_INSTITUTION_BOARDS:
        items.extend(fetch_kr_board_items(board))
    for src in PRODUCT_ADVISORY_SOURCES:
        items.extend(fetch_product_advisories(src))
    items.extend(extra_items or [])
    clues = {}
    for it in items:
        blob = " ".join([it.get("title", ""), it.get("summary", "")])
        # 벤더 공지는 '위험도·컴포넌트' 같은 구조화 필드를 파서가 직접 CVE ID 로 넘겨준다.
        ids = list(dict.fromkeys(list(it.get("cve_ids") or []) + CVE_ID_RE.findall(blob)))
        for cve_id in ids:
            clue = {
                "cve_id": cve_id,
                "source": it["source"],
                "title": clean(it.get("title", ""), 300),
                "url": it.get("link", ""),
                "published_at": it.get("published_at", ""),
                "summary": clean(it.get("summary", ""), 1200),
                "rank": it.get("rank", 3),
            }
            if it.get("severity"):  # 벤더가 공지에 적은 위험도(추정 아님)
                clue["severity"] = it["severity"]
            if it.get("cvss") is not None:
                clue["cvss"] = it["cvss"]
            clues.setdefault(cve_id, []).append(clue)
    for cve_id, rows in clues.items():
        rows.sort(key=lambda r: (r["rank"], r["published_at"]), reverse=False)
        # rank 우선, 같은 rank 안에서는 최신 발행 우선
        rows.sort(key=lambda r: r["published_at"], reverse=True)
        rows.sort(key=lambda r: r["rank"])
    with_alert = sum(1 for rows in clues.values() if any(r["rank"] == 0 for r in rows))
    official = sum(1 for rows in clues.values()
                   if any(r["source"] in OFFICIAL_SOURCE_NAMES for r in rows))
    print(f"  [경보] 경보·뉴스·공식 공지에서 CVE {len(clues)}건 확인 "
          f"(CISA 경보 {with_alert}건 · 제품·OS·DB 공식 공지 {official}건)")
    return clues


def clue_rows(clues):
    """cve_alerts 테이블에 적재할 평평한 단서 목록.

    severity·cvss 는 컬럼이 아니라 레코드 생성(build_alert_records) 쪽에서 쓰는 힌트라
    함께 넘긴다 — upsert_cve_alerts 는 아는 키만 읽으므로 저장에는 영향이 없다.
    """
    rows = []
    for cve_id, items in clues.items():
        for it in items:
            row = {
                "cve_id": cve_id,
                "source": it["source"],
                "title": it["title"],
                "url": it["url"],
                "published_at": it["published_at"],
                "summary": it["summary"],
            }
            if it.get("severity"):
                row["severity"] = it["severity"]
            if it.get("cvss") is not None:
                row["cvss"] = it["cvss"]
            rows.append(row)
    return rows


def build_alert_records(clues, known_ids, limit=ALERT_CANDIDATE_LIMIT):
    """경보·기사에서만 확인된 CVE 를 수집 후보로 만든다.

    ① NVD 단건 조회 → ② CIRCL 일괄 조회(/vulnerability/bulk) → ③ 경보·기사 메타데이터만으로 기본 레코드.
    (NVD·CIRCL 에 아직 없더라도 그날 바로 리포트에 세우기 위한 마지막 단계)
    """
    def _fresh_key(rows):
        """같은 순위 안에서는 최근 발행분부터, 발행일이 없는 공지(벤더 목록)는 그 뒤로. """
        raw = (rows[0].get("published_at") or "")[:10]
        try:
            return -datetime.strptime(raw, "%Y-%m-%d").toordinal()
        except ValueError:
            return 0

    candidates = [(cid, rows) for cid, rows in clues.items() if cid not in known_ids]
    candidates.sort(key=lambda kv: (kv[1][0]["rank"], _fresh_key(kv[1])))
    # 출처별 상한을 두어 한 출처(주로 OS 패키지)가 후보 자리를 모두 가져가지 않게 한다.
    if ALERT_CANDIDATE_PER_SOURCE > 0:
        picked, per_src = [], {}
        for cid, rows in candidates:
            src = rows[0].get("source") or ""
            if per_src.get(src, 0) >= ALERT_CANDIDATE_PER_SOURCE:
                continue
            per_src[src] = per_src.get(src, 0) + 1
            picked.append((cid, rows))
            if len(picked) >= limit:
                break
        candidates = picked
    else:
        candidates = candidates[:limit]
    if not candidates:
        return []
    print(f"  [경보] NVD·KEV·CIRCL 에 없는 후보 CVE {len(candidates)}건 상세 보강 시도")
    out = []
    # CIRCL 일괄 조회를 먼저 쓴다.
    #  공식 공지 출처가 17곳 늘면서 후보가 하루 30~60건이 되었고, NVD 단건 조회(45초×2회
    #  재시도)를 후보마다 돌리면 공지 수집만으로 회차 시간이 넘었다. CIRCL bulk 는 같은
    #  CVE 레코드(설명·CVSS·CWE·영향 제품)를 100건씩 한 요청에 주므로 먼저 채우고,
    #  CIRCL 에 없는 소수만 NVD 단건으로 보완한다.
    circl_recs = circl_bulk_records([cid for cid, _rows in candidates]) if candidates else {}
    nvd_budget = ALERT_NVD_LOOKUP_LIMIT
    for cve_id, rows in candidates:
        rec = None
        detail = parse_circl_record(circl_recs.get(cve_id.upper()))
        if detail:
            rec = {
                    "cve_id": cve_id,
                    "source": "CIRCL CVE",
                    "vendor": detail.get("vendor", ""),
                    "product": detail.get("product", ""),
                    "published_at": detail.get("published_at") or rows[0]["published_at"],
                    "cvss_score": detail.get("cvss_score"),
                    "severity": detail.get("severity") or "UNKNOWN",
                    "is_kev": False,
                    "description_orig": detail.get("description_orig", ""),
                    "affected_products": detail.get("affected_products", []),
                    "references": detail.get("references", []),
                    "cwe": detail.get("cwe", []),
                }
        if not rec and nvd_budget > 0:
            nvd_budget -= 1
            rec = fetch_nvd_cve(cve_id)
            time.sleep(0.4)
        if not rec:
            top = rows[0]
            print(f"  [경보] {cve_id} — NVD·CIRCL 미등록, 기사·경보 메타데이터로 기본 레코드 생성 ({top['source']})")
            rec = {
                "cve_id": cve_id,
                "source": top["source"],
                "vendor": "",
                "product": "",
                "published_at": top["published_at"],
                "cvss_score": None,
                "severity": "UNKNOWN",
                "is_kev": False,
                "description_orig": top["summary"] or top["title"],
                "affected_products": [],
                "references": [],
                "cwe": [],
            }
        # NVD·CIRCL 레코드에 점수·등급이 비어 있으면, 공지에 적힌 벤더 위험도로 채운다.
        #  (추정이 아니라 해당 벤더가 공지에 표기한 값. 점수가 있으면 등급은 점수 기준으로 다시 매긴다.)
        if str(rec.get("severity") or "UNKNOWN").upper() in ("", "UNKNOWN"):
            hint = next((r for r in rows if r.get("severity")), None)
            if hint:
                rec["severity"] = hint["severity"]
        if rec.get("cvss_score") is None:
            hint = next((r for r in rows if r.get("cvss") is not None), None)
            if hint:
                rec["cvss_score"] = hint["cvss"]
                rec["severity"] = classify_severity(hint["cvss"])
        # 경보·기사 링크를 참고 자료에 남긴다 (중복 URL 은 한 번만)
        refs = list(rec.get("references") or [])
        seen = {r.get("url") for r in refs if isinstance(r, dict)}
        for it in rows[:3]:
            if it["url"] and it["url"] not in seen:
                refs.append({"url": it["url"], "title": it["title"]})
                seen.add(it["url"])
        rec["references"] = refs[:10]
        if not rec.get("published_at"):
            rec["published_at"] = rows[0]["published_at"]
        out.append(rec)
    return out


def fetch_epss(cve_ids):
    scores = {}
    ids = list(dict.fromkeys([c for c in cve_ids if c]))
    for i in range(0, len(ids), 100):
        chunk = ids[i:i + 100]
        url = EPSS_URL.format(ids=",".join(chunk))
        try:
            data = http_json(url, timeout=45, retries=1)
        except Exception as e:  # noqa: BLE001
            print(f"  [EPSS] 조회 실패({len(chunk)}건): {e}")
            continue
        for row in data.get("data") or []:
            try:
                scores[row["cve"]] = (float(row["epss"]), float(row.get("percentile") or 0))
            except (KeyError, TypeError, ValueError):
                continue
        time.sleep(0.6)
    print(f"  [EPSS] 악용 확률 {len(scores)}건 병합")
    return scores


def gh_available():
    try:
        r = subprocess.run(["gh", "auth", "status"], capture_output=True, text=True, timeout=20)
        return r.returncode == 0
    except Exception:  # noqa: BLE001
        return False


def fetch_poc(cve_id, use_gh=True, aliases=None):
    """GitHub 공개 PoC 저장소 조회. gh CLI 인증(분당 30회) → 없으면 무인증(분당 10회).

    aliases: 취약점 별칭(예: 'nginx2root'). CVE ID 로 0건이면 별칭으로 한 번 더 찾는다.
    """
    out = _fetch_poc_query(cve_id, use_gh)
    if isinstance(out, list) and not out and aliases:
        for alias in aliases:
            alt = _fetch_poc_query(alias, use_gh)
            if isinstance(alt, list):
                out.extend(alt)
            if out:
                break
    return out


def _fetch_poc_query(query, use_gh=True):
    q = urllib.parse.quote(query)
    if use_gh:
        try:
            r = subprocess.run(
                ["gh", "api", f"search/repositories?q={q}+in:name,description&sort=stars&per_page=3",
                 "--jq", "[.items[] | {name: .full_name, url: .html_url, stars: .stargazers_count, description: (.description // \"\"), updated: (.updated_at // \"\")}]"],
                capture_output=True, text=True, timeout=45)
            if r.returncode == 0:
                return json.loads(r.stdout or "[]")
            if "rate limit" in (r.stderr or "").lower():
                time.sleep(30)
            return None
        except Exception:  # noqa: BLE001
            return None
    try:
        data = http_json(GH_SEARCH_URL.format(q=q), timeout=45, retries=0)
    except urllib.error.HTTPError as e:
        if e.code in (403, 429):
            return "RATE_LIMIT"
        return None
    except Exception:  # noqa: BLE001
        return None
    out = []
    for it in (data.get("items") or [])[:3]:
        out.append({
            "name": it.get("full_name"),
            "url": it.get("html_url"),
            "stars": it.get("stargazers_count") or 0,
            "description": clean(it.get("description"), 160),
            "updated": (it.get("updated_at") or "")[:10],
        })
    return out


def collect_pocs(records, cache):
    """KEV 전체 + 고위험 비-KEV 순으로 PoC 조회 (12시간 캐시 재사용)

    원칙: 이번 실행에서 실제로 새로 조회해 링크를 얻지 못한 CVE 는
    기존 캐시(cve_cache.json)의 PoC 를 그대로 유지한다. 빈 배열로 덮어써서
    이미 확보한 공개 PoC 를 잃지 않게 하기 위함이다.
    """
    use_gh = gh_available()
    delay = 2.4 if use_gh else 7.0

    # 0) 조회 대상에서 빠지는 항목(POC_QUERY_LIMIT 밖)도 캐시 PoC 를 먼저 복원
    for rec in records:
        if rec.get("poc_links"):
            continue
        seeded = (cache["poc"].get(rec["cve_id"]) or {}).get("links") or []
        if seeded:
            rec["poc_links"] = list(seeded)

    ordered = sorted(records, key=lambda r: (not r.get("is_kev"), -(r.get("cvss_score") or 0), -(r.get("epss_score") or 0)))
    targets = ordered[:POC_QUERY_LIMIT]
    fetched = 0
    rate_limited = False
    now_naive = now_kst().replace(tzinfo=None)
    for rec in targets:
        cve_id = rec["cve_id"]
        cached = cache["poc"].get(cve_id)
        cached_links = (cached or {}).get("links") or []
        if cached and cached.get("fetched_at"):
            ts = parse_cache_time(cached["fetched_at"])
            if ts is not None and (now_naive - ts) < timedelta(hours=12):
                rec["poc_links"] = cached_links
                continue
        if rate_limited:
            rec["poc_links"] = rec.get("poc_links") or cached_links
            continue
        res = fetch_poc(cve_id, use_gh=use_gh, aliases=POC_ALIASES.get(cve_id))
        if res == "RATE_LIMIT" or res is None:
            # gh 실패 → 다음 항목부터는 딜레이를 늘려 재시도
            rec["poc_links"] = rec.get("poc_links") or cached_links
            time.sleep(10)
            res2 = fetch_poc(cve_id, use_gh=use_gh, aliases=POC_ALIASES.get(cve_id))
            if res2 in (None, "RATE_LIMIT"):
                rate_limited = True
                print(f"  [GitHub] {cve_id} 조회 실패 — 이후 조회는 캐시값으로 유지")
                continue
            res = res2
        if res:
            rec["poc_links"] = res
            cache["poc"][cve_id] = {"fetched_at": now_str(), "links": rec["poc_links"]}
            save_cache(cache)
            fetched += 1
        else:
            # 조회는 됐지만 0건 → 기존에 확보한 링크가 있으면 유지(캐시도 덮지 않는다)
            rec["poc_links"] = rec.get("poc_links") or cached_links
        time.sleep(delay)
    print(f"  [GitHub] PoC 조회 {fetched}건 완료 (대상 {len(targets)}건, {'gh 인증' if use_gh else '무인증'})")
    print(f"  [GitHub] PoC 보유 {sum(1 for r in records if r.get('poc_links'))}건 / 링크 {sum(len(r.get('poc_links') or []) for r in records)}개")


# ---------------------------------------------------------------------------
# 2) 한국어 폴백 (EXAONE 실패 대비)
# ---------------------------------------------------------------------------

VULN_TYPES = [
    ("원격 코드 실행", r"remote code execution|\brce\b|execute arbitrary code|arbitrary code execution"),
    ("명령어 주입", r"command injection|os command|shell command|command execution|inject[^.]{0,60}commands?"),
    ("SQL 주입", r"sql injection|\bsqli\b"),
    ("크로스사이트 스크립팅", r"cross[- ]site scripting|\bxss\b"),
    ("인증 우회", r"authentication bypass|auth(?:entication)? bypass|improper authentication|missing authentication|bypass authentication"),
    ("권한 상승", r"privilege escalation|elevation of privilege|escalate privileges"),
    ("경로 순회", r"path traversal|directory traversal|arbitrary file read"),
    ("역직렬화", r"deserializ|unsafe deserialization"),
    ("파일 업로드", r"unrestricted file upload|arbitrary file upload|malicious file upload"),
    ("정보 노출", r"information disclosure|sensitive information|exposure of|information leak|data leak"),
    ("서비스 거부", r"denial of service|\bDoS\b|resource exhaustion|infinite loop"),
    ("메모리 손상", r"buffer overflow|out[- ]of[- ]bounds|use[- ]after[- ]free|heap overflow|stack overflow|memory corruption|double free"),
    ("요청 위조", r"server[- ]side request forgery|\bSSRF\b|cross[- ]site request forgery|\bCSRF\b"),
    ("접근 제어 미흡", r"improper access control|authorization bypass|insecure direct object|missing authorization|permission"),
]

IMPACT_KO = {
    "원격 코드 실행": "공격자가 원격에서 임의 코드를 실행해 서버를 완전히 장악하고, 내부 데이터 유출·추가 침해의 발판으로 삼을 수 있습니다.",
    "명령어 주입": "조작된 입력으로 서버 명령을 실행할 수 있어 시스템 장악과 데이터 유출로 이어질 수 있습니다.",
    "SQL 주입": "데이터베이스 조회·변조·삭제가 가능해 계정 정보와 주요 데이터가 유출될 수 있습니다.",
    "크로스사이트 스크립팅": "로그인 사용자의 세션을 탈취하거나 악성 스크립트를 실행시켜 관리자 권한을 노릴 수 있습니다.",
    "인증 우회": "인증 없이 보호된 기능·관리 화면에 접근해 설정 변경과 데이터 조회가 가능합니다.",
    "권한 상승": "낮은 권한의 사용자가 관리자 수준 권한을 얻어 시스템 전반을 통제할 수 있습니다.",
    "경로 순회": "서버 파일 시스템의 중요 파일을 읽거나 조작해 설정·자격 증명이 노출될 수 있습니다.",
    "역직렬화": "신뢰할 수 없는 데이터가 역직렬화되면서 원격 코드 실행으로 이어질 수 있습니다.",
    "파일 업로드": "악성 파일 업로드를 통해 웹셸 실행이나 서버 장악이 가능합니다.",
    "정보 노출": "민감 정보가 외부에 노출되어 추가 공격의 단서가 되거나 개인정보 침해로 이어질 수 있습니다.",
    "서비스 거부": "반복 요청으로 서비스 응답이 멈추거나 지연되어 정상 사용자가 서비스를 이용하지 못합니다.",
    "메모리 손상": "메모리 오류를 악용해 서비스가 중단되거나 원격 코드 실행으로 이어질 수 있습니다.",
    "요청 위조": "서버가 내부 자원에 접근하도록 유도해 내부 서비스 정보 노출이나 요청 변조가 가능합니다.",
    "접근 제어 미흡": "권한 없는 사용자가 다른 사용자의 데이터나 관리 기능에 접근할 수 있습니다.",
}

TYPE_HINT = {
    "원격 코드 실행": "원격 코드 실행(RCE)",
    "명령어 주입": "명령어 주입",
    "SQL 주입": "SQL 주입",
    "크로스사이트 스크립팅": "XSS",
    "인증 우회": "인증 우회",
    "권한 상승": "권한 상승",
    "경로 순회": "경로 순회",
    "역직렬화": "역직렬화",
    "파일 업로드": "파일 업로드",
    "정보 노출": "정보 노출",
    "서비스 거부": "서비스 거부(DoS)",
    "메모리 손상": "메모리 손상",
    "요청 위조": "요청 위조",
    "접근 제어 미흡": "접근 제어 미흡",
}


def guess_vuln_type(rec):
    blob = " ".join([rec.get("description_orig", ""), rec.get("product", ""),
                     " ".join(rec.get("affected_products") or []), " ".join(rec.get("cwe") or [])])
    cwe_map = {"CWE-78": "명령어 주입", "CWE-77": "명령어 주입", "CWE-94": "원격 코드 실행",
               "CWE-787": "메모리 손상", "CWE-125": "메모리 손상", "CWE-416": "메모리 손상",
               "CWE-89": "SQL 주입", "CWE-79": "크로스사이트 스크립팅", "CWE-22": "경로 순회",
               "CWE-287": "인증 우회", "CWE-306": "인증 우회", "CWE-269": "권한 상승",
               "CWE-502": "역직렬화", "CWE-434": "파일 업로드", "CWE-200": "정보 노출",
               "CWE-918": "요청 위조", "CWE-352": "요청 위조", "CWE-862": "접근 제어 미흡",
               "CWE-863": "접근 제어 미흡", "CWE-284": "접근 제어 미흡"}
    for c in rec.get("cwe") or []:
        if c in cwe_map:
            return cwe_map[c]
    for label, pat in VULN_TYPES:
        if re.search(pat, blob, re.I):
            return label
    return "보안 취약점"


def product_label(rec):
    prod = clean(rec.get("product") or "")
    vendor = clean(rec.get("vendor") or "")
    if vendor.lower() in ("unknown", "n/a", "none"):
        vendor = ""
    prod = re.sub(r"^(?:unknown|n/a)\s+", "", prod, flags=re.I)
    if prod.lower() in ("multiple products", "multiple products and versions", "multiple", "various"):
        affected = rec.get("affected_products") or []
        if affected:
            first = re.split(r"\s*\(", affected[0])[0].strip()
            if first:
                return first
        return f"{vendor} 제품군" if vendor else "복수 제품"
    if prod and vendor:
        if vendor.lower() in prod.lower() or prod.lower() in vendor.lower():
            return prod
        return f"{vendor} {prod}"
    if prod:
        return prod
    if vendor:
        return vendor
    affected = rec.get("affected_products") or []
    return affected[0] if affected else "영향 제품"


def action_ko(action):
    a = (action or "").strip()
    if not a:
        return ""
    low = a.lower()
    if "discontinue use" in low and "mitigations" in low:
        return "벤더가 안내하는 완화 조치를 적용하고, 완화 조치가 없으면 해당 제품의 사용을 중단해야 합니다."
    if low.startswith("apply updates"):
        return "벤더가 제공하는 보안 업데이트를 가능한 한 빠르게 적용해야 합니다."
    if low.startswith("apply mitigations") or "mitigations" in low:
        return "벤더가 안내하는 완화 조치를 적용하고, 패치가 제공되면 최신 버전으로 업데이트해야 합니다."
    if "update" in low or "patch" in low:
        return "벤더의 보안 패치를 적용해야 합니다."
    return "벤더가 안내하는 조치를 확인해 적용해야 합니다."


def fallback_korean(rec, reason=""):
    """EXAONE 실패 시 제품·CVSS·CISA 권고·취약점 유형으로 한국어 문구를 구성한다."""
    vtype = guess_vuln_type(rec)
    label = clean(product_label(rec), 70)
    if label and label[0].islower() and len(label.split()[0]) <= 14:
        label = label[0].upper() + label[1:]
    sev = rec.get("severity") or "UNKNOWN"
    cvss = rec.get("cvss_score")
    epss = rec.get("epss_score")
    if vtype == "보안 취약점":
        title = f"{label} 보안 취약점".strip()
    else:
        title = f"{label} {TYPE_HINT.get(vtype, '취약점')} 취약점".strip()
    title = re.sub(r"\s+", " ", title)[:110]

    bits = []
    if rec.get("is_kev"):
        bits.append(f"{rec['cve_id']}는 CISA가 실제 공격 악용 정황을 확인해 KEV 목록에 등재한 {label}의 {TYPE_HINT.get(vtype, '보안')} 취약점입니다.")
    else:
        bits.append(f"{rec['cve_id']}는 {label}에서 확인된 {TYPE_HINT.get(vtype, '보안')} 취약점입니다.")
    if cvss is not None:
        bits.append(f"CVSS {cvss:g}점({SEVERITY_KO.get(sev, '미평가')})으로 평가됐습니다.")
    if epss is not None:
        pct = rec.get("epss_percentile")
        pct_txt = ""
        if pct is not None:
            top = max(1, round((1 - pct) * 100))
            pct_txt = f"(악용 위험 상위 {top}% 수준)"
        bits.append(f"향후 30일 내 악용될 확률(EPSS)은 {epss * 100:.1f}%{pct_txt}입니다.")
    if rec.get("kev_date_added"):
        bits.append(f"CISA는 {rec['kev_date_added']}에 이 취약점을 알려진 악용 목록에 추가했습니다.")
    summary_ko = " ".join(bits)

    impact = IMPACT_KO.get(vtype, "취약점이 악용되면 시스템 기밀성·무결성이 훼손될 수 있습니다.")
    if rec.get("is_kev"):
        impact += " 실제 악용 사례가 확인된 만큼 인터넷에 노출된 자산은 즉시 영향 여부를 확인해야 합니다."
    if rec.get("kev_ransomware") and rec["kev_ransomware"].lower().startswith("known"):
        impact += " 랜섬웨어 캠페인에서의 악용도 알려져 있습니다."

    steps = []
    act = action_ko(rec.get("kev_required_action"))
    if act:
        steps.append(act)
    # 수집 원문에 적힌 수정 버전 기준을 찾아 구체적으로 안내 (커밋 해시 등 버전이 아닌 값은 제외)
    fixed_list = []
    for p in rec.get("affected_products") or []:
        for m in re.finditer(r"<\s*([0-9][\w.\-]*)", p):
            v = m.group(1)
            if re.fullmatch(r"[0-9a-f]{12,}", v):
                continue
            if v not in fixed_list:
                fixed_list.append(v)
    if not fixed_list:
        m = re.search(r"(?:fixed|resolved|patched|corrected|addressed) (?:in|by) (?:version |v)?([0-9][\w.\-]*)", rec.get("description_orig", ""), re.I)
        if m:
            fixed_list.append(m.group(1))
    fixed = "·".join(fixed_list[:3])
    if fixed:
        steps.append(f"영향 범위는 {fixed} 미만 버전이며, 자산 목록과 대조해 {fixed} 이상 버전으로 업데이트하면 해결됩니다.")
    else:
        steps.append("영향받는 제품·버전을 자산 목록에서 확인하고, 벤더 보안 공지의 수정 버전으로 업데이트하세요.")
    if rec.get("kev_due_date"):
        steps.append(f"CISA는 {rec['kev_due_date']}까지 조치를 완료하도록 권고하고 있습니다.")
    steps.append("인터넷에 직접 노출된 서비스는 접근 제어·WAF 차단 등 임시 완화 조치를 함께 적용하고, 침해 흔적 점검을 병행하세요.")
    remediation_ko = " ".join(f"{chr(0x2460 + i)} {s}" for i, s in enumerate(steps[:4]))

    return {
        "title_ko": title,
        "summary_ko": summary_ko,
        "impact_ko": impact,
        "remediation_ko": remediation_ko,
        "analyzed_by": f"fallback:{reason}" if reason else "fallback",
    }


# ---------------------------------------------------------------------------
# 3) EXAONE 분석
# ---------------------------------------------------------------------------

AI_SYSTEM_PROMPT = (
    "당신은 정보보안 취약점 분석가입니다. CVE 정보를 읽고 실무자가 바로 참고할 수 있는 한국어 분석을 작성합니다. "
    "제공된 사실만 사용하고 추측하지 않으며, 반드시 지정된 JSON 배열만 출력합니다."
)


def build_ai_prompt(batch, desc_chars=AI_DESC_CHARS):
    lines = []
    for i, r in enumerate(batch, 1):
        kev = "KEV 실제 악용 등재"
        if r.get("kev_date_added"):
            kev += f" ({r['kev_date_added']}"
            if r.get("kev_due_date"):
                kev += f", 조치기한 {r['kev_due_date']}"
            kev += ")"
        epss = ""
        if r.get("epss_score") is not None:
            epss = f"{r['epss_score'] * 100:.1f}%"
            if r.get("epss_percentile"):
                epss += f" (상위 {round(r['epss_percentile'] * 100)}%)"
        prod = product_label(r)
        affected = "; ".join((r.get("affected_products") or [])[:4])
        lines.append(
            f"{i}) {r['cve_id']} | 제품: {prod}"
            + (f" | 영향 버전: {affected}" if affected else "")
            + f" | CVSS: {r.get('cvss_score') if r.get('cvss_score') is not None else '미평가'} ({r.get('severity') or 'UNKNOWN'})"
            + (f" | EPSS: {epss}" if epss else "")
            + f" | {'KEV: ' + kev if r.get('is_kev') else 'KEV: 미등재'}"
            + (f" | CISA 권고: {r['kev_required_action']}" if r.get("kev_required_action") else "")
            + (f" | CWE: {', '.join(r.get('cwe') or [])}" if r.get("cwe") else "")
            + f" | 설명: {clean(r.get('description_orig'), desc_chars)}"
        )
    return (
        "다음 CVE를 한국어로 분석해 JSON 배열로만 답하세요. 입력과 같은 순서·개수로 작성합니다.\n"
        "형식: [{\"cve_id\":\"CVE-...\",\"title_ko\":\"...\",\"summary_ko\":\"...\",\"impact_ko\":\"...\",\"remediation_ko\":\"...\"}]\n"
        "규칙: title_ko 45자 이내 '제품명+취약점 유형'(영문 제품명 유지) / summary_ko 2~3문장 200~330자(무엇이 문제이고 어떤 조건에서 악용되는지) / "
        "impact_ko 1~2문장(유출·권한 탈취·서비스 중단) / explain_ko 3~5문장(근본 원인·공격 조건·성공 시 영향·악용 현황, 입력 사실만) / ""manual_check.steps 3~5개(자산·버전 확인→영향 범위 대조→노출·설정 확인→로그 점검, 비파괴적 점검만, 익스플로잇 실행·페이로드 금지, 입력에 없는 명령어·경로·설정명 지어내기 금지, 모르면 관리 콘솔 확인 수준으로) / ""manual_check.verdict 해당·미해당·확인 불가 판정 기준 1문장 / manual_check.recheck 패치 후 재확인 1문장 / manual_check.basis는 입력이 벤더 공지 근거면 vendor, 아니면 nvd / remediation_ko '① … ② …' 한 문단(실무 조치 2~3개, CISA 권고 우선, 미확인 패치 버전 추측 금지, 인터넷 노출 자산 점검 포함). "
        "모든 문장 한국어(고유명사·버전·CVE ID만 영문). 과장·추측 금지.\n\n"
        "입력:\n" + "\n".join(lines)
    )


def call_exaone(prompt, api_key, max_tokens=2600, timeout=180):
    # 생각 과정(reasoning_content)이 본문 예산을 다 먹는 문제는 exaone_client 가 처리한다.
    content, _finish = exaone_client.complete(
        prompt, api_key, system=AI_SYSTEM_PROMPT, max_tokens=max_tokens,
        temperature=0.2, timeout=timeout, usage_script=USAGE_SCRIPT,
    )
    return content


def parse_ai_json(text):
    if not text:
        return []
    t = text.strip()
    t = re.sub(r"^```(?:json)?|```$", "", t, flags=re.M).strip()
    m = re.search(r"\[[\s\S]*\]", t)
    if not m:
        return []
    try:
        data = json.loads(m.group(0))
    except json.JSONDecodeError:
        return []
    return data if isinstance(data, list) else []


def src_hash(rec):
    blob = "|".join([rec.get("cve_id", ""), rec.get("description_orig", ""), str(rec.get("cvss_score")),
                     str(rec.get("is_kev")), rec.get("kev_required_action", ""), product_label(rec)])
    return hashlib.sha1(blob.encode("utf-8")).hexdigest()[:16]


def desc_hash(rec):
    """설명문·제품·KEV 상태만으로 만든 해시.

    NVD 가 나중에 CVSS 점수만 덧붙인 경우처럼 분석 문장에 영향이 없는 변경으로는
    캐시를 버리지 않기 위한 비교용 키다(KEV 등재·조치 권고 변경은 다시 분석한다).
    """
    blob = "|".join([rec.get("description_orig", ""), product_label(rec),
                     str(bool(rec.get("is_kev"))), rec.get("kev_required_action", "")])
    return hashlib.sha1(blob.encode("utf-8")).hexdigest()[:16]



MANUAL_CHECK_FORBIDDEN = ("페이로드", "익스플로잇을 실행", "익스플로잇 실행", "curl ", "wget ",
                          "실행해 본다", "실행해본다", "우회해 본다", "공격을 시도")


def validate_manual_check(mc, rec):
    """AI가 만든 수동 확인 절차 검증. 통과하면 정규화 dict, 아니면 None(generic으로 대체)."""
    if not isinstance(mc, dict):
        return None
    steps = [clean(x, 220) for x in (mc.get("steps") or []) if clean(x, 220)]
    verdict = clean(mc.get("verdict"), 300)
    if not (3 <= len(steps) <= 5) or not verdict:
        return None
    joined = " ".join(steps) + " " + verdict
    if any(w in joined for w in MANUAL_CHECK_FORBIDDEN):
        return None
    affected = [a for a in (rec.get("affected_products") or []) if a]
    if affected and not any(a.split("(")[0].strip() in joined or a in joined for a in affected):
        # 영향 제품/범위를 전혀 인용하지 않은 절차는 환각 가능성이 커서 버린다
        return None
    basis = mc.get("basis") if mc.get("basis") in ("vendor", "nvd") else "nvd"
    return {"steps": steps, "verdict": verdict, "recheck": clean(mc.get("recheck"), 300),
            "basis": basis,
            "basis_note": "벤더 공지 근거" if basis == "vendor" else "NVD·KEV 정보 기반"}


def analyze_records(records, cache, ai_limit=None, budget=AI_TIME_BUDGET, patient=False, caller=None):
    caller = caller or call_exaone
    key = get_api_key()
    if not key:
        print("  [EXAONE] API 키 없음 — 한국어 폴백으로 구성")
        for r in records:
            r.update(fallback_korean(r, "nokey"))
        ai_usage.note_fallback(USAGE_SCRIPT, len(records))
        ai_usage.report(USAGE_SCRIPT)
        return

    todo = []
    hits = 0
    for r in records:
        h = src_hash(r)
        dh = desc_hash(r)
        cached = cache["analysis"].get(r["cve_id"])
        # 1) 원문·CVSS·KEV 가 모두 같으면 그대로 재사용(기존 동작)
        # 2) 설명·제품·KEV 가 같고 CVSS 만 나중에 채워진 경우도 재사용(불필요한 재분석 방지)
        same_source = bool(cached) and (
            cached.get("hash") == h
            or (cached.get("desc_hash") and cached.get("desc_hash") == dh)
        )
        if same_source and cached.get("title_ko"):
            r.update({k: cached[k] for k in ("title_ko", "summary_ko", "impact_ko", "remediation_ko", "explain_ko", "manual_check") if cached.get(k)})
            r["analyzed_by"] = cached.get("analyzed_by", "cache")
            hits += 1
            continue
        r["_hash"] = h
        r["_desc_hash"] = dh
        todo.append(r)
    if hits:
        ai_usage.note_cache_hit(USAGE_SCRIPT, hits)

    if ai_limit:
        todo = todo[:int(ai_limit)]
        # 이번 실행에서 다루지 않는 항목은 기존 캐시/폴백 유지
        rest = [r for r in records if r not in todo and "_hash" in r]
        for r in rest:
            cached = cache["analysis"].get(r["cve_id"])
            if cached and cached.get("title_ko"):
                r.update({k: cached[k] for k in ("title_ko", "summary_ko", "impact_ko", "remediation_ko", "explain_ko", "manual_check") if cached.get(k)})
                r["analyzed_by"] = cached.get("analyzed_by", "cache")
            else:
                r.update(fallback_korean(r, "pending"))

    print(f"  [EXAONE] 분석 대상 {len(todo)}건 (캐시 재사용 {len(records) - len(todo)}건)")
    blocked = ai_usage.blocked_reason(USAGE_SCRIPT)
    if blocked and todo:
        print(f"  [EXAONE] 호출 보류({blocked}) — {len(todo)}건은 한국어 폴백으로 마감")
        ai_usage.note_skip(USAGE_SCRIPT, len(todo))
        for r in todo:
            r.update(fallback_korean(r, blocked))
        ai_usage.report(USAGE_SCRIPT)
        return
    started = time.time()
    done = 0
    consec_fail = 0
    for i in range(0, len(todo), AI_BATCH):
        if time.time() - started > budget:
            print(f"  [EXAONE] 시간 예산({budget}s) 초과 — 남은 {len(todo) - i}건은 폴백 처리")
            for r in todo[i:]:
                r.update(fallback_korean(r, "budget"))
            break
        if not ai_usage.can_call(USAGE_SCRIPT):
            blocked = ai_usage.blocked_reason(USAGE_SCRIPT)
            print(f"  [EXAONE] 호출 중단({blocked}) — 남은 {len(todo) - i}건은 폴백 처리")
            for r in todo[i:]:
                r.update(fallback_korean(r, blocked or "budget"))
            ai_usage.note_skip(USAGE_SCRIPT, len(todo) - i)
            break
        batch = todo[i:i + AI_BATCH]
        prompt = build_ai_prompt(batch)
        # 배치가 클수록 출력이 길어져 2600 토큰에서 JSON이 잘리던 문제 → 건당 여유를 두고 상한을 올린다
        max_tokens = min(8192, 2000 * len(batch) + 600)
        content = None
        for attempt, wait in enumerate((0, 8, 20, 40)):
            if wait:
                time.sleep(wait)
            try:
                content = caller(prompt, key, max_tokens=max_tokens)
                break
            except urllib.error.HTTPError as e:
                ai_usage.note_http(USAGE_SCRIPT, e.code)
                if e.code in (429, 500, 502, 503, 504):
                    print(f"  [EXAONE] {e.code} — {wait or 15}s 후 재시도 ({len(batch)}건 배치)")
                    content = None
                    if e.code == 429 and ai_usage.blocked_reason(USAGE_SCRIPT) == "breaker":
                        print(f"  [EXAONE] 429 연속 — 서킷 열림({ai_usage.breaker_note()}). 남은 건은 폴백")
                        break
                    continue
                print(f"  [EXAONE] HTTP {e.code} — 폴백 전환")
                content = None
                break
            except Exception as e:  # noqa: BLE001
                print(f"  [EXAONE] 호출 실패({type(e).__name__}) — 재시도")
                content = None
                continue
        parsed = {str(x.get("cve_id")): x for x in parse_ai_json(content) if isinstance(x, dict)}
        batch_ok = 0
        for r in batch:
            got = parsed.get(r["cve_id"])
            ok = got and got.get("title_ko") and got.get("summary_ko") and got.get("remediation_ko")
            if ok:
                r["title_ko"] = clean(got.get("title_ko"), 90)
                r["summary_ko"] = clean(got.get("summary_ko"), 700)
                r["impact_ko"] = clean(got.get("impact_ko"), 500)
                r["remediation_ko"] = clean(got.get("remediation_ko"), 700)
                r["explain_ko"] = clean(got.get("explain_ko"), 900)
                mc = validate_manual_check(got.get("manual_check"), r)
                if mc:
                    r["manual_check"] = mc
                r["analyzed_by"] = "exaone"
                cache["analysis"][r["cve_id"]] = {
                    "hash": r["_hash"],
                    "desc_hash": r.get("_desc_hash"),
                    "title_ko": r["title_ko"],
                    "summary_ko": r["summary_ko"],
                    "impact_ko": r["impact_ko"],
                    "remediation_ko": r["remediation_ko"],
                    "explain_ko": r.get("explain_ko", ""),
                    "manual_check": r.get("manual_check"),
                    "analyzed_by": "exaone",
                    "analyzed_at": now_str(),
                }
                done += 1
                batch_ok += 1
            else:
                r.update(fallback_korean(r, "ai-fail"))
        ai_usage.note_fallback(USAGE_SCRIPT, len(batch) - batch_ok)
        save_cache(cache)
        print(f"  [EXAONE] {min(i + AI_BATCH, len(todo))}/{len(todo)} 처리 (성공 누적 {done}건)")
        # 연속 실패(혼잡)가 이어지면 남은 항목은 폴백으로 마감하고, 추후 --ai-only 로 재시도
        consec_fail = 0 if batch_ok else consec_fail + 1
        if consec_fail >= 2 and not patient:
            remain = todo[i + AI_BATCH:]
            if remain:
                print(f"  [EXAONE] 혼잡으로 연속 실패 — 남은 {len(remain)}건은 폴백 처리 (추후 --ai-only 재분석)")
                for r in remain:
                    r.update(fallback_korean(r, "busy"))
                ai_usage.note_skip(USAGE_SCRIPT, len(remain))
            break
        time.sleep(1.5)
    print(f"  [EXAONE] 최종 EXAONE 분석 {done}건 / 폴백 {len(todo) - done}건")
    ai_usage.report(USAGE_SCRIPT)


# ---------------------------------------------------------------------------
# 3-b) 사람이 검증한 한국어 분석 (cve_curated.json)
#   AI 분석·폴백보다 우선한다. 다음 날 자동 수집이 같은 CVE 를 다시 가져와도
#   (설명문·CVSS 가 바뀌어 캐시 해시가 달라져도) 검증된 문장이 되돌아가지 않게 한다.
# ---------------------------------------------------------------------------

def load_curated():
    if not os.path.exists(CURATED_FILE):
        return {}
    try:
        with open(CURATED_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except Exception as e:  # noqa: BLE001
        print(f"  [수동] cve_curated.json 읽기 실패: {type(e).__name__}")
        return {}


def ensure_curated_reports():
    """cve_curated.json 에만 있고 DB 에는 아직 없는 CVE 를 적재한다.

    수동 검증 항목(예: 공개 당일 수집 전인 NGINX2Root 5종)을 자동 수집을 기다리지 않고
    바로 사이트에 올리기 위한 경로다. 이미 있는 CVE 는 건드리지 않는다(apply_curated 담당).
    """
    curated = load_curated()
    if not curated:
        return 0
    existing = {r.get("cve_id") for r in get_cve_reports()}
    new_records = []
    for cve_id, c in curated.items():
        if not isinstance(c, dict) or cve_id in existing:
            continue
        if not (c.get("title_ko") and c.get("summary_ko")):
            continue
        new_records.append({
            "cve_id": cve_id,
            "title_ko": c["title_ko"],
            "summary_ko": c["summary_ko"],
            "impact_ko": c.get("impact_ko", ""),
            "remediation_ko": c.get("remediation_ko", ""),
            "cvss_score": c.get("cvss_score"),
            "severity": c.get("severity", "UNKNOWN"),
            "epss_score": c.get("epss_score"),
            "epss_percentile": c.get("epss_percentile"),
            "is_kev": bool(c.get("is_kev")),
            "kev_date_added": c.get("kev_date_added", ""),
            "kev_due_date": c.get("kev_due_date", ""),
            "kev_required_action": c.get("kev_required_action", ""),
            "kev_ransomware": c.get("kev_ransomware", ""),
            "vendor": c.get("vendor", ""),
            "product": c.get("product", ""),
            "affected_products": c.get("affected_products", []),
            "poc_links": c.get("poc_links", []),
            "references": c.get("references", []),
            "cwe": c.get("cwe", []),
            "description_orig": c.get("description_orig", ""),
            "published_at": c.get("published_at", ""),
            "analyzed_by": "curated",
        })
    if not new_records:
        return 0
    count = upsert_cve_reports(new_records)
    print(f"  [수동] cve_curated.json 신규 {count}건 적재: {', '.join(r['cve_id'] for r in new_records)}")
    return count


def apply_curated(records):
    """원문 대조로 직접 작성한 분석을 최종값으로 적용한다."""
    curated = load_curated()
    if not curated:
        return 0
    applied = 0
    for r in records:
        c = curated.get(r.get("cve_id"))
        if not isinstance(c, dict):
            continue
        for k in ("title_ko", "summary_ko", "impact_ko", "remediation_ko"):
            if c.get(k):
                r[k] = c[k]
        if c.get("cvss_score") is not None:
            r["cvss_score"] = c["cvss_score"]
        if c.get("severity"):
            r["severity"] = c["severity"]
        for k in ("vendor", "product", "cwe", "affected_products"):
            if c.get(k):
                r[k] = c[k]
        if c.get("poc_links"):
            # 공개 PoC 목록은 GitHub 검색이 놓칠 때를 대비해 검증된 항목을 앞에 붙인다
            seen = set()
            pocs = []
            for poc in list(c["poc_links"]) + list(r.get("poc_links") or []):
                url = (poc or {}).get("url") if isinstance(poc, dict) else poc
                if not url or url in seen:
                    continue
                seen.add(url)
                pocs.append(poc if isinstance(poc, dict) else {"name": url, "url": url, "stars": 0})
            r["poc_links"] = pocs
            r["poc_count"] = len(pocs)
        if c.get("references"):
            seen = set()
            refs = []
            for ref in list(c["references"]) + list(r.get("references") or []):
                url = ref.get("url") if isinstance(ref, dict) else ref
                if not url or url in seen:
                    continue
                seen.add(url)
                refs.append(ref if isinstance(ref, dict) else {"url": ref, "title": ""})
            r["references"] = refs[:10]
        r["analyzed_by"] = "curated"
        applied += 1
    if applied:
        print(f"  [수동] 원문 대조로 검증한 한국어 분석 {applied}건 우선 적용")
    return applied


# ---------------------------------------------------------------------------
# 4) 메인
# ---------------------------------------------------------------------------

def merge_records(*groups):
    """수집 소스 그룹들을 CVE 기준으로 합친다. 앞 그룹(KEV)의 값이 우선하고 뒤 그룹은 빈 칸만 보강한다."""
    merged = {}
    order = []
    for group in groups:
        for r in group:
            cid = r["cve_id"]
            if cid in merged:
                cur = merged[cid]
                # KEV 정보가 우선, 나머지는 빈 필드만 보강
                for k, v in r.items():
                    if k in ("is_kev", "kev_date_added", "kev_due_date", "kev_required_action", "kev_ransomware"):
                        if v:
                            cur[k] = v
                    elif not cur.get(k) and v:
                        cur[k] = v
                    elif k == "affected_products" and v and len(v) > len(cur.get(k) or []):
                        cur[k] = v
                continue
            merged[cid] = dict(r)
            order.append(cid)
    return [merged[c] for c in order]


def parse_circl_record(record):
    """CVE 5.x 레코드(containers.cna)에서 CVSS·설명·제품·CWE·공개일·참고 링크를 꾼다.
    KEV 항목은 CVSS·제품 버전이 피드에 없어 이 보강이 필요하다.

    CNA 가 metrics·problemTypes 를 비워 둔 레코드는 ADP(Authorized Data Publisher, 예: CISA-ADP)
    컨테이너에 있는 CVSS·CWE 를 쓴다 — CVE 레코드에 실제로 실린 원본 값이며 추정이 아니다.
    양쪽에 모두 없으면 미산정(UNKNOWN)으로 남긴다(2026-12-08 과거 회차 백필)."""
    if not isinstance(record, dict):
        return None
    meta = record.get("cveMetadata") or {}
    if str(meta.get("state") or "").upper() == "REJECTED":
        return None  # 철회된 CVE 는 리포트에 세우지 않는다
    containers = record.get("containers") or {}
    if isinstance(containers, list):  # CVE 5.1 형태(배열)도 방어
        containers = containers[0] if containers and isinstance(containers[0], dict) else {}
    cna = (containers.get("cna") or {}) if isinstance(containers, dict) else {}
    adp_list = [a for a in ((containers.get("adp") or []) if isinstance(containers, dict) else [])
                if isinstance(a, dict)]
    out = {}

    metrics = list(cna.get("metrics") or [])
    for adp in adp_list:  # CNA 점수가 우선, 없을 때만 ADP 값 사용
        metrics += list(adp.get("metrics") or [])
    for m in metrics:
        for key in ("cvssV4_0", "cvssV3_1", "cvssV3_0", "cvssV2_0"):
            cd = (m or {}).get(key)
            if isinstance(cd, dict) and cd.get("baseScore") is not None:
                out["cvss_score"] = float(cd["baseScore"])
                out["severity"] = (cd.get("baseSeverity") or "").upper() or classify_severity(cd["baseScore"])
                break
        if out.get("cvss_score") is not None:
            break

    descs = cna.get("descriptions") or []
    for de in descs:
        if de.get("lang") == "en" and de.get("value"):
            out["description_orig"] = clean(de["value"])
            break

    prods, vendor, product = [], "", ""
    ph_vendor = {"n/a", "na", "n.a.", "unknown", "none", "-", "not applicable"}
    for aff in cna.get("affected") or []:
        v = clean((aff or {}).get("vendor") or "")
        p = clean((aff or {}).get("product") or "")
        if not p or p.strip().lower() in ph_vendor:
            continue  # 'n/a'·'unknown' 같은 자리표시자는 제품 정보로 쓰지 않는다
        if v.strip().lower() in ph_vendor:
            v = ""
        if not product:
            vendor, product = v, p
        vers = []
        for ver in (aff or {}).get("versions") or []:
            if ver.get("lessThan"):
                vers.append("< " + str(ver["lessThan"]))
            elif ver.get("version") and str(ver["version"]) not in ("0", "*", "-", "N/A", "n/a"):
                vers.append(str(ver["version"]))
        v_disp = v if (not v or v[0].isupper()) else v[0].upper() + v[1:]
        if not v_disp:
            label = p
        elif v_disp.lower() == p.lower() or p.lower().startswith(v_disp.lower() + " "):
            label = p
        else:
            label = f"{v_disp} {p}".strip()
        if vers:
            label += " (" + ", ".join(vers[:3]) + (" 외" if len(vers) > 3 else "") + ")"
        prods.append(label)
    if prods:
        out["affected_products"] = prods[:6]
        out["vendor"] = vendor
        out["product"] = product

    cwes = []

    def _collect_cwe(container):
        for pt in container.get("problemTypes") or []:
            for dsc in (pt or {}).get("descriptions") or []:
                cid = (dsc or {}).get("cweId") or ""
                if cid.startswith("CWE-") and cid not in cwes:
                    cwes.append(cid)

    _collect_cwe(cna)
    if not cwes:  # CNA problemTypes 가 텍스트만 있을 때도 ADP 의 CWE 를 쓴다
        for adp in adp_list:
            _collect_cwe(adp)
    if cwes:
        out["cwe"] = cwes[:4]

    refs = []
    for r in cna.get("references") or []:
        if (r or {}).get("url"):
            refs.append({"url": r["url"], "title": ""})
    if refs:
        out["references"] = refs[:8]

    pub = (meta.get("datePublished") or "")[:10]
    if pub:
        out["published_at"] = pub
    return out or None


def fetch_circl_detail(cve_id):
    """CIRCL 개별 CVE 레코드에서 상세를 보강한다 (건수가 적은 경보 후보 경로 전용).
    여러 건을 다룰 때는 circl_bulk_records 로 묶어 호출한다."""
    try:
        record = circl_json(CIRCL_CVE_URL.format(cve_id=cve_id), timeout=25, retries=2)
    except Exception:  # noqa: BLE001
        return None
    return parse_circl_record(record)


def circl_bulk_records(cve_ids, chunk=100):
    """CVE 5.x 레코드를 /vulnerability/bulk 로 한번에 받는다 (한 요청 100건·16MiB 상한).

    개별 조회를 60번 반복하면 익명 20회/분 제한에 걸려 대부분 실패했고(2026-12-08),
    회차 시간도 300초를 넘게 했다. 묶음 조회로 요청 수를 1~2회로 줄인다.
    반환: {CVE-ID: CVE 레코드} — 철회·누락건은 빠진다.
    """
    ids = [c for c in dict.fromkeys(str(x).upper() for x in (cve_ids or []) if x)]
    out, missing, omitted = {}, 0, 0
    for i in range(0, len(ids), chunk):
        part = ids[i:i + chunk]
        try:
            resp = circl_json(CIRCL_BULK_URL, data={"ids": part}, timeout=90, retries=3)
        except Exception as e:  # noqa: BLE001
            print(f"  [CIRCL] 일괄 조회 실패({len(part)}건): {e}")
            missing += len(part)
            continue
        items = resp.get("data") if isinstance(resp, dict) else None
        if not isinstance(items, list):
            print(f"  [CIRCL] 일괄 조회 응답 형식 이상({len(part)}건)")
            missing += len(part)
            continue
        for it in items:
            if not isinstance(it, dict):
                continue
            cid = str(it.get("id") or "").upper()
            rec = it.get("vulnerability")
            if cid and isinstance(rec, dict):
                out[cid] = rec
            elif it.get("omitted"):
                omitted += 1
            else:
                missing += 1
    if omitted or missing:
        print(f"  [CIRCL] 일괄 조회 — 누락 {missing}건·크기 초과 {omitted}건")
    return out


STALE_CVSS_RE = re.compile(
    r"CVSS(?:\s*점수)?(?:는|은|가|이)?\s*미평가(?:\s*상태)?(?:\s*기록)?(?:\(UNKNOWN\))?"
    r"(?:\s*(이며|이고|이지만|이나|이지만|이고|,|\.))?"
)


def refresh_stale_cvss_text(rec):
    """CVSS 가 없을 때 만들어진 한국어 문장('CVSS는 미평가이며…')을 실제 점수로 고친다.
    EXAONE 분석문은 그대로 두고 미평가 표현만 치환한다.

    분석문에 나타나는 형태가 여러 가지다 — 'CVSS는 미평가(UNKNOWN)이고', 'CVSS 점수는 미평가 상태이지만',
    'CVSS가 미평가 상태이나', 'CVSS는 미평가, EPSS는'. 모두 같은 문장 연결어를 남기고 점수로 바꾼다."""
    score = rec.get("cvss_score")
    if score is None:
        return False
    sev = SEVERITY_KO.get(rec.get("severity") or "", "미평가")
    lead = f"{score:g}점({sev})"

    def _repl(m):
        # '이 취약점은 CVSS가 미평가…' 처럼 앞말이 주어면 'CVSS 8.8점(높음)',
        # 문장 첫머리면 'CVSS는 8.8점(높음)' 로 이어 붙인다.
        head = m.string[max(0, m.start() - 16):m.start()]
        subject_taken = head.endswith("취약점은 ") or head.endswith("취약점이 ")
        return ("CVSS " if subject_taken else "CVSS는 ") + lead + (m.group(1) or "")

    changed = False
    for k in ("title_ko", "summary_ko", "impact_ko", "remediation_ko"):
        text = rec.get(k)
        if not isinstance(text, str) or "미평가" not in text:
            continue
        new = STALE_CVSS_RE.sub(_repl, text)
        if new != text:
            rec[k] = new
            changed = True
    return changed


def enrich_records(records, lookup=None, only_empty_identity=False):
    """CVSS·제품 정보를 CIRCL CVE 5.x 레코드(CNA·ADP 원문)로 보강한다.
    NVD 신규 CVE는 CPE 분석 전(configurations=null)이라 제품명이 설명문 추출값이므로,
    CNA의 affected(vendor·product)가 있으면 그것을 우선한다.

    lookup: 이미 받아 둔 {CVE-ID: 레코드} 를 넘기면 다시 조회하지 않는다(일괄 백필 스크립트용).
    only_empty_identity: 벤더·제품명이 이미 있는 레코드는 건드리지 않고 빈 칸만 채운다.
      과거 회차 백필에서 KEV 가 준 제품명(ProFTPD 등)을 CNA 의 첫 affected(여러 제품 중 하나)로
      덮어 디스플레이가 흐려지는 일을 막는다.
    """
    targets = [r for r in records if r.get("cve_id")]
    print(f"  [CIRCL] 상세 보강 대상 {len(targets)}건")
    if not targets:
        return records
    if lookup is None:
        lookup = circl_bulk_records([r["cve_id"] for r in targets])
    filled = 0
    rewrote = 0
    fixed_cvss = 0
    for r in targets:
        detail = parse_circl_record(lookup.get(str(r["cve_id"]).upper()))
        before = (r.get("vendor"), r.get("product"), r.get("cvss_score"))
        if detail:
            for k, v in detail.items():
                if k in ("affected_products", "references", "cwe"):
                    if v and (k != "affected_products" or len(v) >= 1):
                        r[k] = v
                elif k in ("vendor", "product"):
                    if v and (not only_empty_identity or not (r.get(k) or "").strip()):
                        r[k] = v
                elif v and not r.get(k):
                    r[k] = v
            filled += 1
        if r.get("cvss_score") is not None and r.get("severity") in (None, "", "UNKNOWN"):
            r["severity"] = classify_severity(r["cvss_score"])
        # 제품·CVSS 가 새로 채워지거나 바뀌었으면 데이터에서 만든 한국어 폴백 문구도 다시 만든다
        if str(r.get("analyzed_by") or "").startswith("fallback") and (
                before != (r.get("vendor"), r.get("product"), r.get("cvss_score"))
                and (r.get("product") or r.get("cvss_score") is not None)):
            analyzed = r.get("analyzed_by") or ""
            reason = analyzed.split(":", 1)[1] if ":" in analyzed else "enrich"
            ko = fallback_korean(r, reason)
            ko["analyzed_by"] = analyzed  # 분석 경로 표기는 그대로 유지
            r.update(ko)
            rewrote += 1
        elif refresh_stale_cvss_text(r):
            fixed_cvss += 1  # EXAONE 문장 안의 'CVSS 미평가'만 실제 점수로 치환
        for k in ("affected_products", "references", "cwe", "poc_links"):
            r.setdefault(k, [])
    extra = f", 폴백 문구 재작성 {rewrote}건" if rewrote else ""
    extra += f", CVSS 미평가 문구 정정 {fixed_cvss}건" if fixed_cvss else ""
    print(f"  [CIRCL] 상세 보강 {filled}건 완료{extra}")
    return records


def save_items(records):
    tmp = RUN_ITEMS_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=1)
    os.replace(tmp, RUN_ITEMS_FILE)


def load_items():
    if not os.path.exists(RUN_ITEMS_FILE):
        return []
    try:
        with open(RUN_ITEMS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:  # noqa: BLE001
        return []


def collect_all():
    """수집 단계 — KEV·NVD·CIRCL·EPSS·GitHub PoC 를 모아 cve_run_items.json 에 보관"""
    init_db()
    cache = load_cache()
    print("=== [CVE] 수집 시작 ===")
    kev_catalog = kev_index(cache)
    kev = fetch_kev(index=kev_catalog)
    nvd = fetch_nvd()
    # 실시간 공식 스트림 3종(CVEListV5·EUVD·OSV) + NVD 수정분 색인 (2026-12-17)
    streams, stream_clues, _stream_stats = collect_realtime_streams()
    nvd_mod = fetch_nvd_modified()
    circl = fetch_circl(exclude={r["cve_id"] for r in (kev + nvd + streams)})
    # KEV·NVD 값이 우선이고, 스트림(CNA·EUVD·OSV)은 빈 칸만 채운다
    records = merge_records(kev, nvd, streams, circl)
    print(f"  [통합] 피드 기준 CVE {len(records)}건")

    # 경보·보안 뉴스·공식 공지에서만 확인된 CVE 를 후보로 편입 (NVD·CIRCL·KEV 반영 지연 대비)
    clues = collect_cve_clues(stream_clues)
    if clues:
        upsert_cve_alerts(clue_rows(clues))
    # 이미 DB 에 있는 CVE 는 후보에서 뺍다 — 공식 공지는 수개월치 목록이라
    # 매번 같은 CVE 를 후보로 다시 세우면 NVD 조회·분석이 하루치 새 CVE 를 못 돌린다.
    known_ids = {r["cve_id"] for r in records} | get_cve_ids()
    extra = build_alert_records(clues, known_ids)
    if extra:
        records = merge_records(records, extra)
        print(f"  [통합] 경보·뉴스에서 추가된 CVE {len(extra)}건 반영")
    print(f"  [통합] 중복 제거 후 CVE {len(records)}건")

    # 수집 경로와 무관하게 KEV 카탈로그 전체와 대조 (최근 25건 밖으로 밀린 KEV 복원)
    apply_kev_index(records, kev_catalog)
    # NVD lastMod 1일 창으로 방금 점수·CWE 가 붙은 카드의 빈 칸만 보강
    apply_nvd_mod_enrichment(records, nvd_mod)

    epss = fetch_epss([r["cve_id"] for r in records])
    for r in records:
        if r["cve_id"] in epss:
            r["epss_score"], r["epss_percentile"] = epss[r["cve_id"]]
        if r.get("cvss_score") is not None and r.get("severity") in (None, "", "UNKNOWN"):
            r["severity"] = classify_severity(r["cvss_score"])
        r.setdefault("severity", "UNKNOWN")
    save_items(records)

    enrich_records(records)
    for r in records:
        if r.get("cvss_score") is not None:
            r["severity"] = classify_severity(r["cvss_score"]) if r.get("severity") in (None, "", "UNKNOWN") else r["severity"]
    save_items(records)

    collect_pocs(records, cache)
    save_cache(cache)
    save_items(records)
    return records


def finish(records=None):
    """미분석(폴백) 항목을 정리하고 DB에 적재"""
    records = records if records is not None else load_items()
    if not records:
        print("수집 결과가 없습니다. 먼저 수집을 실행하세요.")
        return 0
    # 나눠 실행(--collect-only → --finish)에서도 KEV 표기가 지워지지 않도록 마지막에 한 번 더 대조
    apply_kev_index(records, kev_index())
    for r in records:
        if not r.get("title_ko"):
            r.update(fallback_korean(r, "pending"))
        r.pop("_hash", None)
        r["updated_at"] = now_str()
    apply_curated(records)
    init_db()
    count = upsert_cve_reports(records)
    exa = sum(1 for r in records if r.get("analyzed_by") == "exaone")
    print(f"=== [CVE] {count}건 DB 적재 완료 (archive.db · cve_reports) ===")
    print(f"  - EXAONE 분석 {exa}건 / 한국어 폴백 {len(records) - exa}건")
    print(f"  - KEV {sum(1 for r in records if r.get('is_kev'))}건 / PoC 확보 {sum(1 for r in records if r.get('poc_links'))}건")
    return count


def run_collect():
    records = collect_all()
    cache = load_cache()
    analyze_records(records, cache)
    save_cache(cache)
    save_items(records)
    return finish(records)


def run_analyze(ai_limit=None, budget=AI_TIME_BUDGET):
    records = load_items()
    if not records:
        print("수집 결과가 없습니다. 먼저 수집을 실행하세요.")
        return 0
    cache = load_cache()
    analyze_records(records, cache, ai_limit=ai_limit, budget=budget, patient=True)
    save_cache(cache)
    save_items(records)
    print(f"=== [CVE] 분석 저장 완료 ({len(records)}건 중 EXAONE {sum(1 for r in records if r.get('analyzed_by') == 'exaone')}건) ===")
    return len(records)


def run_ai_only(ai_limit=None):
    init_db()
    cache = load_cache()
    records = get_cve_reports()
    if not records:
        print("DB에 CVE 리포트가 없습니다. 먼저 수집을 실행하세요.")
        return 0
    apply_kev_index(records, kev_index())
    analyze_records(records, cache, ai_limit=ai_limit, patient=True)
    save_cache(cache)
    for r in records:
        r.pop("_hash", None)
        r["updated_at"] = now_str()
    apply_curated(records)
    count = upsert_cve_reports(records)
    exa = sum(1 for r in records if r.get("analyzed_by") == "exaone")
    print(f"=== [CVE] 재분석 완료 — EXAONE {exa}건 / 전체 {count}건 ===")
    return count


def kev_missing_entries(entries, existing_ids, cutoff):
    """KEV 카탈로그에는 있으나 DB 에 없는, cutoff 이후 등재분을 골라낸다.

    (--kev-sync --since 실행과 회귀 테스트가 같은 기준을 쓰도록 함수로 분리했다.
     같은 CVE 가 DB 에 다른 출처로 이미 있으면 '없는' 것이 아니다.)
    """
    existing = {str(cid).upper() for cid in (existing_ids or [])}
    missing = [(cid, e) for cid, e in (entries or {}).items()
               if str(cid).upper() not in existing
               and (e.get("kev_date_added") or "") >= (cutoff or "")]
    missing.sort(key=lambda kv: (kv[1].get("kev_date_added") or "", kv[0]))
    return missing


def run_kev_sync(backfill_days=0, cache=None, since=None):
    """KEV 카탈로그 전체와 DB 를 대조해 표기를 복구하고, 카탈로그에만 있는 최근 KEV 를 보충한다.

    · 1단계: DB 전체 레코드의 is_kev·조치기한을 카탈로그 값으로 맞춘다(바뀜 것만 upsert).
    · 2단계: backfill_days > 0 이면, 카탈로그에 등재된 지 그 안쪽인데 DB 에 없는 CVE 를
      KEV 메타데이터로 카드를 만들어 넣는다(한국어는 구조화 폴백, 이후 --ai-only 로 재분석 가능).
    """
    init_db()
    cache = cache if cache is not None else load_cache()
    index = kev_index(cache, force=True)
    save_cache(cache)
    entries = index.get("entries") or {}
    records = get_cve_reports()
    before = {r["cve_id"]: bool(r.get("is_kev")) for r in records}
    changed_ids = apply_kev_index(records, index)
    by_id = {r["cve_id"]: r for r in records}
    updated = []
    for cid in changed_ids:
        r = by_id.get(cid)
        if not r:
            continue
        r["updated_at"] = now_str()
        updated.append(r)
    count = upsert_cve_reports(updated) if updated else 0
    print(f"=== [KEV] DB 표기 동기화 — 변경 {count}건 / DB 전체 {len(records)}건 ===")
    recovered = [cid for cid in changed_ids if not before.get(cid)]
    if recovered:
        print(f"  - 유실에서 복구된 KEV 표기 {len(recovered)}건: {', '.join(sorted(recovered))}")

    backfilled = 0
    cutoff = ""
    if since:
        cutoff = str(since)
    elif backfill_days and int(backfill_days) > 0:
        cutoff = (now_kst().date() - timedelta(days=int(backfill_days))).isoformat()
    if cutoff:
        missing = kev_missing_entries(entries, by_id.keys(), cutoff)
        new_records = []
        for cid, e in missing:
            rec = {
                "cve_id": cid,
                "source": "CISA KEV",
                "vendor": e.get("vendor", ""),
                "product": e.get("product", ""),
                "published_at": e.get("kev_date_added") or "",
                "is_kev": True,
                "description_orig": e.get("kev_description", ""),
                "affected_products": [],
                "references": [],
                "cwe": [],
                "severity": "UNKNOWN",
                "analyzed_by": "fallback:kev-backfill",
                "updated_at": now_str(),
            }
            rec.update({k: e.get(k, "") for k in KEV_FIELDS})
            rec.update(fallback_korean(rec, "kev-backfill"))
            new_records.append(rec)
        if new_records:
            backfilled = upsert_cve_reports(new_records)
            print(f"=== [KEV] DB에 없던 KEV {backfilled}건 보충 ({cutoff} 이후 등재) ===")
            print(f"  - {', '.join(r['cve_id'] for r in new_records)}")
        else:
            print(f"  [KEV] {cutoff} 이후 등재된 항목 중 DB에 없는 KEV 없음")
    return count, backfilled


def main():
    args = sys.argv[1:]
    limit_ai = None
    if "--limit-ai" in args:
        try:
            limit_ai = int(args[args.index("--limit-ai") + 1])
        except (IndexError, ValueError):
            limit_ai = None
    budget = AI_TIME_BUDGET
    if "--budget" in args:
        try:
            budget = int(args[args.index("--budget") + 1])
        except (IndexError, ValueError):
            budget = AI_TIME_BUDGET

    if "--kev-sync" in args:
        days = 0
        if "--backfill-days" in args:
            try:
                days = int(args[args.index("--backfill-days") + 1])
            except (IndexError, ValueError):
                days = KEV_IMPORT_DAYS
        since = None
        if "--since" in args:
            try:
                since = args[args.index("--since") + 1]
            except IndexError:
                since = None
        run_kev_sync(days, since=since)
        return
    if "--ai-only" in args:
        run_ai_only(limit_ai)
        return
    if "--curated-sync" in args:
        init_db()
        ensure_curated_reports()
        return
    if "--streams" in args:
        # 실시간 공식 스트림 3종과 NVD 수정분만 확인한다(DB·수집 파일은 건드리지 않는다)
        recs, cles, stats = collect_realtime_streams()
        idx = fetch_nvd_modified()
        for r in recs:
            print(f"  - {r['cve_id']} [{r['source']}] {r.get('severity')} {r.get('cvss_score')}"
                  f" | {(r.get('product') or '제품 미상')[:38]} | CWE {','.join(r.get('cwe') or []) or '-'}")
        print(f"  단서 {len(cles)}건 · NVD 수정분 색인 {len(idx)}건 · 출처별 {stats}")
        return
    if "--alerts" in args:
        # 경보·보안 뉴스에서 어떤 CVE 가 잡히는지 확인만 하고 DB 레코드는 건드리지 않는다
        init_db()
        clues = collect_cve_clues()
        if clues:
            print(f"  [경보] 단서 {upsert_cve_alerts(clue_rows(clues))}행 적재")
        for cid, rows in sorted(clues.items(), key=lambda kv: (kv[1][0]["rank"], kv[1][0]["published_at"])):
            print(f"  - {cid} [{rows[0]['source']}] {rows[0]['title'][:70]}")
        return
    if "--collect-only" in args:
        collect_all()
        return
    if "--analyze" in args:
        run_analyze(limit_ai, budget)
        return
    if "--enrich" in args:
        records = load_items()
        enrich_records(records)
        for r in records:
            if r.get("cvss_score") is not None and r.get("severity") in (None, "", "UNKNOWN"):
                r["severity"] = classify_severity(r["cvss_score"])
        save_items(records)
        return
    if "--finish" in args:
        finish()
        return
    run_collect()


if __name__ == "__main__":
    main()
