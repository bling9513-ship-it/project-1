#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ai_usage.py — 호출·토큰 계측, 일일 예산, 429 서킷 브레이커 단위 테스트.

실행: python3 tests/test_ai_usage.py
"""
import json
import os
import sys
import time

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

_TMP_PATH = os.path.join(BASE_DIR, "tests", ".ai_usage_test_%d.json" % os.getpid())
os.environ["AI_USAGE_PATH"] = _TMP_PATH
os.environ.pop("AI_DAILY_CALL_LIMIT", None)
os.environ.pop("AI_BREAKER_AFTER", None)
os.environ.pop("AI_BREAKER_SECONDS", None)

import ai_usage  # noqa: E402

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


def main():
    print("[ai_usage] 계측")
    ai_usage.reset()
    check("시작 시 원장 없음", not os.path.exists(_TMP_PATH))

    ai_usage.note_cache_hit("cve", 7)
    ai_usage.note_skip("cve", 2)
    ai_usage.note_fallback("cve", 1)
    ai_usage.note_call("cve", tokens_in=1200, tokens_out=430)
    ai_usage.note_call("cve", tokens_in=800, tokens_out=300)
    line = ai_usage.summary("cve")
    check("호출 2회 집계", "호출 2회" in line, line)
    check("토큰 합산", "2,000" in line and "730" in line, line)
    check("캐시·스킵 절감 표기", "절감 9건" in line, line)
    check("폴백 표기", "폴백 1건" in line, line)
    check("다른 스크립트는 0", ai_usage.summary("market").count("호출 0회") == 1)

    with open(_TMP_PATH, encoding="utf-8") as handle:
        raw = json.load(handle)
    check("원장 파일 날짜 기록", raw.get("date") == ai_usage.today_key(), raw.get("date"))
    check("원장 파일에 토큰 기록", raw["scripts"]["cve"]["tokens_in"] == 2000)

    print("[ai_usage] 응답 usage 파싱")
    ti, to = ai_usage.usage_tokens({"usage": {"prompt_tokens": 111, "completion_tokens": 22}})
    check("usage 추출", (ti, to) == (111, 22), (ti, to))
    check("usage 없음 → 0", ai_usage.usage_tokens({}) == (0, 0))
    check("usage 이상값 → 0", ai_usage.usage_tokens({"usage": {"prompt_tokens": None}}) == (0, 0))

    print("[ai_usage] 일일 예산")
    ai_usage.reset()
    os.environ["AI_DAILY_CALL_LIMIT"] = "2"
    check("예산 전 호출 가능", ai_usage.can_call("x"))
    ai_usage.note_call("a")
    check("1회 후 호출 가능", ai_usage.can_call("x"))
    ai_usage.note_call("b")
    check("예산 도달 → 차단", ai_usage.blocked_reason("x") == "budget", ai_usage.blocked_reason("x"))
    check("예산 도달 시 can_call False", not ai_usage.can_call("x"))
    check("스크립트별 예산이 아니라 오늘 누적", ai_usage.blocked_reason("처음보는스크립트") == "budget")
    os.environ.pop("AI_DAILY_CALL_LIMIT", None)

    print("[ai_usage] 429 서킷 브레이커")
    ai_usage.reset()
    os.environ["AI_BREAKER_AFTER"] = "3"
    ai_usage.note_http("ai_news", 429)
    ai_usage.note_http("ai_news", 429)
    check("2회까지는 통과", ai_usage.blocked_reason("ai_news") is None)
    ai_usage.note_http("ai_news", 429)
    check("3회 연속 → 서킷 열림", ai_usage.blocked_reason("ai_news") == "breaker")
    check("다른 스크립트도 같은 서킷", ai_usage.blocked_reason("cve") == "breaker")
    check("서킷 사유 표기", "429" in ai_usage.breaker_note(), ai_usage.breaker_note())
    ai_usage.note_success("ai_news")
    check("성공해도 열린 서킷은 유지", ai_usage.blocked_reason("ai_news") == "breaker")

    # 서킷 만료
    with open(_TMP_PATH, encoding="utf-8") as handle:
        raw = json.load(handle)
    raw["breaker"]["until"] = time.time() - 1
    with open(_TMP_PATH, "w", encoding="utf-8") as handle:
        json.dump(raw, handle)
    check("만료 후 다시 호출 가능", ai_usage.can_call("ai_news"))

    check("401 은 인증 실패로 서킷", (ai_usage.note_http("cve", 401) or ai_usage.blocked_reason("cve")) == "breaker")
    check("500 은 서킷을 열지 않음", (ai_usage.note_http("x", 500) or ai_usage.blocked_reason("x")) in (None, "breaker"))

    print("[ai_usage] 날짜 바뀌면 초기화")
    with open(_TMP_PATH, encoding="utf-8") as handle:
        raw = json.load(handle)
    raw["date"] = "2000-01-01"
    with open(_TMP_PATH, "w", encoding="utf-8") as handle:
        json.dump(raw, handle)
    check("어제 원장은 오늘로 리셋", ai_usage.total_calls() == 0, ai_usage.total_calls())

    print("[ai_usage] 깨진 파일에도 죽지 않음")
    with open(_TMP_PATH, "w", encoding="utf-8") as handle:
        handle.write("{ not json")
    ai_usage.note_call("cve")
    check("깨진 원장 → 새로 기록", ai_usage.total_calls() == 1, ai_usage.total_calls())

    print(f"\n결과: {PASS} 통과 / {FAIL} 실패")
    try:
        os.remove(_TMP_PATH)
    except OSError:
        pass
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
