# -*- coding: utf-8 -*-
"""
CPPG 로컬 원본(cppg_local/) 재생성 스크립트 — 공개 저장소에는 올리지 않는 로컬 전용 작업.

CPPG 문항·요약의 원천은 exam_builder/cppg_*.py (로컬 전용) 이고,
이 스크립트가 study.html 이 읽는 형식 그대로 cppg_local/cppg_questions.json 과
cppg_local/cppg_summaries.json 을 다시 만든 뒤, .env 의 CPPG_ACCESS_PASSWORD 로
AES-256-GCM 암호문(cppg_questions.enc.js)을 새로 만든다.

    python3 cppg_local_sync.py          # 원본 갱신 + 암호문 재생성
    python3 cppg_local_sync.py --check  # 원본만 대조(파일 수정 없음)

공개 체크아웃(GitHub Actions)에는 exam_builder/cppg_*.py 가 없으므로 이 스크립트는
아무 것도 하지 않고 안내만 출력한다. 빌드(build_study_html.py)는 이 스크립트 없이도
이미 커밋된 암호문을 그대로 쓴다.
"""
import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOCAL_DIR = os.path.join(BASE_DIR, "cppg_local")
EXAM_BUILDER = os.path.join(BASE_DIR, "exam_builder")
sys.path.insert(0, BASE_DIR)
sys.path.insert(0, EXAM_BUILDER)

import cppg_crypto  # noqa: E402
from db_manager import _round_num, _summary_category_code  # noqa: E402


def _subject_id(subject):
    import re
    m = re.match(r"^\s*(\d)", subject or "")
    return int(m.group(1)) if m else 0


def build_questions():
    import cppg_rounds_1_3_questions as r13
    import cppg_round5_questions as r5
    import cppg_ai_privacy_questions as r4

    out = []
    rounds = [(_round_num(rid), rid, items) for rid, items in r13.get_rounds().items()]
    rounds.sort()
    for exam, _rid, items in rounds:
        for q in items:
            out.append({
                "id": f"e{exam}_q{q['question_num']}",
                "exam": exam,
                "exam_name": q["round_name"],
                "subject_id": _subject_id(q["subject"]),
                "subject": q["subject"],
                "prompt": q["prompt"],
                "choices": q["choices"],
                "answer": int(q["answer"]),
                "explanation": q["explanation"],
            })
    ai = r4.get_ai_privacy_questions()
    for num, q in enumerate(ai, 1):
        out.append({
            "id": f"e4_q{num}",
            "exam": 4,
            "exam_name": r4.EXAM_NAME,
            "subject_id": _subject_id(q["subject"]),
            "subject": q["subject"],
            "prompt": q["prompt"],
            "choices": q["choices"],
            "answer": int(q["answer"]),
            "explanation": q["explanation"],
        })
    for q in r5.get_round5_questions():
        out.append({
            "id": f"e5_q{q['question_num']}",
            "exam": 5,
            "exam_name": q["round_name"],
            "subject_id": _subject_id(q["subject"]),
            "subject": q["subject"],
            "prompt": q["prompt"],
            "choices": q["choices"],
            "answer": int(q["answer"]),
            "explanation": q["explanation"],
        })
    return out


CPPG_SUMMARY_TITLE = "CPPG 전 과목 핵심 요약집 125선 (내용별 심층 35선 + 공식 가이드라인 15선 + AI 특강 12선 + 용어·조문 사전 60선 + AI 용어 3선)"
CPPG_SUMMARY_DESC = "개인정보 보호의 이해 / 보호제도 / 라이프사이클 관리 / 보호조치 / 관리체계 5과목 전 범위 핵심정리 35선, 2026년 최신 고시·안내서 기반 공식 가이드라인 15선, 생성형 AI 안내서·AI 기본법·합성데이터·모델 보안을 다루는 AI 개인정보보호 특강 12선, 필수 용어·조문 사전 60선, AI 용어 3선"


def build_summaries():
    import cppg_summary_ext
    data = cppg_summary_ext.get_cppg_summary()
    items = []
    for item in data.get("items", []):
        subject = item.get("category_name", "CPPG 공통")
        items.append({
            "type": item.get("type", "content"),
            "category": _summary_category_code(subject),
            "category_name": subject,
            "title": item.get("title", ""),
            "badge": item.get("badge", ""),
            "points": item.get("points", []),
        })
    return {
        "title": CPPG_SUMMARY_TITLE,
        "description": CPPG_SUMMARY_DESC,
        "summaries": items,
    }


def main():
    if not os.path.exists(EXAM_BUILDER):
        print("exam_builder/ 가 없습니다 — 공개 체크아웃에서는 실행하지 않습니다.")
        return 0
    if not os.path.exists(os.path.join(EXAM_BUILDER, "cppg_rounds_1_3_questions.py")):
        print("exam_builder/cppg_* 원본이 없습니다 — 공개 체크아웃에서는 실행하지 않습니다.")
        return 0

    questions = build_questions()
    summaries = build_summaries()
    print(f"-> CPPG 원본 구성: 문항 {len(questions)} · 요약 {len(summaries['summaries'])}선")

    if "--check" in sys.argv:
        old_q = None
        path = os.path.join(LOCAL_DIR, "cppg_questions.json")
        if os.path.exists(path):
            old_q = json.load(open(path, encoding="utf-8"))
        same = old_q == questions
        print("-> cppg_local/cppg_questions.json", "일치" if same else "불일치(갱신 필요)")
        return 0 if same else 1

    os.makedirs(LOCAL_DIR, exist_ok=True)
    with open(os.path.join(LOCAL_DIR, "cppg_questions.json"), "w", encoding="utf-8") as f:
        json.dump(questions, f, ensure_ascii=False, indent=2)
    with open(os.path.join(LOCAL_DIR, "cppg_summaries.json"), "w", encoding="utf-8") as f:
        json.dump(summaries, f, ensure_ascii=False, indent=2)
    print("-> cppg_local/*.json 갱신 완료")
    result = cppg_crypto.ensure_enc_file(force=True)
    print("-> 암호문:", json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
