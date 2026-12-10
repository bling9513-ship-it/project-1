#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CVE 경보(cve_alerts) 중복·KEV 누락 회귀 테스트 (2026-12-11).

증상
  · cve_alerts 1,202건 중 같은 CVE·같은 기관 경보가 URL 만 달리해 23행 더 쌓였다
    (예: CVE-2026-111497 CISA ICS 5건). 기존 upsert 는 (cve_id, url) 만 키로 썼다.
  · 2026-09~10월 KEV 36건이 DB(cve_reports)에 없어 카탈로그와 어긋났다.

검증
  1) 같은 (cve_id, source) 경보는 URL 이 달라도 1행만 남는다.
  2) 더 최근 발행본이 오면 그 행을 갱신하고, 오래된 발행본은 덮지 않는다.
  3) 다르게 시작한 기존 중복 행은 deduplicate_cve_alerts() 로 정리된다.
  4) kev_missing_entries() 가 카탈로그−DB 차집합을 기준일 이후로 정확히 고른다.
  5) apply_kev_index() 가 KEV 표기를 채우고, 카탈로그에 없어도 지우지 않는다.

실행: python3 tests/test_cve_alerts_dedupe.py
"""
import os
import shutil
import sqlite3
import sys
import tempfile

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import db_manager  # noqa: E402
import cve_crawler as cc  # noqa: E402

failures = []


def check(name, cond, detail=""):
    if cond:
        print("  [통과] %s" % name)
    else:
        failures.append("%s%s" % (name, (" — %s" % detail) if detail else ""))
        print("  [실패] %s%s" % (name, (" — %s" % detail) if detail else ""))


def temp_db():
    tmpdir = tempfile.mkdtemp(prefix="cvealerts-")
    path = os.path.join(tmpdir, "archive.db")
    db_manager.init_db(path)
    return tmpdir, path


def alert_rows(db_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    rows = [dict(r) for r in conn.execute(
        "SELECT cve_id, source, title, url, published_at FROM cve_alerts ORDER BY cve_id, source")]
    conn.close()
    return rows


def test_upsert_dedupe():
    print("\n[1] 같은 CVE·같은 기관 경보는 1행")
    tmpdir, db_path = temp_db()
    try:
        rows = [
            {"cve_id": "CVE-2026-111497", "source": "CISA ICS Advisory",
             "title": "Siemens RUGGEDCOM APE1808", "url": "https://cisa.test/icsa-1",
             "published_at": "2026-11-01"},
            {"cve_id": "CVE-2026-111497", "source": "CISA ICS Advisory",
             "title": "Siemens Desigo", "url": "https://cisa.test/icsa-2",
             "published_at": "2026-11-05"},
            {"cve_id": "CVE-2026-111497", "source": "The Hacker News",
             "title": "Siemens flaw exploited", "url": "https://thn.test/1",
             "published_at": "2026-11-06"},
        ]
        db_manager.upsert_cve_alerts(rows, db_path=db_path)
        got = alert_rows(db_path)
        check("같은 기관 1행 + 다른 기관 1행", len(got) == 2, got)
        ics = [r for r in got if r["source"] == "CISA ICS Advisory"]
        check("더 최근 발행본으로 갱신", ics and ics[0]["title"] == "Siemens Desigo", ics)

        # 오래된 발행본이 다시 들어와도 최신 행을 덮지 않는다.
        db_manager.upsert_cve_alerts([{
            "cve_id": "CVE-2026-111497", "source": "CISA ICS Advisory",
            "title": "Siemens RUGGEDCOM APE1808", "url": "https://cisa.test/icsa-1",
            "published_at": "2026-11-01"}], db_path=db_path)
        ics = [r for r in alert_rows(db_path) if r["source"] == "CISA ICS Advisory"]
        check("오래된 발행본은 무시", len(ics) == 1 and ics[0]["title"] == "Siemens Desigo", ics)
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_cleanup_existing():
    print("\n[2] 기존 중복 행 정리")
    tmpdir, db_path = temp_db()
    try:
        conn = sqlite3.connect(db_path)
        for i in range(3):
            conn.execute(
                "INSERT INTO cve_alerts (cve_id, source, title, url, published_at, summary, fetched_at)"
                " VALUES (?, ?, ?, ?, ?, '', '2026-12-11 09:00:00 KST')",
                ("CVE-2026-84869", "The Hacker News", "t%d" % i, "https://thn.test/%d" % i,
                 "2026-11-0%d" % (i + 1)))
        conn.execute(
            "INSERT INTO cve_alerts (cve_id, source, title, url, published_at, summary, fetched_at)"
            " VALUES (?, ?, ?, ?, ?, '', '2026-12-11 09:00:00 KST')",
            ("CVE-2026-84869", "Qualys Blog", "q", "https://qualys.test/1", "2026-11-02"))
        conn.commit()
        conn.close()
        res = db_manager.deduplicate_cve_alerts(db_path=db_path)
        got = alert_rows(db_path)
        check("중복 2행 제거", res["removed"] == 2, res["removed"])
        check("기관별 1행씩", len(got) == 2, got)
        thn = [r for r in got if r["source"] == "The Hacker News"]
        check("가장 최근 발행본 유지", thn and thn[0]["published_at"] == "2026-11-03", thn)
        check("정리 후 재검사 0건", db_manager.deduplicate_cve_alerts(db_path=db_path)["removed"] == 0)
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_kev_missing():
    print("\n[3] KEV 카탈로그−DB 차집합")
    entries = {
        "CVE-2026-0001": {"kev_date_added": "2026-08-31"},
        "CVE-2026-0002": {"kev_date_added": "2026-09-02"},
        "CVE-2026-0003": {"kev_date_added": "2026-10-11"},
        "CVE-2026-0004": {"kev_date_added": "2026-10-12"},  # 이미 DB 에 있음
    }
    missing = cc.kev_missing_entries(entries, ["cve-2026-0004"], "2026-09-01")
    check("기준일 이전·DB 보유분 제외", [cid for cid, _ in missing] == ["CVE-2026-0002", "CVE-2026-0003"],
          missing)
    check("등재일 순 정렬", missing[0][1]["kev_date_added"] <= missing[-1][1]["kev_date_added"], missing)


def test_apply_kev_index():
    print("\n[4] KEV 표기 적용·보존")
    index = {"entries": {"CVE-2026-0002": {
        "kev_date_added": "2026-09-02", "kev_due_date": "2026-09-23",
        "kev_required_action": "Apply mitigations", "kev_ransomware": "Known",
        "vendor": "Acme", "product": "Widget", "kev_description": "Acme Widget RCE"}}}
    records = [{"cve_id": "CVE-2026-0002", "is_kev": False},
               {"cve_id": "CVE-2026-9999", "is_kev": True, "kev_due_date": "2026-01-01"}]
    changed = cc.apply_kev_index(records, index)
    check("KEV 표기 채움", records[0]["is_kev"] is True and records[0]["kev_due_date"] == "2026-09-23",
          records[0])
    check("벤더·제품 보충", records[0]["vendor"] == "Acme" and records[0]["product"] == "Widget", records[0])
    check("카탈로그에 없는 CVE 표기 유지", records[1]["is_kev"] is True and
          records[1]["kev_due_date"] == "2026-01-01", records[1])
    check("변경 목록", changed == ["CVE-2026-0002"], changed)


def main():
    test_upsert_dedupe()
    test_cleanup_existing()
    test_kev_missing()
    test_apply_kev_index()
    print("\n%s" % ("모든 검사 통과" if not failures else "실패 %d건" % len(failures)))
    for f in failures:
        print("  -", f)
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
