#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CVE 수동 확인 방법(1단계 generic) 회귀 테스트 (2026-12-17).

검증
  1) generic_manual_check — 단계 4개, 판정 기준·재확인·basis=generic, 영향 범위 인용
  2) attach_manual_checks — 기존 manual_check(AI/curated)는 덮지 않음
  3) 금지 패턴 — 익스플로잇 실행 유도 표현이 없음
실행: python3 tests/test_cve_manual_check.py
"""
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import build_cve_html as b  # noqa: E402

failures = []


def check(name, cond, detail=""):
    if cond:
        print("  [통과] %s" % name)
    else:
        failures.append(name)
        print("  [실패] %s%s" % (name, (" — " + detail) if detail else ""))


it = {"product": "Example Server", "affected_products": ["Example Server (< 2.0)"]}
mc = b.generic_manual_check(it)
check("단계 4개", len(mc["steps"]) == 4)
check("영향 범위 인용", "< 2.0" in mc["steps"][1])
check("판정 기준 존재", "미해당" in mc["verdict"] and "확인 불가" in mc["verdict"])
check("basis generic", mc["basis"] == "generic" and "벤더 공지" in mc["basis_note"])
joined = " ".join(mc["steps"]) + mc["verdict"]
check("금지 패턴 없음", not any(w in joined for w in ("페이로드", "익스플로잇을 실행", "curl ")))

items = [{"product": "A", "affected_products": []},
         {"product": "B", "manual_check": {"steps": ["수동"], "basis": "vendor"}}]
b.attach_manual_checks(items)
check("빈 항목에 generic 부착", items[0]["manual_check"]["basis"] == "generic")
check("기존 manual_check 유지", items[1]["manual_check"]["basis"] == "vendor")

if failures:
    print("실패 %d건" % len(failures))
    sys.exit(1)
print("전부 통과")
