#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-10 보안사고 아카이브 확충.

incident_crawler.py 가 2026-12-10 09:16 실행에서 새로 잡은 보도·공시 중 incidents_data.json 에
없던 사건을 원문(데일리시큐·보안뉴스·BleepingComputer)을 직접 열람해 확인한 사실만 넣는다.

새로 수록한 6건(모두 회사·기관 공지 내용을 인용한 보도만 열람 → press_unconfirmed):
- 극동대학교: 학생역량강화시스템 취약점 악용 침입(2026-11-22), 자체 점검에서 12-08 발견, 12-09 사과문
- 서울시 통합건강증진사업지원단: 관리자 계정 탈취·서버 침입으로 회원 2,832명 정보 유출(12-02~12-06)
- 계단뿌셔클럽: 앱 서비스 DB 무단 접근(11-24~11-28), 12-04 공지
- 숲(SOOP): 숲토어 제휴 관리 기능 SQL 인젝션으로 회원 정보·API 토큰 유출(12-06), 12-07 KISA 신고
- 웅진프리드라이프: 정보시스템 비정상 외부 접근 정황(12-07), 실제 유출 미확인·DR 복구, 12-09 공지
- 웅진씽크빅 스마트올 CP서비스: 외부 공격으로 회원 코드·이름·학년 추가 유출 확인(12-09)

이미 수록된 사건의 후속 보도라 새 항목을 만들지 않고 기존 항목을 보강한 것:
- 울워스 그룹: 12-08 ASX 공지로 두 번째 사이버 사고·온라인 쇼핑/Everyday Rewards 일시 중단(기존 woolworths-2026)
- 웅진씽크빅 DKT수학 API 사고(기존 woongjin-thinkbig-2026)는 12-09 스마트올 CP서비스 건과 시스템·공개일이 달라 별도 항목으로 수록

규칙대로 제외한 것:
- 루치노바(현대코퍼레이션 자회사)·코스닥 이차전지 부품사·파페치 — 공격자(랜섬웨어 조직) 주장만 있고 회사·기관 확인 없음
- Caspian Raven 스파이 캠페인·TURNTAG 악성코드·IIS2Bleed/NemesIIS 취약점·MS 패치·WordPress 플러그인 피드 오염
  — 특정 기업 침해사고가 아닌 위협·취약점 경보
- Emperador 랜섬웨어 SystemKiller, KISA 복구도구 성과, 개인정보위 예산 해명 등 도구·정책 기사
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "incidents_data.json")

DS_FAREAST = "https://www.dailysecu.com/news/articleView.html?idxno=210117"
DS_SEOULHEALTH = "https://www.dailysecu.com/news/articleView.html?idxno=210124"
DS_STAIR = "https://www.dailysecu.com/news/articleView.html?idxno=210114"
BN_SOOP = "https://www.boannews.com/news/articleView.html?idxno=147887"
BN_WJFREELIFE = "https://www.boannews.com/news/articleView.html?idxno=147890"
BN_WJSMARTALL = "https://www.boannews.com/news/articleView.html?idxno=147892"
BC_WOOLWORTHS2 = "https://www.bleepingcomputer.com/news/security/woolworths-shuts-down-website-online-shopping-after-new-breach/"
ASX_WOOLWORTHS2 = "https://announcements.asx.com.au/asxpdf/20261208/pdf/077ly3k78h6261.pdf"

TODAY = "2026-12-10"


def block(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


def press_note(what):
    return ("%s만 열람해 언론 보도 단계로 구분했습니다. 회사·기관 공지 원문은 직접 열람하지 못했습니다."
            % what)


NEW = [
    {
        "incident_id": "far-east-univ-2026",
        "org": "극동대학교",
        "org_en": "Far East University",
        "region": "domestic",
        "country": "KR",
        "industry": "교육·대학",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 대학이 홈페이지에 게시한 사과·안내문을 인용한 데일리시큐 보도로 확인했습니다.",
        "vector_type": "web",
        "headline": "학생역량강화시스템 취약점 악용 침입 — 사용자 목록 파일 생성, 개인정보 유출 정황",
        "summary": (
            "극동대학교가 2026년 12월 9일 오후 9시 5분 공식 홈페이지에 '개인정보 유출 정황 발생에 따른 사과 및 안내 말씀'을 "
            "게시하고, 학생역량강화시스템에서 외부 비인가 접근과 개인정보 유출 정황을 확인했다고 밝혔습니다. 외부 공격자는 "
            "2026년 11월 22일 해당 시스템의 보안 취약점을 악용해 비인가 파일을 업로드하고 사용자 목록 파일을 생성했으며, "
            "침해 정황은 공격 발생 16일 뒤인 12월 8일 교육부의 사이버공격 대비 보안강화 권고에 따른 자체 점검 과정에서 "
            "발견됐습니다. 유출 가능성이 있는 항목은 아이디(학번·사번), 암호화된 비밀번호, 성명, 소속 및 학과, 이메일, "
            "휴대전화번호, 사용자 구분이며 주민등록번호와 계좌번호는 포함되지 않았습니다. 실제 개인정보의 외부 다운로드 "
            "여부와 피해 인원, 악용된 구체적 취약점과 공격자 신원은 아직 확인되지 않았습니다."
        ),
        "vector": block("학생역량강화시스템 보안 취약점을 악용한 비인가 파일 업로드 — 2026-11-22", DS_FAREAST, "2026-12-10"),
        "cause": block("시스템 취약점 악용으로 비인가 파일 업로드·사용자 목록 생성. 구체 취약점은 미확인", DS_FAREAST, "2026-12-10"),
        "impact": block("아이디(학번·사번)·암호화된 비밀번호·성명·소속 및 학과·이메일·휴대전화번호·사용자 구분의 유출 가능성. "
                        "주민등록번호·계좌번호 미포함, 실제 외부 다운로드 여부와 피해 인원 미확인", DS_FAREAST, "2026-12-10"),
        "remediation": block("침해 시스템 대외 서비스 중단, 비인가 파일 제거, 소스코드 보안 취약점 패치, 교내 전체 웹시스템 전수 점검, "
                            "교육부 사이버안전센터·개인정보보호포털 신고, 외부 보안 전문기관 정밀 조사, 수사기관 고발, "
                            "학생·교직원·졸업생 비밀번호 변경 권고", DS_FAREAST, "2026-12-10"),
        "occurred_date": "2026-11-22",
        "occurred_precision": "day",
        "discovered_date": "2026-12-08",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-09",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": DS_FAREAST,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": press_note("대학 홈페이지 사과·안내문을 인용한 데일리시큐 보도"),
        "source_note": "데일리시큐 보도(2026-12-10 01:14)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": DS_FAREAST,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "취약점 악용 침입·사용자 목록 생성", "date": "2026-11-22",
             "date_label": "2026-11-22", "detail": "외부 공격자가 취약점을 악용해 비인가 파일 업로드, 사용자 목록 파일 생성",
             "source_url": DS_FAREAST},
            {"key": "discovered", "label": "자체 점검에서 침해 정황 발견", "date": "2026-12-08",
             "date_label": "2026-12-08", "detail": "교육부 보안강화 권고에 따른 자체 점검에서 공격 16일 만에 발견",
             "source_url": DS_FAREAST},
            {"key": "disclosed", "label": "홈페이지 사과·안내문 게시", "date": "2026-12-09",
             "date_label": "2026-12-09 21:05", "detail": "유출 정황과 유출 가능 항목 공개, 교육부 사이버안전센터·개인정보보호포털 신고",
             "source_url": DS_FAREAST},
        ],
        "sources": [
            {"label": "데일리시큐 — 극동대학교 해킹 피해…학생역량강화시스템 개인정보 유출 정황 확인",
             "url": DS_FAREAST, "date": "2026-12-10", "kind": "언론"},
        ],
        "aliases": ["극동대", "극동대학교", "Far East University", "학생역량강화시스템"],
    },
    {
        "incident_id": "seoul-health-promotion-2026",
        "org": "서울시 통합건강증진사업지원단(건국대학교 글로컬산학협력단 위탁 운영)",
        "org_en": "Seoul Integrated Health Promotion Support Center",
        "region": "domestic",
        "country": "KR",
        "industry": "공공·보건",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 지원단이 홈페이지에 게시한 유출 안내·사과문을 인용한 데일리시큐 단독 보도로 확인했습니다.",
        "vector_type": "credential",
        "headline": "관리자 계정 탈취로 회원 2,832명 정보 유출 — 회원 DB·백업 파일까지 탈취",
        "summary": (
            "서울시 통합건강증진사업지원단 홈페이지가 두 차례 침해를 받아 탈퇴 회원을 포함한 전체 회원 2,832명의 개인정보가 "
            "유출됐습니다. 공격자는 2026년 12월 2일 오후 7시경 홈페이지 관리자 계정으로 접속해 회원 목록 파일을 내려받았고, "
            "12월 6일 오후 6시부터 10시 사이 홈페이지 서버에 침입해 회원정보 데이터베이스와 백업 파일을 외부로 반출했습니다. "
            "12월 7일에는 유출된 비밀번호 암호화값을 해독하려 한 흔적이 확인됐고, 지원단은 이날 점검 과정에서 이상 징후를 "
            "발견해 12월 8일 유출 사실을 확인한 뒤 12월 9일 홈페이지에 사과문과 사고 경위·피해 규모를 공개하고 "
            "개인정보보호위원회와 한국인터넷진흥원(KISA)에 신고했습니다. 유출 항목은 이름, 아이디, 비밀번호(일방향 암호화값), "
            "생년월일, 이메일 주소, 휴대전화번호, 회원등급, 가입상태, 가입일이며 주민등록번호·금융정보·건강정보는 "
            "데이터베이스에 저장돼 있지 않아 유출되지 않았습니다. 최초 침입 경로와 관리자 계정 확보 경위, 비밀번호 해독 성공 "
            "여부는 확인되지 않았습니다. 지원단은 서울시가 25개 자치구 보건소의 건강증진사업을 지원하도록 위탁해 "
            "건국대학교 글로컬산학협력단이 운영하고 있습니다."
        ),
        "vector": block("관리자 계정 접속으로 회원 목록 반출 후 서버 침입 — 2026-12-02 19:00, 2026-12-06 18:00~22:00",
                        DS_SEOULHEALTH, "2026-12-10"),
        "cause": block("관리자 계정 확보 경위와 최초 침입 경로 미확인. 탈퇴 회원 정보가 계속 보관된 경위도 확인 필요",
                       DS_SEOULHEALTH, "2026-12-10"),
        "impact": block("탈퇴 회원 포함 전체 회원 2,832명 — 이름·아이디·비밀번호(일방향 암호화값)·생년월일·이메일·휴대전화번호·"
                        "회원등급·가입상태·가입일. 주민등록번호·금융정보·건강정보 미저장으로 유출 없음",
                        DS_SEOULHEALTH, "2026-12-10"),
        "remediation": block("악성 파일 제거, 공격 경로 차단, 관리자 계정 비밀번호 변경, 전체 회원 비밀번호 초기화, 보안 취약점 긴급 보완, "
                            "개인정보보호위원회·KISA 신고, 서버 재구축·관리자 접속 제한·2단계 인증·비밀번호 저장 방식 강화·정기 보안 점검 계획",
                            DS_SEOULHEALTH, "2026-12-10"),
        "occurred_date": "2026-12-02",
        "occurred_precision": "day",
        "discovered_date": "2026-12-07",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-09",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": DS_SEOULHEALTH,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": press_note("지원단 홈페이지 유출 안내·사과문을 인용한 데일리시큐 단독 보도"),
        "source_note": "데일리시큐 보도(2026-12-10 07:15)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": DS_SEOULHEALTH,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "관리자 계정으로 회원 목록 반출", "date": "2026-12-02",
             "date_label": "2026-12-02 19:00경", "detail": "공격자가 홈페이지 관리자 계정으로 접속해 회원 목록 파일 다운로드",
             "source_url": DS_SEOULHEALTH},
            {"key": "occurred", "label": "서버 침입·DB·백업 파일 반출", "date": "2026-12-06",
             "date_label": "2026-12-06 18:00~22:00", "detail": "회원정보 데이터베이스와 백업 파일을 외부로 유출",
             "source_url": DS_SEOULHEALTH},
            {"key": "discovered", "label": "이상 징후 발견·유출 확인", "date": "2026-12-07",
             "date_label": "2026-12-07~12-08", "detail": "비밀번호 암호화값 해독 시도 흔적 확인, 12-07 점검 중 발견해 12-08 유출 확인",
             "source_url": DS_SEOULHEALTH},
            {"key": "disclosed", "label": "사과문 게시·기관 신고", "date": "2026-12-09",
             "date_label": "2026-12-09", "detail": "홈페이지에 유출 사실·사고 경위·피해 규모 공개, 개인정보보호위원회·KISA 신고",
             "source_url": DS_SEOULHEALTH},
        ],
        "sources": [
            {"label": "데일리시큐 — [단독] 서울시 통합건강증진사업지원단 해킹, 탈퇴 회원 포함 2,832명 개인정보 유출",
             "url": DS_SEOULHEALTH, "date": "2026-12-10", "kind": "언론"},
        ],
        "aliases": ["서울시 통합건강증진사업지원단", "통합건강증진사업지원단", "건국대 글로컬산학협력단",
                    "Seoul Integrated Health Promotion Support Center"],
    },
    {
        "incident_id": "stair-climb-club-2026",
        "org": "계단뿌셔클럽",
        "org_en": "Stair Climb Club",
        "region": "domestic",
        "country": "KR",
        "industry": "접근성 정보 플랫폼",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 플랫폼이 홈페이지에 게시한 유출 안내 공지를 인용한 데일리시큐 보도로 확인했습니다.",
        "vector_type": "db",
        "headline": "앱 서비스 데이터베이스 무단 접근 — 일부 회원 개인정보 유출, 12-04 공지",
        "summary": (
            "이동약자의 시설 접근성 정보를 공유하는 플랫폼 계단뿌셔클럽이 외부 해킹 공격을 받아 일부 회원의 개인정보가 "
            "유출됐습니다. 플랫폼은 2026년 12월 4일 공식 홈페이지에 '개인정보 유출 및 유출 가능성 안내' 공지를 게시하고, "
            "2026년 11월 24일부터 28일까지 외부인이 앱 서비스 데이터베이스에 무단으로 접근해 일부 회원의 개인정보가 유출된 "
            "사실을 확인했다고 밝혔습니다. 다른 회원의 개인정보도 유출됐을 가능성을 배제할 수 없는 상황입니다. 유출된 개인정보 "
            "항목과 피해 규모, 이동약자 관련 정보나 위치정보의 포함 여부는 공개되지 않았습니다."
        ),
        "vector": block("앱 서비스 데이터베이스 무단 접근 — 2026-11-24~11-28", DS_STAIR, "2026-12-09"),
        "cause": block("외부인 데이터베이스 무단 접근. 침입 경로·취약점 미공개", DS_STAIR, "2026-12-09"),
        "impact": block("일부 회원 개인정보 유출 확인, 다른 회원 유출 가능성 배제 못함. 유출 항목·피해 규모·위치정보 포함 여부 미공개",
                        DS_STAIR, "2026-12-09"),
        "remediation": block("홈페이지에 개인정보 유출 및 유출 가능성 안내 공지 게시", DS_STAIR, "2026-12-09"),
        "occurred_date": "2026-11-24",
        "occurred_precision": "day",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-12-04",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": DS_STAIR,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": press_note("플랫폼 홈페이지 유출 안내 공지를 인용한 데일리시큐 보도"),
        "source_note": "데일리시큐 보도(2026-12-09 18:43)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": DS_STAIR,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "앱 DB 무단 접근", "date": "2026-11-24",
             "date_label": "2026-11-24~11-28", "detail": "외부인이 앱 서비스 데이터베이스에 무단 접근, 일부 회원 정보 유출",
             "source_url": DS_STAIR},
            {"key": "disclosed", "label": "유출 안내 공지 게시", "date": "2026-12-04",
             "date_label": "2026-12-04", "detail": "홈페이지에 개인정보 유출 및 유출 가능성 안내 공지",
             "source_url": DS_STAIR},
        ],
        "sources": [
            {"label": "데일리시큐 — 이동약자 접근성 정보 플랫폼 '계단뿌셔클럽' 해킹…회원 개인정보 유출",
             "url": DS_STAIR, "date": "2026-12-09", "kind": "언론"},
        ],
        "aliases": ["계단뿌셔클럽", "Stair Climb Club"],
    },
    {
        "incident_id": "soop-2026",
        "org": "숲(SOOP)",
        "org_en": "SOOP Co., Ltd.",
        "region": "domestic",
        "country": "KR",
        "industry": "인터넷·플랫폼(라이브 스트리밍·커머스)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 공지사항을 인용한 보안뉴스 보도로 확인했습니다.",
        "vector_type": "web",
        "headline": "숲토어 제휴 관리 기능 SQL 인젝션 — 회원 정보·API 접근 토큰 유출",
        "summary": (
            "숲(SOOP)이 2026년 12월 6일 허가받지 않은 외부 공격자가 시스템에 비정상적으로 접근해 일부 회원의 개인정보를 "
            "유출한 사실을 확인했다고 공지했습니다. 공격자는 숲의 커머스 서비스 '숲토어' 제휴 관리 기능의 SQL 인젝션 "
            "취약점을 악용해 데이터베이스에 비정상적으로 접근했습니다. 회사가 사고 당시 웹 접속 기록으로 공격 요청을 "
            "재현해 확인한 유출 항목은 아이디, 포인트 및 활동 기록, 숲토어 회원정보, 숲토어 주문정보, 글로벌 계정 이전 기록, "
            "제휴 앱이 오픈 API를 이용할 때 쓰는 접근·갱신 토큰, 계정 연동용 접근·갱신 토큰, 글로벌 계정 이전에 쓰인 "
            "토큰 관련 값입니다. 회사는 악용된 취약점을 보완하고 공격 IP를 차단했으며 유출된 접근·갱신 토큰과 제휴 인증 "
            "비밀값을 폐기·교체했습니다. 2026년 12월 7일 오전 12시 24분 한국인터넷진흥원(KISA)에 침해사고를 신고했습니다. "
            "피해 회원 수는 공개되지 않았습니다."
        ),
        "vector": block("숲토어 제휴 관리 기능의 SQL 인젝션으로 데이터베이스 비정상 접근 — 2026-12-06", BN_SOOP, "2026-12-09"),
        "cause": block("외부 입력값 검증 미흡으로 SQL 인젝션 허용 — 기초 보안 조치 미흡 지적", BN_SOOP, "2026-12-09"),
        "impact": block("아이디·포인트 및 활동 기록·숲토어 회원정보·숲토어 주문정보·글로벌 계정 이전 기록·오픈 API 접근·갱신 토큰·"
                        "계정 연동 접근·갱신 토큰 유출. 피해 회원 수 미공개", BN_SOOP, "2026-12-09"),
        "remediation": block("SQL 인젝션 취약점 보완, 공격 IP 차단, 유출된 접근·갱신 토큰 폐기·무효화, 제휴 인증 비밀값 교체, "
                            "12-07 00:24 KISA 침해사고 신고, 관계기관 조사 협조", BN_SOOP, "2026-12-09"),
        "occurred_date": "2026-12-06",
        "occurred_precision": "day",
        "discovered_date": "2026-12-06",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-09",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BN_SOOP,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": press_note("회사 공지사항을 인용한 보안뉴스 보도"),
        "source_note": "보안뉴스 보도(2026-12-09 15:26, 23:25 업데이트)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BN_SOOP,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "SQL 인젝션으로 DB 비정상 접근", "date": "2026-12-06",
             "date_label": "2026-12-06", "detail": "숲토어 제휴 관리 기능 취약점 악용, 회원 정보·토큰 유출",
             "source_url": BN_SOOP},
            {"key": "discovered", "label": "유출 사실 확인·KISA 신고", "date": "2026-12-07",
             "date_label": "2026-12-07 00:24", "detail": "취약점 보완·공격 IP 차단·토큰 폐기 후 KISA에 침해사고 신고",
             "source_url": BN_SOOP},
            {"key": "disclosed", "label": "공지사항 게시", "date": "2026-12-09",
             "date_label": "2026-12-09", "detail": "공지사항으로 유출 경위와 유출 항목, 조치 내용 공개",
             "source_url": BN_SOOP},
        ],
        "sources": [
            {"label": "보안뉴스 — SOOP, 해킹으로 개인정보 유출... SQL인젝션에 당했다",
             "url": BN_SOOP, "date": "2026-12-09", "kind": "언론"},
        ],
        "aliases": ["SOOP", "숲", "숲토어", "아프리카TV"],
    },
    {
        "incident_id": "woongjin-freelife-2026",
        "org": "웅진프리드라이프",
        "org_en": "Woongjin FreeLife",
        "region": "domestic",
        "country": "KR",
        "industry": "상조(장례·멤버십)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 공지를 인용한 보안뉴스 보도로 확인했습니다.",
        "vector_type": "system",
        "headline": "정보시스템 비정상 외부 접근 — 유출 가능성 조사 중, 재해복구 시스템으로 복구",
        "summary": (
            "상조 기업 웅진프리드라이프가 2026년 12월 9일 공지를 내고, 12월 7일 정보시스템에 대한 비정상적 외부 접근 정황을 "
            "확인해 즉시 보안조치를 하고 조사 중이라고 밝혔습니다. 고객 개인정보가 실제로 유출됐는지는 아직 확인되지 않았으나 "
            "유출 가능성을 배제할 수 없다며 전체 고객에 안내하고 개인정보보호위원회와 한국인터넷진흥원(KISA) 등 관계기관에 "
            "신고했습니다. 회사는 사고 인지 직후 재해복구(DR) 시스템을 활용해 시스템을 복구했고 정확한 사고 경위와 유출 여부를 "
            "조사하고 있다고 설명했습니다."
        ),
        "vector": block("정보시스템에 대한 비정상적 외부 접근 — 2026-12-07", BN_WJFREELIFE, "2026-12-09"),
        "cause": block("비정상 외부 접근 경위·침입 경로 미확인, 조사 중", BN_WJFREELIFE, "2026-12-09"),
        "impact": block("고객 개인정보 유출 가능성 — 실제 유출 여부·유출 항목·피해 규모 미확인", BN_WJFREELIFE, "2026-12-09"),
        "remediation": block("즉시 보안조치, 재해복구(DR) 시스템으로 시스템 복구, 전체 고객 유출 가능성 안내, "
                            "개인정보보호위원회·KISA 신고, 사고 경위·유출 여부 조사", BN_WJFREELIFE, "2026-12-09"),
        "occurred_date": "2026-12-07",
        "occurred_precision": "day",
        "discovered_date": "2026-12-07",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-09",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BN_WJFREELIFE,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": press_note("회사 공지를 인용한 보안뉴스 보도"),
        "source_note": "보안뉴스 보도(2026-12-09 17:17, 23:25 업데이트)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BN_WJFREELIFE,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "정보시스템 비정상 외부 접근", "date": "2026-12-07",
             "date_label": "2026-12-07", "detail": "비정상적 외부 접근 정황 확인, 즉시 보안조치·DR 복구",
             "source_url": BN_WJFREELIFE},
            {"key": "disclosed", "label": "고객 안내·기관 신고", "date": "2026-12-09",
             "date_label": "2026-12-09", "detail": "전체 고객에 유출 가능성 안내, 개인정보보호위원회·KISA 신고",
             "source_url": BN_WJFREELIFE},
        ],
        "sources": [
            {"label": "보안뉴스 — 웅진프리드라이프 해킹 정황... 개인정보 유출 가능성",
             "url": BN_WJFREELIFE, "date": "2026-12-09", "kind": "언론"},
        ],
        "aliases": ["웅진프리드라이프", "Woongjin FreeLife", "웅진상조"],
    },
    {
        "incident_id": "woongjin-smartall-2026",
        "org": "웅진씽크빅(스마트올 CP서비스)",
        "org_en": "Woongjin ThinkBig Co., Ltd.",
        "region": "domestic",
        "country": "KR",
        "industry": "교육·에듀테크(학습지)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 홈페이지 공지를 인용한 보안뉴스 보도로 확인했습니다.",
        "vector_type": "web",
        "headline": "스마트올 CP서비스 외부 공격 — 회원 코드·이름·학년 추가 유출",
        "summary": (
            "웅진씽크빅이 2026년 12월 9일 홈페이지에 스마트올 CP서비스에서 외부 공격으로 회원 개인정보가 일부 유출된 사실을 "
            "추가로 확인했다고 공지했습니다. 유출 항목은 회원 코드와 이름, 학년이며 이메일·휴대전화번호·주민등록번호·"
            "결제정보는 포함되지 않았다고 회사는 밝혔습니다. 유출 규모는 공개되지 않았습니다. 앞서 12월 7일 회사는 12월 3일 "
            "외부인이 API를 탈취해 개인정보를 조회했다고 밝혔고, 그 사고에서는 AI 스피킹 서비스에서 아이디(이메일주소), "
            "암호화된 비밀번호, 자녀코드, 부모코드 등이 유출돼 직원 37건·고객 90건·교사 85건 등 총 212건이 유출된 것으로 "
            "보도됐습니다. 이 항목은 2026-12-04 공지 기준으로 별도 수록한 DKT수학 진단평가 API 사고와는 다른 시스템에서 "
            "발생한 추가 유출입니다."
        ),
        "vector": block("스마트올 CP서비스에 대한 외부 공격 — 발생 시점 미공개, 2026-12-09 추가 확인", BN_WJSMARTALL, "2026-12-09"),
        "cause": block("외부 공격. 침입 경로·취약점은 회사가 공개하지 않음", BN_WJSMARTALL, "2026-12-09"),
        "impact": block("회원 코드·이름·학년 유출. 이메일·휴대전화번호·주민등록번호·결제정보 미포함이라고 회사 설명. 유출 규모 미공개",
                        BN_WJSMARTALL, "2026-12-09"),
        "remediation": block("즉시 필요한 보안조치 실시, 관련 사항 조사, 홈페이지 공지", BN_WJSMARTALL, "2026-12-09"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-12-09",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-09",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BN_WJSMARTALL,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": press_note("회사 홈페이지 공지를 인용한 보안뉴스 보도"),
        "source_note": "보안뉴스 보도(2026-12-09 17:26)를 열람했습니다. 같은 기사가 인용한 12-03 AI 스피킹 서비스 사고(212건)는 "
                       "기존 woongjin-thinkbig-2026 항목과 함께 봅니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BN_WJSMARTALL,
        "penalties": [],
        "stages": [
            {"key": "disclosed", "label": "추가 유출 확인·공지", "date": "2026-12-09",
             "date_label": "2026-12-09", "detail": "스마트올 CP서비스 회원 코드·이름·학년 추가 유출 확인, 홈페이지 공지·보안조치",
             "source_url": BN_WJSMARTALL},
        ],
        "sources": [
            {"label": "보안뉴스 — 웅진씽크빅, 개인정보 추가 유출 확인... 정보시스템 API 탈취 공격",
             "url": BN_WJSMARTALL, "date": "2026-12-09", "kind": "언론"},
        ],
        "aliases": ["웅진씽크빅", "스마트올", "Woongjin ThinkBig", "SmartAll"],
    },
]


def enrich_woolworths(incidents):
    """울워스 두 번째 사고(2026-12-08 ASX 공지)를 기존 항목의 후속 단계로 남긴다."""
    for inc in incidents:
        if inc["incident_id"] != "woolworths-2026":
            continue
        if any(s.get("key") == "second-incident" for s in inc.get("stages") or []):
            return False
        inc["summary"] = inc["summary"].rstrip() + (
            " 이어 2026년 12월 8일 호주증권거래소(ASX) 공지에서 또 다른 사이버 사고를 탐지해 영향을 받은 시스템을 "
            "격리하려고 호주·뉴질랜드의 울워스 슈퍼마켓 온라인 쇼핑과 Everyday Rewards, BIG W, Milkrun 서비스를 일시 "
            "중단했다고 밝혔습니다. 두 사고의 연관성은 아직 확인되지 않았고, 매장 영업은 정상이라고 회사는 설명했습니다."
        )
        inc.setdefault("stages", []).append({
            "key": "second-incident",
            "label": "두 번째 사이버 사고·온라인 서비스 중단",
            "date": "2026-12-08",
            "date_label": "2026-12-08",
            "detail": "ASX 공지로 새 사이버 사고 탐지·영향 시스템 격리, 온라인 쇼핑·Everyday Rewards·BIG W·Milkrun 일시 중단",
            "source_url": ASX_WOOLWORTHS2,
        })
        inc.setdefault("sources", []).append({
            "label": "BleepingComputer — Woolworths shuts down website, online shopping after new breach",
            "url": BC_WOOLWORTHS2,
            "date": "2026-12-08",
            "kind": "언론",
        })
        inc["incident_status_checked_on"] = TODAY
        inc["source_note"] = (inc.get("source_note") or "").rstrip() + \
            " 2026-12-10에는 ASX 12-08 공지를 인용한 BleepingComputer 보도를 추가로 열람했습니다."
        return True
    return False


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

    updated_woolworths = enrich_woolworths(incidents)

    breach = sum(1 for i in incidents if i["incident_category"] == "breach")
    reg = sum(1 for i in incidents if i["incident_category"] == "regulatory")
    dom = sum(1 for i in incidents if i["region"] == "domestic")
    ovs = sum(1 for i in incidents if i["region"] == "overseas")
    total = len(incidents)
    data["meta"]["description"] = (
        "기관·기업 공지와 공시, 교차 확인한 보도로 확인된 국내외 침해사고 %d건과 규제·이전 위반 사례 %d건"
        "(합계 %d건, 국내 %d건·해외 %d건), 그리고 일일 공시 수집 결과를 함께 보는 아카이브."
        % (breach, reg, total, dom, ovs))
    data["meta"]["curated_checked_on"] = TODAY
    data["meta"]["curated_note"] = (
        "수록 %d건은 2026-12-10까지 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문·기업 공지·거래소 공시)과 교차 확인한 "
        "언론 보도를 직접 열람해 확인했습니다. 원문에서 확인되지 않은 날짜·금액은 비워 두고 '미확인'으로 표시하며, "
        "공식 확인 전인 보도 단계 사건은 근거 수준 '언론 보도 · 공식 확인 전'으로 구분합니다. 규제·이전 위반 사례 %d건은 "
        "유출·침해 없이 법령상 의무 위반으로 처분된 건으로, 침해사고 집계와 나누어 표시합니다. 2026년에 조사가 시작돼 "
        "아직 처분 전인 사건은 규제 상태 '조사' 또는 '미확인'으로 두고 처분 금액을 비웠습니다." % (total, reg))

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("추가 %d건 · 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (added, total, breach, reg, dom, ovs))
    print("울워스 후속 단계 반영:", updated_woolworths)


if __name__ == "__main__":
    main()
