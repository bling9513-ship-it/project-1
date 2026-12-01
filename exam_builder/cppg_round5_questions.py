# -*- coding: utf-8 -*-
"""cppg_round5_questions.py
2026 개인정보관리사(CPPG) 5회 실전 모의고사 100제 (5지선다)

개요
- `exam_builder/cppg_exam_2026/r5_s{과목}.json` 5개 파일에서 문항을 읽어 온다.
- 과목 배분은 1과목 10 · 2과목 20 · 3과목 25 · 4과목 30 · 5과목 15로 실제 출제 비중에 맞췄다.
- 정답 번호는 `cppg_balance.balance()` 로 1~5번 각 20문항으로 균등 분산한다.
- 회차·문항번호 체계(e5_qN)를 유지해 기존 풀이 기록·북마크·복습 큐가 깨지지 않게 한다.

문항 성격
- 실무 시나리오형, <보기> 조합형, 수치·기한 함정형, 부정형/긍정형을 실제 시험 비중으로 섞었다.
- 오답 4개는 모두 실제 조문·고시에 있는 규정을 숫자·주체·예외 단서만 비튼 그럴듯한 선지다.

출제 근거(2026년 현행 법령·고시 기준)
- 「개인정보 보호법」 법률 제21445호(2026. 9. 11. 시행)
- 「개인정보 보호법 시행령」 대통령령 제36804호(2026. 11. 10. 시행)
- 「개인정보의 안전성 확보조치 기준」 개인정보보호위원회고시 제2026-9호(2026. 7. 1. 시행)
- 「위치정보의 보호 및 이용 등에 관한 법률」, 「정보통신망 이용촉진 및 정보보호 등에 관한 법률」,
  「신용정보의 이용 및 보호에 관한 법률」, 「정보보호산업의 진흥에 관한 법률」
- 개인정보보호위원회 「가명정보 처리 가이드라인」·「개인정보 처리 통합 안내서」

저작물 경계
- 수험서 PDF 원문을 옮기지 않고, 공개 법령 조문과 공식 안내서의 기준으로 자체 구성한 문항이다.
"""
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "cppg_exam_2026")

EXAM_NAME = "5회 실전 모의고사 (100제)"

SUBJECTS = {
    "1": "1과목: 개인정보보호의 이해",
    "2": "2과목: 개인정보보호 제도",
    "3": "3과목: 개인정보 라이프사이클 관리",
    "4": "4과목: 개인정보의 보호조치",
    "5": "5과목: 개인정보 관리체계",
}

SUBJECT_COUNTS = {"1": 10, "2": 20, "3": 25, "4": 30, "5": 15}


def _load_subject(subject_key):
    path = os.path.join(DATA_DIR, "r5_s%s.json" % subject_key)
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if data.get("round") != "r5" or str(data.get("subject")) != subject_key:
        raise ValueError("%s: 회차·과목 표기가 파일명과 다릅니다" % path)
    items = data.get("items") or []
    if len(items) != SUBJECT_COUNTS[subject_key]:
        raise ValueError("%s: %d문항(기대 %d문항)" % (path, len(items), SUBJECT_COUNTS[subject_key]))
    return items


def get_round5_questions(balance=True):
    """5회 100문항. 각 항목에 과목·회차 정보를 붙여 반환한다(정답 번호 균등 분산)."""
    items = []
    for subject_key in ("1", "2", "3", "4", "5"):
        for q in _load_subject(subject_key):
            if len(q["choices"]) != 5:
                raise ValueError("5회 %d번: 선지가 5개가 아닙니다" % (len(items) + 1))
            if not isinstance(q["answer"], int) or not 1 <= q["answer"] <= 5:
                raise ValueError("5회 %d번: 정답 번호가 1~5 범위를 벗어났습니다" % (len(items) + 1))
            if len(q["explanation"]) < 40:
                raise ValueError("5회 %d번: 해설이 너무 짧습니다" % (len(items) + 1))
            item = dict(q)
            item["subject"] = SUBJECTS[subject_key]
            items.append(item)
    if len(items) != 100:
        raise ValueError("5회: 100문항이 아닙니다(%d문항)" % len(items))
    prompts = [q["prompt"] for q in items]
    if len(set(prompts)) != len(prompts):
        raise ValueError("5회: 같은 회차에 중복 지문이 있습니다")
    for idx, q in enumerate(items, 1):
        q.update({"round_id": "r5", "round_name": EXAM_NAME, "question_num": idx})
    if balance:
        from cppg_balance import balance as _balance
        items = _balance(items)
    return items
