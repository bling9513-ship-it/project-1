#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CIRCL 수집·보강 회귀 테스트 (2026-12-08).

배경
- 기존 CIRCL 목록 피드(`/api/last/{n}`)는 CSAF·생태계 권고까지 통째로 실려 59MB까지 커졌고,
  8MB 응답 상한에 걸려 12-01·12-05·12-08 수집이 실패했다.
- 상세 보강은 CVE 60건을 0.25초 간격으로 개별 조회해 익명 20회/분 제한(429)과 300초 회차
  한도에 걸렸고, 실제로는 6건만 채워져 제품명 10건·Exchange KEV CVSS 가 비었다.
- 수리: 경량 색인(light=1)으로 식별자만 받고, 상세는 /vulnerability/bulk 로 한 번에 받는다.

검증 구간
  1) fetch_circl — 경량 엔드포인트만 호출(대용량 목록 피드 호출 없음), ID 정규화·중복 제거·
     기수집 제외·건수 상한
  2) parse_circl_record — CNA affected/metrics/problemTypes/references/공개일, REJECTED 제외
  3) enrich_records — 일괄 조회 1회로 제품·CVSS·CWE 채우고, 데이터가 바뀐 폴백 문구만 재작성
  4) circl_bulk_records — 100건 단위 분할·누락/크기 초과 처리

실행: python3 tests/test_circl_feed.py
"""
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import cve_crawler as cc  # noqa: E402

failures = []


def check(name, cond, detail=""):
    if not cond:
        failures.append(f"{name}{(' — ' + str(detail)) if detail else ''}")


def record(cve_id, state="PUBLISHED", vendor="TeamViewer", product="Full Client",
           score=9.8, cwe="CWE-79", published="2026-12-07"):
    return {
        "dataType": "CVE_RECORD",
        "dataVersion": "5.0",
        "cveMetadata": {"cveId": cve_id, "state": state, "datePublished": published + "T09:00:00Z"},
        "containers": {"cna": {
            "affected": [{"vendor": vendor, "product": product,
                          "versions": [{"status": "affected", "version": "0", "lessThan": "15.84.7"}]}],
            "metrics": [{"cvssV3_1": {"version": "3.1", "baseScore": score, "baseSeverity": "CRITICAL"}}],
            "problemTypes": [{"descriptions": [{"cweId": cwe, "lang": "en", "description": "x"}]}],
            "descriptions": [{"lang": "en", "value": "A crafted request allows remote code execution."}],
            "references": [{"url": "https://vendor.example/adv"}],
        }},
    }


def test_fetch_circl_light():
    calls = []

    def fake(url, data=None, timeout=60, retries=3):
        calls.append(url)
        return [["cve-2026-100001", "cvelistv5"], ["CVE-2026-100002", "cvelistv5"],
                ["cve-2026-100002", "cvelistv5"], ["PYSEC-2025-19", "pysec"],
                ["CVE-2026-100003", "cvelistv5"], ["CVE-2026-099990", "cvelistv5"]]

    orig = cc.circl_json
    cc.circl_json = fake
    try:
        out = cc.fetch_circl(max_cve=5, exclude={"CVE-2026-100003"})
    finally:
        cc.circl_json = orig
    ids = [r["cve_id"] for r in out]
    check("fetch_circl 경량 엔드포인트 호출", len(calls) == 1 and "light=1" in calls[0]
          and "source=cvelistv5" in calls[0] and "since=" in calls[0], calls)
    check("fetch_circl 대용량 목록 피드 미호출", all("/last/" not in c for c in calls), calls)
    check("fetch_circl ID 대문자 정규화", ids == [x.upper() for x in ids], ids)
    check("fetch_circl 중복 제거", len(ids) == len(set(ids)), ids)
    check("fetch_circl 기수집 제외", "CVE-2026-100003" not in ids, ids)
    check("fetch_circl 생태계 ID 제외", not any(i.startswith("PYSEC") for i in ids), ids)
    check("fetch_circl 최신 우선", ids == ["CVE-2026-100002", "CVE-2026-100001", "CVE-2026-099990"], ids)
    check("fetch_circl 건수 상한", len(ids) == 3, ids)
    check("fetch_circl 최소 레코드", all(r["source"] == "CIRCL CVE" and r["product"] == "" for r in out))

    orig = cc.circl_json
    cc.circl_json = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("429"))
    try:
        failed = cc.fetch_circl()
    finally:
        cc.circl_json = orig
    check("fetch_circl 호출 실패 시 빈 목록", failed == [], failed)


def test_parse_record():
    d = cc.parse_circl_record(record("CVE-2026-100001"))
    check("parse CVSS", d and d.get("cvss_score") == 9.8, d)
    check("parse 심각도", d and d.get("severity") == "CRITICAL", d)
    check("parse 제품", d and d.get("vendor") == "TeamViewer" and d.get("product") == "Full Client", d)
    check("parse 영향 제품 버전", d and d.get("affected_products") == ["TeamViewer Full Client (< 15.84.7)"], d)
    check("parse CWE", d and d.get("cwe") == ["CWE-79"], d)
    check("parse 공개일", d and d.get("published_at") == "2026-12-07", d)
    check("parse 설명·참고", d and "remote code execution" in d.get("description_orig", "")
          and d.get("references"), d)
    check("parse REJECTED 제외", cc.parse_circl_record(record("CVE-2026-100009", state="REJECTED")) is None)
    check("parse 빈 레코드", cc.parse_circl_record({}) is None)
    # CVE 5.1 형태(containers 배열)
    rec = record("CVE-2026-100004")
    rec["containers"] = [rec["containers"]]
    check("parse containers 배열", (cc.parse_circl_record(rec) or {}).get("product") == "Full Client")


def test_enrich_bulk():
    bulk_calls = []

    def fake_bulk(ids, chunk=100):
        bulk_calls.append(list(ids))
        return {
            "CVE-2026-125690": record("CVE-2026-125690", vendor="TeamViewer", product="Full Client", score=10.0),
            "CVE-2026-145693": record("CVE-2026-145693", vendor="Microsoft",
                                      product="Microsoft Exchange Server Subscription Edition RTM", score=9.3),
            "CVE-2026-76146": record("CVE-2026-76146", vendor="Genians, Inc",
                                     product="Genian SSL PNS (xenics_auther)", score=8.4),
        }

    orig = cc.circl_bulk_records
    cc.circl_bulk_records = fake_bulk
    try:
        records = [
            {"cve_id": "CVE-2026-125690", "source": "NVD", "vendor": "", "product": "",
             "cvss_score": 10.0, "severity": "CRITICAL", "title_ko": "영향 제품 원격 코드 실행(RCE) 취약점",
             "summary_ko": "…", "impact_ko": "…", "remediation_ko": "…", "analyzed_by": "fallback:budget",
             "affected_products": [], "references": [], "cwe": [], "description_orig": ""},
            {"cve_id": "CVE-2026-145693", "source": "CISA KEV", "vendor": "Microsoft",
             "product": "Exchange Server", "cvss_score": None, "severity": "UNKNOWN",
             "title_ko": "Microsoft Exchange Server OWA 스크립트 실행 취약점", "summary_ko": "분석문",
             "impact_ko": "영향", "remediation_ko": "조치", "analyzed_by": "exaone",
             "is_kev": True, "kev_due_date": "2026-12-10",
             "affected_products": [], "references": [], "cwe": [], "description_orig": ""},
            {"cve_id": "CVE-2026-999999", "source": "NVD", "vendor": "", "product": "",
             "cvss_score": None, "severity": "UNKNOWN", "analyzed_by": "fallback:budget"},
            {"cve_id": "CVE-2026-76146", "source": "NVD", "vendor": "Genians, Inc",
             "product": "Genian SSL PNS allows an", "cvss_score": 8.4, "severity": "HIGH",
             "title_ko": "Genian SSL PNS allows an 명령어 주입 취약점", "summary_ko": "…", "impact_ko": "…",
             "remediation_ko": "…", "analyzed_by": "fallback:budget",
             "affected_products": [], "references": [], "cwe": [], "description_orig": ""},
        ]
        cc.enrich_records(records)
    finally:
        cc.circl_bulk_records = orig

    tv, exch = records[0], records[1]
    check("enrich 일괄 조회 1회", len(bulk_calls) == 1, bulk_calls)
    check("enrich 대상 전체 전달", sorted(bulk_calls[0]) == ["CVE-2026-125690", "CVE-2026-145693", "CVE-2026-76146", "CVE-2026-999999"],
          bulk_calls)
    check("enrich 제품 채움", tv["vendor"] == "TeamViewer" and tv["product"] == "Full Client", tv.get("product"))
    check("enrich 영향 제품·CWE", tv["affected_products"] and tv["cwe"] == ["CWE-79"], tv)
    check("enrich 폴백 제목 재작성", tv["title_ko"].startswith("TeamViewer Full Client"), tv["title_ko"])
    check("enrich 분석 경로 유지", tv["analyzed_by"] == "fallback:budget", tv["analyzed_by"])
    check("enrich KEV CVSS 채움", exch["cvss_score"] == 9.3 and exch["severity"] == "CRITICAL", exch)
    check("enrich 분석문 보존", exch["title_ko"] == "Microsoft Exchange Server OWA 스크립트 실행 취약점", exch["title_ko"])
    check("enrich 미등록 CVE 무변경", records[2].get("product") == "", records[2])
    check("enrich 필수 배열 기본값", records[2].get("affected_products") == [] and records[2].get("cwe") == [])
    check("enrich 제품명 교정 시 제목 재작성", "allows an" not in records[3]["title_ko"]
          and "Genian SSL PNS (xenics_auther)" in records[3]["title_ko"], records[3]["title_ko"])


def test_stale_cvss_text():
    rec = {"cvss_score": 8.2, "severity": "HIGH",
           "summary_ko": "Danfoss AK-SM 800A Series에 부적절한 인증 취약점이 있다. CVSS는 미평가이며 EPSS는 5.1%입니다."}
    check("미평가 문구 치환", cc.refresh_stale_cvss_text(rec) and "CVSS는 8.2점(높음)이며" in rec["summary_ko"], rec)
    rec2 = {"cvss_score": 9.0, "severity": "CRITICAL", "summary_ko": "CVSS는 미평가이고 EPSS는 1%입니다."}
    check("미평가 문구 치환(이고)", cc.refresh_stale_cvss_text(rec2) and "9점(치명적)이고" in rec2["summary_ko"], rec2)
    rec3 = {"cvss_score": None, "severity": "UNKNOWN", "summary_ko": "CVSS는 미평가입니다."}
    check("CVSS 없으면 문구 유지", not cc.refresh_stale_cvss_text(rec3) and "미평가" in rec3["summary_ko"], rec3)


def test_bulk_chunking():
    calls = []

    def fake(url, data=None, timeout=60, retries=3):
        calls.append(list(data["ids"]))
        return {"metadata": {}, "data": [
            {"id": i, "vulnerability": record(i)} if n % 2 == 0 else {"id": i, "vulnerability": None, "omitted": "size_limit"}
            for n, i in enumerate(data["ids"])
        ]}

    orig = cc.circl_json
    cc.circl_json = fake
    try:
        ids = ["CVE-2026-%06d" % n for n in range(250)]
        out = cc.circl_bulk_records(ids)
    finally:
        cc.circl_json = orig
    check("bulk 100건 단위 분할", [len(c) for c in calls] == [100, 100, 50], [len(c) for c in calls])
    check("bulk 레코드만 반환", len(out) == 125, len(out))
    check("bulk 대소문자 무관 키", "CVE-2026-000000" in out, list(out)[:2])


def main():
    test_fetch_circl_light()
    test_parse_record()
    test_enrich_bulk()
    test_stale_cvss_text()
    test_bulk_chunking()
    if failures:
        print("FAIL")
        for f in failures:
            print(" -", f)
        return 1
    print("OK — CIRCL 경량 색인·일괄 보강 테스트 통과")
    return 0


if __name__ == "__main__":
    sys.exit(main())
