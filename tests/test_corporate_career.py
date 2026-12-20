#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""기업 채용사이트 수집기 회귀 테스트 — 네트워크 없이 돈다.

  1) 토스: /career/jobs?job_category=security 의 __NEXT_DATA__
     listing.groups 중 category=security 그룹만 그룹당 1건.
     (예전 범용 파서는 홈으로 리다이렉트돼 블로그 카드를 공고로 오인했다.)
  2) 하나은행: hanabankhr.career.co.kr 표 목록(작은따옴표 href, 숨은
     모집분야수 '(1)', 행 안 접수중/접수마감)으로 보안 공고만.

실행: python3 tests/test_corporate_career.py
"""
import json
import os
import sys
from datetime import date

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import crawler  # noqa: E402

failures = []


def check(name, cond, detail=""):
    if cond:
        print("  [통과] %s" % name)
    else:
        failures.append(name)
        print("  [실패] %s%s" % (name, (" — %s" % detail) if detail else ""))


TODAY = date(2026, 12, 20)


def test_toss():
    print("\n[1] 토스 보안 카테고리 파서")
    payload = {"props": {"pageProps": {"dehydratedState": {"queries": [
        {"state": {"data": {"listing": {"groups": [
            {"id": 111, "title": "Security Analyst", "positions": [
                {"id": 111, "title": "Security Analyst", "company": "토스뱅크",
                 "category": "security"},
                {"id": 112, "title": "Security Analyst", "company": "토스증권",
                 "category": "security"},
            ]},
            {"id": 222, "title": "Privacy Manager", "positions": [
                {"id": 222, "title": "Privacy Manager", "company": "토스",
                 "category": "security"},
            ]},
            {"id": 333, "title": "Backend Developer", "positions": [
                {"id": 333, "title": "Backend Developer", "company": "토스",
                 "category": "engineering"},
            ]},
        ]}}}}]}}}}
    html = ('<script id="__NEXT_DATA__" type="application/json">'
            + json.dumps(payload, ensure_ascii=False) + "</script>")
    rows = crawler.parse_toss_jobs(html, TODAY)
    check("보안 그룹 2건만", len(rows) == 2, str(rows))
    check("그룹당 1건·다회사면 회사=토스",
          rows and rows[0]["company"] == "토스" and rows[0]["external_id"] == "111")
    check("상세 URL", rows and "job_id=111" in rows[0]["url"])
    check("__NEXT_DATA__ 없으면 빈 목록", crawler.parse_toss_jobs("<html></html>", TODAY) == [])


def test_hana():
    print("\n[2] 하나은행 표 목록 파서")
    html = (
        "<tr><td>상시</td><td class='sub'>"
        "<a href='./jobs_view_m.asp?ID=9999'>정보보호부 [보안관제]"
        "<span style='display:none;'>(1)</span></a></td>"
        "<td>2026/12/15</td><td>2026/12/31</td>"
        "<td><span class=iconIng>접수중</span></td></tr>"
        "<tr><td>상시</td><td><a href='./jobs_view_m.asp?ID=8888'>정보보안 담당</a></td>"
        "<td>2026/11/01</td><td>2026/11/30</td><td>접수마감</td></tr>"
        "<tr><td>상시</td><td><a href='./jobs_view_m.asp?ID=7777'>영업점텔러</a></td>"
        "<td>2026/12/11</td><td>2027/01/31</td><td>접수중</td></tr>"
    )
    rows = crawler.parse_generic_career_list(
        html, "하나은행", "https://hanabankhr.career.co.kr/jobs/", TODAY)
    check("접수중 보안 공고 1건만", len(rows) == 1, str(rows))
    check("제목에서 모집분야수 제거",
          rows and rows[0]["title"] == "정보보호부 [보안관제]", str(rows))
    check("마감일 D-11", rows and rows[0]["deadline"].startswith("D-11"), str(rows))


if __name__ == "__main__":
    test_toss()
    test_hana()
    if failures:
        print("\n실패 %d건: %s" % (len(failures), ", ".join(failures)))
        sys.exit(1)
    print("\n전체 통과")
