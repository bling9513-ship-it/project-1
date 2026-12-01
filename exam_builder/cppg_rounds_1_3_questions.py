# -*- coding: utf-8 -*-
"""cppg_rounds_1_3_questions.py
CPPG 1~3회 실전 모의고사 300문항 (2026-12-01 2차 고도화)

개요
- 회차당 100문항(1과목 10 · 2과목 20 · 3과목 25 · 4과목 30 · 5과목 15)을
  `exam_builder/cppg_exam_2026/r{n}_s{과목}.json` 에서 읽어 온다.
- 회차·문항번호·과목 체계와 e1_qN~e3_qN 식별자는 그대로 유지해 기존 풀이 기록·북마크·복습 큐가
  깨지지 않게 한다.
- 정답 번호는 `cppg_balance.balance()` 로 1~5번 각 20문항씩 균등 분산한다(선지 회전만, 내용 불변).

문항 성격
- 실제 CPPG 시험처럼 실무 시나리오형·<보기> 조합형·수치 기한형·부정형/긍정형을 섞었다.
- 오답 4개는 모두 실제 조문·고시에 있는 그럴듯한 규정을 숫자·기한·주체·예외 단서만 비튼 것이다.
  "무방하다", "필요 없다" 같은 즉시 소거용 선지는 쓰지 않는다(tests/test_study_features.py 가 비율 검사).

출제 근거
- 「개인정보 보호법」 법률 제21445호(2026. 9. 11. 시행), 같은 법 시행령 대통령령 제36804호(2026. 11. 10. 시행)
- 「개인정보의 안전성 확보조치 기준」 개인정보보호위원회고시 제2026-9호(2026. 7. 1. 시행)
- 「정보통신망 이용촉진 및 정보보호 등에 관한 법률」, 「위치정보의 보호 및 이용 등에 관한 법률」,
  「신용정보의 이용 및 보호에 관한 법률」, 「정보보호산업의 진흥에 관한 법률」 및 개인정보보호위원회 안내서
- 수험서 PDF 원문 문장·사례는 쓰지 않고 공개 법령 기준만으로 새로 쓴 자체 창작 문항이다.
"""
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "cppg_exam_2026")

SUBJECTS = {
    "1": "1과목: 개인정보보호의 이해",
    "2": "2과목: 개인정보보호 제도",
    "3": "3과목: 개인정보 라이프사이클 관리",
    "4": "4과목: 개인정보의 보호조치",
    "5": "5과목: 개인정보 관리체계",
}

ROUND_NAMES = {
    "r1": "1회 실전 모의고사 (100제)",
    "r2": "2회 실전 모의고사 (100제)",
    "r3": "3회 실전 모의고사 (100제)",
}

SUBJECT_COUNTS = {"1": 10, "2": 20, "3": 25, "4": 30, "5": 15}


def _load_subject(round_key, subject_key):
    path = os.path.join(DATA_DIR, "%s_s%s.json" % (round_key, subject_key))
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if data.get("round") != round_key or str(data.get("subject")) != subject_key:
        raise ValueError("%s: 회차·과목 표기가 파일명과 다릅니다" % path)
    items = data.get("items") or []
    if len(items) != SUBJECT_COUNTS[subject_key]:
        raise ValueError("%s: %d문항(기대 %d문항)" % (path, len(items), SUBJECT_COUNTS[subject_key]))
    return items


def _to_dicts(round_key, entries):
    out = []
    for idx, q in enumerate(entries, 1):
        if len(q["choices"]) != 5:
            raise ValueError("%s %d번: 선지가 5개가 아닙니다" % (round_key, idx))
        if not isinstance(q["answer"], int) or not 1 <= q["answer"] <= 5:
            raise ValueError("%s %d번: 정답 번호가 1~5 범위를 벗어났습니다" % (round_key, idx))
        if len(q["explanation"]) < 40:
            raise ValueError("%s %d번: 해설이 너무 짧습니다" % (round_key, idx))
        out.append({
            "subject": q["subject"],
            "prompt": q["prompt"],
            "choices": list(q["choices"]),
            "answer": q["answer"],
            "explanation": q["explanation"],
            "style": q.get("style", "positive"),
            "question_num": idx,
            "round_id": round_key,
            "round_name": ROUND_NAMES[round_key],
        })
    return out


def get_rounds(balance=True, with_meta=False):
    """회차별 문항 목록. balance=True 이면 정답 번호를 1~5번에 균등 분산한다."""
    from cppg_balance import balance as _balance
    result = {}
    for key in ("r1", "r2", "r3"):
        items = []
        for subject_key in ("1", "2", "3", "4", "5"):
            for q in _load_subject(key, subject_key):
                item = dict(q)
                item["subject"] = SUBJECTS[subject_key]
                items.append(item)
        if len(items) != 100:
            raise ValueError("%s: 100문항이 아닙니다(%d문항)" % (key, len(items)))
        prompts = [q["prompt"] for q in items]
        if len(set(prompts)) != len(prompts):
            raise ValueError("%s: 같은 회차에 중복 지문이 있습니다" % key)
        items = _to_dicts(key, items)
        result[key] = _balance(items) if balance else items
    return result
