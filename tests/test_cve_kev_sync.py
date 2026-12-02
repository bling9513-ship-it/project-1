#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CISA KEV 표기(is_kev·조치기한) 유실 회귀 테스트.

배경 (2026-12-02)
- CISA KEV 카탈로그에는 CVE-2026-40217(BerriAI LiteLLM, 기한 2026-12-02)이 등재돼 있는데
  사이트 cve_data.json·archive.db 에는 is_kev=0, kev_due_date="" 로 실려 있었다.
- 원인: cve_crawler.fetch_kev() 가 '최근 추가 25건'만 레코드로 세우고, 그 25건 밖으로 밀려난
  KEV 항목은 NVD·CIRCL·경보 경로로 다시 수집될 때 is_kev=False 로 들어왔다. --finish 의
  upsert 가 그 False/빈 값을 그대로 덮어써 KEV 표기와 조치기한이 사라졌다.

검증 구간
  1) apply_kev_index — 카탈로그에 있는 CVE 는 최근 25건 창과 무관하게 is_kev=1·기한 동기화
  2) apply_kev_index — 카탈로그에 없는 CVE 의 기존 KEV 표기는 지우지 않는다
  3) merge_records   — 뒤 그룹(NVD·경보)이 KEV 값을 0/빈 값으로 덮어쓰지 않는다
  4) upsert_cve_reports — 이미 KEV 인 행은 is_kev=0 레코드로 다시 들어와도 표기가 유지된다
                          (카탈로그 최신 값이 is_kev=1 로 오면 기한은 갱신된다)
  5) fetch_kev       — 신규 카드 25건은 모두 is_kev=1 이고 카탈로그 메타를 그대로 쓴다

실행: python3 tests/test_cve_kev_sync.py
"""
import os
import sys
import tempfile

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import cve_crawler as cc  # noqa: E402
from db_manager import init_db, upsert_cve_reports, get_connection  # noqa: E402

failures = []


def check(name, cond, detail=""):
    if not cond:
        failures.append(f"{name}{(' — ' + str(detail)) if detail else ''}")


def fake_index():
    """최근 25건 창 밖으로 밀려난 KEV(40217)와 최신 KEV(61500), 비-KEV(2026-99999)를 섞은 색인."""
    return {
        "catalog_version": "test",
        "fetched_at": "2026-12-02 09:00:00 KST",
        "entries": {
            "CVE-2026-40217": {
                "kev_date_added": "2026-11-18",
                "kev_due_date": "2026-12-02",
                "kev_required_action": "Apply mitigations per vendor instructions.",
                "kev_ransomware": "Unknown",
                "vendor": "BerriAI",
                "product": "LiteLLM",
                "kev_description": "BerriAI LiteLLM allows remote code execution.",
            },
            "CVE-2026-61500": {
                "kev_date_added": "2026-11-30",
                "kev_due_date": "2026-12-03",
                "kev_required_action": "Apply mitigations per vendor instructions.",
                "kev_ransomware": "Known",
                "vendor": "Rejetto",
                "product": "HTTP File Server (HFS)",
                "kev_description": "Rejetto HFS allows remote code execution.",
            },
        },
    }


def test_apply_kev_index():
    index = fake_index()
    records = [
        # NVD 가 다시 가져온 KEV 항목 (예전에는 이 False 가 DB 를 덮어써 유실)
        {"cve_id": "CVE-2026-40217", "is_kev": False, "kev_due_date": "", "vendor": "", "product": ""},
        # 이미 KEV 인데 기한이 비어 있던 항목
        {"cve_id": "CVE-2026-61500", "is_kev": True, "kev_due_date": ""},
        # 카탈로그에 없는 비-KEV 항목
        {"cve_id": "CVE-2026-99999", "is_kev": False, "kev_due_date": ""},
        # 카탈로그에 없지만 예전 KEV 표기를 들고 있는 항목(카탈로그 일시 장애 대비)
        {"cve_id": "CVE-2020-0001", "is_kev": True, "kev_due_date": "2020-01-01"},
    ]
    changed = cc.apply_kev_index(records, index)
    by_id = {r["cve_id"]: r for r in records}

    a = by_id["CVE-2026-40217"]
    check("40217 KEV 복구", a["is_kev"] is True, a.get("is_kev"))
    check("40217 기한 동기화", a["kev_due_date"] == "2026-12-02", a.get("kev_due_date"))
    check("40217 등재일", a["kev_date_added"] == "2026-11-18", a.get("kev_date_added"))
    check("40217 제품 보강", a["vendor"] == "BerriAI" and a["product"] == "LiteLLM", a)
    check("40217 설명 보강", "LiteLLM" in a.get("description_orig", ""), a.get("description_orig"))

    b = by_id["CVE-2026-61500"]
    check("61500 기한 보강", b["kev_due_date"] == "2026-12-03", b.get("kev_due_date"))
    check("61500 랜섬웨어 표기", b["kev_ransomware"] == "Known", b.get("kev_ransomware"))

    c = by_id["CVE-2026-99999"]
    check("비-KEV 는 그대로", c["is_kev"] is False and c["kev_due_date"] == "", c)

    d = by_id["CVE-2020-0001"]
    check("카탈로그에 없다고 기존 KEV 삭제 금지", d["is_kev"] is True, d)
    check("카탈로그에 없다고 기존 기한 삭제 금지", d["kev_due_date"] == "2020-01-01", d.get("kev_due_date"))

    check("변경 목록은 실제 바뀐 것만", sorted(changed) == ["CVE-2026-40217", "CVE-2026-61500"], changed)

    # 기한이 카탈로그에서 바뀌면 따라간다
    index2 = fake_index()
    index2["entries"]["CVE-2026-61500"]["kev_due_date"] = "2026-12-10"
    cc.apply_kev_index([b], index2)
    check("기한 개정 반영", b["kev_due_date"] == "2026-12-10", b.get("kev_due_date"))


def test_merge_records():
    kev = [{"cve_id": "CVE-2026-40217", "is_kev": True, "kev_date_added": "2026-11-18",
            "kev_due_date": "2026-12-02", "source": "CISA KEV"}]
    nvd = [{"cve_id": "CVE-2026-40217", "is_kev": False, "kev_due_date": "",
            "cvss_score": 9.8, "source": "NVD"}]
    merged = cc.merge_records(kev, nvd)[0]
    check("merge: KEV 표기 유지", merged["is_kev"] is True, merged)
    check("merge: 기한 유지", merged["kev_due_date"] == "2026-12-02", merged.get("kev_due_date"))
    check("merge: CVSS 보강", merged.get("cvss_score") == 9.8, merged.get("cvss_score"))


def test_upsert_kev_sticky():
    tmpdir = tempfile.mkdtemp(prefix="cve_kev_test_")
    db_path = os.path.join(tmpdir, "test_archive.db")
    init_db(db_path)
    base = {
        "cve_id": "CVE-2026-40217",
        "title_ko": "BerriAI LiteLLM 원격 코드 실행 취약점",
        "summary_ko": "요약",
        "impact_ko": "영향",
        "remediation_ko": "조치",
        "severity": "CRITICAL",
        "is_kev": True,
        "kev_date_added": "2026-11-18",
        "kev_due_date": "2026-12-02",
        "kev_required_action": "Apply mitigations per vendor instructions.",
        "kev_ransomware": "Unknown",
        "analyzed_by": "exaone",
        "updated_at": "2026-12-01 08:00:00 KST",
    }
    upsert_cve_reports([dict(base)], db_path=db_path)

    # 다음 날 NVD 경로로 다시 수집된 KEV 항목 (표기 없음) — 예전에는 이 값이 덮어써 유실
    plain = dict(base, is_kev=False, kev_date_added="", kev_due_date="",
                 kev_required_action="", kev_ransomware="", analyzed_by="fallback:pending",
                 title_ko="", summary_ko="", updated_at="2026-12-02 08:00:00 KST")
    upsert_cve_reports([plain], db_path=db_path)

    conn = get_connection(db_path)
    row = conn.execute("SELECT is_kev, kev_date_added, kev_due_date, kev_required_action, "
                       "title_ko FROM cve_reports WHERE cve_id='CVE-2026-40217'").fetchone()
    check("upsert: is_kev 유지", row["is_kev"] == 1, row["is_kev"])
    check("upsert: 등재일 유지", row["kev_date_added"] == "2026-11-18", row["kev_date_added"])
    check("upsert: 기한 유지", row["kev_due_date"] == "2026-12-02", row["kev_due_date"])
    check("upsert: 조치 권고 유지", "vendor instructions" in row["kev_required_action"],
          row["kev_required_action"])
    check("upsert: 한국어 분석 유지", row["title_ko"].startswith("BerriAI"), row["title_ko"])

    # 카탈로그 값이 개정되어 is_kev=1 로 들어오면 기한은 갱신된다
    updated = dict(base, kev_due_date="2026-12-09", updated_at="2026-12-03 08:00:00 KST")
    upsert_cve_reports([updated], db_path=db_path)
    row = conn.execute("SELECT kev_due_date FROM cve_reports WHERE cve_id='CVE-2026-40217'").fetchone()
    check("upsert: 개정 기한 반영", row["kev_due_date"] == "2026-12-09", row["kev_due_date"])
    conn.close()


def test_fetch_kev_cards():
    index = {"entries": {}}
    for i in range(30):
        cid = "CVE-2026-%05d" % (10000 + i)
        index["entries"][cid] = {
            "kev_date_added": "2026-11-%02d" % (1 + i % 28),
            "kev_due_date": "2026-12-%02d" % (1 + i % 28),
            "kev_required_action": "Apply mitigations per vendor instructions.",
            "kev_ransomware": "Unknown",
            "vendor": "Vendor%d" % i,
            "product": "Product%d" % i,
            "kev_description": "description %d" % i,
        }
    cards = cc.fetch_kev(index=index)
    check("fetch_kev: 최근 25건", len(cards) == 25, len(cards))
    check("fetch_kev: 모두 KEV", all(c["is_kev"] for c in cards))
    check("fetch_kev: 기한 포함", all(c["kev_due_date"] for c in cards))
    added = [c["kev_date_added"] for c in cards]
    check("fetch_kev: 최신 등재 순", added == sorted(added, reverse=True), added[:5])


if __name__ == "__main__":
    test_apply_kev_index()
    test_merge_records()
    test_upsert_kev_sticky()
    test_fetch_kev_cards()
    if failures:
        print("실패 %d건" % len(failures))
        for item in failures:
            print("  ✗", item)
        sys.exit(1)
    print("통과: KEV 표기 유실 방지 4구간 (색인 대조 · 병합 · upsert 고정 · 신규 카드)")
