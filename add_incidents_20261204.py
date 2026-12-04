#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-04 보안사고 아카이브 확충.

incident_crawler.py 가 2026-12-04에 새로 잡은 보도 중 incidents_data.json 에 없던 사건을
원문(데일리시큐·보안뉴스·BleepingComputer)을 직접 열람해 확인한 사실만 넣는다.
망고페이는 3차 침해와 누적 1,432명 규모가 보도돼 기존 항목(mangopay-2026)을 갱신한다.
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "incidents_data.json")

NANO = "https://www.dailysecu.com/news/articleView.html?idxno=209947"
GARAK = "https://www.dailysecu.com/news/articleView.html?idxno=209949"
GOLF = "https://www.dailysecu.com/news/articleView.html?idxno=209945"
WONJU = "https://www.dailysecu.com/news/articleView.html?idxno=209941"
LEZHIN = "https://www.boannews.com/news/articleView.html?idxno=147757"
BARUN = "https://www.dailysecu.com/news/articleView.html?idxno=209937"
SPECTRA = "https://www.dailysecu.com/news/articleView.html?idxno=209942"
SALTWARE = "https://www.boannews.com/news/articleView.html?idxno=147772"
DOORDASH = "https://www.bleepingcomputer.com/news/security/doordash-discloses-data-breach-caused-by-ai-powered-cyberattack/"
ROTTERDAM = "https://www.bleepingcomputer.com/news/security/port-of-rotterdam-authority-investigates-data-breach-exposing-employee-info/"
ABA = "https://www.bleepingcomputer.com/news/security/american-bar-association-battles-ai-powered-cyberattack/"
ACCENTURE = "https://www.boannews.com/news/articleView.html?idxno=147735"
MANGO = "https://www.boannews.com/news/articleView.html?idxno=147756"


def block(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


NEW = [
    {
        "incident_id": "nanotech-assoc-2026",
        "org": "나노기술연구협의회",
        "org_en": "Nano Technology Research Association",
        "region": "domestic",
        "country": "KR",
        "industry": "학회·연구자 협의회",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 협의회 홈페이지 공지 내용을 인용한 데일리시큐 보도(2026-12-04)로 확인한 건입니다.",
        "vector_type": "web",
        "headline": "파일 다운로드 기능 취약점으로 관리자 계정 탈취 — 연구자 회원정보 19개 항목 유출",
        "summary": "나노기술 연구자들의 교류를 지원하는 나노기술연구협의회가 해킹을 당해 회원 개인정보가 유출됐습니다. 협의회는 2026년 12월 3일 홈페이지를 통해 외부 침입자가 파일 다운로드 기능의 보안 취약점을 악용해 관리자 계정을 탈취하고 회원정보에 접근했다고 밝혔습니다. 공격은 12월 2일 오후 8시 52분경부터 오후 11시 33분경까지 약 2시간 41분간 이뤄졌고, 협의회는 다음 날인 3일 오전 8시에 사고를 인지했습니다. 유출 항목은 아이디·이름·이메일·휴대전화번호·주소·생년월일·성별 등 기본정보, 소속기관·부서·직위 등 소속정보, 학위·학위기관·전공·관련분야·학회·홈페이지 등 학력·경력정보, 관리자 메모·회원 구분·회원 상태까지 총 19개 항목입니다. 전체 피해 회원 수와 관리자 메모에 담긴 구체적 내용은 공개되지 않았습니다.",
        "vector": block("파일 다운로드 기능의 보안 취약점 악용 → 관리자 계정 탈취 후 회원정보 접근", NANO, "2026-12-04"),
        "cause": block("파일 다운로드 기능 취약점의 구체적 유형과 관리자 계정 권한 범위는 공개되지 않음", NANO, "2026-12-04"),
        "impact": block("회원 19개 항목(아이디·이름·이메일·휴대전화번호·주소·생년월일·성별, 소속기관·부서·직위, 학위·학위기관·전공·관련분야·학회·홈페이지, 관리자 메모·회원 구분·회원 상태) — 전체 피해 인원 미공개", NANO, "2026-12-04"),
        "remediation": block("침입 경로 차단·취약점 보완, 전체 회원 비밀번호 초기화, 개인정보보호위원회·KISA 신고 및 추가 보안점검", NANO, "2026-12-04"),
        "occurred_date": "2026-12-02",
        "occurred_precision": "day",
        "discovered_date": "2026-12-03",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-03",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": NANO,
        "incident_status_checked_on": "2026-12-04",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "협의회 홈페이지 공지를 인용한 보도로 확인했으나 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-04 07:58)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": NANO,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "취약점 악용 침입", "date": "2026-12-02", "date_label": "2026-12-02",
             "detail": "파일 다운로드 기능 취약점 악용, 관리자 계정 탈취 후 회원정보 접근 (약 2시간 41분)", "source_url": NANO},
            {"key": "discovered", "label": "사고 인지", "date": "2026-12-03", "date_label": "2026-12-03",
             "detail": "오전 8시 사고 인지 후 침입 경로 차단·취약점 보완", "source_url": NANO},
            {"key": "disclosed", "label": "홈페이지 공지", "date": "2026-12-03", "date_label": "2026-12-03",
             "detail": "유출 항목과 비밀번호 초기화 안내 게시, 관계기관 신고", "source_url": NANO},
        ],
        "sources": [
            {"label": "데일리시큐 — 나노기술연구협의회, 해킹으로 관리자 계정 탈취·회원정보 유출", "url": NANO, "date": "2026-12-04", "kind": "언론"},
        ],
        "aliases": ["나노기술연구협의회", "NTRA"],
    },
    {
        "incident_id": "garak-jungangcheongwa-2026",
        "org": "중앙청과",
        "org_en": "Jungang Cheongwa Co., Ltd.",
        "region": "domestic",
        "country": "KR",
        "industry": "농수산물 도매 유통(도매시장법인)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 홈페이지 사과문을 인용한 데일리시큐 보도(2026-12-04)로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "업무시스템 비인가 접근으로 홈페이지 회원 4,370건 항목 유출",
        "summary": "서울 가락농수산물도매시장의 도매시장법인 중앙청과가 외부 해킹 공격을 받아 홈페이지 회원 개인정보가 유출됐습니다. 중앙청과는 2026년 12월 3일 공식 홈페이지에 사과문을 게시하고, 지난 1일 회사 업무시스템에 대한 외부 비인가 접근으로 고객 개인정보가 유출된 사실을 확인했다고 밝혔습니다. 공개된 유출 내역은 관리번호·성명·회원 아이디·가입일 4,187건과 관리번호·성명·회원 아이디·가입일·휴대전화번호 183건으로 단순 합산 4,370건이며, 중복 여부가 공개되지 않아 정확한 피해 인원은 확인되지 않았습니다. 비밀번호는 공개된 유출 항목에 포함되지 않았습니다. 최초 침입 시점과 공격 수법, 공격에 사용된 계정의 탈취 여부, 피해 고객 개별 통지 여부는 공개되지 않았습니다.",
        "vector": block("회사 업무시스템에 대한 외부 비인가 접근 (침입 경로·수법 미공개)", GARAK, "2026-12-04"),
        "cause": block("최초 침입 시점과 침입 경로, 공격에 사용된 계정의 탈취 여부는 미공개", GARAK, "2026-12-04"),
        "impact": block("관리번호·성명·회원 아이디·가입일 4,187건 + 관리번호·성명·회원 아이디·가입일·휴대전화번호 183건(합산 4,370건, 중복 미공개) — 거래·정산 금융정보는 공개 항목에 없음", GARAK, "2026-12-04"),
        "remediation": block("침해 시스템 네트워크 격리, 침입 경로 차단, 공격에 사용된 계정 권한 회수·비활성화 및 시스템 접근 권한 조정, 관계기관 신고·조사", GARAK, "2026-12-04"),
        "occurred_date": "2026-12-01",
        "occurred_precision": "day",
        "discovered_date": "2026-12-01",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-03",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": GARAK,
        "incident_status_checked_on": "2026-12-04",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 홈페이지 사과문을 인용한 보도로 확인했으나 사과문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-04 08:05)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": GARAK,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "업무시스템 비인가 접근", "date": "2026-12-01", "date_label": "2026-12-01",
             "detail": "외부 비인가 접근으로 고객 개인정보 유출", "source_url": GARAK},
            {"key": "disclosed", "label": "홈페이지 사과문 게시", "date": "2026-12-03", "date_label": "2026-12-03",
             "detail": "유출 내역 공개, 침해 시스템 격리·계정 권한 회수, 관계기관 신고", "source_url": GARAK},
        ],
        "sources": [
            {"label": "데일리시큐 — 가락시장 중앙청과 업무시스템 해킹…고객 개인정보 4000여 건 유출", "url": GARAK, "date": "2026-12-04", "kind": "언론"},
        ],
        "aliases": ["중앙청과", "가락시장 중앙청과"],
    },
    {
        "incident_id": "golfzon-county-2026",
        "org": "골프존카운티",
        "org_en": "Golfzon County",
        "region": "domestic",
        "country": "KR",
        "industry": "골프장 운영",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 개인정보 유출 가능성 공지를 인용한 데일리시큐 단독 보도(2026-12-04)로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "비정상 경로로 서버 접근 — 고객 예약정보 8개 항목 유출 가능성",
        "summary": "골프장 운영기업 골프존카운티가 외부 공격을 받아 고객 개인정보와 예약정보가 유출됐을 가능성이 제기됐습니다. 회사는 2026년 12월 3일 개인정보 유출 가능성 공지를 통해 지난 1일 외부의 비정상적인 접근을 인지하고 즉시 차단했으며, 긴급 점검 과정에서 일부 고객 정보가 유출됐을 가능성을 확인했다고 밝혔습니다. 신원 미상의 공격자가 비정상적인 경로로 서버에 접근해 일부 예약정보를 조회한 것으로 추정됩니다. 유출 가능성이 있는 항목은 라운드 일자·티타임·코스정보·내장자명·연락처·성별·프로필 이미지·그린피 등 8개이며, 비밀번호와 결제정보는 포함되지 않았다고 회사는 설명했습니다. 정확한 침해 시점과 피해 고객 수, 실제 정보 반출 여부는 공개되지 않았습니다.",
        "vector": block("비정상적인 경로를 통한 서버 접근·예약정보 조회 추정 (수법 미공개)", GOLF, "2026-12-04"),
        "cause": block("침해 시점과 접근 경로, 취약점 내용은 공개되지 않음", GOLF, "2026-12-04"),
        "impact": block("라운드 일자·티타임·코스정보·내장자명·연락처·성별·프로필 이미지·그린피 등 8개 항목 유출 가능성 — 피해 고객 수·실제 반출 여부 미공개", GOLF, "2026-12-04"),
        "remediation": block("공격 이용 IP·접근 경로 차단, 취약점 긴급 조치, 개인정보보호위원회·KISA 신고, 추가 유출 조사", GOLF, "2026-12-04"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-12-01",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-03",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": GOLF,
        "incident_status_checked_on": "2026-12-04",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사가 '유출 가능성' 단계로 공지한 내용을 인용한 단독 보도로, 실제 유출 범위와 피해 규모가 확정되지 않아 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 단독 보도(2026-12-04 07:53)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": GOLF,
        "penalties": [],
        "stages": [
            {"key": "discovered", "label": "비정상 접근 인지·차단", "date": "2026-12-01", "date_label": "2026-12-01",
             "detail": "외부 비정상 접근 인지 후 즉시 차단, 긴급 점검 착수", "source_url": GOLF},
            {"key": "disclosed", "label": "유출 가능성 공지", "date": "2026-12-03", "date_label": "2026-12-03",
             "detail": "유출 가능 항목 8개 안내, 관계기관 신고, 비밀번호 변경 권고", "source_url": GOLF},
        ],
        "sources": [
            {"label": "데일리시큐 — [단독] 골프존카운티 해킹…고객 이름·연락처·골프장 예약정보 유출 가능성", "url": GOLF, "date": "2026-12-04", "kind": "언론"},
        ],
        "aliases": ["골프존카운티", "Golfzon County"],
    },
    {
        "incident_id": "wonju-police-112-2026",
        "org": "강원경찰청 원주경찰서",
        "org_en": "Wonju Police Station, Gangwon Provincial Police Agency",
        "region": "domestic",
        "country": "KR",
        "industry": "공공(경찰)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 원주경찰서 형사과 명의 홈페이지 유출 통지문을 인용한 데일리시큐 보도(2026-12-03)로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "112 신고자 성명 구두 누설 — 발생 1년 4개월 뒤에 유출 공지",
        "summary": "강원경찰청 원주경찰서에서 112 신고자의 신원을 특정할 수 있는 개인정보가 외부로 유출된 사실이 확인됐습니다. 외부 해킹이 아니라 구두 누설로 발생한 사고입니다. 원주경찰서가 홈페이지에 게시한 개인정보 유출 통지문에 따르면 2025년 8월 초순경 2024년 3월 28일 접수된 112 신고자의 성명이 외부로 유출됐고, 경찰은 유출 사실을 인지한 뒤 조사해 구두로 정보가 누설된 사실을 확인했습니다. 별도 파일이나 자료가 없어 원본 삭제 조치는 필요하지 않다고 밝혔습니다. 원주경찰서는 2026년 12월 1일 오전 9시 23분 홈페이지에 통지문과 사과문을 게시했는데, 사고 발생 시점으로부터 약 1년 4개월이 지난 뒤였습니다. 누가 누구에게 어떤 경위로 누설했는지와 경찰의 최초 인지 시점, 관련 직원 징계·수사 여부는 공개되지 않았습니다.",
        "vector": block("경찰 내부에서 112 신고자 성명을 구두로 누설 (구체 경위 미공개)", WONJU, "2026-12-04"),
        "cause": block("구두 누설로 발생, 원본 파일·자료는 존재하지 않아 삭제 조치 불필요 — 누설 경위는 미공개", WONJU, "2026-12-04"),
        "impact": block("112 신고자 성명 1개 항목 (신원 특정 가능)", WONJU, "2026-12-04"),
        "remediation": block("직원 대상 개인정보 보호 교육, 내부 개인정보 보호 관리체계 개선, 피해구제 절차 안내", WONJU, "2026-12-04"),
        "occurred_date": "2025-08",
        "occurred_precision": "month",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-12-01",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": WONJU,
        "incident_status_checked_on": "2026-12-04",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "원주경찰서 홈페이지 통지문을 인용한 보도로 확인했으나 통지문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-03 17:04, 2026-12-04 10:05 업데이트)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": WONJU,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "신고자 성명 구두 누설", "date": "2025-08", "date_label": "2025-08",
             "detail": "2024-03-28 접수 112 신고자의 성명이 구두로 외부에 누설", "source_url": WONJU},
            {"key": "disclosed", "label": "홈페이지 유출 통지·사과", "date": "2026-12-01", "date_label": "2026-12-01",
             "detail": "형사과 명의 유출 통지문·사과문 게시(사고 발생 약 1년 4개월 후)", "source_url": WONJU},
        ],
        "sources": [
            {"label": "데일리시큐 — 원주경찰서, 112 신고자 신원 외부 누설…사고 발생 1년 4개월 만에 유출 공지", "url": WONJU, "date": "2026-12-03", "kind": "언론"},
        ],
        "aliases": ["원주경찰서", "강원경찰청 원주경찰서"],
    },
    {
        "incident_id": "lezhin-2026",
        "org": "레진엔터테인먼트",
        "org_en": "Lezhin Entertainment",
        "region": "domestic",
        "country": "KR",
        "industry": "웹툰 플랫폼",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 발표를 보도한 보안뉴스 기사(2026-12-03)로 확인한 건입니다.",
        "vector_type": "db",
        "headline": "시스템 이전 과정에서 324만 건 개인정보 유출 — 고객 문의 내역 4만9천 건 포함",
        "summary": "웹툰 서비스 기업 레진엔터테인먼트에서 300만 건 이상의 개인정보 유출 사고가 발생했습니다. 회사는 2026년 12월 3일 과거 시스템 이전 과정에서 2024년 6월 이전 가입 고객의 개인정보가 유출된 사실을 확인하고 같은 날 개인정보보호위원회에 자진 신고했습니다. 유출 항목은 아이디·생년월일·이메일 주소이며, 생년월일과 이메일 주소가 함께 포함된 정보가 약 324만 건, 고객 문의 내역 약 4만9천 건도 유출된 것으로 파악됐습니다. 회사는 해당 데이터가 과거 저장소에 보관된 데이터로 현재 운영 중인 시스템과는 무관하다고 설명했습니다. 유출 경위와 유출 시점은 아직 확인되지 않았고, 회사는 데이터 이전·보관 이력 전수조사와 정보보안 체계 점검에 착수했습니다.",
        "vector": block("과거 시스템 이전 과정에서 저장소에 남은 데이터 유출 (구체 경로 미공개)", LEZHIN, "2026-12-03"),
        "cause": block("데이터 이전·보관 이력 전수조사 중 — 유출 경로와 시점 미확인", LEZHIN, "2026-12-03"),
        "impact": block("아이디·생년월일·이메일 주소 약 324만 건, 고객 문의 내역 약 4만9천 건 (2024년 6월 이전 가입 고객)", LEZHIN, "2026-12-03"),
        "remediation": block("개인정보보호위원회 자진 신고, 데이터 이전·보관 이력 전수조사, 정보보안 체계 점검·보완", LEZHIN, "2026-12-03"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-12-03",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-03",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": LEZHIN,
        "incident_status_checked_on": "2026-12-04",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 발표를 인용한 보도로 확인했으나 회사 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "보안뉴스 보도(2026-12-03 15:30, 2026-12-04 09:23 업데이트)를 열람했습니다.",
        "regulatory_status": "조사",
        "regulatory_status_source_url": LEZHIN,
        "penalties": [],
        "stages": [
            {"key": "discovered", "label": "유출 사실 확인·자진 신고", "date": "2026-12-03", "date_label": "2026-12-03",
             "detail": "과거 시스템 이전 과정의 유출 확인, 개인정보보호위원회 자진 신고", "source_url": LEZHIN},
            {"key": "disclosed", "label": "사과·조사 착수 발표", "date": "2026-12-03", "date_label": "2026-12-03",
             "detail": "전수조사·정보보안 체계 점검 착수, 결과 투명 공개 약속", "source_url": LEZHIN},
        ],
        "sources": [
            {"label": "보안뉴스 — 레진엔터테인먼트 324만명 개인정보 유출... 고객 문의 내역도 털려", "url": LEZHIN, "date": "2026-12-03", "kind": "언론"},
        ],
        "aliases": ["레진엔터테인먼트", "레진코믹스", "Lezhin"],
    },
    {
        "incident_id": "baruncompany-letterb-2026",
        "org": "바른컴퍼니(바른손카드)",
        "org_en": "Barun Company (Barunson Card)",
        "region": "domestic",
        "country": "KR",
        "industry": "모바일 청첩장·카드 서비스",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 홈페이지 유출 공지를 인용한 데일리시큐 보도(2026-12-03)로 확인한 건입니다.",
        "vector_type": "web",
        "headline": "자동화 수단으로 모바일 청첩장 개인정보 대량 수집 — 신랑·신부·혼주 정보와 축의금 계좌번호 유출",
        "summary": "바른손카드 운영사 바른컴퍼니가 운영하는 모바일 청첩장 서비스 '레터비콤마(letterB,)'에서 개인정보 유출 사고가 발생했습니다. 회사는 2026년 12월 2일 오후 7시 44분 홈페이지를 통해 신원이 확인되지 않은 제3자가 11월 26일부터 30일까지 자동화된 수단으로 다수의 모바일 청첩장 페이지에 접속해 개인정보를 수집했다고 공지했습니다. 회사는 30일 접속 기록 분석 과정에서 이를 확인했습니다. 유출 정보는 신랑·신부 및 혼주의 이름과 연락처, 축의금 계좌번호, 결혼식 일시·장소, 청첩장에 등록된 사진 등이며 주민등록번호 등 고유식별정보는 포함되지 않았습니다. 전체 피해 인원과 유출된 청첩장 수는 공개되지 않았습니다. 회사는 지난 10월에도 데이터베이스 불법 접근에 따른 개인정보 유출 가능성을 공지한 바 있어 두 달도 지나지 않아 다시 사고가 발생했습니다.",
        "vector": block("외부 제3자가 자동화된 수단으로 다수 모바일 청첩장 페이지에 접속해 정보 수집", BARUN, "2026-12-03"),
        "cause": block("자동화된 대량 접근을 막는 접근 통제 미흡 (구체 취약점 미공개)", BARUN, "2026-12-03"),
        "impact": block("신랑·신부·혼주 이름과 연락처, 축의금 계좌번호, 결혼식 일시·장소, 청첩장 사진 — 전체 인원·청첩장 수 미공개", BARUN, "2026-12-03"),
        "remediation": block("11월 30일 접속 경로 차단·자동화 대량 수집 방지 조치 강화, 개인정보보호위원회 신고 및 수사기관 수사 의뢰, 2차 피해 주의 안내", BARUN, "2026-12-03"),
        "occurred_date": "2026-11-26",
        "occurred_precision": "day",
        "discovered_date": "2026-11-30",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-02",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BARUN,
        "incident_status_checked_on": "2026-12-04",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 홈페이지 공지를 인용한 보도로 확인했으나 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-03 16:34)를 열람했습니다. 같은 사고를 다룬 보안뉴스 보도(2026-12-03)도 있습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BARUN,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "자동화 수단으로 청첩장 정보 수집", "date": "2026-11-26", "date_label": "2026-11-26~11-30",
             "detail": "11월 26~30일 다수 모바일 청첩장 페이지에 자동 접속해 개인정보 수집", "source_url": BARUN},
            {"key": "discovered", "label": "접속 기록 분석으로 확인·차단", "date": "2026-11-30", "date_label": "2026-11-30",
             "detail": "접속 기록 분석으로 수집 사실 확인, 이용 경로 차단", "source_url": BARUN},
            {"key": "disclosed", "label": "홈페이지 유출 공지", "date": "2026-12-02", "date_label": "2026-12-02",
             "detail": "유출 항목 안내, 개인정보보호위원회 신고·수사 의뢰 계획 공지", "source_url": BARUN},
        ],
        "sources": [
            {"label": "데일리시큐 — 모바일 청첩장 개인정보 대량 유출…바른컴퍼니, 두 달도 안 돼 또 보안사고", "url": BARUN, "date": "2026-12-03", "kind": "언론"},
        ],
        "aliases": ["바른컴퍼니", "바른손카드", "레터비콤마", "letterB"],
    },
    {
        "incident_id": "spectra-2026",
        "org": "스펙트라(Spectra)",
        "org_en": "Spectra",
        "region": "domestic",
        "country": "KR",
        "industry": "기업용 상담·AI 커뮤니케이션 솔루션(SaaS)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 안내문을 인용한 데일리시큐 단독 보도(2026-12-03)로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "사내·구독 서비스 운영 서버 비인가 접근 — 상담 이용자 연락처 유출 가능성",
        "summary": "기업용 상담·AI 커뮤니케이션 솔루션 기업 스펙트라가 외부 해킹을 받아 고객 개인정보가 유출됐을 가능성이 제기됐습니다. 회사는 2026년 12월 2일 오전 0시 22분 외부인의 비인가 접근을 인지하고 KISA에 침해사고를 신고했습니다. 침해 시점은 11월 30일부터 12월 2일 사이로 추정되며 정확한 침입 시점과 경로는 조사 중입니다. 사내 서버뿐 아니라 고객사에 제공하는 구독 서비스 운영 서버 일부에서도 비인가 접근이 확인됐습니다. 현재까지 유출 가능성이 있는 정보는 상담 서비스 이용자의 이메일 주소 등 연락처 정보이며, 실제 유출 여부와 피해 인원, 영향권 고객사 규모는 확정되지 않았습니다. 회사는 2025년 12월 기준 누적 400곳 이상 고객사에 솔루션을 공급했고, LG전자·EBS·한섬 EQL 등에서 위탁·재위탁 관계가 확인됐지만 이들이 이번 침해의 영향을 받았다는 사실은 확인되지 않았습니다.",
        "vector": block("사내 서버·구독 서비스 운영 서버에 대한 외부인 비인가 접근 (경로 조사 중)", SPECTRA, "2026-12-03"),
        "cause": block("정확한 침입 시점·공격 경로 조사 중 — 외부 전문기관 정밀 조사 진행", SPECTRA, "2026-12-03"),
        "impact": block("상담 서비스 이용자 이메일 주소 등 연락처 유출 가능성 — 실제 유출 여부·피해 인원·영향 고객사 미확정", SPECTRA, "2026-12-03"),
        "remediation": block("침해 서버 접근 경로 차단·시스템 상태 보존, 외부 전문기관 정밀 조사, 운영 서버·DB·계정 비밀번호·접속정보 일괄 변경, KISA 신고·고객사 개별 안내", SPECTRA, "2026-12-03"),
        "occurred_date": "2026-11-30",
        "occurred_precision": "day",
        "discovered_date": "2026-12-02",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-02",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": SPECTRA,
        "incident_status_checked_on": "2026-12-04",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 서버 침해사고·개인정보 유출 가능성 안내문을 인용한 단독 보도로, 실제 유출이 확정되지 않아 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-03 21:29, 2026-12-04 06:55 업데이트)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": SPECTRA,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "서버 비인가 접근 추정", "date": "2026-11-30", "date_label": "2026-11-30~12-02",
             "detail": "사내 서버·구독 서비스 운영 서버 일부 비인가 접근 (시점 추정)", "source_url": SPECTRA},
            {"key": "discovered", "label": "침해 인지·KISA 신고", "date": "2026-12-02", "date_label": "2026-12-02",
             "detail": "오전 0시 22분 인지, KISA 침해사고 신고, 접근 경로 차단", "source_url": SPECTRA},
            {"key": "disclosed", "label": "고객사 안내문 발송", "date": "2026-12-02", "date_label": "2026-12-02",
             "detail": "침해사고·유출 가능성 안내, 접속정보 변경·정밀 조사 착수", "source_url": SPECTRA},
        ],
        "sources": [
            {"label": "데일리시큐 — [단독] 기업용 상담 솔루션 업체 스펙트라 해킹…고객 개인정보 유출 가능성", "url": SPECTRA, "date": "2026-12-03", "kind": "언론"},
        ],
        "aliases": ["스펙트라", "Spectra", "디웍스", "DWorks"],
    },
    {
        "incident_id": "saltware-2026",
        "org": "솔트웨어",
        "org_en": "Saltware",
        "region": "domestic",
        "country": "KR",
        "industry": "클라우드 관리서비스(MSP)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사가 고객사에 보낸 공지를 인용한 보안뉴스 보도(2026-12-03)로 확인한 건입니다.",
        "vector_type": "credential",
        "headline": "핏클라우드 계정 도용으로 관리자 자격 증명 탈취 — 고객사 AWS 키 유출 가능성",
        "summary": "공공기관·대학·기업 클라우드를 운영하는 관리사업자(MSP) 솔트웨어에서 외부 해킹으로 내부 시스템이 침해됐습니다. 회사가 2026년 12월 3일 고객사에 보낸 공지에 따르면 지난 2일 외부 공겨자가 자체 클라우드 관리 플랫폼 '핏클라우드(FitCloud)' 계정을 도용해 내부 시스템에 침입했고, 이 과정에서 회사의 관리자 접속 권한(자격 증명)을 빼내 일부 고객사의 AWS 계정에 무단 접근했습니다. 회사는 당일 밤 공격에 쓰인 자격 증명을 차단하고 접근이 확인된 고객사에 개별 통지했습니다. AWS 비용 조회용으로 고객사가 제공한 연동 액세스 키의 유출 가능성도 제기돼, 회사는 고객사에 액세스 키 비활성화·삭제, 루트 키 삭제, 핏클라우드 사용자 비밀번호 변경과 다중 인증 등록, 2일 오후 6시 이후 미생성 리소스·이상 비용 점검을 요청했습니다. 전체 피해 고객사 규모와 최초 계정 도용 경위, KISA 등 관계기관 신고 여부는 공지에 담기지 않았습니다.",
        "vector": block("외부 공격자의 핏클라우드 계정 도용 → 내부 시스템 침입 → 관리자 자격 증명 탈취 → 일부 고객사 AWS 계정 무단 접근", SALTWARE, "2026-12-03"),
        "cause": block("플랫폼 계정 도용 경위와 다중 인증·권한 분리 적용 여부는 조사 중, 고객사 연동 키 보관 구조가 연쇄 침해 경로", SALTWARE, "2026-12-03"),
        "impact": block("일부 고객사 AWS 계정 무단 접근, AWS 비용 조회용 연동 액세스 키 유출 가능성 — 계정별 열람 정보·피해 고객사 규모 조사 중", SALTWARE, "2026-12-03"),
        "remediation": block("공격에 사용된 자격 증명 차단, 접근 확인 고객사 개별 통지, 고객사 액세스 키 비활성화·삭제 및 루트 키 삭제, MFA 등록, 이상 리소스·비용·클라우드트레일 점검 요청", SALTWARE, "2026-12-03"),
        "occurred_date": "2026-12-02",
        "occurred_precision": "day",
        "discovered_date": "2026-12-02",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-03",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": SALTWARE,
        "incident_status_checked_on": "2026-12-04",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사가 고객사에 보낸 공지 내용을 인용한 보도로 확인했으나 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "보안뉴스 보도(2026-12-03 18:20)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": SALTWARE,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "핏클라우드 계정 도용·내부 침입", "date": "2026-12-02", "date_label": "2026-12-02",
             "detail": "계정 도용으로 내부 시스템 침입, 관리자 자격 증명 탈취, 일부 고객사 AWS 계정 무단 접근", "source_url": SALTWARE},
            {"key": "disclosed", "label": "고객사 공지", "date": "2026-12-03", "date_label": "2026-12-03",
             "detail": "당일 밤 자격 증명 차단, 고객사 긴급 조치 요청 공지", "source_url": SALTWARE},
        ],
        "sources": [
            {"label": "보안뉴스 — 계정 하나 뚫린 '솔트웨어'… 고객사 AWS 키 유출 가능성", "url": SALTWARE, "date": "2026-12-03", "kind": "언론"},
        ],
        "aliases": ["솔트웨어", "Saltware", "핏클라우드", "FitCloud"],
    },
    {
        "incident_id": "doordash-2026",
        "org": "도어대시(DoorDash)",
        "org_en": "DoorDash, Inc.",
        "region": "overseas",
        "country": "US",
        "industry": "음식 배달 플랫폼",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사가 제공한 유출 통지와 홈페이지 FAQ를 인용한 BleepingComputer 보도(2026-12-03)로 확인한 건입니다.",
        "vector_type": "web",
        "headline": "AI 자동화 도구로 취약점 악용 — 10월 22일~11월 25일 사용자 연락처 유출",
        "summary": "도어대시(DoorDash)가 AI 자동화 도구를 이용한 공격으로 사용자 정보가 유출돼 이용자에게 통지했습니다. 회사는 2026년 11월 불법 활동을 발견하고 즉시 조사에 착수해 공격자 접근을 차단하고 영향받은 시스템을 패치했으며, 공격자가 2026년 10월 22일부터 11월 25일 사이에 사용자 정보를 열람·탈취한 것으로 확인했습니다. 회사 홈페이지 FAQ에 따르면 공격자는 자동화된 AI 도구로 취약점을 악용해 시스템에 접근했습니다. 유출 정보 대부분은 이름·이메일 주소·전화번호·배달 주소·배달 도착 위치 등 연락처 정보이고, 일부 배달원(다셔)의 경우 완료·배정된 배달 건수, 첫 배달 날짜, 특정 추천 보너스 금액도 포함됐을 수 있습니다. 비밀번호, 전체 은행 계좌 정보, 결제 카드 정보는 유출되지 않았고 배달원의 정부 발급 신분증 번호·운전면허 정보도 접근되지 않았다고 회사는 밝혔습니다. 피해 이용자 수와 취약점 세부 내용, 공격자 신원은 공개되지 않았습니다.",
        "vector": block("자동화된 AI 도구로 취약점 악용 → 시스템 접근·정보 탈취", DOORDASH, "2026-12-03"),
        "cause": block("알려진 취약점 유형·세부 내용은 미공개, 회사는 AI 기반 취약점 탐색·조치 확대 중", DOORDASH, "2026-12-03"),
        "impact": block("이름·이메일·전화번호·배달 주소·도착 위치, 일부 배달원의 배달 건수·첫 배달일·추천 보너스 금액 — 피해 규모 미공개, 비밀번호·카드·은행계좌 정보는 미포함", DOORDASH, "2026-12-03"),
        "remediation": block("공격자 접근 차단, 영향 시스템 패치, 독립 보안업체 조사 의뢰, 수사기관 신고, 이용자 통지, AI 기반 취약점 발견·조치 확대", DOORDASH, "2026-12-03"),
        "occurred_date": "2026-10-22",
        "occurred_precision": "day",
        "discovered_date": "2026-11",
        "discovered_precision": "month",
        "disclosed_date": "2026-12-03",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "복구 확인",
        "incident_status_source_url": DOORDASH,
        "incident_status_checked_on": "2026-12-04",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사가 BleepingComputer에 제공한 유출 통지와 홈페이지 FAQ를 인용한 보도로 확인했으나 통지·FAQ 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "BleepingComputer 보도(2026-12-03 20:08)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": DOORDASH,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "AI 자동화 공격으로 정보 탈취", "date": "2026-10-22", "date_label": "2026-10-22~11-25",
             "detail": "자동화된 AI 도구로 취약점을 악용해 사용자 정보 열람·탈취", "source_url": DOORDASH},
            {"key": "discovered", "label": "불법 활동 발견·차단", "date": "2026-11", "date_label": "2026-11",
             "detail": "11월 불법 활동 발견, 공격자 접근 차단·시스템 패치, 독립 보안업체 조사 의뢰", "source_url": DOORDASH},
            {"key": "disclosed", "label": "이용자 유출 통지", "date": "2026-12-03", "date_label": "2026-12-03",
             "detail": "영향 이용자 통지, 수사기관 신고, 표적 피싱 주의 안내", "source_url": DOORDASH},
        ],
        "sources": [
            {"label": "BleepingComputer — DoorDash discloses data breach caused by AI-powered cyberattack", "url": DOORDASH, "date": "2026-12-03", "kind": "언론"},
        ],
        "aliases": ["도어대시", "DoorDash", "다셔", "Dasher"],
    },
    {
        "incident_id": "rotterdam-port-2026",
        "org": "로테르담 항만공사(Port of Rotterdam Authority)",
        "org_en": "Port of Rotterdam Authority",
        "region": "overseas",
        "country": "NL",
        "industry": "항만 운영(공공기관)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 항만공사 발표를 인용한 BleepingComputer 보도(2026-12-03)로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "사이버 공격으로 직원 개인정보 유출 — 항만 운영·고객 데이터 영향 없음",
        "summary": "유럽 최대 항만인 로테르담 항만을 관리·운영하는 로테르담 항만공사가 최근 사이버 공격으로 직원 개인정보가 유출됐다고 밝혔습니다. 항만공사는 침해를 탐지한 직후 시스템을 확보하고 영향을 받은 직원에게 유출 사실을 통지했습니다. 유출된 정보는 직원의 이름·직책·업무용 전화번호·이메일 주소입니다. 항만공사는 내부 전문가와 외부 전문가가 함께 조사 중이라고 밝혔으며, 침해 탐지 시점과 공격 주체, 피해 직원 수는 공개하지 않았습니다. 항만 운영에는 영향이 없고 고객 데이터에는 공격자가 접근하지 못했다고 설명했습니다. 항만 지역의 다른 사업자가 영향을 받았다거나 고객·공급업체 등 제3자 데이터가 열람됐다는 징후도 없다고 밝혔습니다. 항만공사는 직원 1,400여 명을 두고 매출 약 9억4,000만 유로 규모입니다.",
        "vector": block("사이버 공격에 의한 시스템 침해·직원 정보 유출 (공격 수법 미공개)", ROTTERDAM, "2026-12-03"),
        "cause": block("침해 경로와 공격 주체는 조사 중 — 공개되지 않음", ROTTERDAM, "2026-12-03"),
        "impact": block("직원 이름·직책·업무용 전화번호·이메일 주소 — 피해 직원 수 미공개, 고객 데이터·항만 운영 영향 없음", ROTTERDAM, "2026-12-03"),
        "remediation": block("침해 탐지 직후 시스템 보호 조치, 내부·외부 전문가 합동 조사, 영향 직원 통지", ROTTERDAM, "2026-12-03"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": None,
        "disclosed_precision": "unknown",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": ROTTERDAM,
        "incident_status_checked_on": "2026-12-04",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "항만공사 발표를 인용한 보도로 확인했으나 발표 원문은 직접 열람하지 않고 일자도 보도에 명시되지 않아 언론 보도 단계로 구분했습니다.",
        "source_note": "BleepingComputer 보도(2026-12-03 04:08)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": ROTTERDAM,
        "penalties": [],
        "stages": [
            {"key": "disclosed", "label": "침해 공개·직원 통지", "date": None, "date_label": "일자 미공개",
             "detail": "사이버 공격에 따른 직원 정보 유출 공개, 시스템 보호 조치·조사 착수", "source_url": ROTTERDAM},
        ],
        "sources": [
            {"label": "BleepingComputer — Port of Rotterdam Authority discloses data breach after cyberattack", "url": ROTTERDAM, "date": "2026-12-03", "kind": "언론"},
        ],
        "aliases": ["로테르담 항만공사", "Port of Rotterdam Authority", "로테르담항"],
    },
    {
        "incident_id": "aba-2026",
        "org": "미국변호사협회(American Bar Association)",
        "org_en": "American Bar Association",
        "region": "overseas",
        "country": "US",
        "industry": "법률 전문단체",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 협회 발언과 홈페이지 FAQ를 인용한 BleepingComputer 보도(2026-12-03)로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "AI 기반 악성 트래픽으로 웹사이트 11월 24일부터 오프라인 — 침해·금전 요구 주장은 미확인",
        "summary": "미국변호사협회(ABA)가 AI 기반 악성 활동에 대응해 2026년 11월 24일 웹사이트를 선제적으로 내렸고, 일주일이 넘도록 복구되지 않고 있습니다. ABA는 BleepingComputer에 ‘웹사이트는 11월 24일 대량의 AI 기반 악성 활동 이후 협회가 선제적으로 오프라인으로 전환했으며, 조치와 테스트가 끝날 때까지 내려가 있다’고 확인했습니다. 홈페이지 FAQ에는 ‘ABA 웹사이트는 현재 대량의 AI 기반 악성 활동으로 이용할 수 없다’고 안내했습니다. 다만 협회는 시스템 침해 여부와 금전 요구(협박) 수신 여부에 대한 질문에는 답하지 않았고, 공격의 성격과 AI가 어떻게 이용됐는지도 공개하지 않았습니다. 보도에는 협회가 보안 침해와 금전 요구를 겪었다는 관계자 주장이 담겼으나 독립적으로 확인되지 않았습니다. 사이트 중단으로 온라인 회원 갱신이 지연되고 있으며, 협회는 복구 전까지 회원 자격을 정지하지 않겠다고 밝혔습니다.",
        "vector": block("대량의 AI 기반 악성 활동 (구체 수법·침해 여부 미공개)", ABA, "2026-12-03"),
        "cause": block("공격 성격과 AI 이용 방식 미공개 — 침해·협박 주장은 미확인", ABA, "2026-12-03"),
        "impact": block("웹사이트 11월 24일부터 오프라인(온라인 회원 갱신 지연) — 정보 유출 범위·침해 여부 미확인", ABA, "2026-12-03"),
        "remediation": block("웹사이트 선제 오프라인, 조치·테스트 진행, 회원 자격 정지 유예, 이벤트 등록은 외부 플랫폼으로 우회", ABA, "2026-12-03"),
        "occurred_date": "2026-11-24",
        "occurred_precision": "day",
        "discovered_date": "2026-11-24",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-02",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": ABA,
        "incident_status_checked_on": "2026-12-04",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "협회가 확인한 웹사이트 중단 사실은 보도로 확인했으나 침해·금전 요구 주장은 독립 확인되지 않아 언론 보도 단계로 구분했습니다.",
        "source_note": "BleepingComputer 보도(2026-12-03 16:39)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": ABA,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "AI 기반 악성 활동·웹사이트 오프라인", "date": "2026-11-24", "date_label": "2026-11-24",
             "detail": "대량 AI 기반 악성 활동에 대응해 협회가 웹사이트 선제 중단", "source_url": ABA},
            {"key": "disclosed", "label": "FAQ 공지", "date": "2026-12-02", "date_label": "2026-12-02",
             "detail": "악성 활동으로 사이트 이용 불가 안내, 조치·테스트 진행", "source_url": ABA},
        ],
        "sources": [
            {"label": "BleepingComputer — American Bar Association battles AI-powered cyberattack", "url": ABA, "date": "2026-12-03", "kind": "언론"},
        ],
        "aliases": ["ABA", "미국변호사협회", "American Bar Association"],
    },
    {
        "incident_id": "accenture-inc-2026",
        "org": "액센츄어(Accenture)",
        "org_en": "Accenture plc",
        "region": "overseas",
        "country": "US",
        "industry": "IT 컨설팅",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 랜섬웨어 조직 주장과 회사 입장을 인용한 보안뉴스 보도(2026-12-03)로 확인한 건입니다.",
        "vector_type": "ransomware",
        "headline": "랜섬웨어 조직 INC, 35GB 탈취 주장 — 회사는 단일 환경 조사 중",
        "summary": "대형 컨설팅사 액센츄어가 랜섬웨어 조직 INC의 데이터 탈취 주장을 조사하고 있습니다. INC는 2026년 12월 2일(현지시각) 액센츄어 직원과 네트워크 인프라에 관한 데이터 35GB를 가져갔다고 주장했습니다. 미국 보안 매체 더레코드는 액센츄어가 최근 데이터 침해를 확인했다고 보도했고, 액센츄어 대변인은 INC의 주장을 알고 조사 중이라며 이번 일이 단일 환경에 국한되고 액센츄어나 고객사 시스템에 광범위한 영향이 미쳤다는 증거는 없다고 밝혔습니다. 35GB라는 규모는 INC 측 주장입니다. INC는 2024년 이후 미국 미시간주 대형 병원 그룹, 네덜란드 대형 유통기업, 텍사스주 변호사협회, 야마하발동기, 제록스 등을 공격한 것으로 알려진 조직입니다. 액센츄어는 2021년에도 랜섬웨어 공격을 받은 바 있습니다.",
        "vector": block("랜섬웨어 조직 INC의 데이터 탈취 주장 — 침해 환경·경로는 조사 중", ACCENTURE, "2026-12-03"),
        "cause": block("침해 경로 미확인, 회사는 단일 환경에 국한됐다고 설명", ACCENTURE, "2026-12-03"),
        "impact": block("INC 주장 기준 직원·네트워크 인프라 관련 데이터 35GB — 규모는 조직 주장이며 고객사 영향 증거는 없다고 회사 설명", ACCENTURE, "2026-12-03"),
        "remediation": block("조사 착수, 영향 범위 확인 — 회사는 고객사 시스템 광범위 영향 증거 없다고 발표", ACCENTURE, "2026-12-03"),
        "occurred_date": "2026-12-02",
        "occurred_precision": "day",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-12-02",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": ACCENTURE,
        "incident_status_checked_on": "2026-12-04",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "탈취 규모와 대상은 랜섬웨어 조직 주장이고 회사는 침해를 확인했을 뿐 범위를 확정하지 않아 언론 보도 단계로 구분했습니다.",
        "source_note": "보안뉴스 보도(2026-12-03 14:10)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": ACCENTURE,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "INC 데이터 탈취 주장", "date": "2026-12-02", "date_label": "2026-12-02",
             "detail": "INC가 직원·네트워크 인프라 데이터 35GB 탈취 주장", "source_url": ACCENTURE},
            {"key": "disclosed", "label": "회사 조사 착수 발표", "date": "2026-12-02", "date_label": "2026-12-02",
             "detail": "주장 인지·조사 중, 단일 환경에 국한되며 고객사 영향 증거 없다고 설명", "source_url": ACCENTURE},
        ],
        "sources": [
            {"label": "보안뉴스 — 랜섬웨어 조직 \"35GB 빼냈다\"... 액센츄어 \"단일 환경에 국한\" 조사 나서", "url": ACCENTURE, "date": "2026-12-03", "kind": "언론"},
        ],
        "aliases": ["액센츄어", "Accenture", "INC 랜섬웨어"],
    },
]


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)
    incidents = data["incidents"]
    ids = {i["incident_id"] for i in incidents}
    added = 0
    for inc in NEW:
        if inc["incident_id"] in ids:
            continue
        incidents.append(inc)
        added += 1

    # 망고페이: 보안뉴스(2026-12-03)가 3차 침해와 누적 1,432명 규모를 보도 → 기존 항목 갱신
    for inc in incidents:
        if inc["incident_id"] == "mangopay-2026":
            inc["headline"] = "세 차례 침해 — 결제 고객 1,432명 정보 유출, 같은 공격자에 27·30일 연속 침해"
            inc["impact"] = block(
                "3건 합산 휴대전화번호 기준 중복 제외 결제 고객 1,432명 — 성명·휴대전화번호·결제 일시·결제 금액(봉사료·부가세 포함)·결제 사유·결제 상태·할부 개월 수·승인번호·거래번호·카드 발급사·매입사명·일부 가린 카드번호",
                MANGO, "2026-12-03")
            inc["cause"] = block(
                "서버 무단 접속(11-16~17) → 비밀번호 찾기 기능 결함으로 관리자 계정 탈취(11-27) → 가맹점 앱 결제 목록 조회 기능 결함 악용(11-30). 28일 임시조치 후 점검하지 못한 다른 결함으로 재침해 허용",
                MANGO, "2026-12-03")
            inc["incident_status"] = "대응 중"
            inc["incident_status_checked_on"] = "2026-12-04"
            srcs = inc.get("sources") or []
            if not any(s.get("url") == MANGO for s in srcs):
                srcs.append({"label": "보안뉴스 — 비대면 모바일 결제 '망고페이' 3차례 해킹에 1400여건 개인정보 유출",
                             "url": MANGO, "date": "2026-12-03", "kind": "언론"})
            inc["sources"] = srcs
            stages = inc.get("stages") or []
            if not any(s.get("date") == "2026-11-30" for s in stages):
                stages.append({"key": "occurred", "label": "3차 침해(결제 목록 조회 결함)", "date": "2026-11-30",
                               "date_label": "2026-11-30",
                               "detail": "27일 침해와 같은 공격자로 판단되는 자가 가맹점 앱 결제 목록 조회 기능 결함을 이용해 청구서·결제내역 반출",
                               "source_url": MANGO})
            inc["stages"] = stages

    breach = sum(1 for i in incidents if i["incident_category"] == "breach")
    reg = sum(1 for i in incidents if i["incident_category"] == "regulatory")
    dom = sum(1 for i in incidents if i["region"] == "domestic")
    ovs = sum(1 for i in incidents if i["region"] == "overseas")
    total = len(incidents)
    data["meta"]["description"] = (
        "기관·기업 공지와 공시, 교차 확인한 보도로 확인된 국내외 침해사고 %d건과 규제·이전 위반 사례 %d건"
        "(합계 %d건, 국내 %d건·해외 %d건), 그리고 일일 공시 수집 결과를 함께 보는 아카이브."
        % (breach, reg, total, dom, ovs))
    data["meta"]["curated_checked_on"] = "2026-12-04"
    data["meta"]["curated_note"] = (
        "수록 %d건은 2026-12-04까지 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문·기업 공지)과 교차 확인한 "
        "언론 보도를 직접 열람해 확인했습니다. 원문에서 확인되지 않은 날짜·금액은 비워 두고 '미확인'으로 표시하며, "
        "공식 확인 전인 보도 단계 사건은 근거 수준 '언론 보도 · 공식 확인 전'으로 구분합니다. 규제·이전 위반 사례 %d건은 "
        "유출·침해 없이 법령상 의무 위반으로 처분된 건으로, 침해사고 집계와 나누어 표시합니다. 2026년에 조사가 시작돼 "
        "아직 처분 전인 사건은 규제 상태 '조사' 또는 '미확인'으로 두고 처분 금액을 비웠습니다." % (total, reg))

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("추가 %d건 · 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (added, total, breach, reg, dom, ovs))


if __name__ == "__main__":
    main()
