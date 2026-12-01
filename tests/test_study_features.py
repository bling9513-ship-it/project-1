# -*- coding: utf-8 -*-
"""CPPG 5회 100문항 · 1~3회 저작권 안전 재작성 · study.html 문제 섞기/한 문제씩 풀기 검증.

검사 항목
1) 데이터: 회차별 문항 수·과목 배분·문항 번호 연속성
2) 저작권 안전: 회차 간 지문 중복 없음, PDF 추출 흔적(줄바꿈 이물질) 없음, 지문 길이 하한
3) 정답 분산: r1·r2·r3·r5 각 1~5번 20문항
4) DB/JSON/JS 동기화: archive.db ↔ cppg_questions.json ↔ cppg_questions.js ↔ study.html
5) study.html: 문제 섞기·한 문제씩 DOM/이벤트 위임/CSP 인라인 핸들러 부재, Fisher-Yates 로직 실행
6) study.html: 학습 진행 초기화(진행률 카드 2단계 인라인 확인) DOM·이벤트 위임·실제 초기화 로직 실행
7) local_profile 화이트리스트 호환(study_view_mode_v1)

실행: python3 tests/test_study_features.py
"""
import collections
import json
import os
import re
import sqlite3
import sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "exam_builder"))

FAILED = []


def check(name, cond, detail=""):
    if cond:
        print(f"  OK   {name}")
    else:
        print(f"  FAIL {name} {detail}")
        FAILED.append(name)


def load_module(name):
    import importlib.util
    path = os.path.join(ROOT, "exam_builder", name + ".py")
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def norm_prompt(text):
    return re.sub(r"[^0-9a-zA-Z가-힣]", "", text or "")


def trigrams(text):
    t = norm_prompt(text)
    return {t[i:i + 3] for i in range(len(t) - 2)}


def similarity(a, b):
    ta, tb = trigrams(a), trigrams(b)
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / len(ta | tb)


def test_data_modules():
    print("[1] 데이터 모듈")
    r13 = load_module("cppg_rounds_1_3_questions")
    r5 = load_module("cppg_round5_questions")
    rounds = r13.get_rounds()
    r5q = r5.get_round5_questions()

    check("회차 구성(r1~r3)", sorted(rounds) == ["r1", "r2", "r3"], str(sorted(rounds)))
    expected_subjects = {
        "1과목: 개인정보보호의 이해": 10,
        "2과목: 개인정보보호 제도": 20,
        "3과목: 개인정보 라이프사이클 관리": 25,
        "4과목: 개인정보의 보호조치": 30,
        "5과목: 개인정보 관리체계": 15,
    }
    for key, items in list(rounds.items()) + [("r5", r5q)]:
        check(f"{key} 100문항", len(items) == 100, f"{len(items)}문항")
        subs = collections.Counter(q["subject"] for q in items)
        check(f"{key} 과목 배분", dict(subs) == expected_subjects, str(dict(subs)))
        nums = [q["question_num"] for q in items]
        check(f"{key} 문항 번호 연속", nums == list(range(1, 101)), "번호 불연속")
        check(f"{key} 5지선다", all(len(q["choices"]) == 5 for q in items), "선지 수 이상")
        check(f"{key} 해설 존재", all(len(q["explanation"]) >= 40 for q in items), "해설 누락")
        dist = collections.Counter(q["answer"] for q in items)
        check(f"{key} 정답 1~5번 균등", all(dist.get(i, 0) == 20 for i in range(1, 6)), str(dict(dist)))

    prompts = []
    for key, items in list(rounds.items()) + [("r5", r5q)]:
        prompts += [(key, q["prompt"]) for q in items]
    check("전체 400문항 지문 유일", len(prompts) == len({p for _, p in prompts}), "중복 지문 있음")

    # 유사 지문(베끼기) 점검: 회차를 넘어 0.8 이상 유사하면 재작성 대상
    worst = (0.0, None, None)
    for i in range(len(prompts)):
        for j in range(i + 1, len(prompts)):
            if prompts[i][0] == prompts[j][0]:
                continue
            s = similarity(prompts[i][1], prompts[j][1])
            if s > worst[0]:
                worst = (s, prompts[i], prompts[j])
    check("회차 간 지문 유사도 0.8 미만", worst[0] < 0.8, f"최대 {worst[0]:.2f}")

    # PDF 추출 흔적: 스크립트 내 설명에 남은 줄바꿈 이물질·연속 공백·깨진 조사
    # PDF 추출본은 문장 중간 줄바꿈이 "\\n" 이스케이프로 남거나 단어 사이가 벌어졌다.
    artifacts = [p for _, p in prompts
                 if "\\n" in p or "  " in p or p != p.strip()]
    check("지문에 PDF 줄바꿈 이물질 없음", not artifacts, str(artifacts[:2]))

    r4 = load_module("cppg_ai_privacy_questions").get_ai_privacy_questions()
    r4_prompts = {norm_prompt(q.get("prompt", "")) for q in r4}
    overlap = [p for _, p in prompts if norm_prompt(p) in r4_prompts]
    check("4회(AI 특강) 지문과 중복 없음", not overlap, str(overlap[:2]))


WEAK_DISTRACTOR = re.compile(
    r"(무방하다|무관하다|관계없다|관계가 없다|필요가 없다|필요 없다|불필요하다|"
    r"충분하다|충분히 가능하다|문제가 없다|문제없다|전혀 아니다|아무런 영향이 없다|"
    r"자유롭게 할 수 있다|언제든지 할 수 있다)"
)
WEAK_DISTRACTOR_MAX_RATIO = 0.03


def test_distractor_quality():
    """단순 소거용 어미(무방하다·필요 없다 등) 비율 상한 검증."""
    print("[1-b] 오답 선지 품질")
    r13 = load_module("cppg_rounds_1_3_questions")
    r5 = load_module("cppg_round5_questions")
    items = []
    for _, round_items in r13.get_rounds().items():
        items += round_items
    items += r5.get_round5_questions()

    choices = [c for q in items for c in q["choices"]]
    weak = [c for c in choices if WEAK_DISTRACTOR.search(c)]
    ratio = len(weak) / len(choices) if choices else 0
    check("단순 소거용 선지 비율 3% 이하",
          ratio <= WEAK_DISTRACTOR_MAX_RATIO,
          "%.1f%% (%d/%d) 예: %s" % (ratio * 100, len(weak), len(choices), weak[:1]))

    avg_len = sum(len(c) for c in choices) / len(choices) if choices else 0
    check("선지 평균 길이 25자 이상(서술형 선지)", avg_len >= 25, "%.1f자" % avg_len)

    styles = collections.Counter(q.get("style", "-") for q in items)
    check("<보기> 조합형 40문항 이상", styles.get("bogi", 0) >= 40, str(dict(styles)))
    check("실무 시나리오형 80문항 이상", styles.get("scenario", 0) >= 80, str(dict(styles)))


def test_db_and_exports():
    print("[2] DB·JSON·JS 동기화")
    conn = sqlite3.connect(os.path.join(ROOT, "archive.db"))
    cur = conn.cursor()
    counts = dict(cur.execute(
        "SELECT round_id, COUNT(*) FROM study_questions WHERE category='cppg' GROUP BY round_id").fetchall())
    check("archive.db cppg 총 430문항", sum(counts.values()) == 430, str(counts))
    check("archive.db r5 100문항", counts.get("r5") == 100, str(counts))
    total = cur.execute("SELECT COUNT(*) FROM study_questions").fetchone()[0]
    check("archive.db 전체 767문항", total == 767, f"{total}문항")

    subjects_r5 = dict(cur.execute(
        "SELECT subject, COUNT(*) FROM study_questions WHERE category='cppg' AND round_id='r5' "
        "GROUP BY subject").fetchall())
    check("r5 과목 5종 구성", len(subjects_r5) == 5, str(subjects_r5))

    for rnd in ("r1", "r2", "r3", "r5"):
        dist = dict(cur.execute(
            "SELECT answer, COUNT(*) FROM study_questions WHERE category='cppg' AND round_id=? "
            "GROUP BY answer", (rnd,)).fetchall())
        check(f"db {rnd} 정답 분산", all(dist.get(str(i), 0) == 20 for i in range(1, 6)), str(dist))

    empty = cur.execute("SELECT COUNT(*) FROM study_questions WHERE category='cppg' "
                        "AND (prompt IS NULL OR TRIM(prompt)='' OR choices IN ('[]',''))").fetchone()[0]
    check("빈 지문·빈 선지 없음", empty == 0, f"{empty}건")
    conn.close()

    with open(os.path.join(ROOT, "cppg_questions.json"), encoding="utf-8") as f:
        js_items = json.load(f)
    check("cppg_questions.json 430문항", len(js_items) == 430, f"{len(js_items)}문항")
    ids = [q["id"] for q in js_items]
    check("cppg_questions.json id 유일", len(ids) == len(set(ids)), "id 중복")
    check("cppg_questions.json e5_q100 포함", "e5_q100" in ids, "5회 id 누락")

    with open(os.path.join(ROOT, "cppg_questions.js"), encoding="utf-8") as f:
        js_text = f.read()
    m = re.search(r"window\.ALL_QUESTIONS = (\[.*\]);", js_text, re.S)
    check("cppg_questions.js 파싱", bool(m), "window.ALL_QUESTIONS 없음")
    if m:
        data = json.loads(m.group(1))
        check("cppg_questions.js 430문항", len(data) == 430, f"{len(data)}문항")
        check("cppg_questions.js id 순서 일치", [q["id"] for q in data] == ids, "순서 불일치")


class StudyPage(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.actions = collections.Counter()
        self.inline_handlers = []
        self.scripts = []
        self._in_script = False
        self._buf = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if a.get("data-action"):
            self.actions[a["data-action"]] += 1
        for k in a:
            if k.startswith("on"):
                self.inline_handlers.append((tag, k))
        if tag == "script" and "src" not in a:
            self._in_script = True
            self._buf = []

    def handle_endtag(self, tag):
        if tag == "script" and self._in_script:
            self._in_script = False
            self.scripts.append("".join(self._buf))

    def handle_data(self, data):
        if self._in_script:
            self._buf.append(data)


def test_study_html():
    print("[3] study.html 문제 섞기 · 한 문제씩 풀기")
    with open(os.path.join(ROOT, "study.html"), encoding="utf-8") as f:
        html = f.read()
    p = StudyPage()
    p.feed(html)

    for el_id in ("quizToolbar", "viewAllBtn", "viewFocusBtn", "btnShuffle", "btnReshuffle",
                  "focusNavTop", "focusNavBottom", "focusProgressTop", "focusProgressBottom",
                  "questionsList"):
        check(f"DOM #{el_id}", el_id in p.ids, "없음")
    for action in ("view-mode", "shuffle-toggle", "shuffle-again", "focus-prev", "focus-next"):
        check(f"data-action {action}", p.actions[action] >= 1, "없음")

    check("인라인 이벤트 핸들러 없음(CSP)", not p.inline_handlers, str(p.inline_handlers[:2]))

    js = "\n".join(p.scripts)
    for token in ("fisherYates", "applyShuffleOrder", "collectQuizList", "updateFocusNav",
                  "moveStudyFocus", "toggleStudyShuffle", "reshuffleStudyQuestions", "ArrowLeft", "ArrowRight"):
        check(f"JS {token}", token in js, "누락")
    check("셔플은 Fisher-Yates 순회", "for (let i = a.length - 1; i > 0; i--)" in js, "구현 확인 불가")
    check("5회 버튼 존재", "5회 실전 모의고사 (100문항)" in html, "없음")
    check("430제 라벨", "전체 430제" in html, "없음")
    check("이모지 미사용", not re.search(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", html), "이모지 발견")
    check("한 문제씩 문구", "한 문제씩" in html, "없음")
    check("문제 섞기 문구", "문제 섞기" in html and "다시 섞기" in html, "없음")

    # 순수 로직 실행 검증: 파일에서 함수 본문을 그대로 떼어 quickjs 로 돌린다.
    try:
        import quickjs
    except ImportError:
        print("  SKIP quickjs 없음(로직 실행 검증 생략)")
        return
    m = re.search(r"function fisherYates\(arr\) \{.*?\n    \}", js, re.S)
    m2 = re.search(r"function applyShuffleOrder\(list\) \{.*?\n    \}", js, re.S)
    check("셔플 함수 추출", bool(m and m2), "추출 실패")
    if m and m2:
        ctx = quickjs.Context()
        ctx.eval("var shuffleOn = true; var shuffleOrder = {}; function shuffleScopeKey(){return 'x';}")
        ctx.eval(m.group(0))
        ctx.eval(m2.group(0))
        ids = json.dumps([f"q{i}" for i in range(1, 51)])
        res = ctx.eval(f"""
          (function () {{
            var list = {ids}.map(function (id) {{ return {{ id: id }}; }});
            var out1 = fisherYates(list).map(function (q) {{ return q.id; }});
            shuffleOrder['x'] = out1;
            var ordered = applyShuffleOrder(list).map(function (q) {{ return q.id; }});
            var sameSet = list.length === ordered.length && list.every(function (q) {{ return ordered.indexOf(q.id) >= 0; }});
            return JSON.stringify({{ unique: new Set(out1).size, changed: out1.join() !== list.map(function(q){{return q.id;}}).join(), orderedMatches: ordered.join() === out1.join(), sameSet: sameSet }});
          }})()
        """)
        r = json.loads(res)
        check("셔플 후 문항 집합 보존", r["sameSet"] and r["unique"] == 50, str(r))
        check("셔플 순서가 실제로 뒤섞임", r["changed"], str(r))
        check("셔플 순서 유지(재렌더)", r["orderedMatches"], str(r))


def test_study_reset():
    print("[3-b] study.html 학습 진행 초기화(2단계 인라인 확인)")
    with open(os.path.join(ROOT, "study.html"), encoding="utf-8") as f:
        html = f.read()
    p = StudyPage()
    p.feed(html)

    # 진행률 카드 안에 초기화 버튼과 확인 패널이 있어야 한다.
    start = html.find('id="studyProgress"')
    end = html.find('</section>', start)
    card = html[start:end] if start >= 0 else ""
    check("진행률 카드 존재", bool(card), "#studyProgress 없음")
    for el_id in ("studyResetToggle", "studyResetPanel", "studyResetRoundTitle",
                  "studyResetRoundDesc", "studyResetAllDesc", "studyResetStatus"):
        check(f"진행률 카드 안 #{el_id}", f'id="{el_id}"' in card, "카드 밖 또는 없음")
    check("진행 초기화 문구", "진행 초기화" in card, "없음")
    check("회차/전체 선택 버튼 2개", len(re.findall(r'data-action="reset-scope"\s+data-scope="(?:round|all)"', card)) == 2,
          str(re.findall(r'data-scope="(round|all)"', card)))
    check("취소 버튼", 'data-action="reset-cancel"' in card, "없음")
    check("초기화 패널은 기본 숨김", re.search(r'id="studyResetPanel"[^>]*\shidden', card) is not None, "hidden 없음")
    check("트리거 aria-expanded/aria-controls",
          re.search(r'id="studyResetToggle"[^>]*aria-expanded="false"[^>]*aria-controls="studyResetPanel"', card) is not None
          or re.search(r'id="studyResetToggle"[^>]*aria-controls="studyResetPanel"[^>]*aria-expanded="false"', card) is not None,
          "접근성 속성 누락")
    for action in ("reset-open", "reset-scope", "reset-cancel"):
        check(f"data-action {action}", p.actions[action] >= 1, "없음")
    check("인라인 이벤트 핸들러 없음(CSP)", not p.inline_handlers, str(p.inline_handlers[:2]))
    check("브라우저 confirm 미사용", "confirm(" not in html, "window.confirm 잔류")

    js = "\n".join(p.scripts)
    for token in ("scopeQuestionIds", "clearStudyRecords", "refreshStudyResetScope",
                  "applyStudyReset", "toggleStudyResetPanel", "closeStudyResetPanel",
                  "window.toggleStudyResetPanel", "window.applyStudyReset", "window.closeStudyResetPanel"):
        check(f"JS {token}", token in js, "누락")
    # local_profile.py 와 같은 localStorage 키를 그대로 사용해야 '내 기록' 모달과 호환된다.
    m_keys = re.search(r"const STUDY_RESET_KEYS = \[(.*?)\];", js, re.S)
    keys_text = m_keys.group(1) if m_keys else ""
    for key in ("study_user_answers_v4", "study_bookmarks_v1", "study_review_queue_v1", "study_view_mode_v1"):
        check(f"초기화 키 {key}", key in keys_text, "누락")
    check("전체 초기화는 localStorage.removeItem", "localStorage.removeItem(key)" in js, "미구현")

    try:
        import quickjs
    except ImportError:
        print("  SKIP quickjs 없음(초기화 로직 실행 검증 생략)")
        return
    m_scope = re.search(r"function scopeQuestionIds\(questions, exam\) \{.*?\n    \}", js, re.S)
    m_clear = re.search(r"function clearStudyRecords\(state, ids, wipeAll\) \{.*?\n    \}", js, re.S)
    check("초기화 함수 추출", bool(m_scope and m_clear), "추출 실패")
    if not (m_scope and m_clear):
        return

    ctx = quickjs.Context()
    ctx.eval(m_scope.group(0))
    ctx.eval(m_clear.group(0))
    res = ctx.eval("""
      (function () {
        var questions = [
          { id: 'e5_q1', exam: 5 }, { id: 'e5_q2', exam: 5 },
          { id: 'e1_q1', exam: 1 }, { id: 'e1_q2', exam: 1 }
        ];
        var r5ids = scopeQuestionIds(questions, 5);
        var allIds = scopeQuestionIds(questions, 0);
        var state = {
          userAnswers: { e5_q1: { isCorrect: true }, e5_q2: { isCorrect: false }, e1_q1: { isCorrect: true } },
          bookmarks: { e5_q2: true, e1_q2: true },
          items: { e5_q2: { stage: 0 }, e1_q1: { stage: 1 } },
          dismissed: { e5_q2: true, e1_q1: true }
        };
        var round = clearStudyRecords(state, r5ids, false);
        var wipe = clearStudyRecords(state, [], true);
        return JSON.stringify({
          r5ids: r5ids,
          allIds: allIds,
          roundAnswers: Object.keys(round.userAnswers).sort(),
          roundBookmarks: Object.keys(round.bookmarks).sort(),
          roundItems: Object.keys(round.items).sort(),
          roundDismissed: Object.keys(round.dismissed).sort(),
          wipeCounts: [Object.keys(wipe.userAnswers).length, Object.keys(wipe.bookmarks).length,
                       Object.keys(wipe.items).length, Object.keys(wipe.dismissed).length],
          originalAnswers: Object.keys(state.userAnswers).length,
          originalItems: Object.keys(state.items).length
        });
      })()
    """)
    r = json.loads(res)
    check("회차 범위는 그 회차 문항만", r["r5ids"] == ["e5_q1", "e5_q2"], str(r["r5ids"]))
    check("전체(0) 범위는 종목 전체 문항", sorted(r["allIds"]) == ["e1_q1", "e1_q2", "e5_q1", "e5_q2"], str(r["allIds"]))
    check("현재 회차만 초기화: 그 회차 풀이 삭제", r["roundAnswers"] == ["e1_q1"], str(r["roundAnswers"]))
    check("현재 회차만 초기화: 그 회차 북마크 삭제", r["roundBookmarks"] == ["e1_q2"], str(r["roundBookmarks"]))
    check("현재 회차만 초기화: 그 회차 복습 큐 삭제", r["roundItems"] == ["e1_q1"], str(r["roundItems"]))
    check("현재 회차만 초기화: 그 회차 제외 처리만 삭제", r["roundDismissed"] == ["e1_q1"], str(r["roundDismissed"]))
    check("현재 회차만 초기화: 다른 회차 기록 보존",
          r["roundAnswers"] == ["e1_q1"] and r["roundBookmarks"] == ["e1_q2"] and r["roundItems"] == ["e1_q1"],
          "다른 회차 기록 손실")
    check("시험공부 전체 초기화: 풀이·북마크·복습·제외 전부 0", r["wipeCounts"] == [0, 0, 0, 0], str(r["wipeCounts"]))
    check("원본 상태는 변경하지 않음(순수 함수)",
          r["originalAnswers"] == 3 and r["originalItems"] == 2,
          f"{r['originalAnswers']} / {r['originalItems']}")


def test_local_profile():
    print("[4] local_profile 화이트리스트")
    import local_profile
    keys = {row[0] for row in local_profile.ENTRIES}
    check("study_view_mode_v1 등록", "study_view_mode_v1" in keys, "미등록")
    for key in ("study_user_answers_v4", "study_bookmarks_v1", "study_review_queue_v1"):
        check(f"{key} 유지", key in keys, "삭제됨")


def main():
    test_data_modules()
    test_distractor_quality()
    test_db_and_exports()
    test_study_html()
    test_study_reset()
    test_local_profile()
    print()
    if FAILED:
        print(f"[실패] {len(FAILED)}건: {FAILED}")
        return 1
    print("[통과] 모든 검사 통과")
    return 0


if __name__ == "__main__":
    sys.exit(main())
