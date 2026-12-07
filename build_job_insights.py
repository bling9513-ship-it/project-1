#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""보안채용 인덱스(job-insights.html) — archive.db 집계 빌드.

Infosec Archive 저장소 루트의 채용 크롤러 DB(archive.db)를 **읽기 전용**으로 조회해
집계 지표만 뽑아 job-insights/data/insights_data.json 과 insights_data.js 를 만든다.
(원본은 /workspace/job-insights/tools/build_insights.py — 저장소 평면 구조에 맞춰 경로만 옮긴 사본이다.)

원칙
  · DB에는 절대 쓰지 않는다(SQLite URI mode=ro).
  · 원문 제목·회사명·URL·본문은 산출물에 담지 않는다. 화면에는 집계값만 나간다.
  · 매일 08:00 build_all_from_db.py 배치에서 build() 하나만 호출하면 끝난다.
  · 쓰기는 임시 파일 → 교체로 해 두어, 중간에 실패해도 직전 데이터가 온전히 남는다.

단독 실행
  python3 build_job_insights.py
  python3 build_job_insights.py --db /path/archive.db --out /path/job-insights/data
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sqlite3
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent              # Infosec Archive 저장소 루트
DEFAULT_DB = ROOT / "archive.db"
DEFAULT_OUT = ROOT / "job-insights" / "data"
KST = timezone(timedelta(hours=9))

# 수집 대상 11개 플랫폼(크롤러 crawler.py 기준). 데이터가 0건인 곳도 표에 남겨 커버리지를 보여 준다.
PLATFORMS = ["원티드", "사람인", "잡코리아", "점핏", "리멤버", "인크루트", "링커리어", "랠릿", "고용24", "알리오", "나라일터"]

# ---------------------------------------------------------------- 분류 사전
# 직무 카테고리: 한 공고가 여러 직무에 걸릴 수 있다(멀티 라벨). 비중은 '공고 중 언급률'.
CATEGORIES = [
    ("secops", "보안관제·운영", "보안관제", [
        r"보안관제", r"관제", r"\bSOC\b", r"보안운영", r"정보보안운영", r"보안시스템운영",
        r"통합보안센터", r"보안모니터링", r"모니터링", r"보안시스템관리", r"보안장비운영",
        r"보안인프라운영", r"보안시스템", r"정보보호시스템", r"보안대응", r"통합보안관리",
    ]),
    ("ir", "침해대응·분석", "침해대응", [
        r"침해대응", r"침해사고", r"사고대응", r"위협분석", r"위협대응", r"위협탐지",
        r"위협인텔리전스", r"악성코드", r"보안이벤트", r"\bCERT\b", r"블루팀", r"포렌식",
        r"보안분석", r"위기대응", r"침해\s?대응",
    ]),
    ("pentest", "모의해킹·취약점 진단", "모의해킹", [
        r"모의해킹", r"취약점\s?진단", r"취약점\s?분석", r"취약점\s?점검", r"취약점\s?관리",
        r"취약점\s?대응", r"취약점", r"침투테스트", r"펜테스팅", r"펜테스트", r"레드팀",
        r"red\s?team", r"오펜시브", r"offensive", r"피싱\s?모의해킹", r"보안진단", r"보안테스트",
        r"인프라점검", r"보안성점검", r"보안성검토",
    ]),
    ("privacy", "개인정보·컴플라이언스", "개인정보", [
        r"개인정보", r"ISMS", r"컴플라이언스", r"\bPIA\b", r"프라이버시", r"privacy",
        r"인증심사", r"정보보호인증", r"개인정보영향평가", r"정보보호관리", r"개인정보관리",
    ]),
    ("grc", "보안 거버넌스·정책", "거버넌스", [
        r"보안정책", r"정보보호정책", r"보안전략", r"정보보안전략", r"보안거버넌스",
        r"정보보호거버넌스", r"보안관리", r"보안관리체계", r"관리체계", r"보안기획",
        r"정보보안기획", r"\bCISO\b", r"보안리더십", r"보안체계", r"리스크관리",
        r"IT거버넌스", r"내부통제", r"\bGRC\b", r"보안총괄", r"정보보안총괄",
        r"정보보호최고책임자", r"\bCPO\b", r"사내정보보안", r"사내보안", r"기업보안",
        r"정보보호담당", r"보안담당", r"보안관리자", r"정보보안관리",
    ]),
    ("cloud", "클라우드·인프라 보안", "클라우드", [
        r"클라우드", r"\bCSPM\b", r"인프라보안", r"네트워크보안", r"시스템보안", r"서버보안",
        r"클라우드아키텍처", r"IT인프라", r"보안인프라", r"보안구축", r"인프라", r"OT보안",
        r"ICS보안", r"산업제어",
    ]),
    ("product", "보안 제품·개발", "보안제품", [
        r"보안개발", r"보안솔루션", r"보안제품", r"시그니처개발", r"소스코드보안", r"시큐어코딩",
        r"\bSAST\b", r"\bDAST\b", r"appsec", r"애플리케이션보안", r"웹방화벽", r"보안SW",
        r"SDK개발", r"탐지엔진", r"보안기술개발", r"\bR&D\b", r"보안연구", r"플랫폼보안",
        r"제품보안", r"보안소프트웨어", r"암호모듈", r"암호화", r"CC평가", r"보안엔지니어링",
        r"SW보안", r"보안기술연구",
    ]),
    ("consulting", "보안 컨설팅·심사", "컨설팅", [
        r"보안컨설팅", r"정보보안컨설팅", r"사이버보안컨설팅", r"컨설팅", r"보안자문",
        r"보안평가", r"보안검증", r"기술보호", r"인증\s?심사",
    ]),
    # 아래 "일반 정보보안"은 위 신호가 하나도 없는 공고에만 붙는 대표 직무(겹쳐 세지 않는다).
    ("general", "일반 정보보안", "일반", []),
]

# 역량 신호: 도구·기술(tech)과 자격·인증(cert). 요약·태그·제목에서만 추출한다(원문 JD 미보관).
SKILLS = [
    ("cloud", "클라우드", "tech", [r"클라우드", r"cloud"]),
    ("network", "네트워크", "tech", [r"네트워크"]),
    ("ai", "AI 보안", "tech", [r"\bAI\b", r"인공지능", r"머신러닝"]),
    ("linux", "리눅스", "tech", [r"리눅스", r"\bLinux\b"]),
    ("aws", "AWS", "tech", [r"\bAWS\b"]),
    ("azure", "Azure", "tech", [r"Azure", r"애저"]),
    ("k8s", "Kubernetes", "tech", [r"[Kk]ubernetes", r"\bK8s\b", r"쿠버네티스"]),
    ("docker", "Docker", "tech", [r"[Dd]ocker", r"도커"]),
    ("python", "Python", "tech", [r"Python", r"파이썬"]),
    ("java", "Java", "tech", [r"\bJava\b"]),
    ("siem", "SIEM", "tech", [r"\bSIEM\b"]),
    ("soar", "SOAR", "tech", [r"\bSOAR\b"]),
    ("edr", "EDR", "tech", [r"\bEDR\b", r"\bXDR\b"]),
    ("waf", "WAF", "tech", [r"\bWAF\b", r"웹방화벽"]),
    ("dlp", "DLP", "tech", [r"\bDLP\b"]),
    ("nac", "NAC", "tech", [r"\bNAC\b"]),
    ("idsips", "IDS·IPS", "tech", [r"\bIDS\b", r"\bIPS\b"]),
    ("cspm", "CSPM", "tech", [r"\bCSPM\b"]),
    ("zerotrust", "제로트러스트", "tech", [r"제로\s?트러스트"]),
    ("sast", "SAST·DAST", "tech", [r"\bSAST\b", r"\bDAST\b"]),
    ("secures", "시큐어코딩", "tech", [r"시큐어\s?코딩"]),
    ("devsecops", "DevSecOps", "tech", [r"DevSecOps", r"데브섹옵스"]),
    ("sbom", "공급망 보안", "tech", [r"\bSBOM\b", r"공급망"]),
    ("automation", "보안 자동화", "tech", [r"자동화"]),
    ("isms_p", "ISMS-P", "cert", [r"ISMS[\s-]?P"]),
    ("isms", "ISMS", "cert", [r"ISMS(?![\s-]?P)"]),
    ("infosec_eng", "정보보안기사", "cert", [r"정보보안기사"]),
    ("infopro_eng", "정보처리기사", "cert", [r"정보처리기사"]),
    ("cissp", "CISSP", "cert", [r"CISSP"]),
    ("cisa", "CISA", "cert", [r"CISA"]),
    ("cism", "CISM", "cert", [r"CISM"]),
    ("cppg", "CPPG", "cert", [r"CPPG"]),
    ("iso27001", "ISO 27001", "cert", [r"ISO\s?27001"]),
    ("pci", "PCI-DSS", "cert", [r"PCI[\s-]?DSS"]),
    ("cmmc", "CMMC", "cert", [r"CMMC"]),
    ("cc", "CC 인증", "cert", [r"CC인증", r"CC평가", r"공통평가기준"]),
]

# 처우·근무형태 키워드(요약·태그 기준).
TREATMENTS = [
    ("contract", "정규직", [r"정규직"]),
    ("contract2", "계약직", [r"계약직"]),
    ("intern", "인턴", [r"인턴"]),
    ("remote", "재택·원격", [r"재택", r"리모트", r"원격"]),
    ("flex", "유연근무", [r"유연근무", r"시차출퇴근", r"탄력"]),
    ("shift", "교대·상주", [r"교대", r"상주"]),
    ("global", "해외·글로벌", [r"해외", r"글로벌"]),
    ("education", "교육·자격 지원", [r"교육지원", r"자격증\s?지원", r"컨퍼런스"]),
    ("salary", "연봉·처우 명시", [r"연봉", r"처우"]),
    ("bonus", "성과급·인센티브", [r"성과급", r"인센티브"]),
    ("equity", "스톡옵션", [r"스톡옵션", r"주식보상", r"\bRSU\b"]),
]

EXP_BUCKETS = [
    ("entry", "신입", "신입"),
    ("junior", "주니어 1~3년", "1~3년"),
    ("mid", "미들 4~7년", "4~7년"),
    ("senior", "시니어 8년+", "8년+"),
    ("any", "경력무관", "무관"),
    ("unknown", "연차 미표기", "미표기"),
]

REGION_BUCKETS = [
    ("seoul", "서울"),
    ("pangyo", "경기·판교"),
    ("gyeonggi", "경기 기타"),
    ("incheon", "인천"),
    ("chungcheong", "대전·충청"),
    ("southeast", "부산·경남"),
    ("daegu", "대구·경북"),
    ("honam", "광주·전라"),
    ("gangwon", "강원·제주"),
    ("unknown", "미상"),
]

DEADLINE_BUCKETS = [
    ("dday", "오늘 마감"),
    ("d3", "D-1~3"),
    ("d7", "D-4~7"),
    ("d14", "D-8~14"),
    ("d30", "D-15~30"),
    ("later", "D-31 이후"),
    ("always", "상시·채용시"),
    ("unknown", "마감일 미상"),
]

D_N_RE = re.compile(r"D\s*-\s*(\d{1,3})")
DATE_RE = re.compile(r"(\d{1,2})\s*/\s*(\d{1,2})")
YEAR_RE = re.compile(r"경력\s*(\d{1,2})\s*(?:~\s*(\d{1,2}))?\s*년")
UP_RE = re.compile(r"경력\s*(\d{1,2})\s*년\s*[↑이상]")


# ---------------------------------------------------------------- 유틸
def _json_list(value):
    if not value:
        return []
    try:
        data = json.loads(value)
        return [str(x) for x in data] if isinstance(data, list) else []
    except (TypeError, ValueError):
        return []


def _norm(text):
    return re.sub(r"\s+", " ", text or "").strip()


def corpus_of(row):
    parts = [row["title"] or "", row["summary"] or ""]
    parts += [t.lstrip("#") for t in _json_list(row["tags"])]
    parts += _json_list(row["keywords"])
    return _norm(" ".join(parts))


def matches(patterns, text):
    for pat in patterns:
        if re.search(pat, text, re.I):
            return True
    return False


def experience_bucket(exp):
    s = _norm(exp)
    if not s:
        return "unknown"
    if "무관" in s:
        return "any"
    nums = [int(n) for n in re.findall(r"(\d{1,2})\s*년", s)]
    range_nums = YEAR_RE.search(s)
    if range_nums:
        nums = [int(range_nums.group(1))] + ([int(range_nums.group(2))] if range_nums.group(2) else [])
    if "신입" in s and not nums:
        return "entry"
    if "신입" in s and nums:
        # '신입·경력 3년' 같은 혼합 표기는 신입 지원이 열려 있는 쪽으로 센다.
        return "entry"
    if nums:
        lo = min(nums)
        if lo <= 0:
            return "entry"
        if lo <= 3:
            return "junior"
        if lo <= 7:
            return "mid"
        return "senior"
    if "경력" in s:
        return "unknown"
    return "unknown"


def region_bucket(loc):
    s = _norm(loc)
    if not s:
        return "unknown"
    if "서울" in s:
        return "seoul"
    if "성남" in s and ("분당" in s or "판교" in s):
        return "pangyo"
    if "판교" in s:
        return "pangyo"
    if "경기" in s:
        return "gyeonggi"
    if "인천" in s:
        return "incheon"
    if any(x in s for x in ("대전", "충북", "충남", "세종", "천안", "청주")):
        return "chungcheong"
    if any(x in s for x in ("부산", "경남", "울산", "창원", "김해", "진주")):
        return "southeast"
    if any(x in s for x in ("대구", "경북", "구미", "포항")):
        return "daegu"
    if any(x in s for x in ("광주", "전북", "전남", "전주", "여수")):
        return "honam"
    if any(x in s for x in ("강원", "춘천", "원주", "제주")):
        return "gangwon"
    return "unknown"


def deadline_days(row):
    """활성 공고의 마감까지 남은 일수. 알 수 없으면 None."""
    status = (row["deadline_status"] or "").upper()
    if status in ("ALWAYS", "WHEN_FILLED"):
        return "always"
    for field in ("deadline", "deadline_raw"):
        m = D_N_RE.search(row[field] or "")
        if m:
            return int(m.group(1))
    # 날짜 표기(12/13)만 있는 경우
    m = DATE_RE.search(row["deadline"] or "") or DATE_RE.search(row["deadline_raw"] or "")
    if m:
        month, day = int(m.group(1)), int(m.group(2))
        return ("date", month, day)
    if status == "EXPIRED":
        return "expired"
    return None


def deadline_bucket(days):
    if days == "always":
        return "always"
    if days is None or days == "expired":
        return "unknown"
    if isinstance(days, tuple):
        return "d14"  # 날짜만 있는 경우는 호출부에서 today 기준으로 다시 계산
    n = int(days)
    if n <= 0:
        return "dday"
    if n <= 3:
        return "d3"
    if n <= 7:
        return "d7"
    if n <= 14:
        return "d14"
    if n <= 30:
        return "d30"
    return "later"


def resolve_days(raw, today):
    if isinstance(raw, tuple):
        _, month, day = raw
        for year in (today.year, today.year + 1):
            try:
                cand = date(year, month, day)
            except ValueError:
                return None
            delta = (cand - today).days
            if -30 <= delta <= 365:
                return max(delta, -1)
        return None
    return raw


def bitmask(indexes):
    mask = 0
    for i in indexes:
        mask |= 1 << i
    return mask


# ---------------------------------------------------------------- 집계
def build(db_path=None, out_dir=None, quiet=False):
    db_path = Path(db_path or os.environ.get("JOB_INSIGHTS_DB") or DEFAULT_DB)
    out_dir = Path(out_dir or DEFAULT_OUT)
    if not db_path.exists():
        raise FileNotFoundError(f"archive.db를 찾지 못했습니다: {db_path}")

    today = datetime.now(KST).date()
    generated_at = datetime.now(KST).strftime("%Y-%m-%d %H:%M KST")

    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True, timeout=20)
    con.row_factory = sqlite3.Row
    try:
        rows = con.execute(
            "SELECT job_key, company, title, platforms, keywords, location, experience, deadline, deadline_raw,"
            " deadline_status, status, summary, tags, first_seen_at, last_seen_at FROM jobs"
        ).fetchall()
        src_mtime = datetime.fromtimestamp(db_path.stat().st_mtime, KST).strftime("%Y-%m-%d %H:%M KST")
    finally:
        con.close()

    cat_index = {cid: i for i, (cid, _, _, _) in enumerate(CATEGORIES)}
    skill_index = {sid: i for i, (sid, _, _, _) in enumerate(SKILLS)}
    exp_index = {bid: i for i, (bid, _, _) in enumerate(EXP_BUCKETS)}
    reg_index = {bid: i for i, (bid, _) in enumerate(REGION_BUCKETS)}
    dl_index = {bid: i for i, (bid, _) in enumerate(DEADLINE_BUCKETS)}
    platform_index = {name: i for i, name in enumerate(PLATFORMS)}

    postings = []
    company_index = {}
    platform_missing = 0
    coverage = {"experience": 0, "location": 0, "deadline": 0, "skill": 0, "treatment": 0}
    companies_active = set()
    for row in rows:
        text = corpus_of(row)
        cats = [i for i, (_, _, _, pats) in enumerate(CATEGORIES) if pats and matches(pats, text)]
        if not cats:
            cats = [cat_index["general"]]
        skills = [i for i, (_, _, _, pats) in enumerate(SKILLS) if matches(pats, text)]
        treats = [tid for tid, _, pats in TREATMENTS if matches(pats, text)]
        exp_id = experience_bucket(row["experience"])
        reg_id = region_bucket(row["location"])
        days_raw = deadline_days(row)
        days = resolve_days(days_raw, today)
        dl_id = deadline_bucket(days if days is not None else days_raw)

        plat_bits = 0
        plats = _json_list(row["platforms"])
        for name in plats:
            if name in platform_index:
                plat_bits |= 1 << platform_index[name]
            else:
                platform_missing += 1

        try:
            first = datetime.strptime((row["first_seen_at"] or "")[:10], "%Y-%m-%d").date()
        except ValueError:
            first = today

        comp_name = _norm(row["company"])
        if comp_name not in company_index:
            company_index[comp_name] = len(company_index)
        comp_id = company_index[comp_name]

        active = (row["status"] or "").upper() == "ACTIVE"
        if active:
            if row["experience"]:
                coverage["experience"] += 1
            if _norm(row["location"]):
                coverage["location"] += 1
            if days is not None and days != "always":
                coverage["deadline"] += 1
            if skills:
                coverage["skill"] += 1
            if treats:
                coverage["treatment"] += 1
            if row["company"]:
                companies_active.add(_norm(row["company"]))

        postings.append({
            "c": bitmask(cats),
            "s": skills,
            "t": bitmask([TREATMENT_INDEX[tid] for tid in treats]),
            "e": exp_index[exp_id],
            "r": reg_index[reg_id],
            "p": plat_bits,
            "d": dl_index[dl_id],
            "f": first.isoformat(),
            "n": days if isinstance(days, int) else -1,   # 남은 일수(모르면 -1)
            "co": comp_id,
            "a": 1 if active else 0,
        })

    active_total = sum(p["a"] for p in postings)
    if not postings:
        raise RuntimeError("jobs 테이블이 비어 있습니다 — 집계를 만들 수 없습니다.")

    timeline_start = today - timedelta(days=13)
    new_series = []
    for offset in range(14):
        day = (timeline_start + timedelta(days=offset)).isoformat()
        new_series.append({
            "date": day,
            "active": sum(1 for p in postings if p["f"] == day and p["a"]),
            "all": sum(1 for p in postings if p["f"] == day),
        })

    due_series = []
    for offset in range(14):
        day = today + timedelta(days=offset)
        due_series.append({
            "date": day.isoformat(),
            "count": sum(1 for p in postings if p["a"] and p["n"] == offset),
        })

    first_dates = sorted(p["f"] for p in postings)
    meta = {
        "generated_at": generated_at,
        "collected_from": first_dates[0] if first_dates else today.isoformat(),
        "collected_to": first_dates[-1] if first_dates else today.isoformat(),
        "source": "archive.db (읽기 전용)",
        "source_updated_at": src_mtime,
        "source_db": db_path.name,
        "today": today.isoformat(),
        "total": len(postings),
        "active": active_total,
        "expired": len(postings) - active_total,
        "platforms_declared": PLATFORMS,
        "platform_unknown_mentions": platform_missing,
        "coverage": {k: v for k, v in coverage.items()},
        "coverage_base": active_total,
        "companies_active": len(companies_active),
        "companies_total": len(company_index),
        "note": "원문 제목·회사명·URL·본문은 싣지 않습니다. 집계 수치와 분류 결과만 제공합니다.",
    }

    data = {
        "meta": meta,
        "dimensions": {
            "categories": [{"id": cid, "label": label, "short": short} for cid, label, short, _ in CATEGORIES],
            "skills": [{"id": sid, "label": label, "kind": kind} for sid, label, kind, _ in SKILLS],
            "experience": [{"id": bid, "label": label, "short": short} for bid, label, short in EXP_BUCKETS],
            "regions": [{"id": bid, "label": label} for bid, label in REGION_BUCKETS],
            "deadlines": [{"id": bid, "label": label} for bid, label in DEADLINE_BUCKETS],
            "treatments": [{"id": tid, "label": label} for tid, label, _ in TREATMENTS],
            "platforms": PLATFORMS,
        },
        "series": {"new": new_series, "due": due_series},
        "postings": postings,
    }

    out_dir.mkdir(parents=True, exist_ok=True)
    json_path = out_dir / "insights_data.json"
    js_path = out_dir / "insights_data.js"
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    js_body = (
        "/* 보안채용 인덱스 집계 데이터 — build_job_insights.py 자동 생성, 직접 수정 금지 */\n"
        "window.JOB_INSIGHTS = " + payload + ";\n"
    )
    # 직전 데이터를 지키기 위해 임시 파일에 먼저 쓰고 교체한다(중간 실패 시 원본 그대로).
    for path, body in ((json_path, payload), (js_path, js_body)):
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_text(body, encoding="utf-8")
        os.replace(tmp, path)

    summary = {
        "total": len(postings),
        "active": active_total,
        "expired": len(postings) - active_total,
        "companies_active": len(companies_active),
        "categories": len(CATEGORIES),
        "skills_with_hits": sum(1 for i in range(len(SKILLS)) if any(i in p["s"] for p in postings)),
        "json": str(json_path),
        "js": str(js_path),
        "generated_at": generated_at,
    }
    if not quiet:
        print(f"보안채용 인덱스 집계 완료 — 전체 {summary['total']}건 / 활성 {summary['active']}건 "
              f"/ 활성 기업 {summary['companies_active']}곳 / 역량 신호 있는 공고 {coverage['skill']}건")
        print(f"  -> {json_path} ({json_path.stat().st_size:,} bytes)")
        print(f"  -> {js_path} ({js_path.stat().st_size:,} bytes)")
    return summary


# TREATMENTS 인덱스는 모듈 로드 시 한 번 만든다.
TREATMENT_INDEX = {tid: i for i, (tid, _, _) in enumerate(TREATMENTS)}


def main(argv=None):
    ap = argparse.ArgumentParser(description="보안채용 인덱스(job-insights.html) — archive.db 집계 빌드")
    ap.add_argument("--db", help=f"archive.db 경로 (기본: {DEFAULT_DB})")
    ap.add_argument("--out", help=f"출력 디렉터리 (기본: {DEFAULT_OUT})")
    args = ap.parse_args(argv)
    build(db_path=args.db, out_dir=args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
