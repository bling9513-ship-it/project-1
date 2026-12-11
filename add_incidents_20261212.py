#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-12 보안사고 아카이브 확충.

incident_crawler.py 가 2026-12-12 08:22 실행에서 새로 잡은 공시·보도 중 incidents_data.json 에
없던 사건을 원문(기업 공지 인용 보도·정부 기관 공지·기업 보안 블로그)을 직접 열람해 확인한 사실만 넣는다.

새로 수록한 11건
- BGF리테일(CU): 고객센터 시스템 외부 침해로 문의 고객 정보 497건 유출(회사 공지 인용 보도)
- 글로벌금융판매: 영업지원시스템 '웹곰스' API 취약점·협력업체 계정 무단 접속, 유출 항목 미확정(단독 보도)
- 퀀티파이드이에스지(QESG): 서버 취약점으로 관리자 권한·서버 접속키·DB 비밀번호 탈취, 회원 3개 항목 유출(회사 공지 인용 보도)
- LG전자: 12-08 침해사고 신고, 과기정통부가 LG CNS·LG에너지솔루션과 관련성 파악·민관합동조사단 구성(과기정통부 발표 인용 보도)
- 라이언에어·APEXX: 결제대행 APEXX DB 무단 접근으로 승객 약 50만 명 정보 유출(회사 확인 인용 보도)
- 체코 내무부: 사이버 공격 탐지로 전 정보시스템 예방 차단, 주민·여권·운전면허 민원 중단(정부기관 공지 원문)
- GitHub: 2026년 5월 공급망 공격 후속 조사로 내부 저장소 약 4,300개 유출 확인, 12-10 영향 기업 고객 통지(기업 보안 블로그 원문)
- 미 사이버사령부: 내부 네트워크 2곳 침해 보도(언론 보도, 국방부 미확인)
- 미 국무부 SHIFTS: 해외 인사 급여·수당 지급 시스템 11월 침해로 가동 중단, 대변인 확인(보도)
- 미 CIA: OSINT 분석 시스템 침해, ODNI·NGA도 영향, 기밀망 미포함(보도)
- 미 재무부 FinCEN: 일부 시스템 무단 접근, 예방적 오프라인·FBI·CISA 협조(기관 성명 인용 보도)

기존 항목 보강(후속 단계 추가)
- LG CNS(VDI)·LG에너지솔루션: 12-11 과기정통부 민관합동조사단 구성·중대 사고 판단, 자료 보전 요구

규칙대로 제외한 것
- 김수키의 일본 기관 애니데스크 악용 — 특정 피해 기관이 공개되지 않은 위협 수법 분석(JPCERT/CC)
- 전자금융·온투업체 47건 침해사고·60억 원 무단이체 — 금융위 간담회의 집계·대책 발표로 개별 사건 특정 불가
- 알뜰폰 KISA 모의해킹, 개인정보 유출 신고 1,019건 급증, 상시평가 오발송, 국가안보실 AI 전략,
  영국 국가 사이버 행동계획 — 정책·제도·통계 기사
- 지니언스 EDR 점유율, 공장 폐쇄망 랜섬웨어 동향 — 제품·시장·동향 기사
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "incidents_data.json")

DS_CU = "https://www.dailysecu.com/news/articleView.html?idxno=210190"
DS_GFS = "https://www.dailysecu.com/news/articleView.html?idxno=210192"
DS_QESG = "https://www.dailysecu.com/news/articleView.html?idxno=210193"
BN_LG = "https://www.boannews.com/news/articleView.html?idxno=147941"
BC_RYANAIR = "https://www.bleepingcomputer.com/news/security/ryanair-data-breach-at-payment-provider-impacts-500-000-passengers/"
DIA_CZ = "https://www.dia.gov.cz/cs/aktuality/docasna-nedostupnost-czechpoint-portalu-obcana-pvs-a-edokladu"
BC_CZ = "https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/"
GH_BLOG = "https://blog.github.com/security/update-on-the-may-2026-github-security-incident/"
BC_GH = "https://www.bleepingcomputer.com/news/security/github-says-hackers-breached-4-300-internal-repos-in-may-incident/"
BC_CYBERCOM = "https://www.bleepingcomputer.com/news/security/hackers-reportedly-breach-us-cyber-command-target-pentagon/"
BN_STATE = "https://www.boannews.com/news/articleView.html?idxno=147864"
BC_CIA = "https://www.bleepingcomputer.com/news/security/hackers-reportedly-breached-cia-intelligence-analysis-system/"

TODAY = "2026-12-12"


def blk(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


def src(label, url, date, kind):
    return {"label": label, "url": url, "date": date, "kind": kind}


def stage(key, label, date, detail, url, date_label=None):
    return {"key": key, "label": label, "date": date, "date_label": date_label or date,
            "detail": detail, "source_url": url}


NEW = [
    {
        "incident_id": "bgf-cu-customer-center-2026",
        "org": "BGF리테일(CU 편의점)",
        "org_en": "BGF Retail Co., Ltd. (CU)",
        "region": "domestic",
        "country": "KR",
        "industry": "유통·편의점",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. 회사 공지(안내 및 사과문, 2026-12-11)를 인용한 보도로 확인했습니다.",
        "vector_type": "web",
        "headline": "CU 고객센터 시스템 외부 침해 — 문의 고객 정보 497건 유출, 시스템 가동 중단",
        "summary": (
            "편의점 CU를 운영하는 BGF리테일은 2026년 12월 11일 'CU 고객센터 시스템 개인정보 유출 사실 안내 및 사과문'을 "
            "통해 고객센터 시스템이 외부 해킹 공격을 받아 일부 고객의 개인정보가 유출된 사실을 확인했다고 밝혔습니다. "
            "회사는 12월 10일 오후 6시경 외부 보안 전문기관의 포렌식 분석 과정에서 유출을 확인했고, 개인정보 유출 추정 시점은 "
            "12월 2일로 외부 공격자가 고객센터 시스템에 비정상적으로 접근했다고 설명했습니다. 현재까지 확인된 유출 건수는 "
            "497건으로 성명 330건, 휴대전화번호 44건, 이메일 156건이며 항목 간 중복이 포함돼 있습니다. 성명만 단독으로 "
            "유출된 316건은 추가 식별정보가 없어 개별 통지와 유출 여부 확인이 어렵다고 밝혔습니다. 회사는 이번 사고가 CU "
            "회원정보를 관리하는 시스템과 완전히 분리된 별도 고객센터 시스템에서 발생했고 CU 회원정보는 안전하다고 설명했습니다. "
            "비정상 접근을 인지한 직후 침해 경로를 전면 차단하고 고객센터 시스템 가동을 중단했으며 개인정보보호위원회와 "
            "한국인터넷진흥원(KISA)에 신고하고 정밀 포렌식 분석을 진행 중입니다. 추가 유출 사실이 확인되면 즉시 공지할 "
            "예정이며 전사 보안 점검과 접근통제 강화 등 재발 방지 대책을 마련한다고 밝혔습니다."
        ),
        "vector": blk("외부 공격자의 고객센터 시스템 비정상 접근 — 유출 추정 시점 2026-12-02", DS_CU, "2026-12-11"),
        "cause": blk("침해 경로·악용 취약점은 공개되지 않음. 외부 보안기관 포렌식 분석 진행 중", DS_CU, "2026-12-11"),
        "impact": blk("개인정보 497건 — 성명 330건·휴대전화번호 44건·이메일 156건(항목 간 중복 포함), "
                      "성명만 유출 316건은 개별 통지 불가. CU 회원정보 시스템과는 분리된 고객센터 시스템", DS_CU, "2026-12-11"),
        "remediation": blk("침해 경로 전면 차단·고객센터 시스템 가동 중단, 개인정보위·KISA 신고, 외부 보안기관 정밀 포렌식, "
                           "추가 유출 확인 시 공지, 전사 보안 점검·접근통제 강화", DS_CU, "2026-12-11"),
        "occurred_date": "2026-12-02",
        "occurred_precision": "day",
        "discovered_date": "2026-12-10",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-11",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": DS_CU,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 공지(안내 및 사과문)를 인용한 데일리시큐 보도만 열람했고 회사 공지 원문은 직접 열람하지 못해 "
                         "언론 보도 단계로 구분했습니다. 유출 건수·항목은 회사가 공지한 값입니다.",
        "source_note": "데일리시큐 보도(입력 2026-12-11 17:45, 업데이트 17:46)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": DS_CU,
        "penalties": [],
        "stages": [
            stage("occurred", "고객센터 시스템 비정상 접근·정보 유출 추정", "2026-12-02",
                  "외부 공격자가 고객센터 시스템에 비정상 접근(회사 추정 시점)", DS_CU),
            stage("detected", "포렌식 분석 중 유출 확인", "2026-12-10",
                  "오후 6시경 외부 보안 전문기관 포렌식 분석 과정에서 개인정보 유출 확인", DS_CU),
            stage("disclosed", "공지·시스템 중단·관계기관 신고", "2026-12-11",
                  "안내 및 사과문 게시, 침해 경로 차단·고객센터 시스템 가동 중단, 개인정보위·KISA 신고", DS_CU),
        ],
        "sources": [
            src("데일리시큐 — CU 고객센터 해킹으로 개인정보 497건 유출…BGF리테일, 시스템 가동 중단",
                DS_CU, "2026-12-11", "언론"),
        ],
        "aliases": ["CU", "BGF리테일", "BGF Retail", "CU 고객센터"],
    },
    {
        "incident_id": "global-finance-sales-2026",
        "org": "글로벌금융판매(법인보험대리점)",
        "org_en": "Global Financial Sales (corporate insurance agency)",
        "region": "domestic",
        "country": "KR",
        "industry": "보험·금융판매",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. 회사 유출 안내·사과문을 인용한 데일리시큐 단독 보도로 확인했습니다.",
        "vector_type": "web",
        "headline": "영업지원시스템 API 취약점·협력업체 계정 무단 접속 — 보험계약·설계사 주민번호·계좌정보 유출 정황",
        "summary": (
            "국내 법인보험대리점(GA) 글로벌금융판매가 2026년 12월 11일 개인정보 유출 안내 및 사과문을 통해 내부 "
            "영업지원시스템 '웹곰스'에 외부 비인가자의 불법 접근이 있었다고 밝혔습니다. 접근은 12월 8일 오후 5시 30분경부터 "
            "오후 9시 55분경까지 약 4시간 25분간 이뤄졌고, 회사가 침해 사실을 인지한 시점은 다음 날인 12월 9일 오후 "
            "5시경으로 최초 침입부터 약 23시간 30분이 지난 뒤였습니다. 공격자는 영업지원시스템의 API 취약점을 악용해 "
            "협력업체 계정에 무단 접속한 뒤 일부 고객정보와 사원정보를 조회한 것으로 조사됐습니다. 유출 가능성이 있는 "
            "고객정보는 성명·생년월일·연락처·보험증권번호·계약명이고, 임직원·보험설계사는 성명·주민등록번호·생년월일·"
            "휴대전화번호·이메일·자택주소·은행명·계좌번호·예금주 등이 유출 의심 항목에 포함됐습니다. 여러 보험사 상품을 "
            "취급하는 법인보험대리점 특성상 실제 유출이 확인되면 다수 보험사 고객의 계약정보가 함께 노출될 수 있습니다. "
            "회사는 공격에 이용된 계정과 IP 대역을 차단하고 해당 API 취약점 보안 패치를 완료했으며 개인정보보호위원회·"
            "금융감독원·금융보안원·한국인터넷진흥원에 신고했습니다. 실제 유출 항목과 피해 인원은 아직 확정되지 않았습니다."
        ),
        "vector": blk("영업지원시스템 '웹곰스' API 취약점을 악용한 협력업체 계정 무단 접속 — 2026-12-08 17:30~21:55",
                      DS_GFS, "2026-12-11"),
        "cause": blk("영업지원시스템 API 취약점·협력업체 계정 권한 악용. 조사 대상은 개인정보 접근권한, API 인증·인가 체계, "
                     "비정상 조회 탐지·차단 체계", DS_GFS, "2026-12-11"),
        "impact": blk("유출 의심 — 고객: 성명·생년월일·연락처·보험증권번호·계약명 / 임직원·설계사: 성명·주민등록번호·"
                      "생년월일·휴대전화·이메일·자택주소·은행명·계좌번호·예금주. 실제 유출 항목·피해 인원 미확정", DS_GFS,
                      "2026-12-11"),
        "remediation": blk("공격 이용 계정·IP 대역 차단, API 취약점 보안 패치 완료, 개인정보위·금감원·금융보안원·KISA 신고, "
                           "접근 로그 원본 보전·조사, 임직원·설계사 비밀번호 변경 요청, 고객 대상 사칭 금융사기 주의 안내",
                           DS_GFS, "2026-12-11"),
        "occurred_date": "2026-12-08",
        "occurred_precision": "day",
        "discovered_date": "2026-12-09",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-11",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": DS_GFS,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 유출 안내·사과문을 인용한 데일리시큐 단독 보도만 열람했고 회사 안내문 원문은 직접 열람하지 "
                         "못해 언론 보도 단계로 구분했습니다. 유출 항목은 회사가 '유출 의심'으로 밝힌 범위입니다.",
        "source_note": "데일리시큐 단독 보도(입력 2026-12-11 20:27, 업데이트 20:30)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": DS_GFS,
        "penalties": [],
        "stages": [
            stage("occurred", "영업지원시스템 무단 접근", "2026-12-08",
                  "오후 5시 30분경~9시 55분경 약 4시간 25분간 '웹곰스' 외부 비인가 접근", DS_GFS),
            stage("discovered", "침해 인지·차단·신고", "2026-12-09",
                  "오후 5시경 인지, 이용 계정·IP 차단, API 취약점 패치, 관계기관 신고", DS_GFS),
            stage("disclosed", "유출 안내·사과문 게시", "2026-12-11",
                  "고객·임직원·설계사 대상 유출 의심 항목 안내, 추가 조사 예고", DS_GFS),
        ],
        "sources": [
            src("데일리시큐 — [단독] 글로벌금융판매 해킹…고객 보험계약 정보·설계사 주민번호·계좌정보 유출 정황",
                DS_GFS, "2026-12-11", "언론"),
        ],
        "aliases": ["글로벌금융판매", "웹곰스", "법인보험대리점", "GA"],
    },
    {
        "incident_id": "qesg-2026",
        "org": "퀀티파이드이에스지(㈜큐이에스지)",
        "org_en": "Quantified ESG (QESG)",
        "region": "domestic",
        "country": "KR",
        "industry": "IT서비스·ESG 플랫폼",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. 회사 홈페이지 유출 안내·사과문(2026-12-10)을 인용한 보도로 확인했습니다.",
        "vector_type": "web",
        "headline": "ESG 보고서 작성 플랫폼 서버 취약점 악용 — 관리자 권한·서버 접속키 탈취, 회원정보 유출",
        "summary": (
            "기업 ESG 경영 지원 서비스 'ESG Reporting Tool'을 운영하는 퀀티파이드이에스지가 2026년 12월 10일 공식 "
            "홈페이지에 개인정보 유출 안내 및 사과문을 게시하고 외부 공격으로 회원 개인정보가 유출됐다고 밝혔습니다. "
            "공격자는 12월 7일부터 서비스 서버의 보안 취약점을 악용해 서버 설정정보를 탈취했고, 12월 8일 오전 10시부터 "
            "낮 12시 사이 관리자 권한을 부정하게 확보해 회원 목록을 조회했으며 이 과정에서 개인정보가 유출된 것으로 "
            "회사는 판단했습니다. 유출된 개인정보는 이름·이메일 주소·회원번호 3개 항목이며 비밀번호와 전화번호, 카드번호 등 "
            "결제정보는 포함되지 않았습니다. 전체 피해 회원 수와 악용된 취약점 내용은 공개되지 않았습니다. 회사는 이상 징후를 "
            "7일 밤에 처음 인지했음에도 다음 날 오전 관리자 권한이 확보됐고, 서버 접속 키와 데이터베이스 비밀번호, 외부 연동 "
            "키까지 탈취당했습니다. 회사는 악용된 취약점을 수정하고 공격자가 생성한 계정을 차단했으며 전체 회원 로그인 "
            "세션을 강제 종료하고 탈취된 키와 비밀번호를 모두 교체했습니다. 한국인터넷진흥원과 개인정보보호위원회에 신고하고 "
            "기록을 보존해 조사에 협조 중이며 12월 10일 피해 회원에게 이메일로 개별 통지했습니다."
        ),
        "vector": blk("서비스 서버 보안 취약점 악용 — 2026-12-07 설정정보 탈취, 2026-12-08 오전 10시~12시 관리자 권한 확보",
                      DS_QESG, "2026-12-11"),
        "cause": blk("서비스 서버 보안 취약점. 이상 징후 인지 후 조사·차단 과정에서도 관리자 권한이 확보됨", DS_QESG, "2026-12-11"),
        "impact": blk("회원 이름·이메일 주소·회원번호 3개 항목 유출(피해 회원 수 미공개). 서버 접속 키·DB 비밀번호·"
                      "외부 연동 키 탈취, 관리자 권한 확보. 결제정보·비밀번호 유출 정황 없음. 고객사 자료 접근 여부 미확인",
                      DS_QESG, "2026-12-11"),
        "remediation": blk("취약점 수정, 공격자 생성 계정 차단, 전체 회원 세션 강제 종료, 서버 접속 키·DB 비밀번호·"
                           "외부 연동 키 전면 교체, KISA·개인정보위 신고, 12-10 피해 회원 이메일 개별 통지, "
                           "비밀번호 변경 권고", DS_QESG, "2026-12-11"),
        "occurred_date": "2026-12-07",
        "occurred_precision": "day",
        "discovered_date": "2026-12-07",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-10",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": DS_QESG,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 홈페이지 공지(유출 안내 및 사과문)를 인용한 데일리시큐 보도만 열람했고 공지 원문은 직접 "
                         "열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(입력 2026-12-11 21:22)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": DS_QESG,
        "penalties": [],
        "stages": [
            stage("occurred", "서버 취약점 악용·설정정보 탈취", "2026-12-07",
                  "서비스 서버 보안 취약점을 악용해 서버 설정정보 탈취, 밤에 이상 징후 인지", DS_QESG),
            stage("escalated", "관리자 권한 확보·회원정보 유출", "2026-12-08",
                  "오전 10시~낮 12시 관리자 권한 부정 확보, 회원 목록 조회로 개인정보 유출", DS_QESG),
            stage("disclosed", "공지·키 교체·개별 통지", "2026-12-10",
                  "취약점 수정, 생성 계정 차단, 전 회원 세션 종료, 키·비밀번호 교체, KISA·개인정보위 신고, 이메일 통지",
                  DS_QESG),
        ],
        "sources": [
            src("데일리시큐 — 기업 ESG 보고서 작성 플랫폼 해킹… 퀀티파이드이에스지 개인정보 유출",
                DS_QESG, "2026-12-11", "언론"),
        ],
        "aliases": ["퀀티파이드이에스지", "QESG", "ESG Reporting Tool"],
    },
    {
        "incident_id": "lg-electronics-2026",
        "org": "LG전자",
        "org_en": "LG Electronics Inc.",
        "region": "domestic",
        "country": "KR",
        "industry": "가전·전자 제조",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. 침해사고 신고·민관합동조사단 구성에 관한 과학기술정보통신부 발표를 "
                            "인용한 보도로 확인했습니다.",
        "vector_type": "system",
        "headline": "12-08 침해사고 신고 — 과기정통부, LG CNS·LG에너지솔루션과 관련성 파악하고 민관합동조사단 구성",
        "summary": (
            "과학기술정보통신부는 2026년 12월 11일 LG CNS, LG에너지솔루션, LG전자 등 LG 계열사 침해사고 조사를 위한 "
            "민관합동조사단을 구성했다고 밝혔습니다. LG 계열사는 12월 6일(LG CNS·LG에너지솔루션)에 이어 12월 8일 "
            "LG전자가 침해사고를 신고했습니다. 과기정통부는 세 사고가 관련성이 있는 것으로 파악하고 과기정통부와 "
            "한국인터넷진흥원(KISA)이 LG에 관련 자료 보전을 요구한 뒤 사고 원인과 피해 규모 조사를 진행했습니다. "
            "12월 10일 침해사고 조사 심의위원회를 긴급 개최한 결과 이번 침해사고가 중대한 사고에 해당한다고 판단해 "
            "민관합동조사단(단장: 과기정통부 정보보호네트워크정책관) 구성을 최종 결정했습니다. 조사단은 과기정통부·산업부·"
            "KISA 외에 포렌식·악성코드·클라우드 분야 민간 전문가로 구성됐고, 과기정통부는 조사 결과를 투명하게 공개할 "
            "계획이라고 밝혔습니다. LG전자 측의 침해 경로, 피해 범위, 개인정보·고객정보 유출 여부는 아직 공개되지 않았습니다."
        ),
        "vector": blk("LG전자 침해사고 신고(2026-12-08) — 과기정통부가 LG CNS·LG에너지솔루션 사고와 관련성 있는 것으로 파악",
                      BN_LG, "2026-12-11"),
        "cause": blk("침해 경로·악용 취약점 미공개. 과기정통부·KISA·민간 전문가 합동 조사 진행", BN_LG, "2026-12-11"),
        "impact": blk("과기정통부가 '중대한 사고'로 판단. 피해 범위·개인정보 유출 여부 미공개", BN_LG, "2026-12-11"),
        "remediation": blk("관련 자료 보전 요구, 12-10 침해사고 조사 심의위원회 긴급 개최, 12-11 민관합동조사단 구성"
                           "(과기정통부·산업부·KISA·포렌식·악성코드·클라우드 민간 전문가), 조사 결과 공개 예정",
                           BN_LG, "2026-12-11"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-12-11",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BN_LG,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "과학기술정보통신부 발표를 인용한 보안뉴스 보도만 열람했고 부처 보도자료 원문은 직접 열람하지 "
                         "못해 언론 보도 단계로 구분했습니다. 신고일(12-08)과 중대 사고 판단, 조사단 구성은 부처 발표 내용입니다.",
        "source_note": "보안뉴스 보도(2026-12-11 11:01)를 열람했습니다.",
        "regulatory_status": "조사",
        "regulatory_status_source_url": BN_LG,
        "penalties": [],
        "stages": [
            stage("reported", "침해사고 신고", "2026-12-08",
                  "LG전자가 과기정통부·KISA에 침해사고 신고(LG CNS·LG에너지솔루션은 12-06 신고)", BN_LG),
            stage("reviewed", "침해사고 조사 심의위원회 — 중대 사고 판단", "2026-12-10",
                  "긴급 심의위 개최, 관련 자료 보전 요구, 중대한 사고 해당 판단", BN_LG),
            stage("investigating", "민관합동조사단 구성", "2026-12-11",
                  "과기정통부 정보보호네트워크정책관 단장, 산업부·KISA·민간 전문가 참여, 조사 결과 공개 예정", BN_LG),
        ],
        "sources": [
            src("보안뉴스 — LG CNS·LG엔솔·LG전자 침해조사 민관합동조사단 구성", BN_LG, "2026-12-11", "언론"),
        ],
        "aliases": ["LG전자", "LG Electronics", "민관합동조사단"],
    },
    {
        "incident_id": "ryanair-apexx-2026",
        "org": "라이언에어(Ryanair)·결제대행 APEXX",
        "org_en": "Ryanair DAC / APEXX Global",
        "region": "overseas",
        "country": "IE",
        "industry": "항공·여행",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. 라이언에어가 고객에게 보낸 유출 통지와 회사 확인을 인용한 "
                            "BleepingComputer 보도로 확인했습니다.",
        "vector_type": "db",
        "headline": "결제대행 APEXX DB 무단 접근 — 승객 약 50만 명 이름·연락처·예약번호 유출",
        "summary": (
            "아일랜드 항공사 라이언에어는 2026년 12월 11일 제3자 결제 서비스 제공업체 APEXX의 데이터 유출로 승객 약 50만 명의 "
            "개인정보가 노출됐다고 밝혔습니다. 라이언에어가 고객에게 보낸 유출 통지에 따르면 2026년 12월 3일 무렵 외부 "
            "제3자가 APEXX 데이터베이스에 무단 접근했습니다. 노출된 정보는 승객 이름, 연락처, 항공 예약번호이며 결제정보는 "
            "침해되지 않았다고 회사는 밝혔습니다. 라이언에어는 APEXX를 통한 결제 처리를 중단하고 영향받은 예약의 온라인 "
            "변경 기능을 제한해 무단 변경을 막았습니다. 라이언에어는 이번 사고가 APEXX 시스템에서 발생했고 자사 IT 시스템은 "
            "영향받지 않았다고 확인했습니다. APEXX도 보안 사고를 확인하고 외부 보안 전문가가 사고가 통제됐음을 확인했다고 "
            "밝혔습니다. 라이언에어는 노출된 정보가 항공사 사칭 표적 피싱에 악용될 수 있다고 경고하며 아일랜드 "
            "개인정보보호위원회(DPC)에 사고를 신고했습니다. APEXX가 사고가 완전히 해결됐다고 확인할 때까지 결제 처리를 "
            "재개하지 않을 예정입니다."
        ),
        "vector": blk("제3자 결제대행 APEXX 데이터베이스 무단 접근 — 2026-12-03 무렵", BC_RYANAIR, "2026-12-11"),
        "cause": blk("APEXX 시스템 침해. 침입 경로·악용 취약점은 미공개, APEXX가 방화벽 보강 등 통제 조치 시행", BC_RYANAIR,
                     "2026-12-11"),
        "impact": blk("승객 약 50만 명 — 이름·연락처·항공 예약번호 노출, 결제정보 미침해. 라이언에어 자체 IT 시스템은 미영향",
                      BC_RYANAIR, "2026-12-11"),
        "remediation": blk("APEXX 결제 처리 중단, 영향 예약의 온라인 변경 기능 제한, 고객 통지·사칭 피싱 주의 안내, "
                           "아일랜드 DPC 신고, APEXX 방화벽 보강·사고 해결 확인까지 결제 재개 보류", BC_RYANAIR, "2026-12-11"),
        "occurred_date": "2026-12-03",
        "occurred_precision": "day",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-12-11",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BC_RYANAIR,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "라이언에어가 BleepingComputer에 사고와 피해 규모를 확인했으나 회사 공지 원문·DPC 문서를 직접 "
                         "열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "BleepingComputer 보도(2026-12-11 15:16)를 열람했습니다. 발생일은 '12월 3일 무렵'으로 원문 표기 "
                       "그대로입니다.",
        "regulatory_status": "조사",
        "regulatory_status_source_url": BC_RYANAIR,
        "penalties": [],
        "stages": [
            stage("occurred", "APEXX DB 무단 접근", "2026-12-03",
                  "외부 제3자가 APEXX 데이터베이스에 무단 접근(원문 '12월 3일 무렵')", BC_RYANAIR),
            stage("disclosed", "고객 통지·DPC 신고", "2026-12-11",
                  "약 50만 명 대상 유출 통지, 결제 처리 중단·예약 변경 제한, 아일랜드 DPC 신고", BC_RYANAIR),
        ],
        "sources": [
            src("BleepingComputer — Ryanair data breach at payment provider impacts 500,000 passengers",
                BC_RYANAIR, "2026-12-11", "언론"),
        ],
        "aliases": ["라이언에어", "Ryanair", "APEXX", "APEXX Global"],
    },
    {
        "incident_id": "czechia-interior-2026",
        "org": "체코 내무부(Ministerstvo vnitra)",
        "org_en": "Ministry of the Interior of the Czech Republic",
        "region": "overseas",
        "country": "CZ",
        "industry": "정부·공공",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. 체코 디지털정보청(DIA) 공지와 내무부 발표를 확인했습니다.",
        "vector_type": "system",
        "headline": "사이버 공격 탐지로 내무부 정보시스템 전면 예방 차단 — 주민·여권·운전면허 민원 중단",
        "summary": (
            "체코 디지털정보청(DIA)은 2026년 12월 11일 공지를 통해 포털오브차나(시민포털), 공공행정포털(PVS), 전자신분증 "
            "앱 eDoklady가 내무부가 제공하는 기반 서비스 중단으로 일시 이용할 수 없다고 밝혔습니다. 내무부는 탐지된 "
            "사이버 공격에 대응해 내무부 소관 정보시스템을 예방적으로 전면 차단했다고 설명했습니다. 대상은 주로 행정 "
            "등록(agenda) 시스템이며, 이에 따라 2026년 12월 11일 금요일에는 주민등록, 주민번호(신분증), 여권, 운전면허 "
            "관련 민원 업무를 처리할 수 없습니다. 내무부는 위기대응본부(장관 직속)를 가동해 복구 작업을 조정하고 있다고 "
            "밝혔습니다. 내무장관은 기자회견에서 이번 사고를 '매우 심각하고 강력한' 공격이라고 표현하며 개별 시스템이 아니라 "
            "전체 네트워크를 차단해야 했다고 말했습니다. 차관은 공격자들이 기본 정부 등록부나 행정 등록 시스템을 직접 "
            "겨냥하지는 않았다고 밝혔습니다. 경찰·사이버보안 당국·정보기관이 참여하는 수사가 시작됐고, 장관은 공인터넷에서 "
            "신속히 분리한 것이 데이터 유출을 막았다고 보지만 포렌식 분석은 계속 진행 중입니다. 공격 유형과 주체는 "
            "확인되지 않았습니다."
        ),
        "vector": blk("내무부 정보시스템에 대한 사이버 공격 탐지 후 예방적 전면 차단 — 2026-12-11 서비스 중단", DIA_CZ,
                      "2026-12-11"),
        "cause": blk("공격 유형·침입 경로 미확인. 경찰·사이버보안 당국·정보기관 합동 수사 중, 비정상적으로 많은 조작이 "
                     "있었다는 점만 언급", BC_CZ, "2026-12-11"),
        "impact": blk("시민포털·공공행정포털(PVS)·eDoklady 중단, 주민등록·신분증·여권·운전면허 민원 처리 불가. "
                      "데이터 유출은 아직 확인되지 않음(포렌식 진행 중)", DIA_CZ, "2026-12-11"),
        "remediation": blk("내무부 정보시스템 예방적 전면 차단, 장관 직속 위기대응본부 가동, 경찰·사이버보안 당국·"
                           "정보기관 수사, 시스템 복구 작업", DIA_CZ, "2026-12-11"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-12-11",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": DIA_CZ,
        "incident_status_checked_on": TODAY,
        "evidence_level": "official",
        "evidence_note": "체코 디지털정보청(DIA) 공지 원문(2026-12-11 게시)과 내무부 발표 내용을 직접 열람했습니다. "
                         "공격 유형·주체·유출 여부는 원문에서 확인되지 않아 비워 두었습니다.",
        "source_note": "DIA 공지(dia.gov.cz, 2026-12-11)와 BleepingComputer 보도(2026-12-11 13:20)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": DIA_CZ,
        "penalties": [],
        "stages": [
            stage("disclosed", "공격 탐지·예방 차단·서비스 중단 공지", "2026-12-11",
                  "내무부 정보시스템 예방적 전면 차단, 시민포털·PVS·eDoklady 중단, 위기대응본부 가동·수사 착수", DIA_CZ),
        ],
        "sources": [
            src("체코 디지털정보청(DIA) — Dočasná nedostupnost Portálu občana, PVS a eDokladů", DIA_CZ, "2026-12-11", "공식"),
            src("BleepingComputer — Czech government shuts down IT systems to contain cyberattack", BC_CZ, "2026-12-11",
                "언론"),
        ],
        "aliases": ["체코 내무부", "체코", "Czechia", "Ministerstvo vnitra", "시민포털", "eDoklady"],
    },
    {
        "incident_id": "github-teampcp-2026",
        "org": "GitHub, Inc.",
        "org_en": "GitHub, Inc. (Microsoft)",
        "region": "overseas",
        "country": "US",
        "industry": "개발 플랫폼·클라우드",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. GitHub 보안 블로그의 사고 후속 조사 결과(2026-12-10)로 확인했습니다.",
        "vector_type": "credential",
        "headline": "2026년 5월 공급망 공격 후속 조사 — 내부 저장소 약 4,300개 유출, 12-10 영향 기업 고객 통지",
        "summary": (
            "GitHub는 2026년 12월 10일 보안 블로그에 2026년 5월 데이터 유출 사고의 원인·영향·후속 조치를 정리한 "
            "업데이트를 게시했습니다. 2026년 5월 18일 공격자가 널리 쓰이는 서드파티 VS Code 확장 Nx Console의 악성 "
            "릴리스(nrwl.angular-console v18.95.0)를 통해 GitHub 직원 노트북에서 GitHub CLI OAuth 토큰을 탈취했습니다. "
            "공격자는 이 토큰과 토큰으로 얻은 자격증명을 이용해 GitHub 내부 저장소 약 4,300개를 복사했고(5월 발표 당시 "
            "약 3,800개에서 포렌식 분석으로 상향), 내부 저장소 11곳에서 무단 GitHub Actions 워크플로를 실행해 해당 "
            "워크플로가 접근할 수 있는 시크릿을 추출했습니다. GitHub는 활동이 내부 저장소 유출과 내부 GitHub API·Slack "
            "워크스페이스 시크릿 조회로 제한됐고 고객 엔터프라이즈·조직·저장소 데이터는 영향받지 않았으며, 공격자가 "
            "고객 데이터에 접근했다는 증거도 없다고 밝혔습니다. 다만 내부 저장소 일부에 제한된 고객 제공 정보(운영·행정 "
            "정보, 일부는 이름·업무 연락처 같은 개인정보)가 있었고, 제3자 검토를 마친 뒤 2026년 12월 10일 영향받은 "
            "기업 고객에게 직접 통지했습니다. GitHub는 5월에 노출 가능 자격증명과 GitHub Enterprise Server 업데이트 "
            "서명 키를 폐기·교체했고 2026년 5월 23일 사고가 통제된 것으로 판단했습니다."
        ),
        "vector": blk("악성 Nx Console 확장(v18.95.0)이 직원 GitHub CLI OAuth 토큰 탈취 — 2026-05-18 15:21 UTC",
                      GH_BLOG, "2026-12-10"),
        "cause": blk("Nx 생태계 공급망 공격의 일부인 악성 VS Code 확장 자동 업데이트로 직원 자격증명 탈취, 이후 토큰·"
                     "봇 계정으로 내부 저장소 복제·워크플로 시크릿 추출", GH_BLOG, "2026-12-10"),
        "impact": blk("GitHub 내부 저장소 약 4,300개 복사, 내부 저장소 11곳에서 시크릿 추출. 고객 엔터프라이즈·조직·"
                      "저장소 데이터는 미영향. 내부 저장소 일부에 고객 제공 정보(이름·업무 연락처 등) 포함 — 12-10 영향 "
                      "기업 고객 통지", GH_BLOG, "2026-12-10"),
        "remediation": blk("노출 자격증명 회수·교체, GHES 업데이트 서명 키 교체(5-26 GHES 관리자 GPG 키 교체 안내), "
                           "영향 Slack 앱 제거, 카나리 토큰 탐지, 제3자 데이터 검토·영향 고객 통지, 5-23 통제 확인",
                           GH_BLOG, "2026-12-10"),
        "occurred_date": "2026-05-18",
        "occurred_precision": "day",
        "discovered_date": "2026-05-18",
        "discovered_precision": "day",
        "disclosed_date": "2026-05-20",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "복구 확인",
        "incident_status_source_url": GH_BLOG,
        "incident_status_checked_on": TODAY,
        "evidence_level": "official",
        "evidence_note": "GitHub 보안 블로그의 사고 후속 조사 업데이트 원문(2026-12-10)을 직접 열람해 공식 근거로 "
                         "구분했습니다. 공격자 지목은 회사가 하지 않았고, 외부 보도는 TeamPCP 주장을 전하고 있습니다.",
        "source_note": "GitHub 보안 블로그(2026-12-10)와 BleepingComputer 보도(2026-12-11 05:58)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": GH_BLOG,
        "penalties": [],
        "stages": [
            stage("occurred", "악성 확장으로 토큰 탈취·내부 저장소 복제", "2026-05-18",
                  "15:21 UTC 토큰 탈취, 16:48~17:47 UTC 내부 저장소 대량 다운로드, 19:57~22:55 UTC 추가 시크릿 추출 "
                  "워크플로 실행", GH_BLOG),
            stage("detected", "자동 탐지·사고 대응 착수", "2026-05-18",
                  "16:45 UTC 워크플로 실행 삭제·대량 다운로드 탐지, 17:58 UTC 사고대응팀 인계", GH_BLOG),
            stage("disclosed", "1차 공개·자격증명 교체", "2026-05-20",
                  "GitHub 공개 블로그 게시, 프로덕션 배포 일시 중지 후 고위험 자격증명 교체", GH_BLOG),
            stage("contained", "사고 통제 확인·서명 키 교체", "2026-05-23",
                  "GHES 업데이트 패키지 서명 키 교체 시작, 사고 통제 확인", GH_BLOG),
            stage("notified", "제3자 검토 완료·영향 기업 고객 통지", "2026-12-10",
                  "유출 데이터 검토 완료, 내부 저장소에 포함된 고객 제공 정보 확인, 영향 기업 고객에 직접 통지", GH_BLOG),
        ],
        "sources": [
            src("GitHub Blog — Update on the May 2026 GitHub security incident", GH_BLOG, "2026-12-10", "공식"),
            src("BleepingComputer — GitHub says hackers breached 4,300 internal repos in May incident", BC_GH, "2026-12-11",
                "언론"),
        ],
        "aliases": ["GitHub", "Nx Console", "TeamPCP", "GHES"],
    },
    {
        "incident_id": "uscybercom-2026",
        "org": "미국 사이버사령부(USCYBERCOM)",
        "org_en": "U.S. Cyber Command",
        "region": "overseas",
        "country": "US",
        "industry": "국방·정부",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. NBC 뉴스 취재를 인용한 BleepingComputer 보도 단계이며 미 국방부는 "
                            "침해를 확인하지 않았습니다.",
        "vector_type": "system",
        "headline": "미 사이버사령부 내부 네트워크 2곳 침해 보도 — 국방부는 시스템 업그레이드라며 확인 거부",
        "summary": (
            "2026년 12월 11일 BleepingComputer가 NBC 뉴스 취재를 인용해 알려지지 않은 공격자들이 미군 사이버공간 작전을 "
            "조정하고 국방부 네트워크를 방어하는 미국 사이버사령부(USCYBERCOM)를 최근 침해해 내부 네트워크 2곳에 "
            "접근했다고 보도했습니다. 피해나 업무 중단이 있었는지는 확인되지 않았습니다. 별도로 미 국방부는 펜타곤 "
            "소프트웨어 공급망을 겨냥한 공격에 대응해 소프트웨어 개발 작업을 중단했습니다. 국방부 대변인은 NBC에 "
            "'분류되지 않은(unclassified) 정보 네트워크'를 현대화하는 계획된 업그레이드를 시행 중이며 일부 시스템의 "
            "일시적 중단은 핵심 임무 능력·핵심 운영 플랫폼·기밀 통신망에 영향이 없다고 밝혔습니다. BleepingComputer는 "
            "USCYBERCOM과 국방부에 질의했으나 즉시 답변을 받지 못했습니다. 이 사건은 CIA·재무부 FinCEN·FBI NCIC·"
            "공군 Cloud One 등 미 연방기관 침해 보도가 잇따른 가운데 나왔습니다."
        ),
        "vector": blk("내부 USCYBERCOM 네트워크 2곳 접근(보도 기준). 침입 경로·악용 취약점 미확인", BC_CYBERCOM, "2026-12-11"),
        "cause": blk("공격 주체·침입 경로 미확인. 미 국방부는 침해 여부를 확인하지 않고 계획된 네트워크 업그레이드라고만 설명",
                     BC_CYBERCOM, "2026-12-11"),
        "impact": blk("내부 네트워크 2곳 접근(보도 기준). 피해·업무 중단 여부 미확인. 별건으로 국방부가 펜타곤 소프트웨어 "
                      "공급망 공격에 대응해 소프트웨어 개발 작업 중단", BC_CYBERCOM, "2026-12-11"),
        "remediation": blk("국방부 '분류되지 않은 정보 네트워크' 현대화 업그레이드 시행 중이라고 설명. 침해 대응 내용은 미공개",
                           BC_CYBERCOM, "2026-12-11"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-12-11",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "미확인",
        "incident_status_source_url": BC_CYBERCOM,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "NBC 뉴스가 사안에 정통한 소식통을 인용한 보도를 BleepingComputer가 전한 단계로, 미 국방부·"
                         "USCYBERCOM은 침해를 공식 확인하지 않았습니다. 인용 보도 한 건만 근거입니다.",
        "source_note": "BleepingComputer 보도(2026-12-11 02:04)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BC_CYBERCOM,
        "penalties": [],
        "stages": [
            stage("disclosed", "언론 보도", "2026-12-11",
                  "NBC 뉴스 취재 인용 보도 — 내부 네트워크 2곳 접근, 국방부는 확인 대신 네트워크 업그레이드라고 설명",
                  BC_CYBERCOM),
        ],
        "sources": [
            src("BleepingComputer — Hackers reportedly breach US Cyber Command, target Pentagon", BC_CYBERCOM, "2026-12-11",
                "언론"),
        ],
        "aliases": ["USCYBERCOM", "미 사이버사령부", "국방부", "Pentagon"],
    },
    {
        "incident_id": "state-dept-shifts-2026",
        "org": "미국 국무부 — 해외 인사 급여·수당 시스템 SHIFTS",
        "org_en": "U.S. Department of State (SHIFTS)",
        "region": "overseas",
        "country": "US",
        "industry": "정부·외교",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. NBC 보도 후 국무부 대변인이 더레코드(The Record)에 확인한 내용을 "
                            "인용한 보도로 확인했습니다.",
        "vector_type": "system",
        "headline": "대사관 주거비·교통비·급여 지급 시스템 '시프츠' 11월 침해로 가동 중단 — 국무부 확인",
        "summary": (
            "미국 국무부가 해외 근무 인력에게 주거비·교통비·급여를 지급하는 데 쓰는 시스템 '시프츠(SHIFTS)'가 사이버 공격을 "
            "받아 약 2주 전 가동이 멈췄다고 2026년 12월 11일 보도됐습니다. NBC가 처음 보도했고 국무부 대변인이 보안 매체 "
            "더레코드(The Record)에 공격 사실을 확인했습니다. NBC는 시프츠에 국무부와 관계가 알려지지 않은 개인·단체의 "
            "정보도 들어 있다고 전했습니다. 국무부 대변인은 시프츠에서 이상 활동 정황을 발견하자 민감한 정보 보호에 "
            "나섰고 시프츠는 비밀로 분류된 시스템이 아니라고 밝혔습니다. 국무부는 침해에 쓰인 취약점을 찾아내 패치했고, "
            "시스템을 복구하는 동안 임시 절차로 지급 업무를 이어가고 있습니다. 공격 배후에 대한 질문에는 답하지 않았습니다. "
            "같은 보도에서 미 연방정부의 재무부·국방부·교통부·법무부·농무부 침해와 연방법원 파산 시스템 중단도 함께 "
            "언급됐습니다."
        ),
        "vector": blk("국무부 급여·수당 지급 시스템 SHIFTS 침해 — 2026년 11월, 2주 전 가동 중단(보도 기준)", BN_STATE,
                      "2026-12-11"),
        "cause": blk("악용된 취약점은 국무부가 패치 완료. 침입 경로·공격 주체는 미공개", BN_STATE, "2026-12-11"),
        "impact": blk("해외 근무 인력 주거비·교통비·급여 지급 시스템 중단, 임시 절차로 지급. 민감정보 보호 조치, "
                      "유출 여부는 확인되지 않음", BN_STATE, "2026-12-11"),
        "remediation": blk("이상 활동 탐지 후 민감정보 보호, 취약점 패치, 네트워크 분리·감시 강화, 시스템 복구 중 임시 "
                           "지급 절차 운영", BN_STATE, "2026-12-11"),
        "occurred_date": "2026-11",
        "occurred_precision": "month",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-12-11",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BN_STATE,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "국무부 대변인이 더레코드에 확인한 내용을 인용한 보안뉴스 보도만 열람했고 국무부·더레코드 원문은 "
                         "직접 열람하지 못해 언론 보도 단계로 구분했습니다. 발생 시점은 보도의 '11월 침해' 표기를 따랐습니다.",
        "source_note": "보안뉴스 보도(2026-12-11 11:13, 연합 인용)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BN_STATE,
        "penalties": [],
        "stages": [
            stage("occurred", "SHIFTS 침해", "2026-11",
                  "11월 침해로 급여·수당 지급 시스템 가동 중단(보도 기준, 정확한 일자 미공개)", BN_STATE, "2026년 11월"),
            stage("disclosed", "국무부 확인·취약점 패치", "2026-12-11",
                  "NBC 최초 보도, 국무부 대변인 더레코드에 확인, 취약점 패치·임시 지급 절차 운영", BN_STATE),
        ],
        "sources": [
            src("보안뉴스 — 대사관 주거비·급여 보내던 시스템 멈춰... 미국 국무부, 사이버 침해 인정", BN_STATE, "2026-12-11",
                "언론"),
        ],
        "aliases": ["국무부", "State Department", "SHIFTS", "시프츠"],
    },
    {
        "incident_id": "cia-osint-2026",
        "org": "미국 중앙정보국(CIA) — OSINT 분석 시스템",
        "org_en": "U.S. Central Intelligence Agency (CIA)",
        "region": "overseas",
        "country": "US",
        "industry": "정보·국방",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. 뉴욕타임스 최초 보도와 사안에 정통한 소식통 인용 보도로 확인했습니다.",
        "vector_type": "system",
        "headline": "CIA 오픈소스 정보(OSINT) 분석 시스템 침해 — ODNI·NGA도 영향, 기밀망은 미포함",
        "summary": (
            "2026년 11월 25일 BleepingComputer는 사안에 정통한 소식통을 인용해 알려지지 않은 공격자들이 미국 중앙정보국"
            "(CIA)의 오픈소스 정보(OSINT) 분석 시스템을 침해했다고 보도했습니다. 뉴욕타임스가 처음 보도했으며, 공격에는 "
            "AI 기반 침투 테스트 프레임워크 ARTEX가 사용됐고 국가정보국장실(ODNI)과 국가지리정보국(NGA)도 영향을 "
            "받았습니다. 소식통은 기밀 네트워크나 기밀 정보는 침해되지 않았고 다른 시스템도 현재 위험하지 않다고 밝혔습니다. "
            "CIA와 ODNI는 세부 질의에 답하지 않았습니다. 같은 시각 재무부 금융범죄단속네트워크(FinCEN)도 별도 침해를 "
            "공개했고, 일주일 전에는 국가안보국(NSA) 분류 네트워크가 며칠간 중단됐으나 NSA는 정기 유지보수라고 설명했습니다. "
            "보도는 이 사건들을 미 연방기관에 대한 연쇄 공격 흐름으로 다뤘습니다."
        ),
        "vector": blk("CIA OSINT 분석 시스템 침해 — AI 기반 침투 테스트 프레임워크 ARTEX 사용(소식통 인용)", BC_CIA, "2026-11-25"),
        "cause": blk("AI 기반 프레임워크 ARTEX를 이용한 공격이라는 소식통 설명 외 침입 경로·취약점은 미확인. 공격 주체 미확인",
                     BC_CIA, "2026-11-25"),
        "impact": blk("CIA OSINT 분석 시스템, ODNI·NGA 영향. 기밀 네트워크·기밀 정보는 미포함이라고 소식통은 밝힘. "
                      "피해 범위는 미공개", BC_CIA, "2026-11-25"),
        "remediation": blk("CIA·ODNI는 세부 내용 미공개. 연방기관 차원의 조사·대응 진행", BC_CIA, "2026-11-25"),
        "occurred_date": "2026-11",
        "occurred_precision": "month",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-11-25",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "미확인",
        "incident_status_source_url": BC_CIA,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "뉴욕타임스 최초 보도와 소식통 인용 보도를 BleepingComputer가 전한 단계로, CIA·ODNI의 공식 확인이 "
                         "없습니다. 기밀 정보 미포함도 소식통 발언입니다.",
        "source_note": "BleepingComputer 보도(2026-11-25 02:45)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BC_CIA,
        "penalties": [],
        "stages": [
            stage("disclosed", "NYT 최초 보도·소식통 확인", "2026-11-25",
                  "CIA OSINT 분석 시스템 침해, ODNI·NGA 영향, 기밀망 미포함이라고 소식통 전언", BC_CIA),
        ],
        "sources": [
            src("BleepingComputer — Hackers reportedly breached CIA intelligence analysis system", BC_CIA, "2026-11-25",
                "언론"),
        ],
        "aliases": ["CIA", "중앙정보국", "ODNI", "NGA", "ARTEX"],
    },
    {
        "incident_id": "fincen-2026",
        "org": "미국 재무부 금융범죄단속네트워크(FinCEN)",
        "org_en": "Financial Crimes Enforcement Network (FinCEN), U.S. Treasury",
        "region": "overseas",
        "country": "US",
        "industry": "정부·금융감독",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. FinCEN 관계자가 BleepingComputer에 전한 성명으로 확인했습니다.",
        "vector_type": "system",
        "headline": "FinCEN 일부 시스템 무단 접근 — 예방적 오프라인·FBI·CISA 협조, 혜택소유 DB 침해 증거 없음",
        "summary": (
            "미국 재무부 금융범죄단속네트워크(FinCEN)는 2026년 11월 25일 일부 시스템에 대한 무단 접근이 포함된 사이버보안 "
            "사고를 조사 중이라고 밝혔습니다. FinCEN은 공격을 탐지한 뒤 예방 조치로 일부 시스템을 오프라인으로 전환했고, "
            "일부 서비스가 중단될 수 있어 은행에 금융기관 핫라인으로 보고하도록 안내했습니다. FinCEN 관계자는 "
            "BleepingComputer에 재무부가 연방수사국(FBI), 사이버보안·인프라보안국(CISA), 제3자 포렌식 전문가와 협력해 "
            "사고 범위와 영향을 확인 중이며, 보고서 제출이 어려운 제출자를 위해 예외적 구제(exceptive relief)를 제공했다고 "
            "밝혔습니다. 포렌식 분석이 진행 중인 가운데 혜택소유(beneficial ownership) 데이터베이스나 은행비밀법(BSA) "
            "관련 침해 증거는 발견되지 않았다고 BleepingComputer는 전했습니다. FinCEN은 재무부의 금융정보분석기구(FIU)로 "
            "금융 정보를 국내외 수사기관과 공유합니다."
        ),
        "vector": blk("FinCEN 일부 시스템 무단 접근 — 탐지 후 예방적 오프라인 전환(2026-11-25 공개)", BC_CIA, "2026-11-25"),
        "cause": blk("침입 경로·악용 취약점 미공개. FBI·CISA·제3자 포렌식 전문가와 원인·범위 조사 중", BC_CIA, "2026-11-25"),
        "impact": blk("일부 FinCEN 시스템 오프라인, 서비스 일부 중단. 혜택소유 DB·은행비밀법 침해 증거는 발견되지 않음. "
                      "유출 규모 미공개", BC_CIA, "2026-11-25"),
        "remediation": blk("일부 시스템 예방적 오프라인 전환, FBI·CISA·포렌식 전문가 협력, 제출자 예외적 구제 제공, "
                           "금융기관 핫라인 보고 안내", BC_CIA, "2026-11-25"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-11-25",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BC_CIA,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "FinCEN 관계자가 BleepingComputer에 전한 성명을 인용한 보도만 열람했고 기관 성명 원문은 직접 "
                         "열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "BleepingComputer 보도(2026-11-25 02:45, 12:09 EST 업데이트)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BC_CIA,
        "penalties": [],
        "stages": [
            stage("disclosed", "침해 공개·시스템 오프라인", "2026-11-25",
                  "일부 시스템 무단 접근 조사, 예방적 오프라인, FBI·CISA·포렌식 협력, 제출자 예외적 구제", BC_CIA),
        ],
        "sources": [
            src("BleepingComputer — Hackers reportedly breached CIA intelligence analysis system (FinCEN 성명 포함)",
                BC_CIA, "2026-11-25", "언론"),
        ],
        "aliases": ["FinCEN", "금융범죄단속네트워크", "재무부", "Treasury"],
    },
]


def enrich_lg(incidents):
    """LG CNS·LG에너지솔루션: 12-11 민관합동조사단 구성·중대 사고 판단 단계를 덧붙인다."""
    done = []
    for inc in incidents:
        if inc["incident_id"] not in ("lg-cns-vdi-2026", "lg-energy-solution-2026"):
            continue
        if any(s.get("key") == "joint-investigation" for s in inc.get("stages", [])):
            continue
        inc.setdefault("stages", []).append(stage(
            "joint-investigation", "민관합동조사단 구성·중대 사고 판단", "2026-12-11",
            "과기정통부, LG CNS·LG에너지솔루션·LG전자 침해사고 관련성 파악 — 12-10 심의위에서 중대 사고로 판단, "
            "자료 보전 요구 후 민관합동조사단 구성", BN_LG))
        inc.setdefault("sources", []).append(src(
            "보안뉴스 — LG CNS·LG엔솔·LG전자 침해조사 민관합동조사단 구성", BN_LG, "2026-12-11", "언론"))
        inc["incident_status_checked_on"] = TODAY
        inc["source_note"] = (inc.get("source_note") or "").rstrip() + \
            " 2026-12-12에는 과기정통부 민관합동조사단 구성 보도(2026-12-11)를 추가로 열람했습니다."
        done.append(inc["incident_id"])
    return done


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

    updated = enrich_lg(incidents)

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
        "수록 %d건은 2026-12-12까지 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문·정부 공지·기업 공지·보안 블로그·"
        "거래소 공시·의회 서한)과 교차 확인한 언론 보도를 직접 열람해 확인했습니다. 원문에서 확인되지 않은 날짜·금액은 "
        "비워 두고 '미확인'으로 표시하며, 공식 확인 전인 보도 단계 사건은 근거 수준 '언론 보도 · 공식 확인 전'으로 "
        "구분합니다. 규제·이전 위반 사례 %d건은 유출·침해 없이 법령상 의무 위반으로 처분된 건으로, 침해사고 집계와 나누어 "
        "표시합니다. 2026년에 조사가 시작돼 아직 처분 전인 사건은 규제 상태 '조사' 또는 '미확인'으로 두고 처분 금액을 "
        "비웠습니다." % (total, reg))

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("추가 %d건 · 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (added, total, breach, reg, dom, ovs))
    print("기존 항목 보강(LG CNS·LG에너지솔루션):", updated)


if __name__ == "__main__":
    main()
