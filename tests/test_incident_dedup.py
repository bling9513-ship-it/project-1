#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""보안사고 수집·아카이브 중복 회귀 테스트 (2026-12-11).

증상: ICO 과징금 수집이 `cmps-unpaid-paid-20251117.csv` 고정 파일명에 묶여 있었고,
그 CSV 는 2025-10-15 이후가 비어 있어 2026년 과징금이 한 건도 들어오지 않았다.
또 incidents_data.json 에 같은 사건이 incident_id·headline·URL 만 달리해 쌓이지 않도록
일일 추가 스크립트가 쓰는 중복 판정 기준을 고정한다.

검증
  1) 소스에 날짜가 박힌 CSV 파일명이 남아 있지 않다.
  2) 집행 페이지의 CSV 링크를 동적으로 찾는다(파일명이 바뀌어도 동작).
  3) HTML 에 CSV 링크가 없으면 페이지가 실제로 쓰는 검색 API 로 채운다.
  4) CSV·API 두 경로 모두 최근 창 안의 항목만, 사건번호를 붙여 돌려준다.
  5) incidents_data.json 은 incident_id·(기관, 헤드라인)·정규화 URL 이 모두 유일하다.

실행: python3 tests/test_incident_dedup.py
"""
import json
import os
import sys
from datetime import datetime, timedelta, timezone

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import incident_crawler as ic  # noqa: E402

KST = timezone(timedelta(hours=9))
failures = []


def check(name, cond, detail=""):
    if cond:
        print("  [통과] %s" % name)
    else:
        failures.append("%s%s" % (name, (" — %s" % detail) if detail else ""))
        print("  [실패] %s%s" % (name, (" — %s" % detail) if detail else ""))


def test_no_hardcoded_csv():
    print("\n[1] 날짜가 박힌 CSV 파일명 제거")
    with open(os.path.join(BASE_DIR, "incident_crawler.py"), encoding="utf-8") as f:
        src = f.read()
    check("ICO_CSV_CANDIDATES 제거", "ICO_CSV_CANDIDATES" not in src)
    check("cmps-unpaid-paid-<날짜>.csv 하드코딩 없음",
          "cmps-unpaid-paid-" not in src)


def test_csv_discovery():
    print("\n[2] 집행 페이지에서 CSV 링크 동적 발견")
    page = '<a href="/media2/abc123/cmps-unpaid-paid-20270101.csv">Download</a>'
    original = ic.read_text
    ic.read_text = lambda url, **kw: page
    try:
        urls = ic.discover_ico_csv_urls()
    finally:
        ic.read_text = original
    check("상대 링크 → 절대 URL", urls == ["https://ico.org.uk/media2/abc123/cmps-unpaid-paid-20270101.csv"], urls)


def test_csv_parse():
    print("\n[3] CSV 경로 — 최근 창 안 항목만")
    recent = (datetime.now(KST).date() - timedelta(days=10))
    old = (datetime.now(KST).date() - timedelta(days=900))
    csv_text = (
        "Data Controller,Sector ,Nature,Date of Final Notice,DPA fine ,PECR fine,Paid / Unpaid,Outcome\n"
        "Recent Corp,Health,personal data breach after ransomware attack,%s,\"£120,000\",,Paid,\n"
        "Old Corp,Health,personal data breach after ransomware attack,%s,\"£90,000\",,Paid,\n"
        % (recent.strftime("%d/%m/%Y"), old.strftime("%d/%m/%Y"))
    )
    original_read, original_discover = ic.read_text, ic.discover_ico_csv_urls
    ic.read_text = lambda url, **kw: csv_text
    ic.discover_ico_csv_urls = lambda: ["https://ico.org.uk/media2/x/data.csv"]
    try:
        items, errors = ic.collect_ico_csv(window_days=45)
    finally:
        ic.read_text, ic.discover_ico_csv_urls = original_read, original_discover
    check("최근 1건, 오래된 1건 제외", len(items) == 1, items)
    check("사건번호 부여", items and items[0]["case_number"].startswith("recent corp|"), items)
    check("과징금 표기 보존", items and "120,000" in items[0]["amount_text"], items)


def test_search_api_fallback():
    print("\n[4] CSV 가 없으면 검색 API 로 채운다")
    recent = (datetime.now(KST).date() - timedelta(days=5)).strftime("%d %B %Y")
    old = (datetime.now(KST).date() - timedelta(days=800)).strftime("%d %B %Y")
    payload = {"results": [
        {"title": "Reddit, Inc.", "url": "/action-weve-taken/enforcement/2026/02/reddit-inc/",
         "filterItemMetaData": recent + ", Monetary penalties",
         "description": "We imposed a £14,472,500 penalty for a personal data breach."},
        {"title": "Spam Calls Ltd", "url": "/action-weve-taken/enforcement/2026/03/spam/",
         "filterItemMetaData": recent + ", Monetary penalties",
         "description": "unsolicited marketing calls to subscribers"},
        {"title": "Ancient Ltd", "url": "/action-weve-taken/enforcement/2020/01/ancient/",
         "filterItemMetaData": old + ", Monetary penalties",
         "description": "personal data breach"},
        {"title": "Duis in aliquet orci", "url": "/testing/test-section/filter-page/duis/",
         "filterItemMetaData": recent + ", Monetary penalties",
         "description": "personal data breach"},
    ], "pagination": {"hasMore": False}}

    original_post, original_discover = ic.post_json, ic.discover_ico_csv_urls
    ic.post_json = lambda url, body, **kw: payload
    ic.discover_ico_csv_urls = lambda: []
    try:
        items = ic.collect_ico(limit=8, window_days=365)
    finally:
        ic.post_json, ic.discover_ico_csv_urls = original_post, original_discover
    titles = [i["title"] for i in items]
    check("보안·개인정보 집행만 수집", len(items) == 1, titles)
    check("원문 URL 절대 경로", items and items[0]["url"].startswith("https://ico.org.uk/action-weve-taken/"), items)
    check("사건번호 = URL 슬러그", items and items[0]["case_number"] == "reddit-inc", items)
    check("과징금 추출", items and items[0]["amount_text"] == "£14,472,500", items)
    check("테스트 페이지·오래된 항목 제외", all("testing" not in i["url"] for i in items) and
          all("Ancient" not in i["title"] for i in items), titles)


def test_incidents_data_unique():
    print("\n[5] incidents_data.json — ID·헤드라인·URL 유일")
    with open(os.path.join(BASE_DIR, "incidents_data.json"), encoding="utf-8") as f:
        data = json.load(f)
    incidents = data.get("incidents") or []
    dups = ic.find_incident_duplicates(incidents)
    check("incident_id 중복 없음", not dups["ids"], dups["ids"][:3])
    check("(기관, 헤드라인) 중복 없음", not dups["headlines"], dups["headlines"][:3])
    check("원문 URL 중복 없음", not dups["urls"], dups["urls"][:3])
    # 중복 판정 자체가 동작하는지(같은 URL 의 추적 파라미터·끝 슬래시 차이)
    fake = [
        {"incident_id": "a", "org": "A", "headline": "유출 사고", "source_url": "https://x.test/a?utm_source=1"},
        {"incident_id": "a", "org": "A", "headline": "유출 사고", "source_url": "https://x.test/a/"},
    ]
    dups = ic.find_incident_duplicates(fake)
    check("중복 ID·헤드라인 감지", dups["ids"] == ["a"] and len(dups["headlines"]) == 1, dups)
    check("정규화 URL 감지", len(dups["urls"]) == 1, dups["urls"])


def main():
    test_no_hardcoded_csv()
    test_csv_discovery()
    test_csv_parse()
    test_search_api_fallback()
    test_incidents_data_unique()
    print("\n%s" % ("모든 검사 통과" if not failures else "실패 %d건" % len(failures)))
    for f in failures:
        print("  -", f)
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
