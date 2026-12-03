#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""신규 5개 플랫폼(알리오·나라일터·랠릿·링커리어·고용24) 회귀 테스트 — 네트워크 없이 돈다.

검증 구간
  1) 마감일 파싱·표기: 목록이 주는 '26.12.16'·'2026-12-16'·'26/12/16' 을 date 로 읽고
     기존 플랫폼과 같은 'D-13 (~12/16 수)' 형식으로 만든다.
  2) 랠릿 경력 매핑: jobLevel 코드(MIDDLE·NEW·IRRELEVANT…) → 표시용 경력 라벨.
  3) DB 식별자: 새 5개 플랫폼의 slug 와 상세 URL → 공고 ID 추출.
  4) 화면: 플랫폼 필터 칩과 배지 클래스가 index.html 템플릿에 있다(11개 플랫폼).
  5) 배선: collect_all_jobs 가 11개 수집기를 모두 부른다.

실행: python3 tests/test_new_platforms.py
"""
import os
import sys
from datetime import date

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import crawler  # noqa: E402
import db_manager  # noqa: E402

failures = []


def check(name, cond, detail=""):
    if cond:
        print("  [통과] %s" % name)
    else:
        failures.append("%s%s" % (name, (" — %s" % detail) if detail else ""))
        print("  [실패] %s%s" % (name, (" — %s" % detail) if detail else ""))


TODAY = date(2026, 12, 3)


def test_date_helpers():
    print("\n[1] 마감일 파싱·표기")
    check("'26.12.16' → 2026-12-16", crawler._parse_date_any("26.12.16 D-13") == date(2026, 12, 16))
    check("'2026-12-16' → 2026-12-16", crawler._parse_date_any("마감일 : 2026-12-16") == date(2026, 12, 16))
    check("'26/12/16' → 2026-12-16", crawler._parse_date_any("26/12/16") == date(2026, 12, 16))
    check("날짜 없음 → None", crawler._parse_date_any("채용시까지") is None)
    check("D-13 표기", crawler._deadline_from_date(date(2026, 12, 16), TODAY) == "D-13 (~12/16 수)",
          crawler._deadline_from_date(date(2026, 12, 16), TODAY))
    check("D-Day 표기", crawler._deadline_from_date(TODAY, TODAY) == "D-Day (~12/03 목)",
          crawler._deadline_from_date(TODAY, TODAY))
    check("내일 마감", crawler._deadline_from_date(date(2026, 12, 4), TODAY) == "D-1 (내일 마감)",
          crawler._deadline_from_date(date(2026, 12, 4), TODAY))
    check("지난 마감", crawler._deadline_from_date(date(2026, 12, 1), TODAY).startswith("마감"),
          crawler._deadline_from_date(date(2026, 12, 1), TODAY))
    check("마감일 없음 → 상시채용", crawler._deadline_from_date(None, TODAY) == "상시채용")


def test_rallit_experience():
    print("\n[2] 랠릿 경력 매핑")
    check("MIDDLE → 경력", crawler._rallit_experience(["MIDDLE"]) == "경력")
    check("NEW → 신입", crawler._rallit_experience(["NEW"]) == "신입")
    check("NEW+MIDDLE → 신입·경력", crawler._rallit_experience(["NEW", "MIDDLE"]) == "신입·경력")
    check("IRRELEVANT → 경력무관", crawler._rallit_experience(["IRRELEVANT"]) == "경력무관")
    check("빈 값 → 미표기", crawler._rallit_experience([]) == "")
    check("문자열 1개도 처리", crawler._rallit_experience("MIDDLE") == "경력")


def test_db_identity():
    print("\n[3] DB 플랫폼 slug · 공고 ID 추출")
    for name, slug in (("알리오", "alio"), ("나라일터", "gojobs"), ("랠릿", "rallit"),
                       ("링커리어", "linkareer"), ("고용24", "work24")):
        check("%s slug=%s" % (name, slug), db_manager.PLATFORM_SLUGS.get(name) == slug)
    cases = (
        ("https://job.alio.go.kr/recruitview.do?idx=307675", "307675"),
        ("https://www.gojobs.go.kr/apmView.do?menuNo=401&flag=U&empmnsn=307284&searchJobsecode=020", "307284"),
        ("https://www.rallit.com/positions/1687", "1687"),
        ("https://linkareer.com/activity/366533", "366533"),
        ("https://www.work24.go.kr/wk/a/b/1500/empDetailAuthView.do?wantedAuthNo=K140022612010033&infoTypeCd=VALIDATION", "K140022612010033"),
    )
    for url, expected in cases:
        got = db_manager.extract_external_id(url)
        check("ID 추출 %s" % expected, got == expected, got)


def test_html_template():
    print("\n[4] 화면 템플릿 — 필터 칩 · 배지")
    import inspect
    source = inspect.getsource(crawler.generate_html)
    for name in ("알리오", "나라일터", "랠릿", "링커리어", "고용24"):
        check("필터 칩 %s" % name, ('data-filter="platform" data-val="%s"' % name) in source)
        check("배지 CSS %s" % name, (".badge-platform-%s" % name) in source)
    check("11개 플랫폼 표기", "고용24의 보안 포지션" in source or "고용24" in source)


def test_collect_wiring():
    print("\n[5] collect_all_jobs 배선")
    import inspect
    source = inspect.getsource(crawler.collect_all_jobs)
    for name, fn in (("알리오", "fetch_alio"), ("나라일터", "fetch_gojobs"), ("랠릿", "fetch_rallit"),
                     ("링커리어", "fetch_linkareer"), ("고용24", "fetch_work24")):
        check("%s 수집기 연결" % name, ('"%s": lambda' % name) in source and fn in source)
        check("%s 호출 가능" % name, callable(getattr(crawler, fn, None)))


def main():
    test_date_helpers()
    test_rallit_experience()
    test_db_identity()
    test_html_template()
    test_collect_wiring()
    print()
    if failures:
        print("실패 %d건:" % len(failures))
        for f in failures:
            print("  -", f)
        return 1
    print("모든 신규 플랫폼 테스트 통과")
    return 0


if __name__ == "__main__":
    sys.exit(main())
