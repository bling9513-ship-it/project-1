#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 보안사고 아카이브 확충.

incident_crawler.py 가 2026-12-17 08:20 실행에서 새로 잡은 공시·보도 중 incidents_data.json 에
없던 사건을 원문(기관·회사 공지, 교차 보도)을 직접 열람해 확인한 사실만 넣는다.

새로 수록한 10건
- 스마일게이트: 12-13 내부 시스템 비정상 접근 — 이용자 이메일·회원번호, 보안뉴스 기준 6,935건 유출(12-16 공지)
- 메뉴잇(MENUIT): 결제 위탁사 효성에프엠에스 침해로 자동이체·정기결제 고객 정보 유출(12-07 홈페이지 공지)
- 나이스정보통신 지역화폐: 12-12 17시 3분경 거래처 계정 악용 서버 비정상 접근 —
  7개 지자체 지역화폐 카드정보 1만 3,516건 유출 가능성(12-16 회사 공지 원문 확인)
- CJ대한통운 오네 챗봇: 11-16경 비정상 자동화 대량 접근 — 인수인 이름·동 단위 주소·일부 전화번호,
  12-15 추가 안내에서 휴대전화번호 유출 가능성 포함
- OMEGA(오메가): 제3자 결제 연동 모듈 취약점 악용 — 2017~2021년 주문 고객 이름·이메일·전화번호·구매액
- Hostelworld: 12-10 IT 시스템 취약점 악용 침해 — 이름·이메일·전화번호·예약 정보
- Julia 프로그래밍 언어 CI: AWS 키 4개·PyPI 토큰 2개 등 활성 비밀정보 탈취(12-16 프로젝트 보안 권고 원문 확인)
- Resy: 12-16 시스템 의심 활동 탐지로 예약 서비스 7시간 이상 중단 — 유출 여부 미확인
- 프랑스 슈퍼마켓·수력발전 OT 공격(샤히드 카베): 10월 슈퍼마켓 700곳 냉장설비 마비 등, EU 12-14 제재
- FTC-GOOGLE(Gemini 아동 기본 켜짐): FTC, COPPA 역대 최대 10억 달러 과징금 합의 발표(규제 사례)

규칙대로 제외한 것
- FortiWeb·SAP NetWeaver·Oracle24Shell 등 취약점 악용·제품 취약점 보도 — 특정 조직 침해사고가 아닌 취약점 경보
- Phishing kit hijacks 2,800 Microsoft 365 accounts — 피싱 키트 위협 분석 기사로 특정 피해 조직 공개 없음
- '아키라' 랜섬웨어 유로폴 공조 — 기획·분석 기사
- 인천공항 자회사 관련 더존비즈온 분석 — 기존 incheon-airport-security-2026·douzone-apo-2026 항목 범위
- NHN클라우드·금감원 디지털금융보안국 등 — 기존 항목·조직 개편 기사
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "incidents_data.json")

BN_SG = "https://www.boannews.com/news/articleView.html?idxno=148047"
DS_SG = "https://www.dailysecu.com/news/articleView.html?idxno=210283"
DS_MENUIT = "https://www.dailysecu.com/news/articleView.html?idxno=210284"
NICE_NOTICE = "https://www.nicevan.co.kr/about/notice?content=NORMAL&id=522"
NICE_LOOKUP = "https://www.nicevan.co.kr/about/notice?content=NORMAL&id=521"
DS_NICE = "https://www.dailysecu.com/news/articleView.html?idxno=210272"
DS_CJ = "https://www.dailysecu.com/news/articleView.html?idxno=210268"
BC_OMEGA = "https://www.bleepingcomputer.com/news/security/luxury-watchmaker-omega-discloses-data-breach-impacting-customers/"
BC_HOSTEL = "https://www.bleepingcomputer.com/news/security/hostelworld-data-breach-exposes-guest-bookings-contact-details/"
JULIA_ADV = "https://discourse.julialang.org/t/security-advisory-no-user-action-required-wide-scale-compromise-of-ci-secrets/143871"
THN_JULIA = "https://thehackernews.com/2026/12/hackers-breach-julia-programming.html"
BC_RESY = "https://www.bleepingcomputer.com/news/security/resy-dining-reservation-service-taken-offline-after-security-incident/"
BN_FR = "https://www.boannews.com/news/articleView.html?idxno=147997"
DS_FR = "https://www.dailysecu.com/news/articleView.html?idxno=210270"
FTC_GOOGLE = ("https://www.ftc.gov/news-events/news/press-releases/2026/12/"
              "ftc-will-require-google-pay-record-1-billion-settle-charges-it-violated-childrens-privacy-law")
ARS_GOOGLE = "https://arstechnica.com/tech-policy/2026/12/google-will-pay-1b-ftc-settlement-let-kids-opt-out-of-ai-in-schools/"

TODAY = "2026-12-17"


def src(label, url, date, kind):
    return {"label": label, "url": url, "date": date, "kind": kind}


def stage(key, label, date, detail, url, date_label=None):
    return {"key": key, "label": label, "date": date, "date_label": date_label or date,
            "detail": detail, "source_url": url}


def block(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


SMILEGATE = {
    "incident_id": "smilegate-2026",
    "org": "스마일게이트",
    "org_en": "Smilegate",
    "region": "domestic",
    "country": "KR",
    "industry": "게임",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 스마일게이트가 2026-12-16 이용자에게 공지한 내용을 전한 보안뉴스(2026-12-16 15:46)·데일리시큐(2026-12-16 14:45) 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "내부 시스템 비정상 접근으로 이용자 이메일·회원번호 유출 — 보안뉴스 기준 6,935건",
    "summary": "게임 기업 스마일게이트는 2026년 12월 13일 외부인의 내부 시스템 비정상 접근으로 일부 이용자의 개인정보가 조회된 사실을 확인하고 12월 16일 공개했습니다. 유출이 확인된 항목은 이용자 이메일 주소와 회원번호이며, 보안뉴스는 유출 규모를 총 6,935건으로 전했습니다. 회사는 유출 사실을 인지한 직후 공격에 사용된 IP를 차단하고 해당 시스템에 대한 외부 접근을 차단하는 등 긴급 보안 조치를 진행하고 있습니다. 전체 피해 이용자 수와 구체적인 침투 경로, 피해 서비스 범위, 관계기관 신고 여부는 보도에서 확인되지 않았습니다.",
    "vector": block("외부인의 내부 시스템 비정상 접근(2026-12-13) — 일부 이용자 개인정보 조회", BN_SG, "2026-12-16"),
    "cause": block("비정상 접근 경로와 침투 수법 미공개", BN_SG, "2026-12-16"),
    "impact": block("이용자 이메일 주소·회원번호 유출 확인 — 보안뉴스 기준 총 6,935건. 전체 피해 이용자 수·피해 서비스 범위 미공개", BN_SG, "2026-12-16"),
    "remediation": block("공격 IP 차단, 해당 시스템 외부 접근 차단, 보안 강화 조치 진행", BN_SG, "2026-12-16"),
    "occurred_date": "2026-12-13",
    "occurred_precision": "day",
    "discovered_date": "2026-12-13",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-16",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": BN_SG,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "스마일게이트가 2026-12-16 이용자에게 공지한 내용을 전한 보안뉴스(2026-12-16 15:46)·데일리시큐(2026-12-16 14:45) 보도를 직접 열람했습니다. 회사 공지 원문 자체는 열람하지 못했습니다.",
    "source_note": "보도가 전한 회사 공지 내용만 근거로 삼았습니다. 유출 건수 6,935건은 보안뉴스가 전한 수치이며 데일리시큐는 전체 피해 이용자 수를 확인하지 못했다고 전했습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": BN_SG,
    "penalties": [],
    "stages": [
        stage("occurred", "내부 시스템 비정상 접근·일부 이용자 개인정보 조회", "2026-12-13",
              "외부인이 내부 시스템에 접근해 일부 이용자의 개인정보를 조회한 사실을 확인", BN_SG),
        stage("notified", "유출 사실 공개·공격 IP 및 외부 접근 차단", "2026-12-16",
              "이용자에게 개인정보 유출 안내. 공격 IP 차단, 해당 시스템 외부 접근 차단 등 긴급 보안 조치", BN_SG),
    ],
    "sources": [
        src("보안뉴스 — 스마일게이트, 이용자 개인정보 6935건 유출... 내부 시스템 비정상 접근", BN_SG, "2026-12-16", "언론"),
        src("데일리시큐 — 스마일게이트 내부 시스템 해킹…이용자 이메일·회원번호 유출 확인", DS_SG, "2026-12-16", "언론"),
    ],
    "aliases": ["스마일게이트", "Smilegate", "스마일게이트 개인정보 유출"],
}

MENUIT = {
    "incident_id": "menuit-2026",
    "org": "메뉴잇(MENUIT)",
    "org_en": "MENUIT",
    "region": "domestic",
    "country": "KR",
    "industry": "테이블오더·외식 IT",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 메뉴잇이 2026-12-07 공식 홈페이지에 게시한 유출 안내를 전한 데일리시큐 보도(2026-12-16 14:55)로 확인했습니다.",
    "vector_type": "credential",
    "headline": "결제 위탁사 효성에프엠에스 침해로 자동이체·정기결제 고객 정보 유출 — 성명·연락처·마스킹 계좌·카드번호",
    "summary": "테이블오더 서비스 기업 메뉴잇은 결제 업무를 위탁한 효성에프엠에스의 침해사고로 고객 개인정보가 유출됐다고 2026년 12월 7일 공식 홈페이지를 통해 밝혔습니다. 11월 28일 오전 11시 9분경 효성에프엠에스와 연동된 프로그램의 접근정보가 외부에 노출되고 이를 이용한 비정상적인 시스템 접근으로 사고가 시작됐습니다. 유출 대상은 메뉴잇 서비스 이용요금을 자동이체나 카드 정기결제로 납부하는 고객이며, 효성에프엠에스가 안내한 유출 항목은 성명, 전화번호, 일부 등록된 이메일·주소, 일부 숫자가 마스킹된 은행 계좌번호와 신용카드 번호입니다. 메뉴잇은 12월 4일 오후 3시 12분 효성에프엠에스로부터 유출 사실을 통보받았고, 12월 7일에는 유출 대상 고객의 회원 ID 목록을 받았으나 자체 전산에 저장되지 않아 피해 고객 특정에 어려움을 겪고 있다고 전했습니다. 전체 피해 고객 수는 공개되지 않았습니다.",
    "vector": block("효성에프엠에스 연동 프로그램 접근정보 노출을 이용한 비정상 시스템 접근(2026-11-28 11:09경)", DS_MENUIT, "2026-12-16"),
    "cause": block("결제 위탁사 효성에프엠에스와 연동된 프로그램의 접근정보가 외부에 노출", DS_MENUIT, "2026-12-16"),
    "impact": block("자동이체·카드 정기결제 고객 — 성명·전화번호·일부 이메일·주소, 일부 숫자가 마스킹된 은행 계좌번호·신용카드 번호. 전체 피해 고객 수 미공개", DS_MENUIT, "2026-12-16"),
    "remediation": block("홈페이지 공지로 유출 사실 안내, 효성에프엠에스에 피해 고객 명부·연락처·세부 유출 항목 요청, 연락처 확보 고객 개별 통지 예정", DS_MENUIT, "2026-12-16"),
    "occurred_date": "2026-11-28",
    "occurred_precision": "day",
    "discovered_date": "2026-12-04",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-07",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": DS_MENUIT,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "메뉴잇이 2026-12-07 홈페이지에 게시한 유출 안내를 전한 데일리시큐 보도(2026-12-16 14:55)를 직접 열람했습니다. 메뉴잇 공지 원문 자체는 열람하지 못했습니다.",
    "source_note": "보도에 인용된 회사 공지 내용만 근거로 삼았습니다. 전체 피해 고객 수와 고객별 세부 유출 항목은 추가 확인 중이라고 전했습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": DS_MENUIT,
    "penalties": [],
    "stages": [
        stage("occurred", "효성에프엠에스 연동 프로그램 접근정보 노출·비정상 접근", "2026-11-28",
              "오전 11시 9분경 효성에프엠에스와 연동된 프로그램의 접근정보가 외부에 노출", DS_MENUIT),
        stage("detected", "효성에프엠에스로부터 유출 사실 통보", "2026-12-04",
              "오후 3시 12분 효성에프엠에스로부터 개인정보 유출 사실 통보. 통보 전 보안사고 대응 과정에서 효성에프엠에스 관리 화면의 고객정보는 삭제된 상태", DS_MENUIT),
        stage("disclosed", "홈페이지 유출 안내 게시", "2026-12-07",
              "공식 홈페이지를 통해 유출 사실 공지. 효성에프엠에스로부터 유출 대상 고객 회원 ID 목록 전달받았으나 자체 전산에 없어 피해 고객 특정 어려움", DS_MENUIT),
    ],
    "sources": [
        src("데일리시큐 — 효성에프엠에스 해킹 여파 확산…테이블오더 업체 메뉴잇 고객정보 유출", DS_MENUIT, "2026-12-16", "언론"),
    ],
    "aliases": ["메뉴잇", "MENUIT", "메뉴잇 개인정보 유출"],
}

NICE_LOCAL = {
    "incident_id": "nice-info-comm-localcurrency-2026",
    "org": "나이스정보통신 주식회사(NICE정보통신)",
    "org_en": "NICE Information Telecommunication Co., Ltd.",
    "region": "domestic",
    "country": "KR",
    "industry": "결제 인프라(VAN·PG)·지역화폐",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. NICE정보통신이 2026-12-16 홈페이지 공지사항에 게시한 '침해사고 발생 사실 통지' 원문을 직접 열람해 확인했습니다.",
    "vector_type": "credential",
    "headline": "거래처 계정 악용한 서버 비정상 접근 — 7개 지자체 지역화폐 카드정보 1만 3,516건 유출 가능성",
    "summary": "결제 인프라(VAN·PG) 사업자 나이스정보통신은 2026년 12월 12일 17시 3분경부터 권한 없는 자가 거래처 계정을 악용해 서버에 비정상적으로 접근한 침해사고를 12월 16일 공지했습니다. 회사는 같은 날 22시에 처음 인지했으며, 카드번호 정보가 유출됐을 가능성이 있다고 판단하고 있습니다. 성명, 휴대폰번호, 주민등록번호 등 고유식별정보는 대상에 포함되지 않았다고 밝혔습니다. 데일리시큐 보도에 따르면 조사 대상은 대전(온통대전), 충남 공주, 경북 구미·청도, 전북 김제·부안, 제주 등 7개 지자체의 지역화폐 카드정보 1만 3,516건으로, 카드번호만 기록된 1만 1,931건, 카드번호와 유효기간이 함께 있는 286건, 카드번호·유효기간·CVC까지 포함된 42건이었습니다. 카드 도용 위험이 상대적으로 높은 328명에게 카드 재발급을 권고했고, 김제시는 삼성제휴 선불카드 18건을 일시 정지했습니다. 현재까지 파일이 외부로 전송된 흔적이나 카드 부정사용에 따른 금융 피해는 확인되지 않았습니다. 회사는 악용된 거래처 계정 삭제와 접근 경로 차단, 개인정보보호위원회·금융위원회·금융감독원 신고, 긴급 패치와 취약 기능 수정, 접근 모니터링 강화, 카드사를 통한 개별 통지, 외부 업체 포렌식·웹 취약점 정밀 조사를 진행하고 있습니다. 앞서 12월 9~10일 머니플러스·단말기 출고관리 시스템 침해와의 연관성은 공개되지 않았습니다.",
    "vector": block("권한 없는 자가 거래처 계정을 악용한 서버 비정상 접근(2026-12-12 17:03경)", NICE_NOTICE, "2026-12-16"),
    "cause": block("거래처 계정 악용 — 구체적 침투 경로·악용 취약점은 조사 중", NICE_NOTICE, "2026-12-16"),
    "impact": block("7개 지자체 지역화폐 카드정보 1만 3,516건 유출 가능성 — 카드번호 1만 1,931건, 카드번호·유효기간 286건, 카드번호·유효기간·CVC 42건. 성명·휴대폰번호·고유식별정보는 미포함", NICE_NOTICE, "2026-12-16"),
    "remediation": block("악용 거래처 계정 삭제·접근 경로 차단, 개인정보보호위원회·금융위원회·금융감독원 신고, 취약점 긴급 패치·취약 기능 수정, 모니터링 강화, 카드사를 통한 개별 통지, 외부 업체 포렌식·웹 취약점 정밀 조사", NICE_NOTICE, "2026-12-16"),
    "occurred_date": "2026-12-12",
    "occurred_precision": "day",
    "discovered_date": "2026-12-12",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-16",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": NICE_NOTICE,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "NICE정보통신 홈페이지 공지사항의 '침해사고 발생 사실 통지'(2026-12-16) 원문을 직접 열람했습니다. 데일리시큐(2026-12-16 12:23) 보도와 발생 시각·유출 가능 항목·조치 내용이 일치합니다.",
    "source_note": "회사 공지 원문과 데일리시큐 보도를 대조했습니다. 보도가 전한 7개 지자체·1만 3,516건·CVC 42건·328명 재발급 권고·김제시 18건 일시 정지는 회사 공지에 없는 보도 수치로 구분해 적었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": NICE_NOTICE,
    "penalties": [],
    "stages": [
        stage("occurred", "거래처 계정 악용한 서버 비정상 접근", "2026-12-12",
              "17시 3분경 침해사고 발생, 22시 최초 인지. 권한 없는 자가 거래처 계정을 악용해 서버에 비정상 접근", NICE_NOTICE),
        stage("followup", "지역화폐 유출 의심 대상 조회 서비스 개시·카드 재발급 권고", "2026-12-15",
              "대전시·나이스정보통신·하나은행·하나카드 조사 결과 공개. 카드 재발급 권고 328명에게 문자·전화, 김제시 선불카드 18건 일시 정지", DS_NICE),
        stage("disclosed", "침해사고 발생 사실 통지·조회 서비스 게시", "2026-12-16",
              "홈페이지에 침해사고 발생 사실 통지와 개인정보 유출 의심 대상 여부 조회 공지 게시. 관계기관 신고·긴급 패치·포렌식 진행", NICE_NOTICE),
    ],
    "sources": [
        src("NICE정보통신 공지사항 — 침해사고 발생 사실 통지", NICE_NOTICE, "2026-12-16", "공식"),
        src("NICE정보통신 공지사항 — 개인정보 유출 의심 대상 여부 조회", NICE_LOOKUP, "2026-12-16", "공식"),
        src("데일리시큐 — 나이스정보통신, 16일 지역화폐 카드정보 유출 의심 공지…7개 지자체 1만3516건 조사", DS_NICE, "2026-12-16", "언론"),
    ],
    "aliases": ["나이스정보통신 지역화폐", "온통대전", "지역화폐 카드정보 유출", "NICE정보통신 지역화폐"],
}

CJ_ONE = {
    "incident_id": "cj-logistics-one-chatbot-2026",
    "org": "CJ대한통운(택배 서비스 오네 O-NE)",
    "org_en": "CJ Logistics (O-NE)",
    "region": "domestic",
    "country": "KR",
    "industry": "택배·물류",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. CJ대한통운이 2026-12-15 공식 홈페이지에 게시한 '개인정보 유출 관련 추가 안내'를 전한 데일리시큐 보도(2026-12-16 08:29)로 확인했습니다.",
    "vector_type": "web",
    "headline": "오네 챗봇 비정상 자동화 대량 접근 — 운송장 기준 인수인 이름·동 단위 주소·일부 전화번호 유출 가능",
    "summary": "CJ대한통운은 택배 서비스 오네(O-NE) 챗봇을 통한 개인정보 유출 사실을 확인하고 2026년 12월 15일 공식 홈페이지에 추가 안내를 게시했습니다. 회사는 11월 16일경 오네 챗봇 서비스의 서버 로그와 데이터베이스 분석 과정에서 비정상적인 자동화 대량 접근을 발견했고, 세부 분석을 통해 개인정보가 외부로 유출된 사실을 확인했습니다. 유출 가능 항목은 운송장번호를 기준으로 택배 인수인의 이름, 행정구역 동 단위 주소, 일부 전화번호(휴대전화번호 또는 기타 전화번호)입니다. 주민등록번호·여권번호·외국인등록번호·운전면허번호 등 고유식별정보와 연계정보(CI)는 포함되지 않았습니다. 11월 18일 최초 공지에서는 휴대전화번호가 대상이 아니라고 밝혔으나 추가 공지에서 일부 전화번호까지 유출 가능 항목에 포함했습니다. 정상 조회와 비정상 접근을 구분하기 어려워 정확한 유출 규모와 대상자는 아직 특정되지 않았고, 확인되는 대로 순차 개별 통지할 예정입니다. 회사는 챗봇 유입 구간에 웹방화벽(WAF) 기반 보안 체계를 적용하고 접근통제 정책 강화와 재발 모니터링을 진행하고 있습니다.",
    "vector": block("오네 챗봇에 대한 비정상적인 자동화 대량 접근(2026-11-16경 발견)", DS_CJ, "2026-12-16"),
    "cause": block("비정상적인 자동화 대량 접근 — 정상 조회와 구분이 어려워 정확한 침투 수법은 미공개", DS_CJ, "2026-12-16"),
    "impact": block("운송장번호 기준 택배 인수인 이름·행정구역 동 단위 주소·일부 전화번호(휴대전화번호 또는 기타 전화번호). 고유식별정보·연계정보(CI)는 미포함. 피해 규모·대상자 미확정", DS_CJ, "2026-12-16"),
    "remediation": block("챗봇 유입 구간 웹방화벽(WAF) 기반 보안 체계 적용, 접근통제 정책 강화, 비정상 접근 재발 모니터링, 피해 대상자 확인 후 순차 개별 통지, 배송 사칭 전화·문자·이메일 주의 안내", DS_CJ, "2026-12-16"),
    "occurred_date": "2026-11-16",
    "occurred_precision": "day",
    "discovered_date": "2026-11-16",
    "discovered_precision": "day",
    "disclosed_date": "2026-11-18",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": DS_CJ,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "CJ대한통운이 2026-12-15 홈페이지에 게시한 '개인정보 유출 관련 추가 안내'와 11월 18일 최초 공지를 전한 데일리시큐 보도(2026-12-16 08:29)를 직접 열람했습니다. 회사 공지 원문 자체는 열람하지 못했습니다.",
    "source_note": "보도가 전한 회사 공지 내용만 근거로 삼았습니다. 유출 규모와 대상자, 최초 조사와 결론이 달라진 이유, 전화번호 노출 범위는 공개되지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": DS_CJ,
    "penalties": [],
    "stages": [
        stage("detected", "오네 챗봇 비정상 자동화 대량 접근 발견", "2026-11-16",
              "오네 챗봇 서버 로그·DB 분석 과정에서 비정상적인 자동화 대량 접근 발견, 이후 세부 분석으로 유출 확인", DS_CJ),
        stage("disclosed", "최초 공지 — 인수인 이름·동 단위 주소 가능성, 휴대전화번호는 제외", "2026-11-18",
              "비정상 자동화 접근으로 조회 가능성이 있는 정보는 인수인 이름과 동 단위 주소이며 휴대전화번호는 해당되지 않는다고 공지", DS_CJ),
        stage("followup", "추가 안내 — 유출 확인, 일부 전화번호 유출 가능 항목에 포함", "2026-12-15",
              "개인정보 유출 사실 공식 확인, 일부 전화번호까지 유출 가능 항목에 포함. WAF 적용·접근통제 강화·재발 모니터링", DS_CJ),
    ],
    "sources": [
        src("데일리시큐 — CJ대한통운 오네 챗봇 개인정보 유출 확인…당초 제외했던 휴대전화번호도 유출 가능성", DS_CJ, "2026-12-16", "언론"),
    ],
    "aliases": ["CJ대한통운", "오네", "O-NE", "CJ대한통운 챗봇", "오네 챗봇"],
}

OMEGA = {
    "incident_id": "omega-2026",
    "org": "OMEGA(스와치 그룹)",
    "org_en": "OMEGA SA (Swatch Group)",
    "region": "overseas",
    "country": "CH",
    "industry": "명품 시계·소매",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 오메가가 영향을 받은 고객에게 보낸 통지 내용을 전한 BleepingComputer 보도(2026-12-16)로 확인했습니다.",
    "vector_type": "web",
    "headline": "온라인 스토어 결제 연동 제3자 모듈 취약점 악용 — 2017~2021년 주문 고객 이름·이메일·전화번호·구매액 유출",
    "summary": "스위스 명품 시계 브랜드 오메가(OMEGA)는 고객에게 보낸 통지에서 해커가 온라인 스토어와 결제 대행사를 연결하는 제3자 구성요소의 취약점을 악용해 고객 개인정보에 접근했다고 밝혔습니다. BleepingComputer가 2026년 12월 16일 전한 내용에 따르면 영향은 2017년부터 2021년 사이 주문 고객의 정보이며, 성명, 이메일 주소, 전화번호, 구매 금액이 유출 가능 항목입니다. 회사는 카드 정보, 은행 계좌 정보, 비밀번호는 유출되지 않았다고 확인했습니다. 사고 인지 후 온라인 스토어를 중단하고 취약점을 수정했으며 추가 무단 접근 방지 조치를 적용했습니다. 피해 고객 수와 사고 발생 시점, 영향 국가 범위는 공개되지 않았고 아직 공격을 주장한 그룹도 없습니다. 회사는 노출된 정보가 피싱에 악용될 수 있다며 의심스러운 이메일 주의와 비밀번호 변경을 권고했습니다.",
    "vector": block("온라인 스토어와 결제 대행사를 연결하는 제3자 구성요소 취약점 악용", BC_OMEGA, "2026-12-16"),
    "cause": block("제3자 결제 연동 모듈의 취약점. 구체적 취약점 유형은 미공개", BC_OMEGA, "2026-12-16"),
    "impact": block("2017~2021년 주문 고객 — 성명·이메일 주소·전화번호·구매 금액. 카드·은행 계좌 정보·비밀번호는 미포함. 피해 고객 수 미공개", BC_OMEGA, "2026-12-16"),
    "remediation": block("온라인 스토어 일시 중단, 취약점 수정, 추가 무단 접근 방지 조치, 피싱 주의·비밀번호 변경 권고", BC_OMEGA, "2026-12-16"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-16",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": BC_OMEGA,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "오메가가 영향을 받은 고객에게 보낸 통지 내용을 전한 BleepingComputer 보도(2026-12-16)를 직접 열람했습니다. 회사 통지서 원문 자체는 열람하지 못했습니다.",
    "source_note": "보도에 인용된 고객 통지 내용만 근거로 삼았습니다. 사고 발생 시점과 피해 고객 수, 영향 국가 범위는 회사가 공개하지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": BC_OMEGA,
    "penalties": [],
    "stages": [
        stage("disclosed", "고객 통지·온라인 스토어 중단·취약점 수정", "2026-12-16",
              "영향 고객에게 유출 통지 발송, 온라인 스토어 중단 후 취약점 수정, 추가 무단 접근 방지 조치. BleepingComputer 보도", BC_OMEGA),
    ],
    "sources": [
        src("BleepingComputer — Luxury watchmaker OMEGA discloses data breach impacting customers", BC_OMEGA, "2026-12-16", "언론"),
    ],
    "aliases": ["오메가", "OMEGA", "스와치 그룹", "Swatch Group"],
}

HOSTELWORLD = {
    "incident_id": "hostelworld-2026",
    "org": "호스텔월드(Hostelworld)",
    "org_en": "Hostelworld Group plc",
    "region": "overseas",
    "country": "IE",
    "industry": "여행·숙박 예약",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 호스텔월드가 숙소에 보낸 통지와 보안연구자 공개 내용을 전한 BleepingComputer 보도(2026-12-16)로 확인했습니다.",
    "vector_type": "web",
    "headline": "IT 시스템 취약점 악용 침해 — 고객 이름·이메일·전화번호·예약 정보 노출, 피싱·왓츠앱 사기 확산",
    "summary": "호스텔·저가 숙박 예약 플랫폼 호스텔월드(Hostelworld)는 정보기술(IT) 시스템 취약점이 악용된 데이터 침해로 고객 예약 정보가 노출됐다고 고객에게 통지했습니다. 침해는 2026년 12월 10일에 발생했고 회사는 12월 15일 영향을 받은 숙소에 이메일로 알렸습니다. BleepingComputer가 12월 16일 전한 내용과 보안연구자 조슈아 로저스가 공개한 통지에 따르면 노출 가능 항목은 성명, 이메일 주소, 전화번호, 예약 날짜, 예약 숙소입니다. 비밀번호, 프로필 사진, 활동 데이터, 결제·은행 정보는 유출되지 않았다고 회사는 밝혔습니다. 취약점은 확인 후 몇 시간 안에 해결됐고, 회사는 영향을 받은 고객에게 통지하고 아일랜드 개인정보보호당국에 신고했으며 추가 보안 조치와 모니터링을 적용했습니다. 피해 고객 수와 노출 예약 기간, 악용된 취약점은 공개되지 않았습니다. 12월 12일부터는 예약 정보를 담은 피싱 왓츠앱 메시지로 결제 정보를 요구하는 사례가 보고됐습니다.",
    "vector": block("IT 시스템 취약점 악용(2026-12-10 발생)", BC_HOSTEL, "2026-12-16"),
    "cause": block("IT 시스템의 취약점 악용. 구체적 취약점 유형은 미공개", BC_HOSTEL, "2026-12-16"),
    "impact": block("성명·이메일 주소·전화번호·예약 날짜·예약 숙소. 비밀번호·프로필 사진·활동 데이터·결제·은행 정보는 미포함. 피해 고객 수·예약 기간 미공개", BC_HOSTEL, "2026-12-16"),
    "remediation": block("취약점 수시간 내 해결, 영향 고객 통지, 아일랜드 개인정보보호당국 신고, 추가 보안 조치·모니터링 강화", BC_HOSTEL, "2026-12-16"),
    "occurred_date": "2026-12-10",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-16",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": BC_HOSTEL,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "숙소에 보낸 회사 통지와 보안연구자 조슈아 로저스 공개 내용을 전한 BleepingComputer 보도(2026-12-16)를 직접 열람했습니다. 회사 통지 원문 자체는 열람하지 못했습니다.",
    "source_note": "보도에 인용된 회사 통지와 보안연구자 공개 내용만 근거로 삼았습니다. 노출 항목은 '노출 가능 항목'으로 보도됐으며 피해 고객 수는 공개되지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": BC_HOSTEL,
    "penalties": [],
    "stages": [
        stage("occurred", "IT 시스템 취약점 악용 침해", "2026-12-10",
              "호스텔월드 IT 시스템 취약점 악용으로 고객 예약 정보 접근", BC_HOSTEL),
        stage("followup", "영향 숙소에 침해 통지", "2026-12-15",
              "영향을 받은 숙소에 이메일로 침해 사실 통지. 12-12부터 예약 정보를 담은 피싱 왓츠앱 메시지 신고", BC_HOSTEL),
        stage("disclosed", "미디어 보도·아일랜드 개인정보보호당국 신고", "2026-12-16",
              "BleepingComputer 보도. 회사는 고객 통지·아일랜드 개인정보보호당국 신고·추가 보안 조치·모니터링 진행", BC_HOSTEL),
    ],
    "sources": [
        src("BleepingComputer — Hostelworld data breach exposes guest bookings, contact details", BC_HOSTEL, "2026-12-16", "언론"),
    ],
    "aliases": ["호스텔월드", "Hostelworld"],
}

JULIA = {
    "incident_id": "julia-ci-2026",
    "org": "Julia 프로그래밍 언어 프로젝트(JuliaLang)",
    "org_en": "JuliaLang / Julia Programming Language project",
    "region": "overseas",
    "country": "US",
    "industry": "오픈소스 소프트웨어·개발 인프라",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Julia 프로젝트가 2026-12-16 공식 포럼에 게시한 보안 권고 원문을 직접 열람해 확인했습니다.",
    "vector_type": "credential",
    "headline": "CI 시스템 침해로 AWS 키 4개·PyPI 토큰 2개 등 활성 비밀정보 탈취 — 5월 사고 봉인 키 재사용이 원인",
    "summary": "오픈소스 프로그래밍 언어 줄리아(Julia) 프로젝트는 CI(지속적 통합) 시스템의 비밀정보가 광범위하게 탈취됐다고 2026년 12월 16일 보안 권고로 공개했습니다. 프로젝트에 따르면 AI 지원을 받는 악의적 공격자가 4개의 AWS IAM 액세스 키, 2개의 PyPI 게시 토큰, 1개의 SSH 배포 키, 1개의 Cloudflare R2 액세스 키, 패키지 서버 HLL 키를 포함한 활성 비밀정보를 확보했습니다. 발단은 벡터 검색 기업 turbopuffer 보안팀이 줄리아 AWS 계정의 IAM 사용자가 자기 시스템에 접근을 시도했다고 알리면서 드러났고, 조사 과정에서 5월 임의 코드 실행 사고로 이미 침해됐던 줄리아 기본 CI 봉인 키가 에코시스템 비밀정보에 재사용돼 SciML 벤치마크 저장소 출력에 노출된 사실이 확인됐습니다. AWS 키로는 Bedrock에서 데이터 수집·추론을 시도한 154~205건의 API 호출이 CloudTrail에 기록됐으나 좁은 권한 때문에 거의 모두 실패했습니다. SSH 키로 GitHub Actions 스크립트 브랜치를 만들고 권한 상승을 시도했으나 성공하지 못한 것으로 보이며 해당 저장소의 Codecov 업로드 토큰이 유출됐습니다. PyPI 토큰은 사용 기록이 없고 악성 패키지 게시·변조 산출물은 확인되지 않았으나, 로깅 한계로 패키지 서버 접근 로그 유출 가능성은 배제하지 못하고 있습니다. 프로젝트는 노출된 비밀정보를 모두 폐기하고 GPG 서명 키와 Apple 코드 서명 인증서를 폐기·회수 요청했으며 최신 릴리스(1.13.5, 1.10.14) 사용을 권고했습니다.",
    "vector": block("CI 비밀정보 봉인(sealing) 키 노출·재사용으로 활성 비밀정보 탈취", JULIA_ADV, "2026-12-16"),
    "cause": block("5월 임의 코드 실행 사고로 침해된 기본 CI 봉인 키가 에코시스템 비밀정보에 재사용돼 SciML 벤치마크 저장소 출력에 노출", JULIA_ADV, "2026-12-16"),
    "impact": block("AWS IAM 키 4개, PyPI 게시 토큰 2개(enzyme-ad·enzyme-jax), SSH 배포 키 1개, Cloudflare R2 키 1개, 패키지 서버 HLL 키 — 변조 산출물·악성 릴리스는 확인되지 않음, 패키지 서버 접근 로그 유출 가능성은 배제 못 함", JULIA_ADV, "2026-12-16"),
    "remediation": block("노출 비밀정보 전량 폐기, GPG 서명 키 폐기·Apple 코드 서명 인증서 회수 요청, 최신 릴리스(1.13.5·1.10.14) 사용 권고, OIDC 워크로드 연동 등 장기 토큰 축소 권고", JULIA_ADV, "2026-12-16"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-16",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-16",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": JULIA_ADV,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "Julia 프로젝트 공식 포럼의 보안 권고(2026-12-16) 원문을 직접 열람했습니다. The Hacker News 보도(2026-12-16)와 탈취 비밀정보 목록·조치 내용이 일치합니다.",
    "source_note": "프로젝트 보안 권고 원문을 1차 근거로 삼았습니다. 악의적 접근이 시작된 시점은 권고에 명시되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": JULIA_ADV,
    "penalties": [],
    "stages": [
        stage("detected", "turbopuffer 보안팀 통보로 침해 확인", "2026-12-16",
              "줄리아 AWS 계정 IAM 사용자가 turbopuffer 시스템 접근 시도. 조사 중 봉인 키 재사용·노출 확인", JULIA_ADV),
        stage("disclosed", "보안 권고 공개·비밀정보 폐기", "2026-12-16",
              "활성 비밀정보 전량 폐기, GPG 키·Apple 코드 서명 인증서 폐기·회수 요청, 최신 릴리스 사용 권고", JULIA_ADV),
    ],
    "sources": [
        src("Julia Discourse — Security Advisory [No user action required]: Wide-scale compromise of CI secrets", JULIA_ADV, "2026-12-16", "공식"),
        src("The Hacker News — Hackers Breach Julia Programming Language CI Systems, Steal AWS Keys and PyPI Tokens", THN_JULIA, "2026-12-16", "언론"),
    ],
    "aliases": ["줄리아", "Julia", "JuliaLang", "Julia CI 침해"],
}

RESY = {
    "incident_id": "resy-2026",
    "org": "레지(Resy, 아메리칸 익스프레스)",
    "org_en": "Resy (American Express)",
    "region": "overseas",
    "country": "US",
    "industry": "레스토랑 예약 서비스",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 레지가 시스템 의심 활동을 확인하고 서비스를 중단했다고 밝힌 내용을 전한 BleepingComputer 보도(2026-12-16)로 확인했습니다.",
    "vector_type": "system",
    "headline": "시스템 의심 활동 탐지로 앱·웹·ResyOS 7시간 이상 중단 — 유출 여부 미확인",
    "summary": "미국 레스토랑 예약 서비스 레지(Resy, 아메리칸 익스프레스 소유)는 2026년 12월 16일 시스템에서 의심스러운 활동을 탐지해 예약 서비스가 7시간 넘게 중단됐다고 확인했습니다. 회사는 이른 아침 의심 활동을 탐지해 조사에 착수하고 고객 보호를 위한 선제 조치를 취했으며, 그 결과 앱과 resy.com, 레스토랑용 소프트웨어 ResyOS가 일시적으로 사용할 수 없게 됐고 Tock 서비스는 계속 운영됐다고 밝혔습니다. 오전 5시 56분(미 동부시간) 안내에서는 로그인·계정 관리·예약 등에 서비스 장애가 발생했다고만 전했습니다. BleepingComputer 보도 시점까지 데이터 유출 여부는 확인되지 않았고 회사는 추가 질문에 답하지 않았습니다.",
    "vector": block("레지 시스템에서 의심스러운 활동 탐지(2026-12-16 이른 아침)", BC_RESY, "2026-12-16"),
    "cause": block("시스템 의심 활동 — 구체적 원인·침투 여부 미공개", BC_RESY, "2026-12-16"),
    "impact": block("앱·resy.com·ResyOS 등 서비스 7시간 이상 중단(27개 구성요소 장애). 데이터 유출 여부 미확인", BC_RESY, "2026-12-16"),
    "remediation": block("시스템 조사 착수, 고객 보호를 위한 선제 조치로 서비스 일시 중단", BC_RESY, "2026-12-16"),
    "occurred_date": "2026-12-16",
    "occurred_precision": "day",
    "discovered_date": "2026-12-16",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-16",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": BC_RESY,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "레지가 공개한 상태 안내와 BleepingComputer 보도(2026-12-16)를 직접 열람했습니다. 회사 공식 발표문 원문은 별도로 열람하지 못했습니다.",
    "source_note": "보도에 인용된 회사 상태 안내만 근거로 삼았습니다. 데이터 유출 여부는 확인되지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": BC_RESY,
    "penalties": [],
    "stages": [
        stage("detected", "시스템 의심 활동 탐지·서비스 중단", "2026-12-16",
              "이른 아침 시스템 의심 활동 탐지, 조사 착수·선제 조치로 앱·resy.com·ResyOS 일시 중단. Tock 서비스는 계속 운영", BC_RESY),
        stage("disclosed", "상태 안내·언론 보도", "2026-12-16",
              "오후 1시 16분(미 동부시간) 상태 업데이트에서 의심 활동 탐지·조사 중이라고 밝힘. BleepingComputer 보도", BC_RESY),
    ],
    "sources": [
        src("BleepingComputer — Resy dining reservation service taken offline after security incident", BC_RESY, "2026-12-16", "언론"),
    ],
    "aliases": ["레지", "Resy", "ResyOS"],
}

FRANCE_OT = {
    "incident_id": "france-supermarket-ot-2026",
    "org": "프랑스 슈퍼마켓·소형 수력발전 시설(이란 혁명수비대 샤히드 카베 공격)",
    "org_en": "French supermarkets and small hydro plants (Shahid Kaveh, IRGC)",
    "region": "overseas",
    "country": "FR",
    "industry": "식품 유통·산업제어(OT)",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. EU 이사회 2026-12-14 제재 발표를 전한 보안뉴스(2026-12-15)·데일리시큐(2026-12-16) 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "이란 혁명수비대 샤히드 카베, 프랑스 슈퍼마켓 700곳 냉장설비·소형 수력발전 공격 — EU 12-14 제재",
    "summary": "유럽연합(EU) 이사회는 2026년 12월 14일 프랑스 슈퍼마켓의 냉장설비와 소형 수력발전 설비를 겨냥한 사이버 공격에 관여한 이란 혁명수비대(IRGC) 산하 사이버부대 샤히드 카베(Shahid Kaveh)와 관계자 3명을 제재 명단에 올렸습니다. 제재 대상은 혁명수비대 전자·사이버센터장 하미드 레자 라슈가리안과 부대 간부 레자 살라르반드, 마흐디 라슈가리안이며, EU는 이들의 역내 자산을 동결하고 입국·경유를 금지했습니다. 2026년 10월 발생한 공격으로 프랑스에서만 슈퍼마켓 700곳의 냉장설비가 정상 작동하지 않았고 카르푸·모노프리·앵테르마르셰 등 주요 유통업체 매장과 정육점, 도축장, 협동조합 식품 가공 공장 등이 피해를 봤으며 냉장 상태를 유지하지 못한 식품이 대량 폐기됐습니다. EU 이사회는 재고 손실과 최소 15건의 화재를 집계했습니다. 소규모 수력발전소 여러 곳의 슈나이더일렉트릭 장비도 공격 대상이 됐으나 피해는 중간 수준으로 평가됐습니다. 프랑스는 11월 이 부대를 배후로 공식 지목하며 페르시아어 문자 흔적, 공격 도구, 정찰 기반시설 등을 근거로 제시했고 파리 검찰은 이들에 대한 국제 체포영장을 청구했습니다. 11월 초 유럽 11개국 이상에서 일어난 2차 냉장설비 공격의 배후는 이번 제재에서 지목되지 않았습니다.",
    "vector": block("이란 혁명수비대 사이버부대 샤히드 카베의 산업제어시스템 대상 공격(2026-10)", BN_FR, "2026-12-15"),
    "cause": block("산업제어시스템을 노린 사이버 공격 — 침투 경로·악용 취약점은 보도에서 확인되지 않음", BN_FR, "2026-12-15"),
    "impact": block("프랑스 슈퍼마켓 700곳 냉장설비 교란, 소규모 수력발전 설비 피해, 재고 손실·식품 대량 폐기, 화재 최소 15건(EU 이사회 집계)", BN_FR, "2026-12-15"),
    "remediation": block("EU 이사회, 샤히드 카베와 관계자 3명 제재(자산 동결·입국 금지), 프랑스 11월 배후 공식 지목·파리 검찰 국제 체포영장 청구", BN_FR, "2026-12-15"),
    "occurred_date": "2026-10",
    "occurred_precision": "month",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-14",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "미확인",
    "incident_status_source_url": BN_FR,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "EU 이사회 2026-12-14 제재 발표 내용을 전한 보안뉴스(2026-12-15 12:00)·데일리시큐(2026-12-16 08:55) 보도를 직접 열람했습니다. EU 이사회 발표문 원문 자체는 열람하지 못했습니다.",
    "source_note": "보도가 전한 EU 이사회 발표 내용만 근거로 삼았습니다. 11월 초 2차 냉장설비 공격은 이번 제재에서 배후가 지목되지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": BN_FR,
    "penalties": [],
    "stages": [
        stage("occurred", "프랑스 슈퍼마켓 700곳 냉장설비·소형 수력발전 공격", "2026-10",
              "슈퍼마켓 700곳 냉장설비 교란, 식품 대량 폐기, 화재 최소 15건, 소형 수력발전 설비 피해", BN_FR),
        stage("followup", "프랑스, 배후 공식 지목", "2026-11",
              "프랑스 사이버위기조정센터 보고서로 이란 혁명수비대 샤히드 카베 공식 지목, 파리 검찰 국제 체포영장 청구", BN_FR),
        stage("disclosed", "EU 이사회, 샤히드 카베·관계자 3명 제재 발표", "2026-12-14",
              "자산 동결·입국 금지. EU 사이버 제재 대상 개인 30명·단체 13곳으로 확대", BN_FR),
    ],
    "sources": [
        src("보안뉴스 — 슈퍼마켓 700곳 냉장설비 교란한 배후... EU, 이란 혁명수비대 사이버 부대와 간부 3명 제재", BN_FR, "2026-12-15", "언론"),
        src("데일리시큐 — 프랑스 슈퍼마켓 700곳 냉장설비 마비…EU, 이란 혁명수비대 사이버부대 제재", DS_FR, "2026-12-16", "언론"),
    ],
    "aliases": ["샤히드 카베", "Shahid Kaveh", "프랑스 슈퍼마켓 냉장설비", "프랑스 수력발전 해킹"],
}

FTC_GOOGLE_AI = {
    "incident_id": "ftc-google-gemini-2026",
    "org": "Google LLC(구글)",
    "org_en": "Google LLC",
    "region": "overseas",
    "country": "US",
    "industry": "AI·검색 플랫폼",
    "incident_category": "regulatory",
    "case_number": None,
    "case_number_note": "FTC는 미국 캘리포니아 북부 연방지방법원에 소장과 합의 최종명령안을 제출했으나, 사건번호는 확인한 자료들에서 확인되지 않아 비워 두었습니다.",
    "vector_type": "regulatory",
    "headline": "13세 미만 아동에게 부모 동의 없이 Gemini 기본 켜짐·검색 통합 — FTC 역대 최대 COPPA 과징금 10억 달러 합의",
    "summary": "미국 연방거래위원회(FTC)는 2026년 12월 16일 구글이 13세 미만 아동을 대상으로 부모에 대한 명확한 고지와 검증 가능한 동의 없이 Gemini 챗봇과 Gemini 기반 검색 서비스를 기본값으로 켜 둔 혐의를 해결하기 위해 역대 최대 COPPA 과징금인 10억 달러를 지급하기로 합의했다고 발표했습니다. FTC는 구글이 부모에게 아동이 Gemini를 사용할 수 있다는 사실을 제대로 알리지 않고 Gemini를 기본 활성화했으며, 부모와 학교가 끌 수 없는 Gemini 기반 검색 AI 모드를 검색에 통합해 COPPA 규칙과 FTC법을 위반했다고 주장했습니다. FTC는 캘리포니아 북부 연방지방법원에 소장과 합의 최종명령안을 제출했습니다. 명령안은 10억 달러 민사 제재금과 함께 아동에게 Gemini 챗봇 기능이 없는 검색 버전(Search Web Mode) 제공, 부모·학교의 켜고 끄기 통제, Gemini를 통해 수집한 아동 개인정보 삭제, 10년간 준수 프로그램 운영 등을 요구합니다. 구글은 혐의를 인정하지도 부인하지도 않으며, 명령은 법원 승인을 받아야 효력을 갖습니다.",
    "vector": block("부모의 검증 가능한 동의 없이 13세 미만 아동에게 Gemini 기본 활성화·검색 AI 모드 통합", FTC_GOOGLE, "2026-12-16"),
    "cause": block("COPPA 규칙상 부모 고지·검증 가능한 동의 의무를 이행하지 않고 Gemini를 아동에게 기본 켜짐으로 제공하고 끌 수 없는 AI 검색 모드를 통합", FTC_GOOGLE, "2026-12-16"),
    "impact": block("유출 사고는 아니며, 13세 미만 아동의 개인정보가 부모 동의 없이 수집·이용될 위험. 영향 아동 수는 미확인", FTC_GOOGLE, "2026-12-16"),
    "remediation": block("10억 달러 민사 제재금, 아동용 Gemini 없는 검색 버전(Search Web Mode) 제공, 부모·학교 통제 제공, 아동 개인정보 삭제, 10년 준수 프로그램, 허위 표시 금지", FTC_GOOGLE, "2026-12-16"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-16",
    "disclosed_precision": "day",
    "decision_date": "2026-12-16",
    "decision_precision": "day",
    "incident_status": "미확인",
    "incident_status_source_url": FTC_GOOGLE,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "FTC 보도자료의 전문 전재(CRWE 프레스릴리스)와 EPIC·Ars Technica·CBS·BBC 보도를 교차 확인했습니다. ftc.gov 원문 페이지는 이 환경에서 404로 열리지 않아 전재본으로 확인했습니다.",
    "source_note": "FTC 보도자료가 전한 소장·합의 최종명령안 내용만 근거로 삼았습니다. 법원 승인 전 단계입니다.",
    "regulatory_status": "결정",
    "regulatory_status_source_url": FTC_GOOGLE,
    "penalties": [
        {"kind": "과징금", "currency": "USD", "amount_min": 1000000000, "amount_max": 1000000000,
         "stage": "결정", "source_url": FTC_GOOGLE, "source_date": "2026-12-16",
         "note": "FTC, 역대 최대 COPPA 과징금. 소장·합의 최종명령안을 캘리포니아 북부 연방지방법원에 제출해 법원 승인 대기."},
    ],
    "stages": [
        stage("decision", "FTC, 소장·합의 최종명령안 제출·발표", "2026-12-16",
              "FTC 위원회 2-0 승인. 구글 10억 달러 COPPA 과징금 합의 포함 소장·합의 최종명령안 법원 제출", FTC_GOOGLE),
    ],
    "sources": [
        src("FTC 보도자료 — FTC Will Require Google to Pay Record $1 Billion to Settle Charges it Violated Children’s Privacy Law by Turning its Gemini Service on by Default for Children", FTC_GOOGLE, "2026-12-16", "공식"),
        src("Ars Technica — Google’s hard stance on AI search in schools just cost it $1 billion", ARS_GOOGLE, "2026-12-16", "언론"),
    ],
    "aliases": ["구글 Gemini FTC", "Google Gemini COPPA", "FTC 구글 10억 달러", "Google COPPA 합의"],
}

NEW_INCIDENTS = [SMILEGATE, MENUIT, NICE_LOCAL, CJ_ONE, OMEGA, HOSTELWORLD, JULIA, RESY, FRANCE_OT, FTC_GOOGLE_AI]


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)
    incidents = data["incidents"]
    ids = {i["incident_id"] for i in incidents}
    added = 0
    for inc in NEW_INCIDENTS:
        if inc["incident_id"] in ids:
            continue
        incidents.append(inc)
        added += 1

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
        "수록 %d건은 2026-12-17까지 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문·정부 공지·기업 공지·보안 블로그·"
        "거래소 공시·의회 서한)과 교차 확인한 언론 보도를 직접 열람해 확인했습니다. 원문에서 확인되지 않은 날짜·금액은 "
        "비워 두고 '미확인'으로 표시하며, 공식 확인 전인 보도 단계 사건은 근거 수준 '언론 보도 · 공식 확인 전'으로 "
        "구분합니다. 규제·이전 위반 사례 %d건은 유출·침해 없이 법령상 의무 위반으로 처분된 건으로, 침해사고 집계와 나누어 "
        "표시합니다. 2026년에 조사가 시작돼 아직 처분 전인 사건은 규제 상태 '조사' 또는 '미확인'으로 두고 처분 금액을 "
        "비웠습니다." % (total, reg))

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("추가 %d건 · 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (added, total, breach, reg, dom, ovs))


if __name__ == "__main__":
    main()
