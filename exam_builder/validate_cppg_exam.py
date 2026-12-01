# -*- coding: utf-8 -*-
"""CPPG 400문항 원천 데이터 검사 (exam_builder/cppg_exam_2026/*.json).

검사 항목
1) 파일·회차·과목 표기와 문항 수(1과목 10 · 2과목 20 · 3과목 25 · 4과목 30 · 5과목 15)
2) 5지선다, 정답 번호 1~5, 선지 중복 없음, 해설 40자 이상
3) 지문 이물질(앞뒤 공백, 연속 공백, PDF 줄바꿈 흔적) 없음
4) <보기> 문항의 보기 기호 순서(ㄱ→ㄹ), 선지 조합 형식
5) 단순 소거용 어미("무방하다", "필요 없다", "충분하다" 등) 비율 상한

실행: python3 exam_builder/validate_cppg_exam.py
"""
import collections
import json
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE, "cppg_exam_2026")
COUNTS = {"1": 10, "2": 20, "3": 25, "4": 30, "5": 15}
ROUNDS = ("r1", "r2", "r3", "r5")

# 즉시 소거용으로 읽히는 어미·표현. 실제 조문·고시 어투로 자연스럽게 쓰인 경우까지
# 막지는 않고, 전체 선지에서 차지하는 비율만 상한으로 둔다.
WEAK_PATTERNS = re.compile(
    r"(무방하다|무관하다|관계없다|관계가 없다|필요가 없다|필요 없다|불필요하다|"
    r"충분하다|충분히 가능하다|문제가 없다|문제없다|전혀 아니다|아무런 영향이 없다|"
    r"자유롭게 할 수 있다|언제든지 할 수 있다)"
)
MAX_WEAK_RATIO = 0.03


def load_all():
    rows = []
    for round_key in ROUNDS:
        for subject_key in ("1", "2", "3", "4", "5"):
            path = os.path.join(DATA_DIR, "%s_s%s.json" % (round_key, subject_key))
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            rows.append((round_key, subject_key, path, data))
    return rows


def main():
    problems = []
    weak_hits = []
    total_choices = 0
    style_counter = collections.Counter()
    prompts = []

    for round_key, subject_key, path, data in load_all():
        name = os.path.basename(path)
        if data.get("round") != round_key or str(data.get("subject")) != subject_key:
            problems.append("%s: 회차·과목 표기 불일치" % name)
        items = data.get("items") or []
        if len(items) != COUNTS[subject_key]:
            problems.append("%s: %d문항(기대 %d)" % (name, len(items), COUNTS[subject_key]))
        for idx, q in enumerate(items, 1):
            tag = "%s #%d" % (name, idx)
            prompt = q.get("prompt", "")
            choices = q.get("choices") or []
            style_counter[q.get("style", "-")] += 1
            prompts.append(prompt)
            if len(choices) != 5:
                problems.append("%s: 선지 %d개" % (tag, len(choices)))
            if len(set(choices)) != len(choices):
                problems.append("%s: 선지 중복" % tag)
            if not isinstance(q.get("answer"), int) or not 1 <= q["answer"] <= 5:
                problems.append("%s: 정답 번호 오류" % tag)
            if len(q.get("explanation", "")) < 40:
                problems.append("%s: 해설 40자 미만" % tag)
            if prompt != prompt.strip() or "  " in prompt or "\\n" in prompt:
                problems.append("%s: 지문에 이물질" % tag)
            if q.get("style") == "bogi":
                bogi = re.findall(r"ㄱ|ㄴ|ㄷ|ㄹ", prompt)
                order = [c for i, c in enumerate(bogi) if i == 0 or bogi[i - 1] != c]
                if order != ["ㄱ", "ㄴ", "ㄷ", "ㄹ"]:
                    problems.append("%s: 보기 기호 순서 %s" % (tag, "".join(order)))
                if not all(re.fullmatch(r"[ㄱ-ㄹ, ]+", c) for c in choices):
                    problems.append("%s: 보기 조합 선지 형식" % tag)
            for choice in choices:
                total_choices += 1
                if WEAK_PATTERNS.search(choice):
                    weak_hits.append("%s: %s" % (tag, choice))
            if "  " in "".join(choices) or any(c != c.strip() for c in choices):
                problems.append("%s: 선지에 이물질" % tag)

    weak_ratio = len(weak_hits) / total_choices if total_choices else 0
    if weak_ratio > MAX_WEAK_RATIO:
        problems.append("단순 소거용 선지 비율 %.1f%% (상한 %.0f%%) — %d/%d"
                        % (weak_ratio * 100, MAX_WEAK_RATIO * 100, len(weak_hits), total_choices))

    dup = [p for p, n in collections.Counter(prompts).items() if n > 1]
    if dup:
        problems.append("지문 중복 %d건: %s" % (len(dup), dup[:2]))

    print("총 %d문항/%d선지 · 스타일 %s" % (len(prompts), total_choices, dict(style_counter)))
    print("단순 소거용 선지: %d개 (%.2f%%, 상한 %.0f%%)"
          % (len(weak_hits), weak_ratio * 100, MAX_WEAK_RATIO * 100))
    for hit in weak_hits[:10]:
        print("  ·", hit)
    if problems:
        print("[실패] %d건" % len(problems))
        for p in problems[:40]:
            print("  -", p)
        return 1
    print("[통과] 형식·분포 검사 통과")
    return 0


if __name__ == "__main__":
    sys.exit(main())
