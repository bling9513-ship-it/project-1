#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""미확인 공고 만료 규칙 회귀 테스트 (2026-12-18).

검증
  1) 7일 이상 안 보인 공고는 마감 표기와 무관하게 EXPIRED
  2) 최근 확인된 공고는 유지
  3) 플랫폼 수집이 멈춘 경우(최근 확인 0건) 그 플랫폼 공고는 죽이지 않음
실행: python3 tests/test_unseen_expiry.py
"""
import json
import os
import sqlite3
import sys
import tempfile
from datetime import date

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import db_manager as db  # noqa: E402

failures = []


def check(name, cond, detail=""):
    if cond:
        print("  [통과] %s" % name)
    else:
        failures.append(name)
        print("  [실패] %s%s" % (name, (" — " + detail) if detail else ""))


path = os.path.join(tempfile.mkdtemp(), "t.db")
db.init_db(path)
conn = sqlite3.connect(path)
rows = [
    # (job_key, platforms, last_seen_at)
    ("stale-saramin", ["사람인"], "2026-12-06 01:18:24 KST"),   # 12일 전 → 만료
    ("fresh-saramin", ["사람인"], "2026-12-18 08:00:00 KST"),   # 오늘 → 유지 (플랫폼 신선도 근거)
    ("recent-saramin", ["사람인"], "2026-12-15 08:00:00 KST"),  # 3일 전 → 유지
    ("stale-alio", ["알리오"], "2026-12-01 08:00:00 KST"),      # 플랫폼 수집 중단 → 유지
    ("stale-noplat", [], "2026-12-01 08:00:00 KST"),            # 플랫폼 없음 → 유지
]
for key, plats, seen in rows:
    conn.execute(
        "INSERT INTO jobs (job_key, company, title, url, platforms, keywords, location,"
        " experience, deadline, deadline_status, status, summary, tags,"
        " first_seen_at, last_seen_at, created_at, updated_at)"
        " VALUES (?, '회사', '제목', 'https://example.com', ?, '[]', '', '',"
        " '상시채용', 'ALWAYS', 'ACTIVE', '', '[]', ?, ?, ?, ?)",
        (key, json.dumps(plats, ensure_ascii=False), seen, seen, seen, seen))
conn.commit()
conn.close()

n = db.expire_unseen_jobs(today_date=date(2026, 12, 18), db_path=path)
check("만료 1건", n == 1, str(n))
conn = sqlite3.connect(path)
status = dict(conn.execute("SELECT job_key, status FROM jobs"))
conn.close()
check("오래된 사람인 공고 만료", status["stale-saramin"] == "EXPIRED")
check("오늘 확인 공고 유지", status["fresh-saramin"] == "ACTIVE")
check("3일 전 공고 유지", status["recent-saramin"] == "ACTIVE")
check("수집 중단 플랫폼 유지", status["stale-alio"] == "ACTIVE")
check("플랫폼 없는 행 유지", status["stale-noplat"] == "ACTIVE")

if failures:
    print("실패 %d건" % len(failures))
    sys.exit(1)
print("전부 통과")
