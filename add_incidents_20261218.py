#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 보안사고 아카이브 확충.

incident_crawler.py 가 2026-12-18 08:29 실행에서 새로 잡은 공시·보도 중 incidents_data.json 에
없던 사건을 원문(공식 공시·기관 공지·교차 보도)을 직접 열람해 확인한 사실만 넣는다.

새로 수록한 11건
- 우리은행: 사내 제휴서비스 신청 시스템 해킹 — 신청인 738건·직원 13,437건, 총 1만4,175건(12-17 발표)
- SC제일은행: 인터넷뱅킹 부가서비스 비정상 조회 — 고객 236명 이용자 번호·입출금 계좌번호 유출(12-17 공지)
- Redis: 개발·릴리스 인프라 침해 — GitHub 토큰 악용 워크플로, 고객 DB 백업 8.4MB(26개) 탈취(12-17 공개)
- Booking.com: 신원확인 위탁사 침해로 신분증 데이터·인증 이미지 노출(12-17 통지 보도)
- MetLife: 미국 단체보험·복리후생 포털 침해, 시스템 하루 미만 중단(SEC 공시·12-16 보도)
- Athene: 12-09 IT 시스템 비인가 활동 — 상당수 개인정보 접근 가능성, 8-K(12-14) 원문 확인
- Allstate: 11-18부터 AI 기반 공격 — 애플리케이션 중단·상담·신규계약 차질, 8-K(12-15) 원문 확인
- 미국 법무부(DOJ): NemesIIS(CVE-2026-142748) 악용 AI 공격으로 긴급통신 시스템 침해(12-16 확인)
- Abbott(구 Exact Sciences): 암 진단 사업부 침해 — 신고 데이터 기준 1,445만 8,982명(12-11 분석 종료 안내)
- 폴란드 DPA — Glovo(Restaurant Partner Polska): 신분증 요구 근거 위반 과징금 140만4,000유로(규제)
- 폴란드 DPA — DPD Poland: 위탁사 계약·권한·보안조치 위반 과징금 272만8,232유로(규제)

규칙대로 제외한 것
- SAP NetWeaver·Barracuda·VMware 인증 우회 등 취약점 악용·제품 취약점 보도 — 특정 조직 침해 확인 전
  단계의 취약점 경보
- jsDelivr·Lowe's CDN 결제 스키머, UAE·사우디 해킹 포허이어 — 캠페인·위협 분석 기사로 피해 조직 특정 불가
- '랜드리퍼' 데이터 파괴 공격, 아키라 랜섬웨어 유로폴 공조 — 기획·분석 기사
- KISA '중소기업 침해사고 지원' 보도자료 — 지원 사업 안내로 사고 사례 아님
- 폴란드 DPA 주택공동체 1,155유로·Lumus Foundation 5,220유로 — 같은 날 공개된 소액 처분, 규제 집계에는
  Glovo·DPD 두 건으로 충분해 보류(다음 회차 검토)
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "incidents_data.json")

BN_WOORI = "https://www.boannews.com/news/articleView.html?idxno=148067"
BN_SC = "https://www.boannews.com/news/articleView.html?idxno=148068"
BC_REDIS = "https://www.bleepingcomputer.com/news/security/redis-suffers-security-breach-exposing-customer-database-backups/"
BC_BOOKING = "https://www.bleepingcomputer.com/news/security/bookingcom-warns-of-third-party-breach-exposing-id-verification-data/"
BC_METLIFE = "https://www.bleepingcomputer.com/news/security/insurance-giant-metlife-discloses-breach-of-groups-benefits-portals/"
DS_INSURERS = "https://www.dailysecu.com/news/articleView.html?idxno=210331"
SEC_ATHENE = "https://www.sec.gov/Archives/edgar/data/1527469/000152746926000095/ahl-20261214.htm"
SEC_ALLSTATE = "https://www.sec.gov/Archives/edgar/data/899051/000089905126000166/all-20261215.htm"
BC_ALLSTATE = "https://www.bleepingcomputer.com/news/security/allstate-blames-service-disruptions-on-ai-driven-cyberattacks/"
BC_DOJ = "https://www.bleepingcomputer.com/news/security/us-justice-department-confirms-cyberattack-amid-ai-hacking-wave/"
DS_DOJ = "https://www.dailysecu.com/news/articleView.html?idxno=210326"
DR_ABBOTT = "https://www.darkreading.com/cyberattacks-data-breaches/abbott-14m-data-breach-class-1-device-recall"
SW_ABBOTT = "https://www.securityweek.com/abbott-data-breach-reportedly-impacts-14-5-million-people/"
FDA_LIBRE = "https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfRES/res.cfm?id=223422"
EDPB_GLOVO = "https://www.edpb.europa.eu/news/polish-dpa-fines-food-delivery-platform-glovo-eur-1-404-000_en"
EDPB_DPD = "https://www.edpb.europa.eu/news/polish-dpa-fines-courier-company-eur-2-728-232-for-gdpr-breach_en"

TODAY = "2026-12-18"


def src(label, url, date, kind):
    return {"label": label, "url": url, "date": date, "kind": kind}


def stage(key, label, date, detail, url, date_label=None):
    return {"key": key, "label": label, "date": date, "date_label": date_label or date,
            "detail": detail, "source_url": url}


def block(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


WOORI = {
    "incident_id": "woori-bank-partner-service-2026",
    "org": "우리은행",
    "org_en": "Woori Bank",
    "region": "domestic",
    "country": "KR",
    "industry": "은행·금융",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 우리은행이 2026-12-17 밝힌 내용을 전한 보안뉴스 보도(2026-12-17 14:00)로 확인했습니다.",
    "vector_type": "system",
    "headline": "사내 제휴서비스 신청 시스템 해킹 — 신청인 738건·직원 1만 3,437건, 총 1만 4,175건 유출",
    "summary": "우리은행은 2026년 12월 17일 사내 제휴서비스 신청 시스템이 해킹돼 신청인 738건, 은행 직원 1만 3,437건 등 모두 1만 4,175건의 개인정보가 유출됐다고 밝혔습니다. 유출 항목은 이름, 사용자 ID, 전화번호, 이메일 주소이며 주민등록번호와 금융정보는 유출되지 않았다고 은행 측은 설명했습니다. 이번 공격에는 앞선 금융권 해킹 사례와 마찬가지로 AI 기술이 활용된 것으로 확인됐고, 공격에 사용된 IP 주소는 남미와 유럽 소재로 알려졌습니다. 우리은행은 유출 피해 당사자에게 안내메일을 발송하고 추후 피해를 보상할 방침이라고 전했습니다. 공격 경로와 침투 수법, 발생 시각은 보도에서 확인되지 않았습니다.",
    "vector": block("외부 해커의 제휴서비스 신청 시스템 침해(공격 경로 미공개)", BN_WOORI, "2026-12-17"),
    "cause": block("침투 경로·악용 취약점 미공개 — AI 활용 공격, 공격 IP는 남미·유럽 소재", BN_WOORI, "2026-12-17"),
    "impact": block("신청인 738건·직원 1만 3,437건, 총 1만 4,175건 — 이름·사용자 ID·전화번호·이메일. 주민등록번호·금융정보는 미유출", BN_WOORI, "2026-12-17"),
    "remediation": block("피해 당사자 안내메일 발송, 추후 피해 보상 방침", BN_WOORI, "2026-12-17"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-17",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": BN_WOORI,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-17 14:00, 강현주 기자) 보도를 직접 열람했습니다. 은행 공지·보도자료 원문은 열람하지 못했습니다.",
    "source_note": "보도에 인용된 은행 발표 내용만 근거로 삼았습니다. 사고 발생·인지 시각과 침투 경로는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": BN_WOORI,
    "penalties": [],
    "stages": [
        stage("disclosed", "제휴서비스 신청 시스템 해킹·1만 4,175건 유출 발표", "2026-12-17",
              "신청인 738건·직원 1만 3,437건 유출, 이름·사용자 ID·전화번호·이메일 노출. 안내메일 발송·보상 방침", BN_WOORI),
    ],
    "sources": [
        src("보안뉴스 — 우리은행, 개인정보 1만4000건 유출... 제휴서비스 신청 시스템 해킹", BN_WOORI, "2026-12-17", "언론"),
    ],
    "aliases": ["우리은행", "Woori Bank", "우리은행 개인정보 유출", "우리은행 제휴서비스 해킹"],
}

SC_FIRST = {
    "incident_id": "sc-first-bank-ibanking-2026",
    "org": "SC제일은행",
    "org_en": "Standard Chartered Bank Korea",
    "region": "domestic",
    "country": "KR",
    "industry": "은행·금융",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. SC제일은행이 2026-12-17 공지사항에 게시한 내용을 전한 보안뉴스 보도(2026-12-17 13:47)로 확인했습니다.",
    "vector_type": "system",
    "headline": "인터넷뱅킹 부가서비스 비정상 조회 — 고객 236명 이용자 번호·입출금 계좌번호 유출",
    "summary": "SC제일은행은 2026년 12월 17일 공지사항을 통해 13일 저녁 인터넷뱅킹 부가서비스에 비정상적인 조회 시도가 있었고, 14일 사고를 인지해 일부 고객의 인터넷뱅킹 이용자 번호와 입출금 계좌번호가 유출된 사실을 확인했다고 밝혔습니다. 현재까지 파악된 유출 규모는 236명이며 유출이 확인된 고객에게는 개별 안내를 마쳤습니다. 은행은 관련 서비스 중단, 의심 IP 차단, 보안 정책 신규 적용 등 긴급 조치를 완료했고, 보안 장비 탐지 시나리오를 최고 수준으로 적용해 모니터링을 강화하는 한편 관련 서비스와 다른 시스템의 전수 점검도 실시했습니다. 은행은 사고 경위와 대응 과정을 점검해 재발 방지 대책을 보완하겠다고 밝혔습니다.",
    "vector": block("인터넷뱅킹 부가서비스에 대한 비정상 조회 시도(2026-12-13 저녁)", BN_SC, "2026-12-17"),
    "cause": block("비정상 조회 경로·수법 미공개", BN_SC, "2026-12-17"),
    "impact": block("고객 236명 — 인터넷뱅킹 이용자 번호·입출금 계좌번호 유출 확인", BN_SC, "2026-12-17"),
    "remediation": block("관련 서비스 중단, 의심 IP 차단, 보안 정책 신규 적용, 탐지 시나리오 최고 수준 적용, 관련 서비스·시스템 전수 점검, 고객 개별 안내", BN_SC, "2026-12-17"),
    "occurred_date": "2026-12-13",
    "occurred_precision": "day",
    "discovered_date": "2026-12-14",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-17",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": BN_SC,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "SC제일은행 공지사항(2026-12-17)을 전한 보안뉴스(2026-12-17 13:47, 김기찬 기자) 보도를 직접 열람했습니다. 은행 공지 원문 자체는 열람하지 못했습니다.",
    "source_note": "보도에 인용된 은행 공지 내용만 근거로 삼았습니다. 공격 주체·침투 경로는 공개되지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": BN_SC,
    "penalties": [],
    "stages": [
        stage("occurred", "인터넷뱅킹 부가서비스 비정상 조회 시도", "2026-12-13",
              "저녁 시간대 부가서비스에 비정상적인 조회 시도 발생", BN_SC),
        stage("detected", "사고 인지·유출 확인", "2026-12-14",
              "일부 고객 인터넷뱅킹 이용자 번호·입출금 계좌번호 유출 확인, 관련 서비스 중단·의심 IP 차단", BN_SC),
        stage("disclosed", "공지사항 게시·고객 개별 안내 완료", "2026-12-17",
              "유출 확인 고객 236명 개별 안내, 전수 점검·모니터링 강화, 재발 방지 대책 보완", BN_SC),
    ],
    "sources": [
        src("보안뉴스 — SC제일은행 고객 정보 236명 유출... 인터넷뱅킹 부가서비스 노린 해킹", BN_SC, "2026-12-17", "언론"),
    ],
    "aliases": ["SC제일은행", "SC은행", "Standard Chartered Korea", "SC제일은행 개인정보 유출"],
}

REDIS = {
    "incident_id": "redis-dev-infra-2026",
    "org": "Redis Ltd.(레디스 오픈소스 프로젝트 운영사)",
    "org_en": "Redis Ltd.",
    "region": "overseas",
    "country": "US",
    "industry": "오픈소스 데이터베이스·소프트웨어 공급망",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Redis 가 공개한 사고 안내와 StepSecurity 분석을 전한 BleepingComputer 보도(2026-12-17 14:24)로 확인했습니다.",
    "vector_type": "credential",
    "headline": "개발·릴리스 인프라 침해 — GitHub 토큰 악용 악성 워크플로, 고객 DB 백업 8.4MB 탈취·APT 서명키 교체",
    "summary": "Redis는 2026년 12월 17일 개발·소프트웨어 릴리스 인프라에 공격자가 무단 접근한 사고를 공개했습니다. 최초 침해는 12월 13일에 발생했고 다음 날 공격자는 GitHub 토큰을 악용해 공개·내부 저장소에 악성 워크플로를 추가했으며, 내부 저장소에서 실행된 워크플로가 일부 자격증명을 노출했습니다. 공격자는 Redis Search·RedisJSON·Redis Time Series 등 9개 공개 저장소에서 악성 워크플로 파일을 남겼고, 서드파티 서비스로 구매해 Redis 관리 저장소에 있던 소규모 엔트리급 데이터베이스 26개의 백업 8.4MB를 가져갔습니다. 현재까지 배포된 소프트웨어 패키지·컨테이너 이미지의 변조 흔적과 공식 클라이언트 라이브러리 영향은 확인되지 않았습니다. StepSecurity 분석에 따르면 침해된 엔지니어링 계정 2개로 15분 동안 9개 저장소에 27개 커밋이 올라갔고, Redis APT 저장소 서명키에 접근할 수 있는 빌드 환경을 노린 악성 워크플로 2개가 확인됐습니다. Redis는 패키지 서명키를 교체하고 12월 14일 이후 소프트웨어를 설치·업데이트한 사용자에게 이전 신뢰 키를 제거하고 새 키를 설정하라고 안내했습니다.",
    "vector": block("GitHub 토큰 악용 — 공개·내부 저장소에 악성 워크플로 추가, 내부 빌드 환경 자격증명 노출", BC_REDIS, "2026-12-17"),
    "cause": block("개발·릴리스 인프라 무단 접근 및 GitHub 토큰 탈취(최초 침투 경로 미공개)", BC_REDIS, "2026-12-17"),
    "impact": block("고객 데이터베이스 백업 8.4MB(엔트리급 DB 26개) 탈취, 내부 자격증명 일부 노출, 공개 저장소 9곳 악성 워크플로 — 패키지·이미지 변조 흔적 없음", BC_REDIS, "2026-12-17"),
    "remediation": block("APT 저장소 패키지 서명키 교체·사용자 재설정 안내, 악성 워크플로 제거, 12-14 이후 설치·업데이트 사용자 대상 지원 안내", BC_REDIS, "2026-12-17"),
    "occurred_date": "2026-12-13",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-17",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": BC_REDIS,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-17, Bill Toulas) 보도와 StepSecurity 분석 인용 내용을 직접 열람했습니다. Redis 공식 사고 안내 원문은 열람하지 못했습니다.",
    "source_note": "보도가 인용한 Redis 안내·StepSecurity 분석만 근거로 삼았습니다. 인지 시각과 공격자 신원은 공개되지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": BC_REDIS,
    "penalties": [],
    "stages": [
        stage("occurred", "개발·릴리스 인프라 최초 침해", "2026-12-13",
              "공격자가 개발·소프트웨어 릴리스 인프라에 무단 접근해 자격증명 노출", BC_REDIS),
        stage("followup", "GitHub 토큰 악용 악성 워크플로 추가·백업 탈취", "2026-12-14",
              "공개·내부 저장소에 악성 워크플로 추가, 26개 DB 백업 8.4MB 탈취, APT 서명키 노린 워크플로 2개 확인", BC_REDIS),
        stage("disclosed", "사고 공개·서명키 교체 안내", "2026-12-17",
              "패키지 서명키 교체, 12-14 이후 설치·업데이트 사용자 대상 조치 안내", BC_REDIS),
    ],
    "sources": [
        src("BleepingComputer — Redis suffers security breach exposing customer database backups", BC_REDIS, "2026-12-17", "언론"),
    ],
    "aliases": ["Redis", "레디스", "Redis 공급망 침해", "Redis 서명키 교체"],
}

BOOKING = {
    "incident_id": "booking-com-idv-processor-2026",
    "org": "Booking.com",
    "org_en": "Booking.com B.V.",
    "region": "overseas",
    "country": "NL",
    "industry": "온라인 여행·숙박 예약",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Booking.com 이 발송한 유출 통지를 취재한 BleepingComputer 보도(2026-12-17 15:19)로 확인했습니다.",
    "vector_type": "system",
    "headline": "신원확인 위탁사 침해로 신분증 데이터·인증 제출 이미지 노출 — 위탁사 이름·규모 미공개",
    "summary": "Booking.com은 신원확인 절차를 맡긴 제3자 업체에서 침해가 발생해 이용자가 제출한 신분증 정보와 인증 과정에서 제출한 이미지, 인증 결과가 노출됐을 수 있다고 안내했습니다. 회사는 자사 시스템은 이번 사고의 영향을 받지 않았고 플랫폼은 안전하다고 밝혔습니다. 침해를 당한 위탁사는 조사와 조치를 마치고 추가 보안 대책을 적용했다고 전해졌으며, Booking.com은 위탁사 조사와 대응을 계속 지켜보고 있습니다. 회사는 이용자에게 개인정보나 송금을 요구하는 의심스러운 이메일·전화·문자에 주의하고 계정마다 다른 비밀번호를 쓰며 은행·카드 명세서를 정기적으로 확인하라고 권고했습니다. 위탁사 이름, 침해 발생 시점, 영향 인원, 여행자·숙소 파트너 중 누가 영향을 받았는지는 공개되지 않았습니다.",
    "vector": block("신원확인 위탁 서비스 업체 침해(자사 시스템 영향 없음)", BC_BOOKING, "2026-12-17"),
    "cause": block("위탁사 측 침해 — 침투 수법·발생 시점 미공개", BC_BOOKING, "2026-12-17"),
    "impact": block("신분증 문서 정보·인증 제출 이미지·인증 결과 노출 가능 — 위탁사 이름·영향 인원 미공개", BC_BOOKING, "2026-12-17"),
    "remediation": block("위탁사 조사·조치 및 추가 보안 대책 적용, 이용자 대상 피싱 주의·비밀번호 관리·명세서 확인 권고", BC_BOOKING, "2026-12-17"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-17",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": BC_BOOKING,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-17, Lawrence Abrams)가 입수한 Booking.com 유출 통지 내용을 직접 열람했습니다. Booking.com 공지 원문은 열람하지 못했습니다.",
    "source_note": "통지에 적힌 범위만 근거로 삼았습니다. 위탁사 이름·침해 시점·영향 인원은 보도 시점에도 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": BC_BOOKING,
    "penalties": [],
    "stages": [
        stage("disclosed", "신원확인 위탁사 침해 유출 통지 발송", "2026-12-17",
              "신분증 정보·인증 이미지·인증 결과 노출 가능성 안내, 자사 시스템 무관 명시, 피싱 주의 권고", BC_BOOKING),
    ],
    "sources": [
        src("BleepingComputer — Booking.com warns of third-party breach exposing ID verification data", BC_BOOKING, "2026-12-17", "언론"),
    ],
    "aliases": ["Booking.com", "부킹닷컴", "Booking.com 신분증 유출", "Booking.com 위탁사 침해"],
}

METLIFE = {
    "incident_id": "metlife-group-benefits-2026",
    "org": "메트라이프(MetLife, Inc.)",
    "org_en": "MetLife, Inc.",
    "region": "overseas",
    "country": "US",
    "industry": "보험·금융",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "사건번호는 공개되지 않았습니다. SEC 공시(8-K)를 인용한 BleepingComputer(2026-12-16)·데일리시큐(2026-12-17) 보도로 확인했으며, 8-K 원문과 접수일은 직접 확인하지 못해 공시일을 비워 두었습니다.",
    "vector_type": "system",
    "headline": "미국 단체보험·임직원 복리후생 포털 침해 — 시스템 하루 미만 중단, 피해 규모 미공개",
    "summary": "메트라이프는 2026년 11월 18일 미국 단체보험(Group Benefits) 포털에 영향을 준 보안 사고를 확인했다고 SEC 공시를 통해 밝혔습니다. 회사는 사고 인지 후 일부 시스템을 내려 하루 미만 동안 오프라인이었고 추가 보안 조치를 적용했으며, 현재 포털은 정상 운영 중이고 다른 시스템에는 운영 영향이 없다고 설명했습니다. 고객 의무 이행에는 차질이 없었다고 밝혔지만 노출된 정보의 종류와 피해 인원, 공격자의 접근 경로는 공개하지 않았습니다. 회사는 외부 포렌식 전문가와 함께 영향 범위를 조사하고 있으며, 배후 단체 주장이나 협박·몸값 요구는 보도 시점까지 없었습니다. 같은 기간 미국에서는 프린시펄 파이낸셜, 리버티 뮤추얼 등 다른 보험사도 잇따라 침해 사실을 공개했습니다.",
    "vector": block("미국 단체보험·복리후생 포털 침해(2026-11-18 인지) — 접근 경로 미공개", BC_METLIFE, "2026-12-16"),
    "cause": block("공격자 접근 경로·수법 미공개, 외부 포렌식 조사 중", BC_METLIFE, "2026-12-16"),
    "impact": block("미국 단체보험 포털 정보 노출 — 노출 항목·피해 인원은 미공개", BC_METLIFE, "2026-12-16"),
    "remediation": block("일부 시스템 하루 미만 중단, 추가 보안 조치 적용, 외부 포렌식 전문가와 영향 범위 조사", BC_METLIFE, "2026-12-16"),
    "occurred_date": "2026-11-18",
    "occurred_precision": "day",
    "discovered_date": "2026-11-18",
    "discovered_precision": "day",
    "disclosed_date": None,
    "disclosed_precision": "unknown",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": BC_METLIFE,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-16, Sergiu Gatlan)와 데일리시큐(2026-12-17 23:50)가 전한 SEC 8-K 공시 내용을 열람했습니다. 8-K 원문은 직접 열람하지 못했습니다.",
    "source_note": "보도에 인용된 공시 문구만 근거로 삼았습니다. SEC 공시 접수일은 보도에서 현지 12월 14~15일로 전해졌으나 원문으로 확인하지 못해 공시일을 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": BC_METLIFE,
    "penalties": [],
    "stages": [
        stage("occurred", "미국 단체보험 포털 보안 사고 인지·일부 시스템 중단", "2026-11-18",
              "포털 영향 확인 후 일부 시스템을 내리고 하루 미만 만에 복구, 추가 보안 조치 적용", BC_METLIFE),
        stage("followup", "SEC 공시로 사고 공개", "2026-12-15",
              "외부 포렌식 전문가와 영향 범위 조사 중, 피해 인원·노출 정보 미공개 (공시일은 보도 기준)", DS_INSURERS),
    ],
    "sources": [
        src("BleepingComputer — Insurance giant MetLife discloses breach of groups benefits portals", BC_METLIFE, "2026-12-16", "언론"),
        src("데일리시큐 — 미국 대형 보험사 잇따라 해킹…메트라이프·애신·올스테이트 침해사고 공개", DS_INSURERS, "2026-12-17", "언론"),
    ],
    "aliases": ["메트라이프", "MetLife", "메트라이프 해킹", "MetLife Group Benefits"],
}

ATHENE = {
    "incident_id": "athene-holding-2026",
    "org": "아테네 홀딩(Athene Holding Ltd., 데일리시큐 표기 '애신')",
    "org_en": "Athene Holding Ltd.",
    "region": "overseas",
    "country": "US",
    "industry": "보험·연금(퇴직연금·생명보험)",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "소송 사건번호는 없습니다. Athene Holding 이 2026-12-14 SEC에 제출한 8-K(Item 8.01) 원문을 직접 열람해 확인했습니다.",
    "vector_type": "system",
    "headline": "12월 9일 IT 시스템 비인가 활동 — 상당수 개인정보 접근 가능성, 시스템 일부 오프라인",
    "summary": "아테네 홀딩은 2026년 12월 9일 자사 정보기술 시스템 일부에서 비인가 활동을 탐지했다고 12월 14일 SEC 8-K로 공시했습니다. 회사는 사고 대응 계획을 가동해 예방적으로 일부 시스템을 오프라인으로 전환했고, 그 결과 보험금·연금 지급, 청약 접수·처리, 수수료 지급 등 주요 업무는 대체로 정상 운영되고 있다고 밝혔습니다. 현재까지 회사나 고객 자금의 손실 증거는 발견되지 않았고 비인가 접근은 통제된 것으로 판단하고 있습니다. 다만 조사가 진행 중이며 위협 행위자가 상당한 수의 개인에 대한 개인정보에 무단 접근했을 가능성이 있다고 회사는 예상했습니다. 회사는 외부 사이버보안 전문가를 선임하고 수사기관과 규제기관에 신고했으며, 영향받은 개인과 규제기관에 법령에 따라 통지할 예정입니다. CEO 그랜트 크발하임은 성명에서 에이전트형 AI가 금융권 사이버 위협 환경을 바꾸고 있다고 언급했습니다.",
    "vector": block("정보기술 시스템 일부에 대한 비인가 활동(2026-12-09 탐지) — 침투 경로 미공개", SEC_ATHENE, "2026-12-14"),
    "cause": block("침투 수법·경로는 조사 중으로 미공개 — CEO는 '에이전트형 AI' 위협 환경 변화 언급", SEC_ATHENE, "2026-12-14"),
    "impact": block("상당수 개인의 개인정보 무단 접근 가능성 — 구체 규모·항목은 조사 중", SEC_ATHENE, "2026-12-14"),
    "remediation": block("사고 대응 계획 가동, 일부 시스템 예방적 오프라인, 정보·접근 요청에 대한 강화된 검증, 외부 전문가 선임, 수사·규제기관 신고, 개인·규제기관 통지 예정", SEC_ATHENE, "2026-12-14"),
    "occurred_date": "2026-12-09",
    "occurred_precision": "day",
    "discovered_date": "2026-12-09",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-14",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": SEC_ATHENE,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "Athene Holding Ltd. 8-K(2026-12-14 제출, Item 8.01 Other Events) 원문을 직접 열람했습니다. 데일리시큐(2026-12-17)가 '애신'으로 표기한 보험사가 이 회사이며, 연금·퇴직자산 전문이라는 설명과 12월 9일 탐지·시스템 오프라인·자금 손실 없음 서술이 8-K와 일치합니다.",
    "source_note": "8-K 원문 문구만 근거로 삼았습니다. 피해 규모·개인정보 항목·침투 경로는 공시에 없어 비워 두었습니다.",
    "regulatory_status": "조사",
    "regulatory_status_source_url": SEC_ATHENE,
    "penalties": [],
    "stages": [
        stage("occurred", "IT 시스템 비인가 활동 탐지·일부 시스템 오프라인", "2026-12-09",
              "사고 대응 계획 가동, 예방적 시스템 오프라인, 정보·접근 요청 검증 강화, 자금 손실 증거 없음", SEC_ATHENE),
        stage("disclosed", "SEC 8-K 제출로 사고 공개", "2026-12-14",
              "상당수 개인정보 무단 접근 가능성 예상, 외부 전문가 선임·수사·규제기관 신고, 개인 통지 예정", SEC_ATHENE),
    ],
    "sources": [
        src("SEC EDGAR — Athene Holding Ltd. Form 8-K (2026-12-14, Item 8.01)", SEC_ATHENE, "2026-12-14", "공식"),
        src("데일리시큐 — 미국 대형 보험사 잇따라 해킹…메트라이프·애신·올스테이트 침해사고 공개", DS_INSURERS, "2026-12-17", "언론"),
    ],
    "aliases": ["Athene", "아테네", "애신", "Athene Holding", "아테네 홀딩"],
}

ALLSTATE = {
    "incident_id": "allstate-ai-attack-2026",
    "org": "올스테이트(The Allstate Corporation)",
    "org_en": "The Allstate Corporation",
    "region": "overseas",
    "country": "US",
    "industry": "손해보험·금융",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "소송 사건번호는 없습니다. Allstate 가 2026-12-15 SEC에 제출한 8-K(Item 8.01) 원문을 직접 열람해 확인했습니다.",
    "vector_type": "system",
    "headline": "11월 18일부터 AI 기반 공격 — 애플리케이션 중단으로 상담·설계사 지원·신규 계약 차질",
    "summary": "올스테이트는 2026년 11월 18일부터 기술 환경에서 의심스러운 활동을 여러 차례 확인했고, 이를 인공지능 기반 사이버 공격으로 판단한다고 12월 15일 SEC 8-K로 공시했습니다. 회사는 사고 대응 절차를 가동해 애플리케이션을 오프라인으로 전환하고 일부 시스템 접근을 중단했으며, 그 결과 고객 상담, 설계사 지원, 신규 계약 판매 기능이 일시적으로 차질을 빚었습니다. 회사는 보험금 처리와 긴급출동 서비스를 유지하기 위한 업무 연속성·대체 계획을 가동했고, 서비스 중단으로 영향을 받은 고객이 보장을 잃거나 연체료를 물지 않도록 조치했습니다. 조사가 진행 중이어서 사고의 전체 범위와 영향은 아직 알려지지 않았고, 고객정보 유출 여부도 공개되지 않았습니다. 회사는 수사기관에 신고하고 규제기관 질의에 대응하고 있으며, 필요에 따라 규제기관·영향받은 개인에게 통지할 예정입니다. CEO 톰 윌슨은 최근 수주간 시스템 침투·무력화를 목적으로 설계된 AI 도구의 공격을 거의 끊임없이 받았다고 밝혔습니다.",
    "vector": block("AI 기반 사이버 공격으로 판단되는 기술 환경 내 의심 활동(2026-11-18부터)", SEC_ALLSTATE, "2026-12-15"),
    "cause": block("AI 도구를 이용한 침투·무력화 시도 — 구체 수법·경로는 조사 중", SEC_ALLSTATE, "2026-12-15"),
    "impact": block("애플리케이션 오프라인·시스템 접근 중단으로 고객 상담·설계사 지원·신규 계약 판매 차질. 고객정보 유출 여부 미공개", SEC_ALLSTATE, "2026-12-15"),
    "remediation": block("애플리케이션 오프라인·시스템 접근 중단, 업무 연속성·대체 계획 가동, 연체료 환원·실효 보장 복원, 외부 포렌식 전문가 선임, 수사기관 신고", SEC_ALLSTATE, "2026-12-15"),
    "occurred_date": "2026-11-18",
    "occurred_precision": "day",
    "discovered_date": "2026-11-18",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-15",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": SEC_ALLSTATE,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "The Allstate Corporation 8-K(2026-12-15 제출, Item 8.01 Other Events) 원문을 직접 열람했습니다. BleepingComputer(2026-12-16) 보도와 CEO 성명이 일치합니다.",
    "source_note": "8-K 원문 문구를 근거로 삼았습니다. 고객정보 접근·유출 여부, 공격자 신원은 공시에 없어 비워 두었습니다.",
    "regulatory_status": "조사",
    "regulatory_status_source_url": SEC_ALLSTATE,
    "penalties": [],
    "stages": [
        stage("occurred", "기술 환경 의심 활동 확인·애플리케이션 오프라인", "2026-11-18",
              "AI 기반 공격으로 판단, 사고 대응 절차 가동, 일부 시스템 접근 중단", SEC_ALLSTATE),
        stage("followup", "핵심 업무 대체 계획 가동·고객 보호 조치", "2026-12-01",
              "보험금·긴급출동 업무 유지, 연체료 환원·실효 보장 복원, 고객 상담 서비스 대부분 복구(보도 기준)", BC_ALLSTATE),
        stage("disclosed", "SEC 8-K 제출로 AI 기반 공격 공개", "2026-12-15",
              "조사 진행 중, 전체 범위 미확인, 수사기관 신고·규제기관 대응, 개인 통지 예정", SEC_ALLSTATE),
    ],
    "sources": [
        src("SEC EDGAR — The Allstate Corporation Form 8-K (2026-12-15, Item 8.01)", SEC_ALLSTATE, "2026-12-15", "공식"),
        src("BleepingComputer — Allstate blames service disruptions on AI-driven cyberattacks", BC_ALLSTATE, "2026-12-16", "언론"),
        src("데일리시큐 — 미국 대형 보험사 잇따라 해킹…메트라이프·애신·올스테이트 침해사고 공개", DS_INSURERS, "2026-12-17", "언론"),
    ],
    "aliases": ["올스테이트", "Allstate", "The Allstate Corporation", "올스테이트 AI 공격"],
}

DOJ = {
    "incident_id": "us-doj-artex-nemesiis-2026",
    "org": "미국 법무부(U.S. Department of Justice)",
    "org_en": "U.S. Department of Justice",
    "region": "overseas",
    "country": "US",
    "industry": "정부·공공",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 미국 법무부가 로이터에 한 확인과 Gambit Security·SOCRadar 분석을 전한 BleepingComputer(2026-12-16)·데일리시큐(2026-12-17) 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "NemesIIS(CVE-2026-142748) 악용 AI 공격으로 긴급통신 시스템 침해 — 레거시 시스템 오프라인",
    "summary": "미국 법무부는 긴급 상황에서 직원에게 알림을 보내는 데 쓰던 시스템이 침해를 당해 조사 중이라고 2026년 12월 16일 로이터에 확인했습니다. 공격에는 마이크로소프트가 12월 8일 패치한 클래식 ASP.NET 원격코드실행 취약점 NemesIIS(CVE-2026-142748)가 악용됐고, 보안업체 Gambit Security가 공격자들이 실수로 노출한 AI 기반 모의해킹 프레임워크 ARTEX 로그를 발견하면서 침해가 드러났습니다. 로그에는 정부 직원의 전화번호와 문자 통신이 담긴 것으로 추정되는 데이터베이스에 접근한 정황이 있었고, 포브스가 인용한 관계자는 연방 법집행 인력 정보가 탈취됐다는 증거가 있다고 전했습니다. 법무부는 이미 폐기 절차에 들어간 레거시 시스템이 영향을 받았고 시스템을 오프라인으로 전환했으며 중대한 서비스 중단은 없다고 밝혔습니다. 보안업체 SOCRadar는 같은 취약점이 주로 미국 연방·주·지방 정부 기관 96곳에서 악용된 정황을 확인했다고 밝혔습니다.",
    "vector": block("NemesIIS(CVE-2026-142748) 악용 — AI 기반 모의해킹 프레임워크 ARTEX 사용 정황", BC_DOJ, "2026-12-16"),
    "cause": block("패치되지 않은 IIS/ASP.NET 취약점 악용 추정 — 정확한 침투 시점 미공개", BC_DOJ, "2026-12-16"),
    "impact": block("긴급통신 시스템 침해 — 정부 직원 전화번호·문자 통신 DB 접근 정황, 연방 법집행 인력 정보 탈취 증거 보도. 공식 피해 규모 미공개", BC_DOJ, "2026-12-16"),
    "remediation": block("영향 시스템 오프라인 전환, 조사 진행. 마이크로소프트는 12-08 취약점 패치 배포", BC_DOJ, "2026-12-16"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-16",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": BC_DOJ,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-16, Lawrence Abrams)와 데일리시큐(2026-12-17) 보도를 직접 열람했습니다. 법무부 대변인의 로이터 성명은 보도 인용으로만 확인했고 원문 성명은 열람하지 못했습니다.",
    "source_note": "법무부가 확인한 범위(레거시 시스템 영향·오프라인·중대한 서비스 중단 없음)와 보도가 전한 조사 내용을 구분해 적었습니다. 침해 규모와 시점은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "조사",
    "regulatory_status_source_url": BC_DOJ,
    "penalties": [],
    "stages": [
        stage("detected", "Gambit Security가 노출된 ARTEX 공격 로그로 침해 발견·법무부 통보", "2026-12-11",
              "지난주 후반 법무부에 통보, 영향 시스템 오프라인 전환 (보도 기준 'late last week')", BC_DOJ),
        stage("disclosed", "법무부, 로이터에 침해 사실 확인", "2026-12-16",
              "폐기 절차 중이던 레거시 시스템 영향, 오프라인 전환, 조사 중, 중대한 서비스 중단 없음", BC_DOJ),
    ],
    "sources": [
        src("BleepingComputer — US Justice Department confirms cyberattack amid AI hacking wave", BC_DOJ, "2026-12-16", "언론"),
        src("데일리시큐 — 미국 법무부도 뚫렸다…AI 해킹 도구 '아르텍스'에 긴급통신 시스템 침해", DS_DOJ, "2026-12-17", "언론"),
    ],
    "aliases": ["미국 법무부", "DOJ", "US Department of Justice", "NemesIIS", "ARTEX", "아르텍스"],
}

ABBOTT = {
    "incident_id": "abbott-cancer-diagnostics-2026",
    "org": "애보트 래버러토리스(암 진단 사업부, 구 Exact Sciences)",
    "org_en": "Abbott Laboratories (Cancer Diagnostics, formerly Exact Sciences)",
    "region": "overseas",
    "country": "US",
    "industry": "의료·진단",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "소송 사건번호는 확인되지 않았습니다. 주(州) 법무장관 신고 자료와 애보트 공지를 분석한 Dark Reading(2026-12-17)·SecurityWeek(2026-12-17) 보도로 확인했습니다.",
    "vector_type": "credential",
    "headline": "음성 피싱으로 암 진단 사업부 침해 — 신고 자료 기준 1,445만 8,982명 정보 유출",
    "summary": "애보트의 암 진단 사업부(구 Exact Sciences)는 2026년 6월 19일 무렵 시작된 침해를 7월 8일 탐지했고, 7월 16일 사고를 처음 공개했습니다. 공격자는 6월에 이 사업부 직원 여러 명을 음성 피싱(vishing)으로 속여 내부 시스템에 접근했고, ShinyHunters 협박 조직이 7월 15일 공격을 주장한 뒤 탈취했다고 주장한 데이터를 유포했습니다. 애보트는 12월 11일 영향 분석을 마치고 정보가 유출된 사람들에게 통지를 시작했다고 밝혔습니다. 회사는 전체 피해자 수를 공개하지 않았지만, 미국 주 법무장관 신고 자료를 바탕으로 집계한 규제 데이터에는 1,445만 8,982명으로 기록돼 있습니다(텍사스주 신고 기준 131만 5,174명). 유출 항목은 이름, 주민등록번호(SSN), 생년월일, 연락처, 금융정보, 세금 ID, 건강보험·청구 정보, 진단·치료 등 의료 정보이며, 여권·주민증·운전면허 등 정부 발급 신분증 번호도 신고서에 포함됐습니다. 침해 데이터를 분석한 Have I Been Pwned는 8월 유포분에서 약 1,090만 개의 서로 다른 이메일 주소를 확인했습니다. 애보트는 다른 사업부와 시스템은 영향받지 않았고 파일 암호화 악성코드는 없었다고 밝혔습니다.",
    "vector": block("직원 대상 음성 피싱(vishing)으로 암 진단 사업부 내부 시스템 접근(2026-06)", DR_ABBOTT, "2026-12-17"),
    "cause": block("직원 음성 피싱 — 파일 암호화 악성코드는 없었음", SW_ABBOTT, "2026-12-17"),
    "impact": block("신고 자료 기준 1,445만 8,982명(텍사스 131만 5,174명) — 이름·SSN·생년월일·연락처·금융·세금 ID·건강보험·청구·의료 정보·정부 신분증 번호. 회사는 전체 수치 미공개", DR_ABBOTT, "2026-12-17"),
    "remediation": block("탐지 직후 영향 시스템 격리, 12-11 영향 분석 종료·대상자 통지 시작, 다른 사업부와 시스템 분리", SW_ABBOTT, "2026-12-17"),
    "occurred_date": "2026-06-19",
    "occurred_precision": "day",
    "discovered_date": "2026-07-08",
    "discovered_precision": "day",
    "disclosed_date": "2026-07-16",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": SW_ABBOTT,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "Dark Reading(2026-12-17, Nate Nelson)과 SecurityWeek(2026-12-17, Eduard Kovacs) 보도, FDA 리콜 기록을 열람했습니다. 사고와 별개인 FDA Class 1 리콜(Libre 앱)은 기기 보안 이슈로 이 침해사고와 무관하다고 보도됐습니다.",
    "source_note": "1,445만 8,982명은 회사 발표가 아니라 주 법무장관 신고 데이터를 집계한 규제 추적 사이트 수치이며 SecurityWeek는 독립 검증하지 못했다고 밝혔습니다. 한 사업부, 파일 암호화 악성코드 없음은 회사 입장입니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": DR_ABBOTT,
    "penalties": [],
    "stages": [
        stage("occurred", "음성 피싱으로 암 진단 사업부 내부 시스템 접근", "2026-06-19",
              "직원 여러 명 대상 음성 피싱, 6월 19일 무렵 시스템 접근 시작", SW_ABBOTT),
        stage("detected", "침해 탐지·영향 시스템 격리", "2026-07-08",
              "7월 8일 탐지, 즉시 영향 시스템 격리. 주 법무장관 신고서에는 침해 종료일이 7월 17일로 기록", DR_ABBOTT),
        stage("disclosed", "사고 최초 공개", "2026-07-16",
              "7월 16일 사고 공개, 8월 초 음성 피싱 경로 설명", SW_ABBOTT),
        stage("followup", "영향 분석 종료·대상자 통지 시작", "2026-12-11",
              "12월 11일 분석 종료 발표, 정보 유출 대상자 통지 시작. 주 법무장관 신고 자료 공개", DR_ABBOTT),
    ],
    "sources": [
        src("Dark Reading — Abbott Suffers 14M+ Data Breach & Class 1 Device Recall", DR_ABBOTT, "2026-12-17", "언론"),
        src("SecurityWeek — Abbott Data Breach Reportedly Impacts 14.5 Million People", SW_ABBOTT, "2026-12-17", "언론"),
    ],
    "aliases": ["애보트", "Abbott", "Exact Sciences", "Abbott Cancer Diagnostics", "ShinyHunters"],
}

GLOVO = {
    "incident_id": "polish-dpa-glovo-2026",
    "org": "Restaurant Partner Polska(배달 플랫폼 Glovo 폴란드 운영사)",
    "org_en": "Restaurant Partner Polska Ltd. (Glovo Poland)",
    "region": "overseas",
    "country": "PL",
    "industry": "음식 배달 플랫폼",
    "incident_category": "regulatory",
    "case_number": None,
    "case_number_note": "폴란드 DPA 결정문 번호는 EDPB 게시 요약에서 확인되지 않았습니다. EDPB가 2026-12-17 게시한 폴란드 DPA 결정 요약으로 확인했습니다.",
    "vector_type": "regulatory",
    "headline": "사기 의심 시 신분증 제출 요구 — 적법 근거 없음으로 과징금 140만 4,000유로",
    "summary": "폴란드 개인정보보호청(UODO)은 배달 플랫폼 Glovo 폴란드 운영사 Restaurant Partner Polska에 2026년 2월 19일 과징금 140만 4,000유로와 시정 명령을 부과했습니다. 사건은 UODO가 Glovo 앱 이용자 데이터의 처리 근거·목적·범위를 점검한 조사에서 시작됐습니다. 청은 사기 의심 상황에서 회사가 주문 도난 시도, 위조 지폐 사용, 결제카드 정보와 이용자 정보 불일치, 불법 물질 의심 등의 경우 신분증 사진 제출을 요구한 점을 문제 삼았습니다. 회사는 GDPR 제6조 1항 f호(정당한 이익)를 근거로 들며 문서 요구는 예외적이고 영향평가·이익형량을 거쳤다고 주장했지만, 청은 이를 받아들이지 않고 개인정보 처리에는 제6조 1항의 적법 근거가 필요하다고 지적했습니다. EDPB는 이 결정을 2026년 12월 17일 회원국 소식으로 게시했습니다.",
    "vector": block("사기 의심 시 이용자에게 신분증 스캔·사진 제출 요구", EDPB_GLOVO, "2026-12-17"),
    "cause": block("GDPR 제6조 1항의 적법한 처리 근거 없이 신분증 처리를 요구(정당한 이익 주장 배척)", EDPB_GLOVO, "2026-12-17"),
    "impact": block("Glovo 앱 이용자 개인정보(신분증 이미지 포함) 처리 — 적법 근거 없음", EDPB_GLOVO, "2026-12-17"),
    "remediation": block("과징금 140만 4,000유로 및 시정 명령", EDPB_GLOVO, "2026-12-17"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": None,
    "disclosed_precision": "unknown",
    "decision_date": "2026-02-19",
    "decision_precision": "day",
    "incident_status": "미확인",
    "incident_status_source_url": EDPB_GLOVO,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "EDPB 회원국 소식(2026-12-17 게시)에 실린 폴란드 DPA 결정 요약을 직접 열람했습니다. 결정 원문(폴란드어)은 열람하지 못했습니다.",
    "source_note": "EDPB 요약에 적힌 범위만 근거로 삼았습니다. 위반 기간과 결정문 번호는 요약에 없어 비워 두었습니다.",
    "regulatory_status": "결정",
    "regulatory_status_source_url": EDPB_GLOVO,
    "penalties": [
        {"kind": "과징금", "currency": "EUR", "amount_min": 1404000, "amount_max": 1404000,
         "stage": "결정", "source_url": EDPB_GLOVO, "source_date": "2026-12-17"},
    ],
    "stages": [
        stage("investigated", "UODO, Glovo 앱 이용자 데이터 처리 근거·목적·범위 조사", "2026-01-01",
              "앱 이용자 개인정보의 적법 근거·처리 목적·범위 점검(조사 착수일은 요약에 없어 연도만 표기)", EDPB_GLOVO, "2026년"),
        stage("decision", "과징금 140만 4,000유로·시정 명령", "2026-02-19",
              "사기 의심 시 신분증 제출 요구에 적법 근거 없음, 정당한 이익 항변 배척", EDPB_GLOVO),
        stage("published", "EDPB 회원국 소식으로 결정 공개", "2026-12-17",
              "EDPB가 폴란드 DPA 결정 요약 게시", EDPB_GLOVO),
    ],
    "sources": [
        src("EDPB — Polish DPA fines food delivery platform Glovo EUR 1 404 000", EDPB_GLOVO, "2026-12-17", "공식"),
    ],
    "aliases": ["Glovo", "글로보", "Restaurant Partner Polska", "폴란드 DPA Glovo"],
}

DPD = {
    "incident_id": "polish-dpa-dpd-poland-2026",
    "org": "DPD 폴란드(DPD Poland Ltd.)",
    "org_en": "DPD Poland Ltd.",
    "region": "overseas",
    "country": "PL",
    "industry": "택배·물류",
    "incident_category": "regulatory",
    "case_number": None,
    "case_number_note": "폴란드 DPA 결정문 번호는 EDPB 게시 요약에서 확인되지 않았습니다. EDPB가 2026-12-17 게시한 폴란드 DPA 결정 요약으로 확인했습니다.",
    "vector_type": "regulatory",
    "headline": "위탁 운송사와 처리위탁 계약 누락·자동 권한부여 — 과징금 합계 272만 8,232유로",
    "summary": "폴란드 개인정보보호청(UODO)은 택배사 DPD Poland에 2026년 2월 5일 과징금 합계 272만 8,232유로를 부과했습니다. 사건은 청이 회사 본사에서 직권으로 실시한 택배 서비스 개인정보 처리 점검에서 시작됐습니다. 청은 운송·상하차 과정에서 개인정보를 처리하는 외부 운송사들과 처리위탁 계약을 체결하지 않은 점, 개인정보 보호 지식시험을 통과하면 자동 발급되는 권한이 컨트롤러가 부여한 유효한 권한으로 볼 수 없는 점, 권한 부여에 관한 내부 개인정보 보호 정책을 마련하지 않은 점을 GDPR 위반으로 판단했습니다. 과징금은 제5조 1항 a호·제28조 3항 위반에 148만 8,126유로, 제5조 1항 f호·제5조 2항·제29조·제32조 1항 위반에 124만 106유로로 나뉘어 부과됐습니다. EDPB는 이 결정을 2026년 12월 17일 회원국 소식으로 게시했습니다.",
    "vector": block("외부 운송사와 처리위탁 계약 미체결, 자동 발급 권한, 내부 권한 정책 부재", EDPB_DPD, "2026-12-17"),
    "cause": block("GDPR 제5·28·29·32조 위반 — 위탁 계약·권한 관리·보안 조치 미비", EDPB_DPD, "2026-12-17"),
    "impact": block("택배 서비스 과정에서 처리되는 개인정보의 위탁·권한 관리 부실", EDPB_DPD, "2026-12-17"),
    "remediation": block("과징금 합계 272만 8,232유로(148만 8,126유로 + 124만 106유로)", EDPB_DPD, "2026-12-17"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": None,
    "disclosed_precision": "unknown",
    "decision_date": "2026-02-05",
    "decision_precision": "day",
    "incident_status": "미확인",
    "incident_status_source_url": EDPB_DPD,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "EDPB 회원국 소식(2026-12-17 게시)에 실린 폴란드 DPA 결정 요약을 직접 열람했습니다. 결정 원문(폴란드어)은 열람하지 못했습니다.",
    "source_note": "EDPB 요약에 적힌 위반 사항과 과징금 배분만 근거로 삼았습니다. 조사 착수일·위반 기간은 요약에 없어 비워 두었습니다.",
    "regulatory_status": "결정",
    "regulatory_status_source_url": EDPB_DPD,
    "penalties": [
        {"kind": "과징금", "currency": "EUR", "amount_min": 2728232, "amount_max": 2728232,
         "stage": "결정", "source_url": EDPB_DPD, "source_date": "2026-12-17"},
    ],
    "stages": [
        stage("investigated", "UODO, 본사 직권 점검으로 택배 서비스 개인정보 처리 조사", "2026-01-01",
              "운송·상하차 과정의 위탁 계약·권한 관리 실태 점검(조사 착수일은 요약에 없어 연도만 표기)", EDPB_DPD, "2026년"),
        stage("decision", "과징금 합계 272만 8,232유로 부과", "2026-02-05",
              "위탁 계약 미체결·자동 권한 부여·내부 정책 부재를 GDPR 위반으로 판단", EDPB_DPD),
        stage("published", "EDPB 회원국 소식으로 결정 공개", "2026-12-17",
              "EDPB가 폴란드 DPA 결정 요약 게시", EDPB_DPD),
    ],
    "sources": [
        src("EDPB — Polish DPA fines courier company EUR 2 728 232 for GDPR breach", EDPB_DPD, "2026-12-17", "공식"),
    ],
    "aliases": ["DPD Poland", "DPD 폴란드", "폴란드 DPA DPD", "UODO DPD"],
}

NEW_INCIDENTS = [WOORI, SC_FIRST, REDIS, BOOKING, METLIFE, ATHENE, ALLSTATE, DOJ, ABBOTT, GLOVO, DPD]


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
        "수록 %d건은 2026-12-18까지 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문·정부 공지·기업 공지·보안 블로그·"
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
