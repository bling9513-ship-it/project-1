#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""수집 데이터 품질 검증 통합 러너.

한 번의 실행으로 아래를 묶어 확인한다.
  1) 퍼즐·워게임 회귀 테스트
       tests/test_mission_puzzles.py · tests/test_seat_puzzles.py · tests/test_load_puzzles.py
       · tests/test_hangul_puzzles.py · tests/test_cards_data.py · tests/test_wash_data.py
       · tests/test_recycle_data.py · tests/test_food_data.py · tests/test_grocery_data.py
       · tests/test_paymeter_logic.py · tests/test_subway_data.py · tests/test_basket_mission.py
       · tests/test_mystery90_puzzles.py · tests/test_movein_report.py · tests/test_nearby_data.py
       · tests/test_market_data.py (증시 이슈: 기사·장 상태·일정·브리핑)
       · tests/test_wargame_rotate.py · tests/test_wargame_spread.py
       · tests/test_job_dedup.py · tests/test_job_dedup_active.py · tests/test_location_normalize.py
       · tests/test_experience_normalize.py (경력 정규화·현황 바·경력 필터)
       · tests/test_deadline_expiry.py (KST 자정 경과·빌드 기준일 불일치 시 마감 공고 정리)
       · tests/test_chart_synthetic.py (차트 추리실 합성 OHLCV·정답·해설 무결성)
       · tests/test_security_reference.py (점검 백과사전 22항목·오픈소스 툴 7·판별 패턴 3·샘플 위생·tools 상호 링크)
       · tests/test_incidents.py (보안사고 42건 근거·날짜 정밀도·처분 단계·검색/연도 접기·수집기 폴백·SVG/표 집계)
       · tests/test_local_profile.py (무서버 내 기록: 키 화이트리스트·백업 코드·오염 차단·32페이지 주입)
       · tests/test_cve_streams.py (실시간 공식 스트림: CVEListV5 delta·ENISA EUVD·Google OSV·NVD lastMod 보강)
       · tests/test_cwe_dict.py (MITRE CWE 사전 파싱·한국어 이름·카드 cwe_meta 정합성)
  2) 커밋된 수집 결과(JSON) 무결성
       - 파싱 실패·필수 필드 누락·ID 중복·날짜 형식 오류·미래 시각
       - meta.total 과 실제 건수 불일치
       - 오래된(갱신 누락) 수집 시각 — 경고, 14일 초과는 실패
  3) HTML 에 심긴 데이터와 원본 JSON 의 정합성(빌드 누락 검출)
       index·cve·ai·study·outfit·pick 이 마지막 데이터로 다시 빌드됐는지
  4) archive.db 검사(있을 때만)
       테이블별 ID 중복·필수 값·정답 범위·날짜 형식

CI(GitHub Actions)에는 브라우저가 없고 archive.db 가 없을 수도 있으므로,
커밋된 JSON·HTML·스크립트만으로 동작하고 DB 는 존재할 때만 검사한다.
네트워크는 쓰지 않는다.

실행: python3 tests/check_data_quality.py
      python3 tests/check_data_quality.py --skip-unit-tests   # 빠른 데이터만
"""
import argparse
import json
import os
import re
import sqlite3
import subprocess
import sys
import urllib.parse
from datetime import datetime, timedelta, timezone

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)
KST = timezone(timedelta(hours=9))

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
STAMP_RE = re.compile(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} KST$")
ISO_RE = re.compile(r"^\d{4}-\d{2}-\d{2}([T ]\d{2}:\d{2}(:\d{2})?(Z|[+-]\d{2}:?\d{2})?)?$")
CVE_RE = re.compile(r"^CVE-\d{4}-\d{4,}$")
URL_RE = re.compile(r"^https?://[^\s\"'<>]+$")
SEVERITIES = {"CRITICAL", "HIGH", "MEDIUM", "LOW", "UNKNOWN"}
DEADLINE_STATUS = {"ALWAYS", "D_DAY", "UPCOMING", "URGENT", "WHEN_FILLED"}
STALE_WARN_DAYS = 3
STALE_FAIL_DAYS = 14

failures = []
warnings = []
checks_run = 0


def check(name, cond, detail=""):
    global checks_run
    checks_run += 1
    if not cond:
        failures.append("%s %s" % (name, ("— %s" % detail) if detail else ""))
    return bool(cond)


def warn(name, detail=""):
    warnings.append("%s %s" % (name, ("— %s" % detail) if detail else ""))


def load_json(name):
    path = os.path.join(BASE_DIR, name)
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        check("%s 존재" % name, False, "파일 없음")
    except json.JSONDecodeError as exc:
        check("%s JSON 파싱" % name, False, str(exc))
    return None


def parse_stamp(value):
    """'YYYY-MM-DD HH:MM:SS KST' 또는 KST 생략 형식."""
    if not isinstance(value, str):
        return None
    for fmt in ("%Y-%m-%d %H:%M:%S KST", "%Y-%m-%d %H:%M KST",
                "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M:%S"):
        try:
            return datetime.strptime(value.strip(), fmt).replace(tzinfo=KST)
        except ValueError:
            continue
    return None


def parse_iso(value):
    if not isinstance(value, str) or not ISO_RE.match(value):
        return None
    text = value.replace("Z", "+00:00")
    if " " in text:
        text = text.replace(" ", "T", 1)
    try:
        dt = datetime.fromisoformat(text)
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=KST)


def is_date(value):
    if not isinstance(value, str) or not DATE_RE.match(value):
        return False
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def not_future(dt, slack_days=1):
    return dt is not None and dt <= datetime.now(KST) + timedelta(days=slack_days)


def stale_note(label, dt):
    if dt is None:
        return
    age = (datetime.now(KST) - dt).days
    if age >= STALE_FAIL_DAYS:
        check("%s 갱신" % label, False, "%d일 지남(%s)" % (age, dt.strftime("%m-%d %H:%M")))
    elif age >= STALE_WARN_DAYS:
        warn("%s 갱신" % label, "%d일 지남" % age)


def embedded_json(page, marker):
    """HTML/JS 안에 심긴 `marker` 뒤의 JSON 을 읽는다."""
    path = os.path.join(BASE_DIR, page)
    try:
        with open(path, encoding="utf-8") as f:
            src = f.read()
    except FileNotFoundError:
        return None
    pos = src.find(marker)
    if pos == -1:
        return None
    start = pos + len(marker)
    while start < len(src) and src[start] in " \n\t":
        start += 1
    try:
        data, _ = json.JSONDecoder().raw_decode(src[start:])
    except json.JSONDecodeError:
        return None
    return data


def count_articles(page, css_class):
    path = os.path.join(BASE_DIR, page)
    try:
        with open(path, encoding="utf-8") as f:
            src = f.read()
    except FileNotFoundError:
        return None
    return len(re.findall(r'<article class="%s"' % re.escape(css_class), src))


# ---------------------------------------------------------------- 1) 회귀 테스트
def run_unit_tests():
    scripts = ["tests/test_mission_puzzles.py", "tests/test_seat_puzzles.py", "tests/test_load_puzzles.py",
               "tests/test_hangul_puzzles.py", "tests/test_cards_data.py", "tests/test_wash_data.py",
               "tests/test_recycle_data.py", "tests/test_food_data.py", "tests/test_grocery_data.py",
               "tests/test_paymeter_logic.py", "tests/test_subway_data.py", "tests/test_basket_mission.py",
               "tests/test_mystery90_puzzles.py", "tests/test_movein_report.py", "tests/test_nearby_data.py",
               "tests/test_market_data.py",
               "tests/test_monetization.py",
               "tests/test_wargame_rotate.py", "tests/test_wargame_spread.py",
               "tests/test_job_dedup.py", "tests/test_job_dedup_active.py",
               "tests/test_job_company_alias.py",
               "tests/test_incident_dedup.py",
               "tests/test_cve_alerts_dedupe.py",
               "tests/test_cve_kev_sync.py",
               "tests/test_circl_feed.py",
               "tests/test_cve_streams.py",
               "tests/test_cwe_dict.py",
               "tests/test_location_normalize.py", "tests/test_experience_normalize.py",
               "tests/test_deadline_expiry.py",
               "tests/test_chart_synthetic.py",
               "tests/test_incidents.py",
               "tests/test_local_profile.py",
               "tests/test_outfit_band.py",
               "tests/test_security_reference.py"]
    for script in scripts:
        path = os.path.join(BASE_DIR, script)
        if not os.path.exists(path):
            check("%s 존재" % script, False, "파일 없음")
            continue
        proc = subprocess.run([sys.executable, path], cwd=BASE_DIR, capture_output=True, text=True)
        output = (proc.stdout or "") + (proc.stderr or "")
        tail = output.strip().splitlines()[-1] if output.strip() else ""
        check("%s 통과" % script, proc.returncode == 0, tail[:160])
        print("  [%s] %s · %s" % ("통과" if proc.returncode == 0 else "실패", script, tail[:120]))


# ---------------------------------------------------------------- 2) JSON 무결성
def check_jobs():
    jobs = load_json("jobs.json")
    if jobs is None:
        return
    check("jobs.json 목록", isinstance(jobs, list) and len(jobs) > 0, "건수 %s" % (len(jobs) if isinstance(jobs, list) else "?"))
    if not isinstance(jobs, list):
        return
    seen_title = set()
    exact = 0
    bad_stamp = bad_deadline_status = bad_future = 0
    url_seen = {}
    for job in jobs:
        if not isinstance(job, dict):
            check("jobs.json 항목 형식", False, "dict 아님")
            return
        company = (job.get("company") or "").strip()
        title = (job.get("title") or "").strip()
        url = (job.get("url") or "").strip()
        check("jobs.json 회사·제목", bool(company) and bool(title), repr(title)[:40])
        check("jobs.json URL 형식", bool(URL_RE.match(url)), url[:60])
        key = (company, title, url)
        if key in seen_title:
            exact += 1
        seen_title.add(key)
        url_seen.setdefault(url, set()).add(title)
        status = job.get("deadline_status")
        if status is not None and status not in DEADLINE_STATUS:
            bad_deadline_status += 1
        first, last = parse_stamp(job.get("first_seen_at")), parse_stamp(job.get("last_seen_at"))
        if first is None or last is None:
            bad_stamp += 1
        else:
            if last < first:
                check("jobs.json 수집 시각 순서", False, "%s < %s" % (last, first))
            if not not_future(last):
                bad_future += 1
        dl = job.get("deadline")
        if isinstance(dl, str) and re.match(r"^\u0000", dl):  # 방어적: 제어문자 유입
            check("jobs.json 마감 표기", False, repr(dl)[:40])
    check("jobs.json 중복 항목", exact == 0, "%d건" % exact)
    job_keys = [job.get("job_key") for job in jobs]
    check("jobs.json 공고 키", all(isinstance(k, str) and k for k in job_keys),
          "빈 키 %d건" % sum(1 for k in job_keys if not k))
    check("jobs.json 공고 키 중복", len(set(job_keys)) == len(job_keys),
          "중복 %d건" % (len(job_keys) - len(set(job_keys))))
    check("jobs.json 수집 시각 형식", bad_stamp == 0, "%d건" % bad_stamp)
    check("jobs.json 마감 상태값", bad_deadline_status == 0, "%d건" % bad_deadline_status)
    check("jobs.json 미래 수집 시각", bad_future == 0, "%d건" % bad_future)
    shared = sum(1 for titles in url_seen.values() if len(titles) > 1)
    if shared:
        warn("jobs.json 같은 URL 다른 공고", "%d건(통합 링크 · job_key 로 분리)" % shared)
    stamps = [parse_stamp(j.get("last_seen_at")) for j in jobs]
    stamps = [s for s in stamps if s]
    if stamps:
        stale_note("jobs.json 최근 수집", max(stamps))


def check_cve():
    data = load_json("cve_data.json")
    if not isinstance(data, dict):
        return
    items = data.get("items") or []
    meta = data.get("meta") or {}
    check("cve_data.json 건수", len(items) > 0, "%d건" % len(items))
    check("cve_data.json meta.total", meta.get("total") == len(items), "%s vs %d" % (meta.get("total"), len(items)))
    ids = [str(item.get("cve_id") or "") for item in items]
    check("cve_data.json CVE ID 중복", len(ids) == len(set(ids)), "%d건 중복" % (len(ids) - len(set(ids))))
    bad_id = [i for i in ids if not CVE_RE.match(i)]
    check("cve_data.json CVE ID 형식", not bad_id, bad_id[:3])
    bad_sev = [item.get("cve_id") for item in items if item.get("severity") not in SEVERITIES]
    check("cve_data.json 심각도 값", not bad_sev, bad_sev[:3])
    bad_date = []
    for item in items:
        for field in ("published_at", "kev_date_added", "kev_due_date"):
            value = item.get(field)
            if value in (None, ""):
                continue
            if not is_date(value):
                bad_date.append("%s:%s=%r" % (item.get("cve_id"), field, value))
        updated = item.get("updated_at")
        if updated not in (None, "") and not (is_date(updated) or parse_stamp(updated)):
            bad_date.append("%s:updated_at=%r" % (item.get("cve_id"), updated))
        if not str(item.get("title_ko") or "").strip():
            check("cve_data.json 제목", False, item.get("cve_id"))
    check("cve_data.json 날짜 형식", not bad_date, bad_date[:3])
    collected = parse_stamp(meta.get("collected_at"))
    check("cve_data.json 수집 시각", collected is not None, meta.get("collected_at"))
    if collected:
        check("cve_data.json 미래 수집 시각", not_future(collected), meta.get("collected_at"))
        stale_note("cve_data.json 수집", collected)


def check_ai():
    data = load_json("ai_data.json")
    if not isinstance(data, dict):
        return
    items = data.get("items") or []
    check("ai_data.json 건수", len(items) > 0, "%d건" % len(items))
    check("ai_data.json total", data.get("total") == len(items), "%s vs %d" % (data.get("total"), len(items)))
    keys = [str(item.get("item_key") or "") for item in items]
    check("ai_data.json item_key 중복", len(keys) == len(set(keys)), "%d건" % (len(keys) - len(set(keys))))
    check("ai_data.json item_key 형식", all(keys), "빈 값 있음")
    bad_url = [item.get("item_key") for item in items if not URL_RE.match(str(item.get("url") or ""))]
    check("ai_data.json URL 형식", not bad_url, bad_url[:3])
    bad_date = [item.get("item_key") for item in items
                if item.get("published_at") not in (None, "") and not is_date(str(item.get("published_at"))[:10])]
    check("ai_data.json 발행일 형식", not bad_date, bad_date[:3])
    cats = [c.get("key") for c in (data.get("categories") or []) if isinstance(c, dict)]
    if cats:
        bad_cat = [item.get("item_key") for item in items if item.get("category") not in cats]
        check("ai_data.json 카테고리", not bad_cat, bad_cat[:3])
    updated = parse_stamp(data.get("updated_at"))
    check("ai_data.json 수집 시각", updated is not None, data.get("updated_at"))
    if updated:
        check("ai_data.json 미래 수집 시각", not_future(updated), data.get("updated_at"))
        stale_note("ai_data.json 수집", updated)


def check_chart():
    data = load_json("chart_data.json")
    if not isinstance(data, dict):
        return
    episodes = data.get("episodes") or []
    check("chart_data.json 문항", len(episodes) > 0, "%d건" % len(episodes))
    ids = [e.get("id") for e in episodes]
    check("chart_data.json ID 중복", len(ids) == len(set(ids)), "%d건" % (len(ids) - len(set(ids))))
    for ep in episodes:
        eid = ep.get("id")
        bars = ep.get("bars") or []
        check("chart_data.json 봉 데이터 %s" % eid, len(bars) >= 10, "%d봉" % len(bars))
        if bars:
            keys = []
            for bar in bars:
                if not isinstance(bar, (list, tuple)) or len(bar) < 4:
                    check("chart_data.json 봉 형식 %s" % eid, False, repr(bar)[:40])
                    break
                stamp = bar[0]
                if isinstance(stamp, str) and is_date(stamp[:10]):
                    keys.append(stamp[:10])
                    continue
                try:
                    keys.append(float(stamp))
                except (TypeError, ValueError):
                    check("chart_data.json 봉 시각 %s" % eid, False, repr(stamp))
                    break
            if len(keys) == len(bars):
                check("chart_data.json 봉 정렬 %s" % eid, keys == sorted(keys), "시각 역순")
                check("chart_data.json 봉 중복 시각 %s" % eid, len(set(keys)) == len(keys))
        quiz = ep.get("quiz") or {}
        choices = quiz.get("choices") or []
        check("chart_data.json 선택지 %s" % eid, len(choices) >= 2, "%d개" % len(choices))
        answer = quiz.get("answer")
        check("chart_data.json 정답 범위 %s" % eid,
              isinstance(answer, int) and 0 <= answer < max(len(choices), 1), answer)
        check("chart_data.json 공개 시점 %s" % eid, is_date(ep.get("visible_until")), ep.get("visible_until"))
    generated = parse_iso(data.get("generated_at"))
    check("chart_data.json 생성 시각", generated is not None, data.get("generated_at"))
    if generated:
        check("chart_data.json 미래 생성 시각", not_future(generated), data.get("generated_at"))


def check_cppg_lock():
    """CPPG 는 공개 저장소에 평문으로 나가지 않는다 — 암호문(enc)만 배포된다."""
    enc_path = os.path.join(BASE_DIR, "cppg_questions.enc.js")
    if not os.path.exists(enc_path):
        check("cppg_questions.enc.js 존재", False, "파일 없음")
        return
    raw = open(enc_path, encoding="utf-8").read()
    prefix = "window.CPPG_ENC = "
    check("cppg_questions.enc.js 형식", raw.startswith(prefix), raw[:40])
    if not raw.startswith(prefix):
        return
    try:
        envelope = json.loads(raw[len(prefix):].strip().rstrip(";"))
    except json.JSONDecodeError as exc:
        check("cppg_questions.enc.js JSON", False, str(exc))
        return
    for key in ("v", "kid", "kdf", "iter", "salt", "iv", "ct", "src", "counts"):
        check("cppg_questions.enc.js %s" % key, key in envelope, "누락")
    check("cppg_questions.enc.js PBKDF2 600000회",
          int(envelope.get("iter") or 0) >= 600000, envelope.get("iter"))
    check("cppg_questions.enc.js 암호문", len(str(envelope.get("ct") or "")) > 10000,
          len(str(envelope.get("ct") or "")))
    counts = envelope.get("counts") or {}
    check("cppg_questions.enc.js 문항 수", counts.get("questions") == 430, counts)
    check("cppg_questions.enc.js 요약 수", counts.get("summaries") == 125, counts)
    leaked = [m for m in ('"prompt"', '"choices"', '"explanation"', "window.ALL_QUESTIONS =",
                          "CPPG_SUMMARY_DATA = {") if m in raw]
    check("cppg_questions.enc.js 평문 없음", not leaked, leaked)

    for name in ("cppg_questions.js", "cppg_questions.json"):
        check("%s 미배포" % name, not os.path.exists(os.path.join(BASE_DIR, name)), "평문 파일 잔존")
    exam = os.path.join(BASE_DIR, "infosec_exam_data.js")
    if os.path.exists(exam):
        src = open(exam, encoding="utf-8").read()
        check("infosec_exam_data.js CPPG 요약 평문 없음", "CPPG_SUMMARY_DATA" not in src,
              "CPPG_SUMMARY_DATA 블록 잔존")
    study = os.path.join(BASE_DIR, "study.html")
    if os.path.exists(study):
        src = open(study, encoding="utf-8").read()
        check("study.html 암호문 로드", "cppg_questions.enc.js" in src, "enc 스크립트 없음")
        check("study.html 평문 스크립트 없음", 'src="cppg_questions.js' not in src, "cppg_questions.js 참조")
        check("study.html CPPG 잠금 UI", 'id="cppgLock"' in src and 'id="cppgLockInput"' in src, "잠금 폼 없음")


def check_study():
    check_cppg_lock()
    questions = None
    if os.path.exists(os.path.join(BASE_DIR, "cppg_questions.json")):
        questions = load_json("cppg_questions.json")
    if isinstance(questions, list):
        check("cppg_questions.json 문항", len(questions) > 0, "%d문항" % len(questions))
        ids = [q.get("id") for q in questions]
        check("cppg_questions.json ID 중복", len(ids) == len(set(ids)), "%d건" % (len(ids) - len(set(ids))))
        bad = []
        for q in questions:
            choices = q.get("choices") or []
            try:
                answer = int(q.get("answer"))
            except (TypeError, ValueError):
                answer = None
            if len(choices) < 2:
                bad.append("%s:선택지%d" % (q.get("id"), len(choices)))
            elif answer is None or not 1 <= answer <= len(choices):
                bad.append("%s:정답%s" % (q.get("id"), q.get("answer")))
            elif not str(q.get("prompt") or "").strip():
                bad.append("%s:문제없음" % q.get("id"))
        check("cppg_questions.json 정답·선택지", not bad, bad[:3])

    units = load_json("custom_study.json")
    if isinstance(units, list):
        ids = [u.get("id") for u in units]
        check("custom_study.json ID 중복", len(ids) == len(set(ids)), "%d건" % (len(ids) - len(set(ids))))
        bad = []
        for unit in units:
            for q in unit.get("questions") or []:
                choices = q.get("choices") or []
                try:
                    answer = int(q.get("answer"))
                except (TypeError, ValueError):
                    answer = None
                if len(choices) < 2 or answer is None or not 1 <= answer <= len(choices):
                    bad.append("%s/%s" % (unit.get("id"), q.get("id")))
        check("custom_study.json 정답·선택지", not bad, bad[:3])
        bad_date = [u.get("id") for u in units if not parse_stamp(u.get("created_at"))]
        check("custom_study.json 생성 시각", not bad_date, bad_date[:3])


# ---------------------------------------------------------------- 3) HTML ↔ 데이터
def check_pages():
    jobs = load_json("jobs.json")
    if isinstance(jobs, list):
        embedded = embedded_json("index.html", "const JOBS = ")
        if isinstance(embedded, list):
            check("index.html 공고 수", len(embedded) == len(jobs), "%d vs %d" % (len(embedded), len(jobs)))
            a = {str(j.get("url")) for j in jobs if isinstance(j, dict)}
            b = {str(j.get("url")) for j in embedded if isinstance(j, dict)}
            check("index.html 공고 일치", a == b, "차이 %d건" % len(a ^ b))
        else:
            check("index.html 데이터 블록", False, "const JOBS 파싱 실패")

    cve = load_json("cve_data.json")
    if isinstance(cve, dict):
        embedded = embedded_json("cve.html", "const CVE_ITEMS = ")
        meta = embedded_json("cve.html", "const CVE_META = ")
        items = cve.get("items") or []
        if isinstance(embedded, list):
            check("cve.html CVE 수", len(embedded) == len(items), "%d vs %d" % (len(embedded), len(items)))
            check("cve.html CVE ID 일치",
                  {i.get("cve_id") for i in embedded} == {i.get("cve_id") for i in items},
                  "ID 집합 불일치")
            if isinstance(meta, dict):
                page_stamp = parse_stamp(meta.get("built_at")) or parse_stamp(meta.get("collected_at"))
                data_stamp = parse_stamp((cve.get("meta") or {}).get("collected_at"))
                if page_stamp and data_stamp:
                    check("cve.html 최신 수집 반영", page_stamp >= data_stamp - timedelta(seconds=1),
                          "페이지 %s < 수집 %s" % (page_stamp, data_stamp))
        else:
            check("cve.html 데이터 블록", False, "const CVE_ITEMS 파싱 실패")

    ai = load_json("ai_data.json")
    if isinstance(ai, dict):
        embedded = embedded_json("ai.html", "const AI_ITEMS = ")
        meta = embedded_json("ai.html", "const AI_META = ")
        if isinstance(embedded, list):
            # ai.html 은 DB(archive.db)에서 최근 N건을 렌더링하고, ai_data.json 은 수집 캐시다.
            # 페이지 안에서 메타와 목록이 어긋나지 않는지, 항목 자체가 온전한지를 본다.
            keys = [str(i.get("item_key") or "") for i in embedded]
            check("ai.html item_key 중복", len(keys) == len(set(keys)), "%d건" % (len(keys) - len(set(keys))))
            check("ai.html item_key 값", all(keys), "빈 값 있음")
            bad_url = [k for k, i in zip(keys, embedded) if not URL_RE.match(str(i.get("url") or ""))]
            check("ai.html URL 형식", not bad_url, bad_url[:3])
            if isinstance(meta, dict):
                check("ai.html meta.total", meta.get("total") == len(embedded),
                      "%s vs %d" % (meta.get("total"), len(embedded)))
                stamp = parse_stamp(meta.get("updated_at"))
                check("ai.html 갱신 시각", stamp is not None, meta.get("updated_at"))
                data_stamp = parse_stamp(ai.get("updated_at"))
                if stamp and data_stamp:
                    check("ai.html 최신 수집 반영", stamp >= data_stamp - timedelta(seconds=1),
                          "페이지 %s < 수집 %s" % (meta.get("updated_at"), ai.get("updated_at")))
            else:
                check("ai.html 데이터 블록", False, "const AI_META 파싱 실패")
        else:
            check("ai.html 데이터 블록", False, "const AI_ITEMS 파싱 실패")

    # 학습 데이터: CPPG 는 암호문으로만 배포되므로 평문 JS↔JSON 대조는 하지 않는다.
    units = load_json("custom_study.json")
    if isinstance(units, list):
        js = embedded_json("custom_study.js", "window.CUSTOM_STUDIES = ")
        if isinstance(js, list):
            check("custom_study.js 단원 수", len(js) == len(units), "%d vs %d" % (len(js), len(units)))
        else:
            check("custom_study.js 데이터 블록", False, "window.CUSTOM_STUDIES 파싱 실패")

    # 증시 이슈: market_data.json 과 market.html 에 심긴 JSON 이 같은지
    market = load_json("market_data.json")
    if isinstance(market, dict):
        embedded = embedded_json("market.html", 'id="mkData">')
        if isinstance(embedded, dict):
            check("market.html 기사 수", len(embedded.get("issues") or []) == len(market.get("issues") or []),
                  "%s vs %s" % (len(embedded.get("issues") or []), len(market.get("issues") or [])))
            check("market.html 장 상태",
                  (embedded.get("sessions") or {}).get("domestic", {}).get("state")
                  == (market.get("sessions") or {}).get("domestic", {}).get("state"),
                  (embedded.get("sessions") or {}).get("domestic", {}).get("state"))
            check("market.html 시세 수치 미게시",
                  not any(field in embedded for field in ("indices", "bigtech", "fx")),
                  [field for field in ("indices", "bigtech", "fx") if field in embedded])
            check("market.html 일정 수", len(embedded.get("calendar") or []) == len(market.get("calendar") or []),
                  len(embedded.get("calendar") or []))
            paths = {row.get("url") for row in embedded.get("issues") or []}
            check("market.html 기사 링크 https", all(str(path).startswith("https://") for path in paths),
                  len([p for p in paths if not str(p).startswith("https://")]))
            check("market.html 수집 시각",
                  (embedded.get("meta") or {}).get("collectedAt") == (market.get("meta") or {}).get("collectedAt"),
                  (embedded.get("meta") or {}).get("collectedAt"))
        else:
            check("market.html 데이터 블록", False, 'id="mkData" 파싱 실패')

    # 점검 백과사전: security_reference_data.json 과 security-reference.html 의 항목 목록이 같은지
    reference = load_json("security_reference_data.json")
    if isinstance(reference, dict):
        embedded = embedded_json("security-reference.html", 'id="srData">')
        if isinstance(embedded, dict):
            ids = [item.get("id") for item in reference.get("items") or []]
            check("security-reference.html 항목 수", embedded.get("total") == len(ids),
                  "%s vs %s" % (embedded.get("total"), len(ids)))
            check("security-reference.html ID 일치", embedded.get("ids") == ids,
                  "ID 집합 불일치")
            check("security-reference.html 분야 일치",
                  [c.get("key") for c in embedded.get("categories") or []]
                  == [c.get("key") for c in reference.get("categories") or []])
        else:
            check("security-reference.html 데이터 블록", False, "id=srData 파싱 실패")
        src = open(os.path.join(BASE_DIR, "security-reference.html"), encoding="utf-8").read()
        check("security-reference.html 카드 수", src.count('class="sr-item"') == len(ids),
              src.count('class="sr-item"'))

    # 옷차림·오늘 뭐 먹지: 카드 수 = 데이터 수
    outfit_cards = count_articles("outfit.html", "outfit-card")
    check("outfit.html 코디 카드", outfit_cards == 24, "%s개" % outfit_cards)
    path = os.path.join(BASE_DIR, "outfit.html")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            src = f.read()
        check("outfit.html 기온 구간", src.count('class="band-section') >= 8,
              "%d개" % src.count('class="band-section'))

    # 오늘의 카드: cards_data.json 과 cards.html 에 심긴 데이터가 같은지
    cards_json = load_json("cards_data.json")
    cards_embedded = embedded_json("cards.html", 'id="cardsData">')
    if isinstance(cards_json, dict):
        check("cards_data.json 덱 2개", len(cards_json.get("decks") or []) == 2,
              len(cards_json.get("decks") or []))
        total = sum(len(t.get("cards") or []) for d in cards_json.get("decks") or [] for t in d.get("themes") or [])
        check("cards_data.json 카드 24장", total == 24, total)
    if isinstance(cards_json, dict) and isinstance(cards_embedded, dict):
        check("cards.html ↔ cards_data.json 일치", cards_json.get("decks") == cards_embedded.get("decks"))
    else:
        check("cards.html 데이터 블록", False, "id=cardsData 파싱 실패")

    # 세탁 라벨 읽기: wash_data.json 과 wash.html 에 심긴 데이터가 같은지
    wash_json = load_json("wash_data.json")
    wash_embedded = embedded_json("wash.html", 'id="washData">')
    if isinstance(wash_json, dict):
        check("wash_data.json 기호 15개 이상", len(wash_json.get("symbols") or []) >= 15,
              len(wash_json.get("symbols") or []))
        check("wash_data.json 퀴즈 5벌 이상", len(wash_json.get("quizzes") or []) >= 5,
              len(wash_json.get("quizzes") or []))
        check("wash_data.json 확인일", wash_json.get("checkedOn") == "2026-11-22", wash_json.get("checkedOn"))
    if isinstance(wash_json, dict) and isinstance(wash_embedded, dict):
        check("wash.html ↔ wash_data.json 일치",
              wash_json.get("symbols") == wash_embedded.get("symbols")
              and wash_json.get("quizzes") == wash_embedded.get("quizzes"))
    else:
        check("wash.html 데이터 블록", False, "id=washData 파싱 실패")

    # 재질 표시·분리배출: recycle_data.json 과 recycle.html 에 심긴 데이터가 같은지
    recycle_json = load_json("recycle_data.json")
    recycle_embedded = embedded_json("recycle.html", 'id="recycleData">')
    if isinstance(recycle_json, dict):
        check("recycle_data.json 마크 9종 이상", len(recycle_json.get("marks") or []) >= 9,
              len(recycle_json.get("marks") or []))
        check("recycle_data.json 품목 6종 이상", len(recycle_json.get("quizzes") or []) >= 6,
              len(recycle_json.get("quizzes") or []))
        check("recycle_data.json 확인일", recycle_json.get("checkedOn") == "2026-11-22",
              recycle_json.get("checkedOn"))
    if isinstance(recycle_json, dict) and isinstance(recycle_embedded, dict):
        check("recycle.html ↔ recycle_data.json 일치",
              recycle_json.get("marks") == recycle_embedded.get("marks")
              and recycle_json.get("quizzes") == recycle_embedded.get("quizzes"))
    else:
        check("recycle.html 데이터 블록", False, "id=recycleData 파싱 실패")

    # 식품 라벨·영양성분표: food_data.json 과 food.html 에 심긴 데이터가 같은지
    food_json = load_json("food_data.json")
    food_embedded = embedded_json("food.html", 'id="foodData">')
    if isinstance(food_json, dict):
        check("food_data.json 항목 10개 이상", len(food_json.get("items") or []) >= 10,
              len(food_json.get("items") or []))
        check("food_data.json 퀴즈 6문항 이상", len(food_json.get("quizzes") or []) >= 6,
              len(food_json.get("quizzes") or []))
        check("food_data.json 확인일", food_json.get("checkedOn") == "2026-11-22",
              food_json.get("checkedOn"))
        check("food_data.json 영양성분 9항목", len(food_json.get("nutrients") or []) == 9,
              len(food_json.get("nutrients") or []))
    if isinstance(food_json, dict) and isinstance(food_embedded, dict):
        check("food.html ↔ food_data.json 일치",
              food_json.get("items") == food_embedded.get("items")
              and food_json.get("quizzes") == food_embedded.get("quizzes"))
    else:
        check("food.html 데이터 블록", False, "id=foodData 파싱 실패")

    menus = embedded_json("pick.html", "const MENUS = ")
    courses = embedded_json("pick.html", "const COURSES = ")
    menu_cards = count_articles("pick.html", "menu-card")
    course_cards = count_articles("pick.html", "course-card")
    if isinstance(menus, list):
        check("pick.html 메뉴 카드", menu_cards == len(menus), "%s vs %d" % (menu_cards, len(menus)))
        check("pick.html 메뉴 ID 중복", len({m.get("id") for m in menus}) == len(menus))
    if isinstance(courses, list):
        check("pick.html 나들이 카드", course_cards == len(courses), "%s vs %d" % (course_cards, len(courses)))


# ---------------------------------------------------------------- 3-b) 오늘 허브(today.html)
def check_today():
    data = embedded_json("today.html", "const TODAY = ")
    if data is None:
        check("today.html 데이터 블록", False, "const TODAY 파싱 실패")
        return
    check("today.html 오늘 날짜", is_date(data.get("today")), data.get("today"))
    built = parse_stamp(data.get("built_at"))
    check("today.html 빌드 시각", built is not None, data.get("built_at"))
    if built:
        check("today.html 미래 빌드 시각", not_future(built), data.get("built_at"))
        stale_note("today.html 빌드", built)

    jobs = data.get("jobs") or {}
    cve = data.get("cve") or {}
    ai = data.get("ai") or {}
    check("today.html 마감 공고 수", isinstance(jobs.get("count"), int) and jobs.get("count") >= 0,
          jobs.get("count"))
    check("today.html 공고 갱신 시각", bool(jobs.get("updated")), jobs.get("updated"))
    check("today.html KEV 수", isinstance(cve.get("kev"), int), cve.get("kev"))

    cve_data = load_json("cve_data.json")
    if isinstance(cve_data, dict):
        kev = sum(1 for item in cve_data.get("items") or [] if item.get("is_kev"))
        check("today.html KEV 일치", cve.get("kev") == kev, "%s vs %d" % (cve.get("kev"), kev))
        check("today.html CVE 갱신 일치",
              cve.get("updated") == (cve_data.get("meta") or {}).get("collected_at"),
              "%s vs %s" % (cve.get("updated"), (cve_data.get("meta") or {}).get("collected_at")))
    ai_data = load_json("ai_data.json")
    if isinstance(ai_data, dict):
        check("today.html AI 건수 일치", ai.get("total") == ai_data.get("total"),
              "%s vs %s" % (ai.get("total"), ai_data.get("total")))
        check("today.html AI 브리핑", bool(str(ai.get("briefing") or "").strip()), "브리핑 비어 있음")

    weather = data.get("weather") or {}
    check("today.html 날씨 상태값", isinstance(weather.get("ok"), bool), weather.get("ok"))
    if weather.get("ok"):
        check("today.html 기온", isinstance(weather.get("temp"), (int, float)), weather.get("temp"))
        check("today.html 옷차림 한 줄", bool(str(weather.get("line") or "").strip()), weather.get("line"))

    games = data.get("games") or {}
    check("today.html 오늘의 게임", bool((games.get("wargame") or {}).get("title")) or bool((games.get("clue") or {}).get("title")),
          "게임 문제 없음")

    path = os.path.join(BASE_DIR, "today.html")
    with open(path, encoding="utf-8") as f:
        src = f.read()
    for chip in ("jobsState", "cveState", "studyState", "aiState", "weatherState", "gameState"):
        check("today.html 상태 칩 %s" % chip, chip in src, "없음")
    for href in ("index.html", "cve.html", "study.html", "ai.html", "outfit.html", "wargame.html", "clue.html"):
        check("today.html 링크 %s" % href, 'href="%s"' % href in src, "없음")
    for key in ("study_review_queue_v1", "study_user_answers_v4", "study_bookmarks_v1"):
        check("today.html 복습 저장소 %s" % key, key in src, "없음")


# ---------------------------------------------------------------- 4) DB
def check_db():
    path = os.path.join(BASE_DIR, "archive.db")
    if not os.path.exists(path):
        warn("archive.db", "없음 — DB 검사 생략(커밋 데이터만 검사)")
        return
    try:
        conn = sqlite3.connect(path)
    except sqlite3.Error as exc:
        check("archive.db 열기", False, str(exc))
        return
    try:
        tables = {row[0] for row in conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'")}
        for name, minimum in (("jobs", 1), ("study_questions", 1), ("wargame_questions", 20),
                              ("clue_questions", 10), ("cve_reports", 1), ("ai_insights", 1)):
            if name not in tables:
                check("archive.db %s 테이블" % name, False, "없음")
                continue
            count = conn.execute("SELECT COUNT(*) FROM %s" % name).fetchone()[0]
            check("archive.db %s 행 수" % name, count >= minimum, "%d행" % count)

        def duplicates(sql, label):
            rows = conn.execute(sql).fetchall()
            return [r[0] for r in rows if r[1] > 1], label

        for sql, label in (
            ("SELECT cve_id, COUNT(*) FROM cve_reports GROUP BY cve_id HAVING COUNT(*)>1", "cve_reports.cve_id"),
            ("SELECT id, COUNT(*) FROM study_questions GROUP BY id HAVING COUNT(*)>1", "study_questions.id"),
            ("SELECT id, COUNT(*) FROM wargame_questions GROUP BY id HAVING COUNT(*)>1", "wargame_questions.id"),
            ("SELECT id, COUNT(*) FROM clue_questions GROUP BY id HAVING COUNT(*)>1", "clue_questions.id"),
            ("SELECT item_key, COUNT(*) FROM ai_insights GROUP BY item_key HAVING COUNT(*)>1", "ai_insights.item_key"),
        ):
            dup, _ = duplicates(sql, label)
            check("archive.db %s 중복" % label, not dup, str(dup[:3]))

        if "jobs" in tables:
            bad = conn.execute(
                "SELECT COUNT(*) FROM jobs WHERE TRIM(COALESCE(company,''))='' OR TRIM(COALESCE(title,''))=''"
            ).fetchone()[0]
            check("archive.db jobs 필수값", bad == 0, "%d행" % bad)
            bad = conn.execute(
                "SELECT COUNT(*) FROM jobs WHERE COALESCE(url,'') NOT LIKE 'http%'").fetchone()[0]
            check("archive.db jobs URL", bad == 0, "%d행" % bad)
            bad = conn.execute(
                "SELECT COUNT(*) FROM jobs WHERE first_seen_at IS NOT NULL AND last_seen_at IS NOT NULL "
                "AND last_seen_at < first_seen_at").fetchone()[0]
            check("archive.db jobs 수집 시각 순서", bad == 0, "%d행" % bad)

        for table, column in (("study_questions", "category"), ("wargame_questions", "kind"),
                              ("clue_questions", "category")):
            if table in tables:
                bad = conn.execute("SELECT COUNT(*) FROM %s WHERE TRIM(COALESCE(%s,''))=''" % (table, column)).fetchone()[0]
                check("archive.db %s.%s 값" % (table, column), bad == 0, "%d행" % bad)

        if "clue_questions" in tables:
            rows = conn.execute("SELECT id, puzzle_date FROM clue_questions").fetchall()
            bad = [r[0] for r in rows if r[1] and not is_date(str(r[1])[:10])]
            check("archive.db clue_questions.puzzle_date", not bad, str(bad[:3]))

        if "wargame_questions" in tables:
            bad = []
            for qid, choices_json, answer in conn.execute(
                    "SELECT id, choices_json, answer_idx FROM wargame_questions"):
                try:
                    choices = json.loads(choices_json or "[]")
                except json.JSONDecodeError:
                    bad.append("%s:choices" % qid)
                    continue
                if choices and (not isinstance(answer, int) or not 0 <= answer < len(choices)):
                    bad.append("%s:answer%s" % (qid, answer))
            check("archive.db wargame 정답 범위", not bad, str(bad[:3]))

        if "study_questions" in tables:
            bad = []
            for qid, choices_raw, answer in conn.execute(
                    "SELECT id, choices, answer FROM study_questions"):
                try:
                    choices = json.loads(choices_raw or "[]")
                except json.JSONDecodeError:
                    choices = []
                try:
                    answer_no = int(answer)
                except (TypeError, ValueError):
                    answer_no = None
                if len(choices) >= 2 and (answer_no is None or not 1 <= answer_no <= len(choices)):
                    bad.append("%s:answer%s" % (qid, answer))
            check("archive.db study 정답 범위", not bad, str(bad[:3]))

        if "cve_reports" in tables:
            bad = conn.execute(
                "SELECT COUNT(*) FROM cve_reports WHERE COALESCE(published_at,'')<>'' AND "
                "published_at NOT GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'").fetchone()[0]
            check("archive.db cve published_at 형식", bad == 0, "%d행" % bad)

        # --- 2026-12-11 재발 방지 검사 -------------------------------------
        # (a) 활성 공고 중복 — 회사명 음차·별칭까지 합친 판정 기준으로 0이어야 한다.
        if "jobs" in tables:
            try:
                import db_manager as _dm
                cursor = conn.execute("SELECT id, company, title, url FROM jobs WHERE status = 'ACTIVE'")
                columns = [d[0] for d in cursor.description]
                active = [dict(zip(columns, row)) for row in cursor]
                clusters = [c for c in _dm.cluster_posting_indices(active) if len(c) > 1]
                detail = ["%s | %s" % (active[c[0]]["company"], active[c[0]]["title"][:40]) for c in clusters]
                check("archive.db jobs 활성 중복(별칭 포함)", not clusters, str(detail[:3]))
            except Exception as exc:  # noqa: BLE001 - 검사 실패는 경고로 남김
                warn("archive.db jobs 활성 중복 검사", str(exc)[:120])
            dup_expired = conn.execute(
                "SELECT COUNT(*) FROM (SELECT company, title, url, first_seen_at, COUNT(*) c "
                "FROM jobs WHERE status='EXPIRED' GROUP BY 1,2,3,4 HAVING c > 1)").fetchone()[0]
            check("archive.db jobs 만료 완전 중복 행", dup_expired == 0, "%d묶음" % dup_expired)

        # (b) cve_alerts — 같은 CVE·같은 기관 경보는 1행.
        if "cve_alerts" in tables:
            dup_alerts = conn.execute(
                "SELECT COUNT(*) FROM (SELECT cve_id, source, COUNT(*) c FROM cve_alerts "
                "GROUP BY cve_id, source HAVING c > 1)").fetchone()[0]
            check("archive.db cve_alerts 중복(같은 기관·같은 CVE)", dup_alerts == 0, "%d묶음" % dup_alerts)
            if "cve_reports" in tables:
                orphan = [r[0] for r in conn.execute(
                    "SELECT DISTINCT a.cve_id FROM cve_alerts a LEFT JOIN cve_reports r "
                    "ON r.cve_id = a.cve_id WHERE a.source = 'KISA 취약점 정보' "
                    "AND r.cve_id IS NULL")]
                check("archive.db KISA 취약점 CVE 리포트 누릭", not orphan, str(orphan[:3]))

        # (c) CVE 분석 폴백 — 수집은 되었는데 한국어 심층 분석이 없는 행(경고).
        if "cve_reports" in tables:
            fallback = conn.execute(
                "SELECT COUNT(*) FROM cve_reports WHERE analyzed_by LIKE 'fallback%'").fetchone()[0]
            if fallback:
                warn("archive.db CVE 폴백 분석 잔존", "%d건(다음 --ai-only·repair 실행 대상)" % fallback)
            unknown_vendor = conn.execute(
                "SELECT COUNT(*) FROM cve_reports WHERE LOWER(TRIM(COALESCE(vendor,''))) "
                "IN ('unknown','n/a','미상','')").fetchone()[0]
            if unknown_vendor:
                warn("archive.db CVE 벤더 미상", "%d건(원문 CNA 표기 그대로)" % unknown_vendor)
    finally:
        conn.close()


def check_incidents():
    """보안사고 아카이브: 검증 데이터와 일일 수집본, 페이지 임베드가 같은지 본다."""
    data = load_json("incidents_data.json")
    if not isinstance(data, dict):
        return
    incidents = data.get("incidents") or []
    check("incidents_data.json 사고 160~460건", 160 <= len(incidents) <= 460, len(incidents))
    ids = [i.get("incident_id") for i in incidents]
    check("incidents_data.json ID 중복", len(ids) == len(set(ids)), len(ids) - len(set(ids)))
    bad_url = [i.get("incident_id") for i in incidents
               for key in ("vector", "cause", "impact", "remediation")
               if not URL_RE.match(str((i.get(key) or {}).get("source_url") or ""))]
    check("incidents_data.json 근거 URL", not bad_url, bad_url[:3])
    bad_pen = [i.get("incident_id") for i in incidents for p in i.get("penalties") or []
               if not URL_RE.match(str(p.get("source_url") or ""))]
    check("incidents_data.json 처분 근거 URL", not bad_pen, bad_pen[:3])
    cat_keys = {c.get("key") for c in (data.get("meta") or {}).get("incident_categories") or []}
    check("incidents_data.json 분류 정의", cat_keys == {"breach", "regulatory"}, cat_keys)
    uncategorized = [i.get("incident_id") for i in incidents
                     if i.get("incident_category") not in cat_keys]
    check("incidents_data.json 분류 누락", not uncategorized, uncategorized[:3])
    # 같은 사건이 헤드라인·URL 만 달리해 쌓이지 않았는지(일일 추가 스크립트와 같은 기준).
    def _norm_url(url):
        url = (url or "").strip()
        if not url:
            return ""
        parts = urllib.parse.urlsplit(url)
        query = [(k, v) for k, v in urllib.parse.parse_qsl(parts.query)
                 if not k.lower().startswith(("utm_", "fbclid", "gclid"))]
        return urllib.parse.urlunsplit((parts.scheme.lower(), parts.netloc.lower(),
                                        parts.path.rstrip("/") or "/",
                                        urllib.parse.urlencode(query), ""))

    seen_headlines, dup_headlines = set(), []
    seen_urls, dup_urls = set(), []
    for item in incidents:
        headline = re.sub(r"\s+", "", (item.get("headline") or "")).lower()
        if headline:
            key = ((item.get("org") or "").strip().lower(), headline)
            if key in seen_headlines:
                dup_headlines.append(item.get("incident_id"))
            seen_headlines.add(key)
        url = _norm_url(item.get("source_url") or item.get("url") or "")
        if url:
            if url in seen_urls:
                dup_urls.append(item.get("incident_id"))
            seen_urls.add(url)
    check("incidents_data.json 헤드라인 중복", not dup_headlines, dup_headlines[:3])
    check("incidents_data.json 원문 URL 중복", not dup_urls, dup_urls[:3])

    feed = load_json("incidents_feed.json")
    if isinstance(feed, dict):
        meta = feed.get("meta") or {}
        items = feed.get("items") or []
        check("incidents_feed.json 총계", meta.get("total") == len(items),
              "%s vs %d" % (meta.get("total"), len(items)))
        check("incidents_feed.json 구분", meta.get("official", 0) + meta.get("news", 0) == len(items),
              "공식 %s + 언론 %s" % (meta.get("official"), meta.get("news")))
        check("incidents_feed.json 항목 URL",
              all(URL_RE.match(str(i.get("url") or "")) for i in items),
              [i.get("title") for i in items if not URL_RE.match(str(i.get("url") or ""))][:3])
        check("incidents_feed.json 항목 구분",
              all(i.get("kind") in ("official", "news") for i in items))
        collected = parse_stamp(meta.get("collected_at"))
        check("incidents_feed.json 수집 시각", collected is not None, meta.get("collected_at"))
        if collected:
            check("incidents_feed.json 미래 수집 시각", not_future(collected), meta.get("collected_at"))
            stale_note("incidents_feed.json 수집", collected)

    embedded = embedded_json("incidents.html", 'id="incData">')
    if isinstance(embedded, dict):
        check("incidents.html 사고 수", embedded.get("total") == len(incidents),
              "%s vs %d" % (embedded.get("total"), len(incidents)))
        check("incidents.html ID 일치", embedded.get("ids") == ids, "ID 순서·집합 불일치")
    else:
        check("incidents.html 데이터 블록", False, "id=incData 파싱 실패")

    path = os.path.join(BASE_DIR, "incidents.html")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            src = f.read()
        check("incidents.html 카드 수", src.count('class="inc-card"') == len(incidents),
              src.count('class="inc-card"'))
        check("incidents.html 갱신 표기", "일일 갱신 · 최신 원문 확인" in src)
        check("incidents.html 분류 지표",
              "침해사고 <strong>" in src and "규제·위반 사례 <strong>" in src, "분류 지표 없음")


def check_security_reference():
    """점검 백과사전의 분야·항목 구성이 데이터 정의와 같은지 한 번 더 확인한다."""
    data = load_json("security_reference_data.json")
    if not isinstance(data, dict):
        return
    cats = [c.get("key") for c in data.get("categories") or []]
    items = data.get("items") or []
    check("점검 백과사전 분야 8개", len(cats) == 8, len(cats))
    check("점검 백과사전 항목 22개", len(items) == 22, len(items))
    per_cat = {key: sum(1 for item in items if item.get("category") == key) for key in cats}
    expected = {"asset": 2, "web": 2, "tls": 2, "packet": 2, "code": 2, "os": 2,
                "osscan": 7, "probe": 3}
    check("점검 백과사전 분야별 항목", per_cat == expected, per_cat)
    check("점검 백과사전 오픈소스 툴",
          sum(1 for item in items if item.get("category") == "osscan") == 7)
    check("점검 백과사전 판별 패턴",
          sum(1 for item in items if item.get("category") == "probe") == 3)
    check("점검 백과사전 영향 등급",
          all(item.get("impact") in {"로컬 파일 읽기", "네트워크 요청", "별도 변경 승인 필요"}
              for item in items))


def main(argv=None):
    parser = argparse.ArgumentParser(description="수집 데이터 품질 검증")
    parser.add_argument("--skip-unit-tests", action="store_true", help="퍼즐·워게임 회귀 테스트 생략")
    args = parser.parse_args(argv)

    global failures, warnings, checks_run
    failures, warnings, checks_run = [], [], 0

    print("[1/4] 퍼즐·워게임 회귀 테스트")
    if args.skip_unit_tests:
        print("  생략(--skip-unit-tests)")
    else:
        run_unit_tests()

    print("[2/4] 수집 결과 JSON 무결성")
    check_jobs()
    check_cve()
    check_ai()
    check_chart()
    check_study()

    print("[3/4] HTML ↔ 데이터 정합성(빌드 누락)")
    check_pages()
    check_security_reference()
    check_incidents()

    check_today()

    print("[4/4] archive.db")
    check_db()

    for message in warnings:
        print("  [경고] %s" % message)
    if failures:
        print("\n데이터 품질 검사 실패 %d건 (검사 %d항목)" % (len(failures), checks_run))
        for message in failures:
            print("  [실패] %s" % message)
        raise SystemExit(1)
    print("데이터 품질 검사 통과: %d항목%s" % (checks_run, (" · 경고 %d건" % len(warnings)) if warnings else ""))
    return 0


if __name__ == "__main__":
    main()
