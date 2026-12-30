#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""마감 공고 자동 정리 회귀 테스트 (KST 자정 경과 · 빌드 기준일 불일치).

배경
- 08:00 정적 빌드만으로는 자정~08:00 사이에 어제 마감된 공고가 화면·jobs.json 에 남는다.
  2026-11-30 00:05 사용자 지적("채용공고 페이지 왜 마감된 공고 정리 안해?")의 재발을 막는다.

검증 구간
  1) 백엔드 규칙 (db_manager 실제 함수)
       · 'D-Day (오늘 마감)' + 수집일 11-29 → 11-30 기준 EXPIRED
       · 'D-Day (~11/29 일)' → 11-30 기준 EXPIRED
       · 'D-1 (내일 마감)' + 수집일 11-29 → 11-30 기준 ACTIVE(D_DAY), 라벨은 'D-Day (오늘 마감)'
       · 'D-2 (~ 12/01(화))' → 11-30 기준 D-1
  2) 빌드 산출물 (index.html · jobs.json)
       · index.html 이 빌드 기준일(BUILD_KST_DATE, KST)을 심고, 클라이언트 실시간 마감 필터
         (getLiveJobs·anyRefBeforeTodayC·formatDeadlineLabelC)를 포함한다
       · 오늘(KST) 빌드라면 jobs.json·index.html 에 이미 마감된 공고가 0건이다
         (빌드가 하루 이상 지난 경우에는 경고만 남긴다 — 갱신 누락은 check_data_quality 가 잡는다)

실행: python3 tests/test_deadline_expiry.py
"""
import json
import os
import re
import sys
from datetime import date, datetime, timedelta, timezone

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from db_manager import (  # noqa: E402
    compute_remaining_days,
    normalize_deadline_label,
    parse_deadline_status,
)

KST = timezone(timedelta(hours=9))
TODAY = date(2026, 11, 30)
YESTERDAY_STAMP = "2026-11-29 08:07:35 KST"
TODAY_STAMP = "2026-11-30 08:01:12 KST"
NOW = datetime(2026, 11, 30, 0, 5, 0, tzinfo=KST)

failures = []
warnings = []


def check(name, cond, detail=""):
    if not cond:
        failures.append(f"{name}{(' — ' + str(detail)) if detail else ''}")


# ---------------------------------------------------------------- 1) 백엔드 규칙
BACKEND_CASES = [
    # (deadline, last_seen_at, 기대 deadline_status, 기대 EXPIRED 여부, 기대 남은일수, 기대 라벨)
    ("D-Day (오늘 마감)", YESTERDAY_STAMP, "EXPIRED", True, -1, None),
    ("D-Day (~11/29 일)", YESTERDAY_STAMP, "EXPIRED", True, -1, None),
    ("D-Day (~ 11/29(일))", YESTERDAY_STAMP, "EXPIRED", True, -1, None),
    ("D-1 (내일 마감)", YESTERDAY_STAMP, "D_DAY", False, 0, "D-Day (오늘 마감)"),
    ("D-2 (~ 12/01(화))", YESTERDAY_STAMP, "URGENT", False, 1, "D-1 (~ 12/01(화))"),
    ("D-Day (오늘 마감)", TODAY_STAMP, "D_DAY", False, 0, "D-Day (오늘 마감)"),
    ("상시채용", YESTERDAY_STAMP, "ALWAYS", False, None, "상시채용"),
]


def test_backend_rules():
    for deadline, seen, want_status, want_expired, want_days, want_label in BACKEND_CASES:
        status, state = parse_deadline_status(deadline, TODAY, seen, now_dt=NOW)
        tag = f"{deadline!r} / {seen}"
        check(f"{tag} 상태", status == want_status, f"{status} != {want_status}")
        check(f"{tag} 마감 여부", (state == "EXPIRED") == want_expired, state)
        days = compute_remaining_days(deadline, TODAY, seen, now_dt=NOW)
        check(f"{tag} 남은 일수", days == want_days, f"{days} != {want_days}")
        if want_label is not None:
            label = normalize_deadline_label(deadline, TODAY, seen, now_dt=NOW)
            check(f"{tag} 표시 라벨", label == want_label, f"{label!r} != {want_label!r}")


# ---------------------------------------------------------------- 2) 빌드 산출물
def _read(path):
    full = os.path.join(BASE_DIR, path)
    if not os.path.exists(full):
        return None
    with open(full, encoding="utf-8") as f:
        return f.read()


def _page_build_date(html):
    m = re.search(r"const BUILD_KST_DATE = '(\d{4}-\d{2}-\d{2})';", html)
    return m.group(1) if m else None


def _expired_in_labels(jobs, ref_date=None):
    """라벨에 적힌 실제 날짜(MM/DD)가 기준일(기본 TODAY, 빌드 산출물은 실제 오늘 KST)보다 지난 공고
    (수집일 기준 상대 표기는 날짜가 없어 제외)."""
    ref = ref_date or TODAY
    out = []
    for job in jobs:
        for key in ("deadline_label", "deadline"):
            text = job.get(key) or ""
            m = re.search(r"(\d{1,2})\s*/\s*(\d{1,2})", text)
            if not m:
                continue
            month, day = int(m.group(1)), int(m.group(2))
            try:
                target = date(ref.year, month, day)
            except ValueError:
                continue
            if (ref - target).days > 180:
                target = date(ref.year + 1, month, day)
            if target < ref:
                out.append((job.get("company"), text, target.isoformat()))
            break
    return out


def test_build_artifacts():
    html = _read("index.html")
    check("index.html 존재", html is not None)
    if html is None:
        return

    built = _page_build_date(html)
    check("index.html BUILD_KST_DATE", bool(built), "빌드 기준일이 심겨 있지 않음")
    if built:
        today_kst = datetime.now(KST).date().isoformat()
        stale_build = built != today_kst

    # 클라이언트 실시간 마감 필터가 페이지에 살아 있는지 (템플릿 회귀 방지)
    for needle in ("function getLiveJobs()", "function anyRefBeforeTodayC(",
                   "function formatDeadlineLabelC(", "if (dlMeta.expired) return false;",
                   "const BUILD_KST_DATE = '"):
        check(f"index.html 클라이언트 마감 필터: {needle}", needle in html)

    jobs = json.loads(_read("jobs.json") or "[]")
    check("jobs.json 존재", isinstance(jobs, list) and len(jobs) > 0)

    today_ref = datetime.now(KST).date()
    expired = _expired_in_labels(jobs, today_ref)
    if built and stale_build:
        if expired:
            warnings.append(
                "빌드 기준일 %s 가 오늘(KST)과 달라 마감 공고 %d건이 남아 있음 — 다음 빌드에서 정리된다"
                % (built, len(expired))
            )
    else:
        check("jobs.json 마감 공고 0건", not expired,
              ", ".join("%s %s(%s)" % item for item in expired[:5]))

    # index.html 에 심긴 JOBS 도 같은 기준으로 확인
    m = re.search(r"const JOBS = (\[.*?\]);\n", html, re.S)
    check("index.html JOBS 임베드", bool(m))
    if m:
        try:
            embedded = json.loads(m.group(1))
        except json.JSONDecodeError as error:
            check("index.html JOBS 파싱", False, str(error))
            embedded = []
        if embedded and not (built and stale_build):
            check("index.html 마감 공고 0건", not _expired_in_labels(embedded, today_ref),
                  ", ".join("%s %s" % (item[0], item[1]) for item in _expired_in_labels(embedded, today_ref)[:5]))


if __name__ == "__main__":
    test_backend_rules()
    test_build_artifacts()
    for message in warnings:
        print("  [경고] %s" % message)
    if failures:
        print(f"실패 {len(failures)}건")
        for item in failures:
            print("  ✗", item)
        sys.exit(1)
    print("통과: 마감 공고 자동 정리 %d케이스 · index.html 클라이언트 필터 · jobs.json"
          % len(BACKEND_CASES))
