#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EXAONE 호출·토큰 절감 동작 테스트.

- 캐시가 맞으면 EXAONE 을 부르지 않는다(호출 0).
- 본문·프롬프트가 상한 길이로 잘린다(입력 토큰 다이어트).
- 여러 건을 묶어 한 번에 부르고, 예전과 같은 건수를 더 적은 호출로 처리한다.
- 429·예산 소진 시 재시도로 시간을 쓰지 않고 정형 폴백으로 마감한다.
- 설명이 같고 CVSS 만 나중에 채워진 CVE 는 다시 분석하지 않는다.

실행: python3 tests/test_ai_cost.py  (네트워크 호출 없음 — 가짜 caller 사용)
"""
import json
import os
import re
import sys
import urllib.error

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
sys.path.insert(0, os.path.join(BASE_DIR, "tests"))

_TMP_DIR = os.path.join(BASE_DIR, "tests")
_LEDGER = os.path.join(_TMP_DIR, ".ai_cost_test_%d.json" % os.getpid())
os.environ["AI_USAGE_PATH"] = _LEDGER
os.environ.pop("AI_DAILY_CALL_LIMIT", None)
os.environ.pop("AI_BREAKER_AFTER", None)

import ai_usage  # noqa: E402
import ai_news_crawler as an  # noqa: E402
import cve_crawler as cc  # noqa: E402
import market_crawler as mc  # noqa: E402
import wargame_generator as wg  # noqa: E402

PASS = 0
FAIL = 0


def check(name, cond, detail=""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"  ok   {name}")
    else:
        FAIL += 1
        print(f"  FAIL {name}  {detail}")


def _tmp(name):
    path = os.path.join(_TMP_DIR, ".%s_%d" % (name, os.getpid()))
    return path


def cve_record(cve_id="CVE-2026-111111", desc=None, cvss=8.1, kev=False):
    return {
        "cve_id": cve_id,
        "description_orig": desc or ("OpenSSL memory corruption allows remote attackers to execute code. " * 40),
        "cvss_score": cvss,
        "severity": "HIGH",
        "is_kev": kev,
        "kev_required_action": "Apply updates per vendor instructions." if kev else "",
        "affected_products": ["OpenSSL 3.0.x"],
        "vendor": "OpenSSL",
        "product": "OpenSSL",
        "epss_score": 0.12,
        "cwe": ["CWE-787"],
    }


def test_cve():
    print("[cve] 프롬프트·캐시·폴백")
    ai_usage.reset()
    rec = cve_record()
    prompt = cc.build_ai_prompt([rec])
    desc_len = len(rec["description_orig"])
    check("설명 원문이 650자 넘음", desc_len > 900, desc_len)
    check("프롬프트 설명이 650자로 절단", cc.AI_DESC_CHARS == 650 and len(prompt) < 1800,
          (cc.AI_DESC_CHARS, len(prompt)))
    check("프롬프트에 CVE ID 유지", "CVE-2026-111111" in prompt)
    check("지시문이 이전보다 짧음(2,000자 이내)", len(prompt) < 2000, len(prompt))

    # 캐시 적중 — 호출 0
    real_cache_file = cc.CACHE_FILE
    cc.CACHE_FILE = _tmp("cve_cache")
    try:
        cache = {"analysis": {}, "poc": {}}
        calls = []

        def fake_ok(prompt, key, max_tokens=0, timeout=0):
            calls.append(len(prompt))
            ids = re.findall(r"CVE-\d{4}-\d{4,7}", prompt)
            return json.dumps([{"cve_id": cid, "title_ko": "테스트 취약점",
                                "summary_ko": "요약", "impact_ko": "영향", "remediation_ko": "① 조치"} for cid in ids])

        records = [cve_record()]
        cc.analyze_records(records, cache, caller=fake_ok)
        check("신규 1건 → 호출 1회", len(calls) == 1, calls)
        check("분석 결과 반영", records[0].get("title_ko") == "테스트 취약점")
        check("캐시에 desc_hash 저장", bool(cache["analysis"]["CVE-2026-111111"].get("desc_hash")))

        calls.clear()
        again = [cve_record()]
        cc.analyze_records(again, cache, caller=fake_ok)
        check("같은 본문 재수집 → 호출 0", len(calls) == 0, calls)
        check("캐시 문장 재사용", again[0].get("analyzed_by") == "exaone")

        # CVSS 만 나중에 채워진 경우(설명 동일) → 재분석 안 함
        calls.clear()
        cvss_changed = [cve_record(cvss=9.8)]
        cc.analyze_records(cvss_changed, cache, caller=fake_ok)
        check("CVSS 만 바뀌면 호출 0", len(calls) == 0, calls)

        # 설명이 바뀌면 재분석
        calls.clear()
        desc_changed = [cve_record(desc="Different description of the bug. " * 20)]
        cc.analyze_records(desc_changed, cache, caller=fake_ok)
        check("설명이 바뀌면 다시 분석", len(calls) == 1, calls)

        # 429 → 폴백, 남은 배치는 호출하지 않는다
        def fake_429(prompt, key, max_tokens=0, timeout=0):
            raise urllib.error.HTTPError("https://api.exaone.ai", 429, "Too Many Requests", None, None)

        os.environ["AI_BREAKER_AFTER"] = "1"
        os.environ["AI_BREAKER_SECONDS"] = "300"
        calls.clear()

        def counting_429(prompt, key, max_tokens=0, timeout=0):
            calls.append(1)
            raise urllib.error.HTTPError("https://api.exaone.ai", 429, "Too Many Requests", None, None)

        busy = [cve_record("CVE-2026-2%05d" % i, desc="unique desc %d " % i * 30) for i in range(12)]
        cc.analyze_records(busy, {"analysis": {}, "poc": {}}, caller=counting_429)
        check("429 뒤 서킷으로 남은 배치 중단", len(calls) == 1, len(calls))
        check("중단된 항목은 한국어 폴백", all(str(r.get("analyzed_by", "")).startswith("fallback") for r in busy))
        os.environ.pop("AI_BREAKER_AFTER", None)
        os.environ.pop("AI_BREAKER_SECONDS", None)

        # 예산 소진 → 호출 0, 폴백
        ai_usage.reset()
        os.environ["AI_DAILY_CALL_LIMIT"] = "0"
        calls.clear()
        budgeted = [cve_record("CVE-2026-3%05d" % i, desc="budget desc %d " % i * 30) for i in range(4)]
        cc.analyze_records(budgeted, {"analysis": {}, "poc": {}}, caller=counting_429)
        check("예산 소진 시 호출 0", len(calls) == 0, calls)
        check("예산 소진 시 폴백 표기", all(str(r.get("analyzed_by", "")).startswith("fallback") for r in budgeted))
        os.environ.pop("AI_DAILY_CALL_LIMIT", None)
        ai_usage.reset()
    finally:
        cc.CACHE_FILE = real_cache_file
        for path in (_tmp("cve_cache"), _tmp("cve_cache") + ".tmp"):
            try:
                os.remove(path)
            except OSError:
                pass


def _ai_item(i, summary=None):
    return {
        "item_key": "key-%d" % i,
        "source": "arXiv",
        "title_orig": "Paper %d on LLM agents" % i,
        "published_at": "2026-11-30",
        "score": 0,
        "source_hint": "cs.AI",
        "track": None,
        "summary_orig": summary if summary is not None else ("Abstract sentence about the method and results. " * 30),
    }


def test_ai_news():
    print("[ai_news] 묶음 호출·입력 다이어트·캐시")
    ai_usage.reset()
    real_cache = an.CACHE_FILE
    an.CACHE_FILE = _tmp("ai_news_cache")
    try:
        prompt = an.build_prompt([_ai_item(1, "가" * 3000)])
        check("원문 요약 500자로 절단",
              an.SRC_SUMMARY_CHARS == 500 and "가" * 500 in prompt and "가" * 501 not in prompt,
              prompt.count("가"))
        check("지시문이 이전보다 짧음(2,400자 이내)",
              len(an.build_prompt([_ai_item(1, "짧은 요약")])) < 2400,
              len(an.build_prompt([_ai_item(1, "짧은 요약")])))

        calls = []

        def fake(prompt, key, max_tokens=0, timeout=0):
            calls.append({"len": len(prompt), "max_tokens": max_tokens})
            ids = [line.split("]")[0].strip("[") for line in prompt.splitlines() if line.startswith("[") and "]" in line]
            return json.dumps([{"id": int(x), "title_ko": "한국어 제목 %s" % x, "category": "LLM·에이전트",
                                "summary": "요약 문장입니다.", "tech_insight": "포인트 문장입니다.",
                                "tags": ["#에이전트"], "is_featured": False} for x in ids if x.isdigit()])

        items = [_ai_item(i) for i in range(5)]
        an.analyze_items(items, caller=fake)
        check("5건을 1회 호출로 처리(batch 6)", len(calls) == 1, len(calls))
        check("모두 분석 반영", all(it.get("analyzed_by") == "exaone" for it in items),
              [it.get("analyzed_by") for it in items])
        check("출력 상한이 건수에 맞게 조정", 0 < calls[0]["max_tokens"] <= 8192, calls[0]["max_tokens"])

        # 캐시 적중 → 호출 없음
        calls.clear()
        items2 = [_ai_item(i) for i in range(5)]
        an.analyze_items(items2, caller=fake)
        check("같은 항목 재실행 → 호출 0", len(calls) == 0, len(calls))
        check("캐시 문장 재사용", all(it.get("analyzed_by") == "cache" for it in items2))

        # 11건 → 2회 호출(6+5)
        calls.clear()
        fresh = [_ai_item(100 + i) for i in range(11)]
        an.analyze_items(fresh, caller=fake)
        check("11건 → 2회 호출", len(calls) == 2, len(calls))
    finally:
        an.CACHE_FILE = real_cache
        for path in (_tmp("ai_news_cache"), _tmp("ai_news_cache") + ".tmp"):
            try:
                os.remove(path)
            except OSError:
                pass


def test_market():
    print("[market] 묶음 호출")
    ai_usage.reset()
    real_cache = mc.CACHE_FILE
    mc.CACHE_FILE = _tmp("market_cache")
    try:
        calls = []

        def fake(prompt, key, max_tokens=0, timeout=0):
            calls.append(len(prompt))
            ids = [line.split("]")[0].strip("[") for line in prompt.splitlines() if line.startswith("[")]
            return (json.dumps([{"id": int(x), "title_ko": "제목 %s" % x, "why": "뚜렷한 원인 미확인",
                                 "confidence": "미확인", "sectors": ["매크로"]} for x in ids if x.isdigit()]), "stop")

        items = [{"id": "n%d" % i, "title": "Market headline %d" % i, "source": "CNBC",
                  "published_kst": "2026-11-30 08:00"} for i in range(12)]
        stats = mc.analyze_news(items, "test-key", {}, max_calls=mc.AI_MAX_CALLS, caller=fake)
        check("12건 → 2회 호출(batch 6)", len(calls) == 2, len(calls))
        check("AI_BATCH 기본 6", mc.AI_BATCH == 6, mc.AI_BATCH)
        check("12건 모두 반영", stats["analyzed"] == 12, stats)
    finally:
        mc.CACHE_FILE = real_cache
        for path in (_tmp("market_cache"), _tmp("market_cache") + ".tmp"):
            try:
                os.remove(path)
            except OSError:
                pass


def test_wargame():
    print("[wargame] 소재·프롬프트 다이어트")
    ai_usage.reset()
    sources = [{"ref": "CVE-%d" % i, "kind": "cve", "text": "x" * 400} for i in range(wg.SOURCE_CVE_LIMIT)]
    prompt = wg.build_prompt(sources, 1, ["제목%d" % i for i in range(60)])
    check("소재 CVE 8건 기본", wg.SOURCE_CVE_LIMIT == 8, wg.SOURCE_CVE_LIMIT)
    check("AI 소재 4건 기본", wg.SOURCE_AI_LIMIT == 4, wg.SOURCE_AI_LIMIT)
    check("회피 제목 15개로 제한", "제목14" in prompt and "제목15" not in prompt)
    rules_only = wg.build_prompt([], 1, [])
    check("지시문 2,000자 이내", len(rules_only) < 2000, len(rules_only))
    check("소재 8건 프롬프트 5,200자 이내", len(prompt) < 5200, len(prompt))
    check("중복 번호 '10)' 하나만", prompt.count("10) ") == 1, prompt.count("10) "))


def main():
    ai_usage.reset()
    test_cve()
    test_ai_news()
    test_market()
    test_wargame()
    print(f"\n결과: {PASS} 통과 / {FAIL} 실패")
    try:
        os.remove(_LEDGER)
    except OSError:
        pass
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
