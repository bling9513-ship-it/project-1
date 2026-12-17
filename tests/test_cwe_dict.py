#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MITRE CWE 공식 사전·카드 연결 회귀 테스트 (2026-12-17).

배경
  CVE 카드에는 CWE 식별자(CWE-79 등)만 있어 무슨 유형인지 알기 어려웠다. MITRE 공식 사전
  (cwec_latest.xml.zip)을 14일 캐시로 받아 ID → 영문 공식명·요약 설명을 붙이면서,
  사전 형식이 바뀌거나 내려받기가 실패해도 빌드가 멈추지 않는지 검사한다.

검증
  1) parse_catalog — XML/zip 입력에서 CWE-ID·공식명·설명 추출, 잘못된 입력은 빈 사전
  2) lookup/meta_for — 사전에 없는 CWE 는 추측하지 않고 넘어감, 실제 쓰인 ID 만 추출
  3) 캐시 — 저장·재사용(allow_fetch=False 에서 네트워크 없이 동작)
  4) 페이지 연결 — cve.html 의 CWE_META 블록과 cve_data.json 의 cwe_meta 정합성
     (커밋된 산출물이 있을 때만)

실행: python3 tests/test_cwe_dict.py
"""
import json
import os
import sys
import tempfile
import zipfile
from io import BytesIO

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import cwe_dict  # noqa: E402

failures = []


def check(name, cond, detail=""):
    if cond:
        print("  [통과] %s" % name)
    else:
        failures.append("%s%s" % (name, (" — %s" % detail) if detail else ""))
        print("  [실패] %s%s" % (name, (" — %s" % detail) if detail else ""))


SAMPLE_XML = """<?xml version="1.0" encoding="UTF-8"?>
<Weakness_Catalog Name="CWE" Version="4.19" Date="2026-12-16" xmlns="http://cwe.mitre.org/cwe-7">
  <Weaknesses>
    <Weakness ID="79" Name="Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')" Abstraction="Base">
      <Description>The product does not neutralize or incorrectly neutralizes user-controllable input
      before it is placed in output that is used as a web page.</Description>
    </Weakness>
    <Weakness ID="89" Name="Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')" Abstraction="Base">
      <Description>The product constructs all or part of an SQL command using externally-influenced input.</Description>
    </Weakness>
    <Weakness ID="1234" Name="Unknown Example" Abstraction="Variant">
      <Description>사전에 한국어 이름이 없는 항목.</Description>
    </Weakness>
  </Weaknesses>
</Weakness_Catalog>
"""


def test_parse_catalog():
    items, meta = cwe_dict.parse_catalog(SAMPLE_XML)
    check("CWE 사전 파싱 — 항목 수", len(items) == 3, len(items))
    check("CWE 사전 파싱 — 버전", meta.get("version") == "4.19", meta)
    check("CWE 사전 파싱 — 공식명", items["CWE-79"]["name"].startswith("Improper Neutralization"),
          items["CWE-79"]["name"])
    check("CWE 사전 파싱 — 설명 줄바꿈 정리",
          "\n" not in items["CWE-89"]["desc"] and "SQL command" in items["CWE-89"]["desc"],
          items["CWE-89"]["desc"])
    check("CWE 사전 파싱 — 한국어 짧은 이름", items["CWE-79"]["ko"] == "크로스 사이트 스크립팅(XSS)",
          items["CWE-79"]["ko"])
    check("CWE 사전 파싱 — 한국어 이름 없는 항목은 빈 값", items["CWE-1234"]["ko"] == "",
          items["CWE-1234"]["ko"])


def test_parse_zip_and_bad_input():
    buf = BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        zf.writestr("cwec_v4.19.xml", SAMPLE_XML)
    items, meta = cwe_dict.parse_catalog(buf.getvalue())
    check("CWE 사전 zip 입력", len(items) == 3 and meta.get("version") == "4.19", (len(items), meta))
    check("CWE 사전 잘못된 XML", cwe_dict.parse_catalog(b"<broken") == ({}, {}), "빈 사전")
    check("CWE 사전 빈 zip", cwe_dict.parse_catalog(b"PK\x03\x04broken") == ({}, {}), "빈 사전")


def test_lookup_meta():
    items, _meta = cwe_dict.parse_catalog(SAMPLE_XML)
    info = cwe_dict.lookup("cwe-89", items)
    check("CWE lookup 대소문자 무관", info and info["id"] == "CWE-89", info)
    check("CWE lookup 형식 오류", cwe_dict.lookup("XX-89", items) is None, cwe_dict.lookup("XX-89", items))
    unknown = cwe_dict.lookup("CWE-1234", items)
    check("CWE lookup 사전에 없는 항목은 이름 비움(추측 금지)",
          unknown["name"] == "Unknown Example" and unknown["ko"] == "", unknown)
    meta = cwe_dict.meta_for(["CWE-79", "CWE-79", "CWE-54321", "", "CWE-89"], items)
    check("CWE meta 실제 쓰인 ID 만", set(meta) == {"CWE-79", "CWE-89"}, list(meta))
    check("CWE meta 필드", meta["CWE-79"]["ko"] and meta["CWE-79"]["name"] and meta["CWE-79"]["desc"],
          meta["CWE-79"])


def test_cache_roundtrip():
    items, meta = cwe_dict.parse_catalog(SAMPLE_XML)
    real_cache = cwe_dict.CACHE_FILE
    real_dir = cwe_dict.CACHE_DIR
    tmpdir = tempfile.mkdtemp()
    cwe_dict.CACHE_DIR = tmpdir
    cwe_dict.CACHE_FILE = os.path.join(tmpdir, "cwe_dict.json")
    try:
        cwe_dict.save_cache(items, meta)
        loaded = cwe_dict.load(allow_fetch=False)
        check("CWE 캐시 저장·재사용", len(loaded) == 3 and loaded["CWE-79"]["ko"],
              len(loaded))
        with open(cwe_dict.CACHE_FILE, "r", encoding="utf-8") as f:
            payload = json.load(f)
        check("CWE 캐시 메타", payload.get("version") == "4.19" and payload.get("fetched_at"),
              payload.get("version"))
    finally:
        cwe_dict.CACHE_DIR = real_dir
        cwe_dict.CACHE_FILE = real_cache


def test_built_page():
    """커밋된 cve.html·cve_data.json 이 CWE 설명을 함께 싣고 있는지(빌드 산출물이 있을 때만)."""
    data_path = os.path.join(BASE_DIR, "cve_data.json")
    html_path = os.path.join(BASE_DIR, "cve.html")
    if not (os.path.exists(data_path) and os.path.exists(html_path)):
        print("  [건너뜀] cve.html·cve_data.json 없음 (수집 전 저장소)")
        return
    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    cwe_meta = data.get("cwe_meta") or {}
    used = {c for it in data.get("items") or [] for c in (it.get("cwe") or [])}
    check("cve_data.json cwe_meta 존재", bool(cwe_meta), len(cwe_meta))
    check("cve_data.json cwe_meta 가 실제 쓰인 CWE 만 담는다", set(cwe_meta) <= used,
          list(set(cwe_meta) - used)[:3])
    check("cve_data.json cwe_meta 에 이름·설명", all(v.get("name") or v.get("ko") for v in cwe_meta.values()),
          [k for k, v in cwe_meta.items() if not (v.get("name") or v.get("ko"))][:3])
    with open(html_path, "r", encoding="utf-8") as f:
        page = f.read()
    check("cve.html CWE_META 블록", "const CWE_META =" in page, "없음")
    check("cve.html 취약점 유형 박스 스크립트", "function cweBox(" in page, "없음")
    check("cve.html CWE 사전 출처 표기", "MITRE CWE" in page, "없음")


def main():
    test_parse_catalog()
    test_parse_zip_and_bad_input()
    test_lookup_meta()
    test_cache_roundtrip()
    test_built_page()
    if failures:
        print("\nFAIL — 실패 %d건" % len(failures))
        for f in failures:
            print("  -", f)
        return 1
    print("\nOK — MITRE CWE 사전·카드 연결 테스트 통과")
    return 0


if __name__ == "__main__":
    sys.exit(main())
