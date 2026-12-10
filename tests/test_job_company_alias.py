#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""회사명 음차·별칭 중복 회귀 테스트 (2026-12-11 블링손 님 지적).

증상: 같은 공고가 'SK쉴더스' / '에스케이쉴더스(주)', 'CJ ENM' / '씨제이이엔엠',
'NHN' / '엔에이치엔(주)' / '엔에이치엔클라우드(주)' 처럼 회사 표기가 달라 두 줄로 노출됐다.

검증
  1) 한글 음차 ↔ 영문 표기가 같은 키로 통일된다(SK·CJ·NHN·NIT·HDS·NC·OCI).
  2) 괄호 안 별칭·영문 브랜드 앞머리(Deloitte)·상호 표기 차이는 같은 키로 이어진다.
  3) 서로 다른 법인은 합치지 않는다(세스코 ≠ 세스코시스템즈, 바로팜 ≠ 알엑스 …).
  4) 제목의 [계열사] 태그가 회사 표기를 대신할 수 있다(동원그룹 ↔ 동원홈푸드 공고).
  5) deduplicate_active_jobs() 가 실제 DB 행을 별칭 기준으로 1건으로 병합한다.

실행: python3 tests/test_job_company_alias.py
"""
import json
import os
import shutil
import sqlite3
import sys
import tempfile
from datetime import datetime, timedelta, timezone

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import db_manager  # noqa: E402

KST = timezone(timedelta(hours=9))
NOW = datetime(2026, 12, 11, 9, 0, tzinfo=KST)
TODAY = NOW.date()

failures = []


def check(name, cond, detail=""):
    if cond:
        print("  [통과] %s" % name)
    else:
        failures.append("%s%s" % (name, (" — %s" % detail) if detail else ""))
        print("  [실패] %s%s" % (name, (" — %s" % detail) if detail else ""))


def key(company):
    return db_manager.company_key_variants(company)


def test_transliteration():
    print("\n[1] 한글 음차 ↔ 영문 표기")
    pairs = [
        ("SK쉴더스", "에스케이쉴더스(주)"),
        ("CJ ENM", "씨제이이엔엠"),
        ("NHN", "엔에이치엔(주)"),
        ("NIT서비스", "엔아이티서비스"),
        ("현대HDS(주)", "현대에이치디에스(주)"),
        ("NC", "(주)엔씨"),
        ("OCI정보통신", "오씨아이정보통신"),
        ("CJ푸드빌", "씨제이 푸드빌 (주)"),
        ("신세계I&C", "(주)신세계아이앤씨"),
        ("(주)원익에이치앤엑스", "원익H&X"),
    ]
    for a, b in pairs:
        check("%s = %s" % (a, b), db_manager.companies_match(a, b),
              "%s vs %s" % (key(a), key(b)))


def test_alias_variants():
    print("\n[2] 괄호 별칭·영문 브랜드 앞머리·영문 병기")
    pairs = [
        ("Kim & Chang (김앤장 법률사무소)", "김앤장법률사무소"),
        ("Deloitte 안진회계법인", "안진회계법인"),
        ("씨제이이엔엠(CJ ENM)", "(주)CJ ENM"),
        ("(주)하이브", "하이브(HYBE)"),
    ]
    for a, b in pairs:
        check("%s = %s" % (a, b), db_manager.companies_match(a, b),
              "%s vs %s" % (key(a), key(b)))


def test_negative():
    print("\n[3] 서로 다른 법인은 합치지 않는다")
    pairs = [
        ("(주)세스코", "(주)세스코시스템즈"),
        ("바로팜", "알엑스"),
        ("(주)씨앤씨인터내셔널", "㈜바텍이우홀딩스"),
        ("(주)교원", "(주)교원프라퍼티"),
        ("CJ ENM", "CJ올리브네트웍스(주)"),
        ("NHN", "NHN KCP"),
    ]
    for a, b in pairs:
        check("%s ≠ %s" % (a, b), not db_manager.companies_match(a, b),
              "%s vs %s" % (key(a), key(b)))
    # 세스코사와 세스코시스템즈는 같은 제목이어도 다른 공고로 남는다.
    rows = [{"company": "(주)세스코", "title": "정보보호 담당자"},
            {"company": "(주)세스코시스템즈", "title": "정보보호 담당자"}]
    check("세스코 vs 세스코시스템즈 같은 제목", db_manager.cluster_posting_indices(rows) == [[0], [1]],
          db_manager.cluster_posting_indices(rows))


def test_title_tag():
    print("\n[4] 제목 [계열사] 태그로 회사 표기 차이 잇기")
    rows = [
        {"company": "동원그룹", "title": "[동원홈푸드] 정보보호실 정보보호 담당 채용"},
        {"company": "(주)동원홈푸드", "title": "[동원홈푸드] 정보보호실 정보보호 담당 채용"},
        {"company": "두꺼비세상", "title": "정보보호 담당자"},
    ]
    clusters = db_manager.cluster_posting_indices(rows)
    check("동원그룹 + 동원홈푸드 병합", sorted(sorted(c) for c in clusters) == [[0, 1], [2]],
          clusters)
    check("[경력] 같은 노이즈 태그는 회사 근거가 아니다",
          not db_manager.title_company_tags("[경력] 정보보안 담당자"),
          db_manager.title_company_tags("[경력] 정보보안 담당자"))
    # 법인인 다르지만(바텍 vs 바텍이우홀딩스) 제목 태그가 어느 쪽을 가리키면 같은 공고로 병합한다.
    baek = [{"company": "바텍", "title": "[바텍] [바텍이우홀딩스] 정보보안"},
            {"company": "바텍이우홀딩스", "title": "[바텍이우홀딩스] 정보보안"},
            {"company": "미디어로그", "title": "정보보안"}]
    check("바텍 태그로 병합", sorted(sorted(c) for c in db_manager.cluster_posting_indices(baek)) == [[0, 1], [2]],
          db_manager.cluster_posting_indices(baek))


def temp_db():
    tmpdir = tempfile.mkdtemp(prefix="jobalias-")
    path = os.path.join(tmpdir, "archive.db")
    db_manager.init_db(path)
    return tmpdir, path


def insert_job(db_path, *, company, title, url, platform, job_key, deadline="D-5", summary=""):
    stamp = NOW.strftime("%Y-%m-%d %H:%M:%S KST")
    status = db_manager.parse_deadline_status(deadline, TODAY, stamp, now_dt=NOW)[0]
    conn = sqlite3.connect(db_path)
    conn.execute(
        """INSERT INTO jobs (job_key, company, title, url, platforms, keywords, location, deadline,
                             deadline_status, status, summary, tags, first_seen_at, last_seen_at,
                             created_at, updated_at)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'ACTIVE', ?, ?, ?, ?, ?, ?);""",
        (job_key, company, title, url, json.dumps([platform], ensure_ascii=False),
         json.dumps(["정보보안"], ensure_ascii=False), "서울", deadline, status, summary,
         json.dumps(["정보보안"], ensure_ascii=False), stamp, stamp, stamp, stamp))
    conn.commit()
    conn.close()


def test_db_merge():
    print("\n[5] deduplicate_active_jobs — 별칭 기준 실제 병합")
    tmpdir, db_path = temp_db()
    try:
        insert_job(db_path, company="에스케이쉴더스(주)", title="모의해킹 경력직 채용",
                   url="https://www.saramin.co.kr/a", platform="사람인",
                   job_key="saramin:1:sk", summary="요약 있음")
        insert_job(db_path, company="SK쉴더스", title="[SK쉴더스] 모의해킹 경력직 채용",
                   url="https://linkareer.com/activity/2", platform="링커리어",
                   job_key="linkareer:2:sk")
        insert_job(db_path, company="(주)세스코", title="정보보호 담당자",
                   url="https://www.wanted.co.kr/wd/3", platform="원티드",
                   job_key="wanted:3:se")
        insert_job(db_path, company="(주)세스코시스템즈", title="정보보호 담당자",
                   url="https://www.wanted.co.kr/wd/4", platform="원티드",
                   job_key="wanted:4:se2")
        res = db_manager.deduplicate_active_jobs(db_path=db_path, today_date=TODAY, now_dt=NOW)
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        active = [dict(r) for r in conn.execute(
            "SELECT company, title, platforms FROM jobs WHERE status='ACTIVE' ORDER BY id")]
        conn.close()
        check("SK 계열 2건 → 1건 병합", res["merged"] == 1, res)
        check("활성 3건 유지(세스코 2건은 별개)", len(active) == 3, active)
        sk = [r for r in active if "쉴더스" in r["company"]]
        check("병합된 플랫폼 배지", sk and json.loads(sk[0]["platforms"]) == ["사람인", "링커리어"],
              sk[0]["platforms"] if sk else None)
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def main():
    test_transliteration()
    test_alias_variants()
    test_negative()
    test_title_tag()
    test_db_merge()
    print("\n%s" % ("모든 검사 통과" if not failures else "실패 %d건" % len(failures)))
    for f in failures:
        print("  -", f)
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
