#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EXAONE(k-exaone_v2.5) 호출 공통 처리.

k-exaone_v2.5 는 답을 쓰기 전에 `reasoning_content`(생각 과정)를 먼저 길게 쓴다.
이 생각 토큰도 `max_tokens` 예산에 함께 포함되기 때문에, 예산이 작으면 생각만 하다
예산을 다 쓰고 본문 `content` 가 빈 문자열로 돌아오며 `finish_reason` 이 `length` 가 된다.
(2026-12-03 일일 수집에서 확인 — AI 뉴스 6/60건, 증시 요약 1/12건이 빈 본문으로 폴백)

API 는 `reasoning_effort`(none/minimal/low)·`enable_thinking`·`thinking`·
`chat_template_kwargs` 로 생각을 끄는 것을 지원하지 않는다(확인: none/minimal·
enable_thinking=False 는 400, thinking·reasoning.enabled=False 는 무시).
그래서 아래 두 가지로 대응한다.

  1) 모든 요청 예산을 최소 MIN_BUDGET(8192)으로 올린다.
  2) 본문이 비고 finish_reason 이 length 면 예산을 두 배로 올려 한 번 더 요청한다.
     (최대 MAX_BUDGET = 16384, 모델 허용 상한)

호출 지점은 각 모듈의 call_exaone 을 그대로 두고 이 모듈의 complete() 로 위임한다.
"""

import json
import urllib.request

from net_guard import read_limited

MODEL = "k-exaone_v2.5"
API_URL = "https://api.exaone.ai/v1/chat/completions"

MIN_BUDGET = 8192
MAX_BUDGET = 16384


def request_budget(max_tokens):
    """요청 max_tokens → 생각 과정까지 넣을 수 있는 예산(8192~16384)."""
    try:
        requested = int(max_tokens or 0)
    except (TypeError, ValueError):
        requested = 0
    return max(MIN_BUDGET, min(MAX_BUDGET, requested))


def is_budget_exhausted(content, finish_reason):
    """본문이 비었고 예산 소진(length) 때문인가 — 재요청 판단."""
    if (content or "").strip():
        return False
    return str(finish_reason or "").strip().lower() == "length"


def _note_usage(usage_script, data):
    if not usage_script:
        return
    try:
        import ai_usage
        tokens_in, tokens_out = ai_usage.usage_tokens(data)
        ai_usage.note_call(usage_script, tokens_in, tokens_out)
        ai_usage.note_success(usage_script)
    except Exception:  # noqa: BLE001 - 계측 실패가 본 호출을 막지 않는다
        pass


def complete(prompt, api_key, *, system=None, max_tokens=MIN_BUDGET, temperature=0.2,
             timeout=180, model=MODEL, usage_script=None, retries=1):
    """EXAONE 응답 1건 → (content, finish_reason).

    예산 소진으로 본문이 비면 예산을 두 배로 올려 `retries`회 더 요청한다.
    HTTP 오류는 그대로 올려 보내 각 모듈의 429/5xx 처리가 이어지게 한다.
    """
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    budget = request_budget(max_tokens)
    content, finish = "", None
    for _attempt in range(max(0, int(retries)) + 1):
        payload = {
            "model": model,
            "messages": messages,
            "max_tokens": budget,
            "temperature": temperature,
            "reasoning_effort": "low",
        }
        req = urllib.request.Request(
            API_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Authorization": "Bearer %s" % api_key, "Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(read_limited(resp).decode("utf-8"))
        _note_usage(usage_script, data)
        choice = (data.get("choices") or [{}])[0]
        content = (choice.get("message") or {}).get("content") or ""
        finish = choice.get("finish_reason")
        if not is_budget_exhausted(content, finish):
            return content, finish
        budget = min(MAX_BUDGET, budget * 2)
    return content, finish
