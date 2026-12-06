# -*- coding: utf-8 -*-
"""CPPG 5회 100문항 · 저작권 안전 재작성 · study.html 잠금/섞기/한 문제씩 풀기 검증.

검사 항목
1) 데이터(로컬 전용): 회차별 문항 수·과목 배분·정답 분산·오답 선지 품질  — cppg_local/ 원본이 있을 때만
2) 공개 산출물: archive.db·평문 JS·infosec_exam_data.js 에 CPPG 평문이 없고
   cppg_questions.enc.js(AES-256-GCM)만 배포되는지, 암호문이 실제로 열리는지
3) study.html: CPPG 잠금 UI · 문제 섞기 · 한 문제씩 DOM/이벤트 위임/CSP
4) study.html: 학습 진행 초기화(진행률 카드 2단계 인라인 확인) 로직 실행
5) local_profile 화이트리스트 호환(study_view_mode_v1, 세션 전용 키 분리)

공개 체크아웃(GitHub Actions)에는 cppg_local/ 원본도 비밀번호도 없다.
그때는 [1]을 건너뛰고 [2]~[4]로 "평문 없이 잠겨서 배포됐는지"를 검증한다.

실행: python3 tests/test_study_features.py
"""
import collections
import importlib.util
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
SKIPPED = []


def check(name, cond, detail=""):
    if cond:
        print(f"  OK   {name}")
    else:
        print(f"  FAIL {name} {detail}")
        FAILED.append(name)


def skip(name, why):
    print(f"  SKIP {name} ({why})")
    SKIPPED.append(name)


def load_module(name):
    path = os.path.join(ROOT, "exam_builder", name + ".py")
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def has_local_sources():
    return all(os.path.exists(os.path.join(ROOT, "exam_builder", name + ".py")) for name in
               ("cppg_rounds_1_3_questions", "cppg_round5_questions", "cppg_ai_privacy_questions"))


def load_cppg_payload():
    """로컬 원본 → 없으면 .env 비밀번호로 암호문 복호화 → 둘 다 없으면 None."""
    import cppg_crypto
    payload = cppg_crypto.load_local_payload()
    if payload:
        return payload, "local"
    envelope = cppg_crypto.read_enc_file()
    password = cppg_crypto.get_password()
    if envelope and password:
        return cppg_crypto.decrypt_envelope(envelope, password), "decrypted"
    return None, None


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
    print("[1] 데이터 모듈 (로컬 전용 원본)")
    if not has_local_sources():
        skip("데이터 모듈", "exam_builder/cppg_* 원본 없음(공개 체크아웃)")
        return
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


WEAK_DISTRACTOR = re.compile(
    r"(무방하다|무관하다|관계없다|관계가 없다|필요가 없다|필요 없다|불필요하다|"
    r"충분하다|충분히 가능하다|문제가 없다|문제없다|전혀 아니다|아무런 영향이 없다|"
    r"자유롭게 할 수 있다|언제든지 할 수 있다)"
)
WEAK_DISTRACTOR_MAX_RATIO = 0.03


def test_distractor_quality():
    """단순 소거용 어미(무방하다·필요 없다 등) 비율 상한 검증."""
    print("[1-b] 오답 선지 품질 (로컬 전용 원본)")
    if not has_local_sources():
        skip("오답 선지 품질", "exam_builder/cppg_* 원본 없음(공개 체크아웃)")
        return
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


def test_public_artifacts():
    print("[2] 공개 산출물 — CPPG 평문 없음 · 암호문만 배포")
    db_path = os.path.join(ROOT, "archive.db")
    if os.path.exists(db_path):
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        counts = dict(cur.execute(
            "SELECT round_id, COUNT(*) FROM study_questions WHERE category='cppg' GROUP BY round_id").fetchall())
        check("archive.db CPPG 평문 0문항", sum(counts.values()) == 0, str(counts))
        sums = cur.execute("SELECT COUNT(*) FROM study_summaries WHERE category='cppg'").fetchone()[0]
        check("archive.db CPPG 요약 평문 0선", sums == 0, f"{sums}선")
        noncppg = cur.execute("SELECT COUNT(*) FROM study_questions WHERE category != 'cppg'").fetchone()[0]
        check("archive.db 공개 종목 문항 보존", noncppg == 337, f"{noncppg}문항")
        conn.close()
    else:
        skip("archive.db 검사", "archive.db 없음")

    for name in ("cppg_questions.js", "cppg_questions.json"):
        check(f"평문 {name} 미배포", not os.path.exists(os.path.join(ROOT, name)), "파일 잔존")

    exam_js = os.path.join(ROOT, "infosec_exam_data.js")
    with open(exam_js, encoding="utf-8") as f:
        exam_text = f.read()
    check("infosec_exam_data.js CPPG 요약 평문 없음", "CPPG_SUMMARY_DATA" not in exam_text, "블록 잔존")
    for token in ("INFOSEC_WRITTEN_DATA", "INFOSEC_PRACTICAL_DATA", "ISMSP_AUDITOR_DATA"):
        check(f"infosec_exam_data.js {token} 보존", token in exam_text, "누락")

    enc_path = os.path.join(ROOT, "cppg_questions.enc.js")
    check("cppg_questions.enc.js 존재", os.path.exists(enc_path), "파일 없음")
    if not os.path.exists(enc_path):
        return
    raw = open(enc_path, encoding="utf-8").read()
    prefix = "window.CPPG_ENC = "
    check("cppg_questions.enc.js 형식", raw.startswith(prefix), raw[:32])
    envelope = json.loads(raw[len(prefix):].strip().rstrip(";"))
    check("PBKDF2-SHA256 · 600000회", envelope.get("kdf") == "PBKDF2-SHA256" and int(envelope.get("iter") or 0) >= 600000,
          str(envelope.get("iter")))
    check("암호문만 포함(평문 없음)",
          not any(m in raw for m in ('"prompt"', '"choices"', '"explanation"', "window.ALL_QUESTIONS =")),
          "평문 흔적")
    check("암호문 길이", len(envelope.get("ct") or "") > 10000, len(envelope.get("ct") or ""))

    payload, source = load_cppg_payload()
    if payload is None:
        skip("복호화 검증", "로컬 원본·비밀번호 없음(공개 체크아웃) — 구조만 확인")
        return
    questions = payload.get("questions") or []
    summaries = ((payload.get("summaries") or {}).get("summaries")) or []
    print(f"  INFO CPPG payload 출처: {source}")
    check("암호문 문항 수", len(questions) == 430, f"{len(questions)}문항")
    check("암호문 요약 수", len(summaries) == 125, f"{len(summaries)}선")
    check("암호문 문항 수 메타 일치", (envelope.get("counts") or {}).get("questions") == len(questions),
          str(envelope.get("counts")))
    ids = [q["id"] for q in questions]
    check("문항 id 유일", len(ids) == len(set(ids)), "id 중복")
    check("5회 e5_q100 포함", "e5_q100" in ids, "5회 id 누락")
    bad = [q["id"] for q in questions
           if not str(q.get("prompt") or "").strip() or len(q.get("choices") or []) not in (4, 5)
           or not isinstance(q.get("answer"), int) or not 1 <= q["answer"] <= len(q.get("choices") or [])]
    check("문항 지문·선지·정답 온전", not bad, bad[:3])
    by_round = collections.Counter(q.get("exam") for q in questions)
    check("회차별 문항 수", by_round.get(1) == 100 and by_round.get(2) == 100 and by_round.get(3) == 100
          and by_round.get(4) == 30 and by_round.get(5) == 100, str(dict(by_round)))

    # 암호문 재현성: 원본이 있으면 서명(src)이 현재 원본과 같아야 한다(빌드가 오래되지 않았는지)
    import cppg_crypto
    local_payload = cppg_crypto.load_local_payload()
    if local_payload is not None:
        check("암호문이 로컬 원본과 동기", envelope.get("src") == cppg_crypto.payload_fingerprint(local_payload),
              "원본 변경 후 빌드 필요")
        try:
            cppg_crypto.decrypt_envelope(envelope, "definitely-wrong-password")
            check("잘못된 비밀번호 거부", False, "복호화 성공")
        except Exception:
            check("잘못된 비밀번호 거부", True)


class StudyPage(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.actions = collections.Counter()
        self.inline_handlers = []
        self.scripts = []
        self.script_srcs = []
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
        if tag == "script" and "src" in a:
            self.script_srcs.append(a["src"])

    def handle_endtag(self, tag):
        if tag == "script" and self._in_script:
            self._in_script = False
            self.scripts.append("".join(self._buf))

    def handle_data(self, data):
        if self._in_script:
            self._buf.append(data)


def read_study():
    with open(os.path.join(ROOT, "study.html"), encoding="utf-8") as f:
        html = f.read()
    p = StudyPage()
    p.feed(html)
    return html, p


def test_study_html():
    print("[3] study.html CPPG 잠금 · 문제 섞기 · 한 문제씩 풀기")
    html, p = read_study()

    # 잠금 UI
    for el_id in ("cppgLock", "cppgLockForm", "cppgLockInput", "cppgLockBtn", "cppgLockStatus"):
        check(f"잠금 DOM #{el_id}", el_id in p.ids, "없음")
    check("잠금 입력은 password 타입", 'id="cppgLockInput"' in html and 'type="password"' in html, "없음")
    check("잠금 패널 기본 숨김", re.search(r'id="cppgLock"[^>]*\shidden', html) is not None, "hidden 없음")
    check("암호문 스크립트 로드", any("cppg_questions.enc.js" in s for s in p.script_srcs), str(p.script_srcs))
    check("평문 스크립트 미참조", not any(s.startswith("cppg_questions.js") for s in p.script_srcs), str(p.script_srcs))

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

    for token in ("decryptCppgData", "crypto.subtle", "PBKDF2", "AES-GCM", "cppgDataReady",
                  "showCppgLock", "tryUnlockCppg", "study_cppg_pass_v1"):
        check(f"잠금 JS {token}", token in js, "누락")
    check("CPPG 선택 시 잠금 게이트", "currentCategory === 'cppg' && !cppgDataReady()" in js, "게이트 없음")
    check("비밀번호 입력 Enter 제출", 'cppgLockForm.addEventListener(\'submit\'' in js, "submit 미연결")
    check("오입력 안내", "비밀번호가 맞지 않습니다" in js, "안내 없음")
    check("복습 기록 보호(잠긴 동안 삭제 금지)", "if (cppgDataReady()) {\n        Object.keys(reviewStore.items)" in js
          or "CPPG가 잠겨 있어" in js, "가드 없음")

    check("5회 버튼 존재", "5회 실전 모의고사 (100문항)" in html, "없음")
    check("430제 라벨", "전체 430제" in html, "없음")
    check("이모지 미사용", not re.search(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", html), "이모지 발견")
    check("한 문제씩 문구", "한 문제씩" in html, "없음")
    check("문제 섞기 문구", "문제 섞기" in html and "다시 섞기" in html, "없음")


def run_js_function_tests():
    """셔플·초기화 순수 로직 실행 검증(quickjs 있을 때만)."""
    try:
        import quickjs  # noqa: F401
    except ImportError:
        skip("로직 실행 검증", "quickjs 없음")
        return
    import quickjs
    html, p = read_study()
    js = "\n".join(p.scripts)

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
    html, p = read_study()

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
    m_keys = re.search(r"const STUDY_RESET_KEYS = \[(.*?)\];", js, re.S)
    keys_text = m_keys.group(1) if m_keys else ""
    for key in ("study_user_answers_v4", "study_bookmarks_v1", "study_review_queue_v1", "study_view_mode_v1"):
        check(f"초기화 키 {key}", key in keys_text, "누락")
    check("전체 초기화는 localStorage.removeItem", "localStorage.removeItem(key)" in js, "미구현")


def test_local_profile():
    print("[4] local_profile 화이트리스트")
    import local_profile
    keys = {row[0] for row in local_profile.ENTRIES}
    check("study_view_mode_v1 등록", "study_view_mode_v1" in keys, "미등록")
    for key in ("study_user_answers_v4", "study_bookmarks_v1", "study_review_queue_v1"):
        check(f"{key} 유지", key in keys, "삭제됨")
    check("세션 전용 CPPG 비밀번호는 백업 대상 아님", "study_cppg_pass_v1" in local_profile.SESSION_ONLY_KEYS,
          "SESSION_ONLY_KEYS 누락")
    check("세션 전용 키는 화이트리스트에 없음", "study_cppg_pass_v1" not in keys, "백업 대상에 들어감")


def main():
    test_data_modules()
    test_distractor_quality()
    test_public_artifacts()
    test_study_html()
    run_js_function_tests()
    test_study_reset()
    test_local_profile()
    print()
    if FAILED:
        print(f"[실패] {len(FAILED)}건: {FAILED}")
        return 1
    print(f"[통과] 모든 검사 통과 (건너뛴 항목 {len(SKIPPED)}개)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
