#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EXAONE 호출·토큰 계측과 일일 예산/서킷 브레이커 (공용 모듈).

각 크롤러가 남기는 것
- 호출 수: 실제로 API 를 부른 횟수(재시도 포함)
- 입력·출력 토큰: 응답의 usage.prompt_tokens / completion_tokens (없으면 0)
- 캐시 적중: 본문·제목이 그대로여서 EXAONE 을 부르지 않고 재사용한 건수
- 스킵·폴백: 호출 없이 규칙·정형 문장으로 처리한 건수

이 값은 KST 날짜 기준으로 `ai_usage.json` 에 누적되고, 실행 끝에 한 줄 요약으로 찍힌다.

예산·서킷
- AI_DAILY_CALL_LIMIT(기본 90) 에 닿으면 can_call() 이 False → 각 크롤러는 호출 없이 폴백으로 마감.
- 429 가 연속 AI_BREAKER_AFTER(기본 4)회면 AI_BREAKER_SECONDS(기본 300)초 동안 서킷을 연다.
  (한도 소진 뒤 재시도로 시간을 버리지 않기 위한 조치. 401/403 은 인증 문제라 서킷 대신 각자 중단.)

계측 실패가 수집을 막지 않도록 모든 함수는 예외를 밖으로 내보내지 않는다.
"""
import json
import os
import time
from datetime import datetime, timedelta, timezone

KST = timezone(timedelta(hours=9))
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def ledger_path():
    """원장 파일 경로(테스트에서는 AI_USAGE_PATH 로 바꿔 쓴다)."""
    return os.environ.get("AI_USAGE_PATH") or os.path.join(BASE_DIR, "ai_usage.json")

DEFAULT_DAILY_LIMIT = 90


def _env_int(name, default):
    try:
        value = int(os.environ.get(name) or default)
        return value if value >= 0 else default
    except (TypeError, ValueError):
        return default


def daily_limit():
    return _env_int("AI_DAILY_CALL_LIMIT", DEFAULT_DAILY_LIMIT)


def _breaker_after():
    return max(1, _env_int("AI_BREAKER_AFTER", 4))


def _breaker_seconds():
    return _env_int("AI_BREAKER_SECONDS", 300)


def today_key():
    return datetime.now(KST).strftime("%Y-%m-%d")


def _blank(script=None):
    return {"date": today_key(), "scripts": {}, "breaker": {"streak": 0, "until": 0, "reason": None},
            "updated_at": None}


def _load():
    try:
        with open(ledger_path(), "r", encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, dict) or data.get("date") != today_key():
            return _blank()
        data.setdefault("scripts", {})
        data.setdefault("breaker", {"streak": 0, "until": 0, "reason": None})
        return data
    except (OSError, ValueError):
        return _blank()


def _save(data):
    try:
        data["date"] = today_key()
        data["updated_at"] = datetime.now(KST).strftime("%Y-%m-%d %H:%M:%S")
        tmp = ledger_path() + ".tmp"
        with open(tmp, "w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=1, sort_keys=True)
        os.replace(tmp, ledger_path())
    except OSError:
        pass


def _row(data, script):
    rows = data.setdefault("scripts", {})
    row = rows.setdefault(script, {})
    for key in ("calls", "tokens_in", "tokens_out", "cache_hits", "skips", "fallbacks",
                "retries", "errors429"):
        row.setdefault(key, 0)
    return row


def note_call(script, tokens_in=0, tokens_out=0, retries=0):
    """실제 API 호출 1회 기록."""
    try:
        data = _load()
        row = _row(data, script)
        row["calls"] += 1
        row["retries"] += max(0, retries)
        try:
            row["tokens_in"] += max(0, int(tokens_in or 0))
            row["tokens_out"] += max(0, int(tokens_out or 0))
        except (TypeError, ValueError):
            pass
        row["last_call_at"] = datetime.now(KST).strftime("%H:%M:%S")
        _save(data)
    except Exception:  # noqa: BLE001 - 계측은 절대 수집을 막지 않는다
        pass


def note_cache_hit(script, count=1):
    try:
        data = _load()
        _row(data, script)["cache_hits"] += max(0, int(count))
        _save(data)
    except Exception:  # noqa: BLE001
        pass


def note_skip(script, count=1):
    """EXAONE 호출 없이 규칙·메타데이터로 처리한 건."""
    try:
        data = _load()
        _row(data, script)["skips"] += max(0, int(count))
        _save(data)
    except Exception:  # noqa: BLE001
        pass


def note_fallback(script, count=1):
    """호출은 했지만(또는 예산·서킷으로 못 해서) 정형 문장으로 마감한 건."""
    try:
        data = _load()
        _row(data, script)["fallbacks"] += max(0, int(count))
        _save(data)
    except Exception:  # noqa: BLE001
        pass


def note_http(script, code):
    """HTTP 오류 기록. 429 가 연속되면 서킷을 연다."""
    try:
        data = _load()
        row = _row(data, script)
        breaker = data.setdefault("breaker", {"streak": 0, "until": 0, "reason": None})
        if int(code) == 429:
            row["errors429"] += 1
            breaker["streak"] = int(breaker.get("streak") or 0) + 1
            if breaker["streak"] >= _breaker_after():
                breaker["until"] = time.time() + _breaker_seconds()
                breaker["reason"] = "429 연속 %d회" % breaker["streak"]
        elif int(code) in (401, 403):
            breaker["reason"] = "인증 실패 HTTP %d" % int(code)
            breaker["until"] = time.time() + _breaker_seconds()
        else:
            breaker["streak"] = 0
        _save(data)
    except Exception:  # noqa: BLE001
        pass


def note_success(script):
    """호출 성공 → 429 연속 카운터 초기화."""
    try:
        data = _load()
        row = _row(data, script)
        data.setdefault("breaker", {})["streak"] = 0
        row["last_success_at"] = datetime.now(KST).strftime("%H:%M:%S")
        _save(data)
    except Exception:  # noqa: BLE001
        pass


def blocked_reason(script=None):
    """호출을 시작하면 안 되는 이유('budget' | 'breaker' | None)."""
    try:
        data = _load()
        breaker = data.get("breaker") or {}
        until = float(breaker.get("until") or 0)
        if until and time.time() < until:
            return "breaker"
        total = sum(int((row or {}).get("calls") or 0) for row in (data.get("scripts") or {}).values())
        if total >= daily_limit():
            return "budget"
        return None
    except Exception:  # noqa: BLE001
        return None


def can_call(script=None):
    return blocked_reason(script) is None


def breaker_note():
    """서킷이 열려 있으면 남은 시간과 이유를 문장으로."""
    try:
        data = _load()
        breaker = data.get("breaker") or {}
        remain = float(breaker.get("until") or 0) - time.time()
        if remain > 0:
            return "%s · %d초 남음" % (breaker.get("reason") or "한도", int(remain))
    except Exception:  # noqa: BLE001
        pass
    return ""


def usage_tokens(response_json):
    """chat/completions 응답에서 (입력, 출력) 토큰을 꺼낸다. 없으면 (0, 0)."""
    try:
        usage = (response_json or {}).get("usage") or {}
        return int(usage.get("prompt_tokens") or 0), int(usage.get("completion_tokens") or 0)
    except (TypeError, ValueError, AttributeError):
        return 0, 0


def total_calls():
    try:
        data = _load()
        return sum(int((row or {}).get("calls") or 0) for row in (data.get("scripts") or {}).values())
    except Exception:  # noqa: BLE001
        return 0


def summary(script):
    """실행 끝에 찍는 한 줄 요약."""
    try:
        data = _load()
        row = _row(data, script)
        total = sum(int((r or {}).get("calls") or 0) for r in (data.get("scripts") or {}).values())
        saved = row["cache_hits"] + row["skips"]
        parts = ["[EXAONE 절감] %s 호출 %d회" % (script, row["calls"])]
        if row["tokens_in"] or row["tokens_out"]:
            parts.append("토큰 입력 %s·출력 %s" % (f"{row['tokens_in']:,}", f"{row['tokens_out']:,}"))
        parts.append("캐시 재사용 %d건 · 무호출 처리 %d건 (절감 %d건)" % (row["cache_hits"], row["skips"], saved))
        if row["fallbacks"]:
            parts.append("폴백 %d건" % row["fallbacks"])
        if row["errors429"]:
            parts.append("429 %d회" % row["errors429"])
        parts.append("오늘 누적 %d/%d회" % (total, daily_limit()))
        note = breaker_note()
        if note:
            parts.append("서킷 열림(%s)" % note)
        return " · ".join(parts)
    except Exception:  # noqa: BLE001
        return "[EXAONE 절감] %s 사용량 기록 실패" % script


def report(script):
    """요약을 출력하고 그 문장을 돌려준다."""
    line = summary(script)
    print("  " + line)
    return line


def reset():
    """테스트용 — 원장을 비운다."""
    try:
        path = ledger_path()
        if os.path.exists(path):
            os.remove(path)
    except OSError:
        pass
