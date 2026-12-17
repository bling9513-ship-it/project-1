#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""실시간 CVE 공식 스트림 회귀 테스트 (2026-12-17).

배경
  CVE 수집이 NVD·CIRCL·KEV·경보/뉴스·제품 공지에만 기대고 있어, CNA 가 먼저 등록한 CVE
  (CVEListV5 delta), EU 취약점 DB(EUVD), 오픈소스 생태계 권고(OSV)가 리포트에 늦게 들어왔다.
  사용자가 승인한 실시간 공식 스트림 3종 + NVD lastMod 보강을 붙이면서, 각 API 의 응답 형식이
  바뀌어도 파서가 조용히 0건이 되지 않도록 형식별 회귀 검사를 남긴다.

검증
  1) CVEListV5 — delta 의 new/updated 파싱, 원문(CVE 5.x) 레코드 변환, REJECTED 제외,
     3년 이전 CVE 제외, 건수 상한, 원문 조회 실패 시에도 경보 단서 유지
  2) ENISA EUVD — 별칭에서 CVE 추출, EUVD 전용 ID 제외, 날짜 형식, CVSS·벤더 해석
  3) Google OSV — 생태계 색인(최신순 CSV)에서 권고 ID 고르기(MAL- 제외·부분 응답 처리),
     상세 응답의 CVE 별칭·CWE·패키지·등급 해석, CVSS 점수는 비워 두기(CIRCL·NVD 보강)
  4) NVD lastMod — 색인 생성과 빈 칸만 채우는 보강(기존 값 보존, 'CVSS 미평가' 문구 정정)
  5) 스트림 통합 — 한 스트림이 예외를 내도 나머지가 수집된다

실행: python3 tests/test_cve_streams.py
"""
import io
import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import cve_crawler as cc  # noqa: E402

failures = []


def check(name, cond, detail=""):
    if cond:
        print("  [통과] %s" % name)
    else:
        failures.append("%s%s" % (name, (" — %s" % detail) if detail else ""))
        print("  [실패] %s%s" % (name, (" — %s" % detail) if detail else ""))


def cve_record(cve_id, state="PUBLISHED", score=8.8, cwe="CWE-79",
               vendor="Acme", product="Gateway", published="2026-12-17"):
    """cvelistV5 원문(CVE 5.x) 최소 레코드 — 실제 응답 구조를 그대로 줄인 형태."""
    return {
        "dataType": "CVE_RECORD",
        "dataVersion": "5.1",
        "cveMetadata": {"cveId": cve_id, "state": state,
                        "datePublished": published + "T01:00:00Z"},
        "containers": {"cna": {
            "affected": [{"vendor": vendor, "product": product,
                          "versions": [{"status": "affected", "version": "0", "lessThan": "2.4.1"}]}],
            "metrics": [{"cvssV3_1": {"version": "3.1", "baseScore": score, "baseSeverity": "HIGH"}}],
            "problemTypes": [{"descriptions": [{"cweId": cwe, "lang": "en", "description": "x"}]}],
            "descriptions": [{"lang": "en", "value": "A crafted request allows the attacker to run commands."}],
            "references": [{"url": "https://acme.example/advisory"}],
        }},
    }


def with_http_json(mapping, recorder=None):
    """cc.http_json 을 URL 별 가짜 응답으로 바꿔 두는 헬퍼 (원래 함수를 돌려준다)."""
    orig = cc.http_json

    def fake(url, timeout=40, retries=2, headers=None):
        if recorder is not None:
            recorder.append(url)
        if url in mapping:
            value = mapping[url]
            if isinstance(value, Exception):
                raise value
            return value
        raise AssertionError("예상하지 못한 호출: %s" % url)

    cc.http_json = fake
    return orig


# ---------------------------------------------------------------------------
# 1) MITRE CVEListV5 delta
# ---------------------------------------------------------------------------

def test_cvelistv5_delta():
    delta = {
        "fetchTime": "2026-12-17T12:45:28Z",
        "new": [
            {"cveId": "CVE-2026-200001", "cveOrgLink": "https://www.cve.org/CVERecord?id=CVE-2026-200001",
             "githubLink": "https://raw.example/CVE-2026-200001.json", "dateUpdated": "2026-12-17T12:40:00Z"},
            {"cveId": "CVE-2026-200003", "cveOrgLink": "https://www.cve.org/CVERecord?id=CVE-2026-200003",
             "githubLink": "https://raw.example/CVE-2026-200003.json", "dateUpdated": "2026-12-17T11:00:00Z"},
        ],
        "updated": [
            {"cveId": "CVE-2026-200002", "cveOrgLink": "https://www.cve.org/CVERecord?id=CVE-2026-200002",
             "githubLink": "https://raw.example/CVE-2026-200002.json", "dateUpdated": "2026-12-17T12:30:00Z"},
            {"cveId": "CVE-2019-000111", "githubLink": "https://raw.example/CVE-2019-000111.json",
             "dateUpdated": "2026-12-17T09:00:00Z"},
        ],
        "error": [],
    }
    calls = []
    orig = with_http_json({
        cc.CVE_DELTA_URL: delta,
        "https://raw.example/CVE-2026-200001.json": cve_record("CVE-2026-200001", score=9.8),
        "https://raw.example/CVE-2026-200002.json": cve_record("CVE-2026-200002", state="REJECTED"),
        "https://raw.example/CVE-2026-200003.json": IOError("boom"),
    }, calls)
    try:
        records, clues = cc.fetch_cvelistv5_delta()
    finally:
        cc.http_json = orig
    ids = [r["cve_id"] for r in records]
    check("CVEListV5 delta 좌표 수집", "CVE-2026-200001" in ids, ids)
    check("CVEListV5 3년 이전 CVE 제외", "CVE-2019-000111" not in ids, ids)
    check("CVEListV5 최근 수정 우선 정렬", ids and ids[0] == "CVE-2026-200001", ids)
    top = next(r for r in records if r["cve_id"] == "CVE-2026-200001")
    check("CVEListV5 원문 설명·CVSS·CWE", top["cvss_score"] == 9.8 and top["cwe"] == ["CWE-79"]
          and "crafted request" in top["description_orig"], top)
    check("CVEListV5 제품명", top["vendor"] == "Acme" and "Gateway" in (top["product"] or ""),
          (top["vendor"], top["product"]))
    check("CVEListV5 출처 표기", top["source"] == "CVEListV5", top["source"])
    check("CVEListV5 철회(REJECTED) 제외", "CVE-2026-200002" not in ids, ids)
    clue_ids = [c["cve_id"] for c in clues]
    check("CVEListV5 원문 실패 건도 경보 단서 유지", "CVE-2026-200003" in clue_ids, clue_ids)
    check("CVEListV5 단서 형식", all(c["source"] == "CVEListV5" and c.get("link") for c in clues), clues[:1])
    check("CVEListV5 원문 실패는 카드로 세우지 않음", "CVE-2026-200003" not in ids, ids)


def test_cvelistv5_limit():
    delta = {"new": [{"cveId": f"CVE-2026-30{i:04d}", "githubLink": "", "dateUpdated": "2026-12-17T12:00:00Z"}
                     for i in range(5)]}
    calls = []
    mapping = {cc.CVE_DELTA_URL: delta}
    for i in (0, 1):  # githubLink 가 비어 있으면 저장소 경로 규칙으로 만든 주소를 쓴다
        cve_id = "CVE-2026-30%04d" % i
        mapping[cc._cvelist_link(cve_id)] = cve_record(cve_id)
    orig = with_http_json(mapping, calls)
    try:
        records, _clues = cc.fetch_cvelistv5_delta(limit=2)
    finally:
        cc.http_json = orig
    check("CVEListV5 건수 상한", len(records) == 2, len(records))
    check("CVEListV5 githubLink 없으면 저장소 경로 규칙으로 조회",
          calls[-1] in (cc._cvelist_link("CVE-2026-300000"), cc._cvelist_link("CVE-2026-300001")),
          calls[-1])


def test_cvelist_link():
    check("CVEListV5 원문 경로 규칙",
          cc._cvelist_link("CVE-2026-154856") ==
          "https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/154xxx/CVE-2026-154856.json",
          cc._cvelist_link("CVE-2026-154856"))
    check("CVEListV5 잘못된 ID", cc._cvelist_link("GHSA-xxxx") == "", cc._cvelist_link("GHSA-xxxx"))


# ---------------------------------------------------------------------------
# 2) ENISA EUVD
# ---------------------------------------------------------------------------

def test_euvd_date():
    check("EUVD 날짜 파싱", cc._euvd_date("Dec 17, 2026, 10:23:15 AM") == "2026-12-17",
          cc._euvd_date("Dec 17, 2026, 10:23:15 AM"))
    check("EUVD 날짜 파싱(한 자리 날짜)", cc._euvd_date("Jan 5, 2027, 5:00:01 PM") == "2027-01-05",
          cc._euvd_date("Jan 5, 2027, 5:00:01 PM"))
    check("EUVD 날짜 빈 값", cc._euvd_date("") == "", cc._euvd_date(""))
    check("EUVD 날짜 형식 오류", cc._euvd_date("어제") == "", cc._euvd_date("어제"))


def test_euvd_item():
    item = {
        "id": "EUVD-2026-159592",
        "description": "Vulnerability due to incorrect validation when converting HTTP header names.",
        "datePublished": "Dec 17, 2026, 10:23:15 AM",
        "baseScore": 6.3,
        "baseScoreVersion": "4.0",
        "references": "https://www.incibe.es/en/notice\nhttps://example.org/x\n",
        "aliases": "GHSA-aaaa-bbbb-cccc\nCVE-2026-10730\n",
        "assigner": "INCIBE",
        "enisaIdVendor": [{"id": "x", "vendor": {"name": "lighttpd"}}],
        "enisaIdProduct": None,
    }
    rec = cc.parse_euvd_item(item)
    check("EUVD 별칭에서 CVE 추출", rec and rec["cve_id"] == "CVE-2026-10730", rec and rec["cve_id"])
    check("EUVD CVSS·심각도", rec["cvss_score"] == 6.3 and rec["severity"] == "MEDIUM",
          (rec["cvss_score"], rec["severity"]))
    check("EUVD 공개일", rec["published_at"] == "2026-12-17", rec["published_at"])
    check("EUVD 벤더", rec["vendor"] == "lighttpd", rec["vendor"])
    check("EUVD 참고 링크(줄바꿈 분리)", len(rec["references"]) == 2, rec["references"])
    check("EUVD 출처 표기", rec["source"] == "ENISA EUVD", rec["source"])

    only_euvd = dict(item, aliases="EUVD-only\n", baseScore=None)
    check("EUVD 전용 ID 는 제외", cc.parse_euvd_item(only_euvd) is None, cc.parse_euvd_item(only_euvd))
    check("EUVD 점수 없으면 미평가",
          cc.parse_euvd_item(dict(item, baseScore=None))["severity"] == "UNKNOWN", "UNKNOWN")


def test_euvd_fetch_isolation():
    orig = with_http_json({cc.EUVD_LAST_URL: RuntimeError("down")})
    try:
        records, clues = cc.fetch_euvd()
    finally:
        cc.http_json = orig
    check("EUVD 실패는 빈 목록", records == [] and clues == [], (records, clues))


# ---------------------------------------------------------------------------
# 3) Google OSV
# ---------------------------------------------------------------------------

class _FakeResp:
    def __init__(self, body):
        self.body = body

    def read(self, n=None):
        return self.body if n is None else self.body[:n]

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def test_osv_recent_ids():
    csv = ("2026-12-17T12:00:02Z,MAL-2026-21959\n"
           "2026-12-17T11:00:00Z,GHSA-aaaa-bbbb-cccc\n"
           "2026-12-17T10:00:00Z,MAL-2026-10000\n"
           "2026-12-17T09:00:00Z,GO-2026-7097\n"
           "2026-12-17T08:00:00Z,DEBIAN-CVE-2026-154198\n"
           "2026-12-17T07:00:00Z,GHSA-dddd-eeee-ffff\n").encode("utf-8")
    orig = cc.urllib.request.urlopen
    cc.urllib.request.urlopen = lambda req, timeout=45: _FakeResp(csv)
    try:
        rows = cc._osv_recent_ids("PyPI", keep=3)
    finally:
        cc.urllib.request.urlopen = orig
    ids = [vid for _stamp, vid in rows]
    check("OSV 악성 패키지(MAL-) 제외", all(not i.startswith("MAL-") for i in ids), ids)
    check("OSV 최신순 유지", ids[:2] == ["GHSA-aaaa-bbbb-cccc", "GO-2026-7097"], ids)
    check("OSV 건수 상한", len(rows) == 3, rows)


def test_osv_vuln():
    doc = {
        "id": "GHSA-aaaa-bbbb-cccc",
        "summary": "Vaadin build plugin leaks environment variables",
        "details": "A failed frontend build prints all environment variables.",
        "aliases": ["CVE-2026-7860"],
        "published": "2026-05-19T12:31:42Z",
        "modified": "2026-12-17T00:45:28Z",
        "database_specific": {"severity": "MODERATE", "cwe_ids": ["CWE-209"]},
        "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:L/AC:H/AT:P"}],
        "affected": [{"package": {"name": "com.vaadin:flow-plugin-base", "ecosystem": "Maven"}},
                     {"package": {"name": "com.vaadin:flow-gradle-plugin", "ecosystem": "Maven"}}],
        "references": [{"url": "https://nvd.nist.gov/vuln/detail/CVE-2026-7860"}],
    }
    rec = cc.parse_osv_vuln(doc)
    check("OSV CVE 별칭", rec and rec["cve_id"] == "CVE-2026-7860", rec and rec["cve_id"])
    check("OSV 심각도 매핑(MODERATE→MEDIUM)", rec["severity"] == "MEDIUM", rec["severity"])
    check("OSV CVSS 점수는 비워 둔다(보강 단계에서 채움)", rec["cvss_score"] is None, rec["cvss_score"])
    check("OSV CWE", rec["cwe"] == ["CWE-209"], rec["cwe"])
    check("OSV 패키지(제품·생태계)", rec["product"] == "com.vaadin:flow-plugin-base"
          and rec["vendor"] == "Maven", (rec["product"], rec["vendor"]))
    check("OSV 영향 패키지 목록", rec["affected_products"][0] == "Maven com.vaadin:flow-plugin-base",
          rec["affected_products"])
    check("OSV 공개일", rec["published_at"] == "2026-05-19", rec["published_at"])
    check("OSV 별칭 없으면 제외", cc.parse_osv_vuln(dict(doc, aliases=["GHSA-only"])) is None, "None")

    affected_cwe = dict(doc, database_specific=None,
                        affected=[{"package": {"name": "x", "ecosystem": "PyPI"},
                                   "database_specific": {"cwe_ids": ["CWE-79"]}}])
    check("OSV affected 쪽 CWE 폴백", cc.parse_osv_vuln(affected_cwe)["cwe"] == ["CWE-79"],
          cc.parse_osv_vuln(affected_cwe)["cwe"])


# ---------------------------------------------------------------------------
# 4) NVD lastMod 보강
# ---------------------------------------------------------------------------

def test_nvd_mod_enrichment():
    index = {"CVE-2026-400001": {"cve_id": "CVE-2026-400001", "cvss_score": 7.5, "severity": "HIGH",
                                 "cwe": ["CWE-89"], "vendor": "Nvd", "product": "Nvd Product",
                                 "affected_products": ["Nvd Product (1.0)"]}}
    records = [
        {"cve_id": "CVE-2026-400001", "cvss_score": None, "severity": "UNKNOWN", "cwe": [],
         "vendor": "", "product": "", "affected_products": [],
         "title_ko": "CVE-2026-400001", "summary_ko": "CVSS는 미평가이며 영향 범위를 확인해야 합니다."},
        {"cve_id": "CVE-2026-400002", "cvss_score": None, "severity": "UNKNOWN", "cwe": [],
         "vendor": "", "product": "", "affected_products": []},
    ]
    filled = cc.apply_nvd_mod_enrichment(records, index)
    first = records[0]
    check("NVD 보강 — 빈 CVSS·CWE·제품 채움",
          first["cvss_score"] == 7.5 and first["cwe"] == ["CWE-89"] and first["product"] == "Nvd Product",
          first)
    check("NVD 보강 — 색인에 없는 CVE 는 그대로", records[1]["cvss_score"] is None, records[1])
    check("NVD 보강 — 'CVSS 미평가' 문구 정정", "미평가" not in first["summary_ko"], first["summary_ko"])
    check("NVD 보강 — 건수 보고", len(filled) == 1, filled)

    keep = {"cve_id": "CVE-2026-400003", "cvss_score": 9.9, "severity": "CRITICAL",
            "cwe": ["CWE-79"], "vendor": "Cna", "product": "Cna Product",
            "affected_products": ["Cna Product"]}
    cc.apply_nvd_mod_enrichment([keep], {"CVE-2026-400003": {
        "cve_id": "CVE-2026-400003", "cvss_score": 5.0, "severity": "MEDIUM",
        "cwe": ["CWE-89"], "vendor": "Nvd", "product": "Nvd Product",
        "affected_products": ["Nvd Product"]}})
    check("NVD 보강 — 기존 값은 덮지 않음",
          keep["cvss_score"] == 9.9 and keep["cwe"] == ["CWE-79"] and keep["product"] == "Cna Product",
          keep)


def test_nvd_mod_fetch():
    payload = {"vulnerabilities": [
        {"cve": {"id": "CVE-2026-500001", "published": "2026-12-16T00:00:00.000",
                 "metrics": {"cvssMetricV31": [{"cvssData": {"baseScore": 9.1, "baseSeverity": "CRITICAL"}}]},
                 "weaknesses": [{"description": [{"lang": "en", "value": "CWE-787"}]}],
                 "descriptions": [{"lang": "en", "value": "Out of bounds write in Acme Agent 1.2."}],
                 "configurations": [{"nodes": [{"cpeMatch": [
                     {"vulnerable": True, "criteria": "cpe:2.3:a:acme:agent:1.2:*:*:*:*:*:*:*"}]}]}]}},
    ]}
    orig = cc.http_json

    def fake(url, timeout=40, retries=2, headers=None):
        if "lastModStartDate=" in url:
            return payload
        raise AssertionError("예상하지 못한 호출: %s" % url)

    cc.http_json = fake
    try:
        index = cc.fetch_nvd_modified(days=1, limit=1)
    finally:
        cc.http_json = orig
    check("NVD 수정분 색인 생성", "CVE-2026-500001" in index, list(index))
    check("NVD 수정분 색인 내용", index["CVE-2026-500001"]["cvss_score"] == 9.1
          and index["CVE-2026-500001"]["cwe"] == ["CWE-787"], index.get("CVE-2026-500001"))


# ---------------------------------------------------------------------------
# 5) 스트림 통합
# ---------------------------------------------------------------------------

def test_stream_aggregation():
    orig_cve = cc.fetch_cvelistv5_delta
    orig_euvd = cc.fetch_euvd
    orig_osv = cc.fetch_osv
    cc.fetch_cvelistv5_delta = lambda *a, **k: ([{"cve_id": "CVE-2026-600001", "source": "CVEListV5"}],
                                               [{"cve_id": "CVE-2026-600001", "source": "CVEListV5"}])
    cc.fetch_euvd = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("euvd down"))
    cc.fetch_osv = lambda *a, **k: ([{"cve_id": "CVE-2026-600002", "source": "Google OSV"}], [])
    try:
        records, clues, stats = cc.collect_realtime_streams()
    finally:
        cc.fetch_cvelistv5_delta, cc.fetch_euvd, cc.fetch_osv = orig_cve, orig_euvd, orig_osv
    check("스트림 — 한 출처 실패 격리", len(records) == 2 and len(clues) == 1, (records, clues))
    check("스트림 — 출처별 통계", stats.get("ENISA EUVD") == 0 and stats.get("CVEListV5") == 1, stats)


def test_year_guard():
    check("스트림 3년 기준(올해)", cc._stream_year_ok("CVE-%d-0001" % cc.now_kst().year), "올해")
    check("스트림 3년 기준(5년 전 제외)",
          not cc._stream_year_ok("CVE-%d-0001" % (cc.now_kst().year - 5)), "제외")


def main():
    test_cvelistv5_delta()
    test_cvelistv5_limit()
    test_cvelist_link()
    test_euvd_date()
    test_euvd_item()
    test_euvd_fetch_isolation()
    test_osv_recent_ids()
    test_osv_vuln()
    test_nvd_mod_enrichment()
    test_nvd_mod_fetch()
    test_stream_aggregation()
    test_year_guard()
    if failures:
        print("\nFAIL — 실패 %d건" % len(failures))
        for f in failures:
            print("  -", f)
        return 1
    print("\nOK — 실시간 CVE 공식 스트림(CVEListV5·EUVD·OSV·NVD lastMod) 테스트 통과")
    return 0


if __name__ == "__main__":
    sys.exit(main())
