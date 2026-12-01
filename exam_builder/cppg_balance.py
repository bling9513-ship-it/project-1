# -*- coding: utf-8 -*-
"""CPPG 문항 정답 번호 균등 분산 유틸.

문항을 쓸 때 옳은 선지를 자연스러운 자리에 두면 정답 번호가 한쪽에 몰린다.
이 모듈은 문항 순서·내용을 바꾸지 않고 선지 배열만 결정적으로 회전시켜
정답 번호가 1~5번에 고르게 분포하도록 맞춘다.

- 회전은 순환 이동이므로 옳은 선지의 내용은 그대로 유지된다(정답 내용 불변).
- 같은 입력이면 항상 같은 결과가 나온다(재빌드·재마이그레이션에도 동일).
- 전 항목이 5지선다일 때만 동작하고, 그 외 문항은 그대로 둔다.
"""


def _rotate(choices, answer, k):
    n = len(choices)
    new_choices = choices[k:] + choices[:k]
    new_answer = ((answer - 1 - k) % n) + 1
    return new_choices, new_answer


def balance(items):
    """items: [{"choices": [...], "answer": int, ...}] → 정답 분포를 균등하게 맞춘 사본."""
    out = [dict(it) for it in items]
    candidates = [i for i, it in enumerate(out)
                  if isinstance(it.get("choices"), list) and len(it["choices"]) == 5
                  and isinstance(it.get("answer"), int) and 1 <= it["answer"] <= 5]
    if not candidates:
        return out

    target = (len(candidates) // 5) + (1 if len(candidates) % 5 else 0)
    counts = {a: 0 for a in range(1, 6)}
    for it in out:
        if isinstance(it.get("answer"), int) and 1 <= it["answer"] <= 5:
            counts[it["answer"]] += 1

    for i in candidates:
        it = out[i]
        current = it["answer"]
        # 현재 정답 번호가 아직 목표치에 못 미치면 그대로 둔다.
        if counts[current] <= target:
            continue
        # 부족한 번호 중 가장 적은 곳으로 회전한다.
        deficit = sorted((counts[a], a) for a in range(1, 6) if counts[a] < target)
        if not deficit:
            continue
        _, want = deficit[0]
        k = (current - want) % 5          # want 자리로 옮기는 좌회전 수
        new_choices, new_answer = _rotate(it["choices"], current, k)
        it["choices"], it["answer"] = new_choices, new_answer
        counts[current] -= 1
        counts[new_answer] += 1

    return out
