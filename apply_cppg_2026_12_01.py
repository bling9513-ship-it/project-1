# -*- coding: utf-8 -*-
"""CPPG 문항 일괄 반영 (2026-12-01).

하는 일
1) archive.db 의 category='cppg' 문항을 모두 지우고, 자체 창작 문항 모듈에서 430문항을 다시 넣는다.
   - r1~r3: exam_builder/cppg_rounds_1_3_questions.py (저작권 안전 재작성 300문항)
   - r4   : exam_builder/cppg_ai_privacy_questions.py (기존 30문항, 그대로 유지)
   - r5   : exam_builder/cppg_round5_questions.py (신규 100문항)
2) 회차·문항 번호·과목 체계를 유지해 기존 풀이 기록·북마크·복습 큐 식별자(e1_qN~e5_qN)를 보존한다.
3) 정답 번호는 각 회차 1~5번 20문항씩 균등 분산한다(cppg_balance).
4) jobs 등 다른 테이블은 건드리지 않는다.

실행: python3 apply_cppg_2026_12_01.py
"""
import json
import os
import sqlite3
import sys
from datetime import datetime, timezone, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
sys.path.insert(0, os.path.join(BASE, "exam_builder"))

import cppg_rounds_1_3_questions as r13          # noqa: E402
import cppg_round5_questions as r5mod            # noqa: E402
import cppg_ai_privacy_questions as r4mod        # noqa: E402

DB_PATH = os.path.join(BASE, "archive.db")
KST = timezone(timedelta(hours=9))
NOW = datetime.now(KST).strftime("%Y-%m-%d %H:%M:%S KST")

CATEGORY, CATEGORY_NAME = "cppg", "개인정보관리사 (CPPG)"


def rows():
    out = []
    for round_id, items in r13.get_rounds().items():
        for q in items:
            out.append((round_id, q["round_name"], q["subject"], q["question_num"], q))
    for q_num, q in enumerate(r4mod.get_ai_privacy_questions(), 1):
        out.append(("r4", r4mod.EXAM_NAME, q.get("subject", "AI 개인정보보호"), q_num, q))
    for q in r5mod.get_round5_questions():
        out.append(("r5", r5mod.EXAM_NAME, q["subject"], q["question_num"], q))
    return out


def main():
    data = rows()
    per_round = {}
    for round_id, round_name, subject, q_num, q in data:
        per_round.setdefault(round_id, []).append(q_num)
    for round_id, nums in per_round.items():
        assert nums == list(range(1, len(nums) + 1)), f"{round_id} 문항 번호가 1..N 이 아닙니다"

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    before = cur.execute("SELECT COUNT(*) FROM study_questions WHERE category=?", (CATEGORY,)).fetchone()[0]
    cur.execute("DELETE FROM study_questions WHERE category=?", (CATEGORY,))
    for round_id, round_name, subject, q_num, q in data:
        cur.execute(
            """INSERT INTO study_questions
               (category, category_name, round_id, round_name, subject, question_num,
                question_type, prompt, choices, answer, explanation, created_at)
               VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
            (CATEGORY, CATEGORY_NAME, round_id, round_name, subject, q_num, "choice",
             q["prompt"], json.dumps(q["choices"], ensure_ascii=False), str(q["answer"]),
             q["explanation"], NOW),
        )
    conn.commit()

    print(f"기존 cppg {before}문항 → 신규 {len(data)}문항 적재 완료")
    for round_id in ("r1", "r2", "r3", "r4", "r5"):
        n = cur.execute("SELECT COUNT(*) FROM study_questions WHERE category=? AND round_id=?",
                        (CATEGORY, round_id)).fetchone()[0]
        dist = cur.execute("SELECT answer, COUNT(*) FROM study_questions WHERE category=? AND round_id=? "
                           "GROUP BY answer ORDER BY answer", (CATEGORY, round_id)).fetchall()
        print(f"  {round_id}: {n}문항 / 정답분포 {dict(dist)}")
    total = cur.execute("SELECT COUNT(*) FROM study_questions").fetchone()[0]
    print(f"전체 스터디 문항: {total}")
    conn.close()


if __name__ == "__main__":
    main()
