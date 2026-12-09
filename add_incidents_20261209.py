#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-09 보안사고 아카이브 확충.

incident_crawler.py 가 2026-12-09 08:57 실행에서 새로 잡은 보도·공시 중 incidents_data.json 에
없던 사건을 원문(데일리시큐·보안뉴스·BleepingComputer·The Hacker News·SEC 8-K·회사 공지·상태 페이지)을
직접 열람해 확인한 사실만 넣는다.

공식 원문을 직접 열람한 4건(근거 수준 official):
- 호주우편(Australia Post): 회사 뉴스룸 성명서(2026-12-08) 원문 열람
- International Bancshares Corporation: SEC EDGAR 8-K Item 1.05(2026-12-02 사건 보고, 12-08 서명) 원문 열람
- Nestlé: 회사 공식 성명서(2026-12-07) 원문 열람 — 회사는 '조사 중'만 확인, 유출 주장은 미확인
- Fortra: 회사 상태 페이지 사고 기록(2026-11-30~12-08) 원문 열람

회사 공지를 인용한 보도만 열람한 3건(근거 수준 press_unconfirmed):
- NHN페이코(대표 공식 사과문을 인용한 데일리시큐·보안뉴스 보도 2건)
- 파르나스호텔앤리조트(공식 홈페이지 공지 내용을 인용한 데일리시큐 보도)
- Latitude.sh(회사 상태 페이지 업데이트를 인용한 The Hacker News 보도)

이미 수록된 사건의 후속·교차 보도라 새 항목을 만들지 않은 것:
NHN클라우드(12-07, 모회사 인프라 침해 — 페이코는 별도 서비스 사고로 분리 수록)·LG에너지솔루션·
LG CNS·한국산업은행·부산시설공단·레고랜드 코리아·LF몰·페이소프트·울워스(AU)·도어대시·HashiCorp·
AGCO·109시네마즈·Monash IVF.

규칙대로 제외한 것:
- 파페치 정보 탈취 '주장', 코스닥 이차전지 부품기사 해킹 '주장' — 공격자 주장만 있고 회사·기관 확인 없음
- Apereo CAS 침해(CrowdStrike 보고서, 피해 3개사 사명 비공개) — 12-08에 이어 계속 제외
- 과기정통부 조사단 구성·금감원 점검·KISA 원장 해임처분 집행정지·FBI AI 해킹 경보·랜섬웨어 통계
  같은 정책·기관 동향, 취약점·위협 경보 기사
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "incidents_data.json")

PAYCO_DS = "https://www.dailysecu.com/news/articleView.html?idxno=210077"
PAYCO_BN = "https://www.boannews.com/news/articleView.html?idxno=147856"
PARNAS_DS = "https://www.dailysecu.com/news/articleView.html?idxno=210059"
AUSPOST_NEWS = "https://newsroom.auspost.com.au/australia-post-statement-regarding-cyber-security-incident"
AUSPOST_BC = "https://www.bleepingcomputer.com/news/security/australia-post-discloses-data-breach-affecting-5-million-customers/"
IBOC_8K = "https://www.sec.gov/Archives/edgar/data/0000315709/000110465926135614/iboc-20261202x8k.htm"
NESTLE_STATEMENT = "https://www.nestle.com/ask-nestle/our-company/answers/cyber-security-incident"
NESTLE_BC = "https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/"
FORTRA_STATUS = "https://status.fortra.com/incidents/563daeea-043f-4ecb-9a16-f1dd19c77974"
FORTRA_BC = "https://www.bleepingcomputer.com/news/security/fortra-revokes-all-cobalt-strike-license-keys-after-cyberattack/"
LATITUDE_THN = "https://thehackernews.com/2026/12/cloud-infra-provider-latitude-shuts.html"

TODAY = "2026-12-09"


def block(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


NEW = [
    {
        "incident_id": "nhn-payco-2026",
        "org": "NHN페이코(주)",
        "org_en": "NHN PAYCO Corp.",
        "region": "domestic",
        "country": "KR",
        "industry": "간편결제·핀테크",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 대표 공식 사과문과 사고 경위를 인용한 데일리시큐·보안뉴스 보도로 확인했습니다.",
        "vector_type": "system",
        "headline": "클라우드 인프라 관리자 권한 탈취·악성코드 설치로 개인·가맹점 회원 약 606만명 정보 유출",
        "summary": "NHN페이코가 2026년 12월 8일 외부 공격으로 개인회원 약 570만명과 가맹점회원 약 36만명의 개인정보가 유출됐다고 발표했습니다. 최초 공격은 11월 29일 오전 5시 25분경 시작됐고, 공격자는 회사가 이용하는 인프라 서비스의 소프트웨어 취약점을 악용해 관리자 권한을 탈취한 뒤 서버 관리 영역에 악성 프로그램을 설치했습니다. 이후 12월 5일 오후 2시부터 6시 사이 서버에 저장된 개인정보가 외부로 유출됐으며, 회사가 사고를 인지한 것은 12월 6일 오후 4시경입니다. 암호화된 채 유출된 항목은 이름·주소·휴대전화번호·계좌번호이고 일부 회원은 주민등록번호와 신분증 사본 이미지도 포함됐으며, 평문으로 유출된 항목은 연계정보(CI)·생년월일·성별·국적, 일부 회원은 직장 정보·자금 출처·거래 목적입니다. 로그인 정보와 결제 비밀번호, 카드번호, 암호화 키는 유출되지 않았다고 회사는 밝혔습니다. 회사는 관계기관 신고와 함께 피해 고객에게 유출 항목과 대응 방법을 순차 안내하고 있습니다.",
        "vector": block("인프라 서비스 소프트웨어 취약점 악용 → 관리자 권한 탈취 → 서버 관리 영역 악성 프로그램 설치", PAYCO_DS, "2026-12-08"),
        "cause": block("이용 중인 클라우드 인프라의 소프트웨어 취약점. 최초 공격(11-29 05:25)부터 인지(12-06 16:00)까지 약 7일 소요", PAYCO_DS, "2026-12-08"),
        "impact": block("개인회원 약 570만명 + 가맹점회원 약 36만명(단순 합산 약 606만명, 중복 인원 미확인) — 이름·주소·휴대전화번호·계좌번호(암호화), CI·생년월일·성별·국적(평문), 일부 주민등록번호·신분증 사본·직장정보. 로그인 정보·결제 비밀번호·카드번호·암호화 키 미유출", PAYCO_BN, "2026-12-08"),
        "remediation": block("침해 경로 차단·공격 서버 격리·악용 권한 삭제, 접속 인증과 이상거래 감시(FDS) 강화, 금융위·금감원 보고 및 개인정보위 신고, 피해 고객 문자 안내·전담 상담센터·유출 조회 서비스 운영", PAYCO_DS, "2026-12-08"),
        "occurred_date": "2026-11-29",
        "occurred_precision": "day",
        "discovered_date": "2026-12-06",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-08",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": PAYCO_DS,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 대표 명의 공식 사과문과 사고 경위를 인용한 보도 두 건을 열람했습니다. 회사 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐(2026-12-08 17:17)·보안뉴스(2026-12-08 16:06) 보도를 열람했습니다.",
        "regulatory_status": "조사",
        "regulatory_status_source_url": PAYCO_DS,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "최초 공격 시작", "date": "2026-11-29", "date_label": "2026-11-29",
             "detail": "오전 5시 25분경 인프라 서비스 취약점 악용, 관리자 권한 탈취·악성 프로그램 설치", "source_url": PAYCO_DS},
            {"key": "occurred", "label": "개인정보 외부 유출", "date": "2026-12-05", "date_label": "2026-12-05",
             "detail": "오후 2시~6시 사이 서버 저장 개인정보 외부 유출", "source_url": PAYCO_DS},
            {"key": "detected", "label": "사고 인지", "date": "2026-12-06", "date_label": "2026-12-06",
             "detail": "오후 4시경 비인가 접근을 통한 악성코드 설치·개인정보 유출 확인", "source_url": PAYCO_BN},
            {"key": "disclosed", "label": "공식 발표·사과문", "date": "2026-12-08", "date_label": "2026-12-08",
             "detail": "대표 명의 사과문 게재, 관계기관 보고·신고, 피해 고객 문자 안내 시작", "source_url": PAYCO_DS},
        ],
        "sources": [
            {"label": "데일리시큐 — NHN클라우드 해킹 여파 확산…페이코 개인·가맹점회원 약 606만명 개인정보 유출",
             "url": PAYCO_DS, "date": "2026-12-08", "kind": "언론"},
            {"label": "보안뉴스 — NHN클라우드 데이터센터 해킹에 NHN페이코도 570만명 대규모 유출사고",
             "url": PAYCO_BN, "date": "2026-12-08", "kind": "언론"},
        ],
        "aliases": ["페이코", "NHN PAYCO", "NHN페이코"],
    },
    {
        "incident_id": "parnas-hotel-2026",
        "org": "파르나스호텔앤리조트",
        "org_en": "Parnas Hotel & Resort",
        "region": "domestic",
        "country": "KR",
        "industry": "호텔·숙박·외식",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 공식 홈페이지 공지 내용을 인용한 데일리시큐 보도로 확인했습니다.",
        "vector_type": "web",
        "headline": "식음 예약 시스템 비인가 접근 — 예약·인룸다이닝 정보 유출, 9월 멤버십 침해 후 약 70일 만에 재발",
        "summary": "파르나스호텔앤리조트가 2026년 12월 7일 공식 홈페이지에 식음 예약 고객 개인정보 유출 안내와 사과문을 게시했습니다. 회사는 12월 4일 외부의 비인가 접근으로 식음 예약 시스템에 저장된 일부 고객 예약정보가 조회된 정황을 확인하고 접근 경로를 차단했으며, 관계기관·외부 보안 전문기관과 침해 경위와 피해 범위를 조사하고 있습니다. 유출 항목은 고객별로 다르며 이름·전화번호·이메일·성별·식음료 업장 예약정보·객실 내 식사(인룸다이닝) 이용정보입니다. 회사는 외부 개발사가 만든 관리자 계정 중 일부가 인수인계 과정에서 누락돼 회사가 존재를 알지 못한 상태에서 탈취된 것으로 보고 있습니다. 앞서 9월 24~25일 통합 멤버십 '파르나스 리워즈'에서도 회원 개인정보 8개 항목이 유출돼 9월 29일 개인정보위·KISA에 신고한 바 있어, 두 달여 만의 재발입니다. 전체 피해 고객 수와 최초 침입 시점은 공개되지 않았습니다.",
        "vector": block("식음 예약 시스템 외부 비인가 접근 — 인수인계에서 누락된 외부 개발사 관리자 계정 탈취 추정", PARNAS_DS, "2026-12-08"),
        "cause": block("외부 개발사가 만든 관리자 계정이 인수인계 과정에서 누락돼 존재를 파악하지 못한 상태에서 탈취된 것으로 회사가 추정. 9월 멤버십 사고와 직접 연관성은 미확인", PARNAS_DS, "2026-12-08"),
        "impact": block("이름·전화번호·이메일·성별·식음료 업장 예약정보·인룸다이닝 이용정보(고객별 상이). 전체 피해 고객 수·최초 침입 시점은 미공개", PARNAS_DS, "2026-12-08"),
        "remediation": block("비정상 접근 계정 권한 회수·사용 중지, 시스템 인증체계 고도화, 접근통제 강화, 기존 인증정보 전면 폐기·재발급, 악용된 취약 경로 제거, 관계기관·외부 전문기관 조사, 피해 고객 개별 통지", PARNAS_DS, "2026-12-08"),
        "occurred_date": "2026-12-04",
        "occurred_precision": "day",
        "discovered_date": "2026-12-04",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-07",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": PARNAS_DS,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 공식 홈페이지 공지 내용을 인용한 보도만 열람해 언론 보도 단계로 구분했습니다. 회사 공지 원문은 직접 열람하지 못했습니다.",
        "source_note": "데일리시큐 보도(2026-12-08 09:32, 11:28 업데이트)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": PARNAS_DS,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "식음 예약 시스템 비인가 접근 확인", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "외부 비인가 접근으로 예약정보 조회 정황 확인, 접근 경로 차단", "source_url": PARNAS_DS},
            {"key": "disclosed", "label": "공식 공지·사과문", "date": "2026-12-07", "date_label": "2026-12-07",
             "detail": "홈페이지에 개인정보 유출 안내 및 사과문 게시, 피해 고객 개별 통지 시작", "source_url": PARNAS_DS},
        ],
        "sources": [
            {"label": "데일리시큐 — 파르나스호텔, 9월 이어 또 개인정보 유출…“인수인계 때 누락된 관리자 계정 탈취 추정”",
             "url": PARNAS_DS, "date": "2026-12-08", "kind": "언론"},
        ],
        "aliases": ["파르나스호텔", "파르나스 리워즈", "Parnas Hotel", "그랜드 인터컨티넨탈 파르나스"],
    },
    {
        "incident_id": "australia-post-2026",
        "org": "호주우편공사",
        "org_en": "Australia Post",
        "region": "overseas",
        "country": "AU",
        "industry": "우편·물류",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 뉴스룸 성명서(2026-12-08) 원문으로 확인했습니다.",
        "vector_type": "system",
        "headline": "고객 약 500만명·현직·전직 임직원 33만5천명 정보 유출 — 은행·신분증 정보는 미포함",
        "summary": "호주우편공사(Australia Post)가 2026년 12월 8일 고객 약 500만명과 현직·전직 임직원 33만5천명의 정보가 무단 접근된 침해사고를 공개했습니다. 고객 정보는 이름·주소·이메일로 한정됐고, 임직원 정보는 이름·이메일·전화번호·주소·생년월일과 일부 급여 정보·연금기금 명칭이 포함될 수 있습니다. 회사는 은행·신용카드 정보와 세금번호(TFN)·여권·운전면허증 같은 신분증 문서는 포함되지 않았으며 사업·서비스 운영에도 영향이 없다고 밝혔습니다. 사고는 금요일(12월 4일) 탐지됐고 회사는 사고를 봉쇄한 상태라고 설명했습니다. 회사는 호주 정보위원회(OAIC)에 통보하고 영향받은 개인에게 안내를 시작했으며, 이미 일부 정보를 아는 사기범의 피싱에 주의할 것을 당부했습니다.",
        "vector": block("고객·임직원 데이터 무단 접근 — 침해 경로는 회사가 공개하지 않고 조사 중", AUSPOST_NEWS, "2026-12-08"),
        "cause": block("무단 접근 사실만 확인, 구체적 침해 경로·원인은 조사 중으로 미공개", AUSPOST_NEWS, "2026-12-08"),
        "impact": block("고객 약 500만명(이름·주소·이메일) + 현직·전직 임직원 33만5천명(이름·이메일·전화번호·주소·생년월일, 일부 급여정보·연금기금 명칭). 은행·카드·TFN·여권·운전면허 등 신분증 미포함", AUSPOST_NEWS, "2026-12-08"),
        "remediation": block("사고 봉쇄, 호주 정보위원회(OAIC) 통보, 영향 개인 안내, 피싱 주의 당부, 강력한 고유 비밀번호·다중인증 권고", AUSPOST_NEWS, "2026-12-08"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-12-04",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-08",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": AUSPOST_NEWS,
        "incident_status_checked_on": TODAY,
        "evidence_level": "official",
        "evidence_note": "회사 뉴스룸 성명서 원문(2026-12-08)을 직접 열람해 공식 근거로 분류했습니다.",
        "source_note": "호주우편 뉴스룸 성명서와 BleepingComputer 보도를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": AUSPOST_NEWS,
        "penalties": [],
        "stages": [
            {"key": "detected", "label": "침해사고 탐지", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "금요일 침해사고 탐지, 사고 봉쇄", "source_url": AUSPOST_NEWS},
            {"key": "disclosed", "label": "공식 성명·개인 통지 시작", "date": "2026-12-08", "date_label": "2026-12-08",
             "detail": "고객·임직원 대상 성명서 발표, OAIC 통보, 영향 개인 안내 시작", "source_url": AUSPOST_NEWS},
        ],
        "sources": [
            {"label": "Australia Post Newsroom — Australia Post statement regarding cyber security incident",
             "url": AUSPOST_NEWS, "date": "2026-12-08", "kind": "공식"},
            {"label": "BleepingComputer — Australia Post discloses data breach affecting 5 million customers",
             "url": AUSPOST_BC, "date": "2026-12-08", "kind": "언론"},
        ],
        "aliases": ["Australia Post", "호주우편", "AusPost"],
    },
    {
        "incident_id": "iboc-2026",
        "org": "인터내셔널 뱅크셰어스(인터내셔널 뱅크 오브 커머스)",
        "org_en": "International Bancshares Corporation (International Bank of Commerce)",
        "region": "overseas",
        "country": "US",
        "industry": "은행·금융지주",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. SEC EDGAR 8-K Item 1.05 공시(2026-12-02 사건 보고, 12-08 서명)로 확인했습니다.",
        "vector_type": "credential",
        "headline": "직원 사칭 사회공학으로 고객 정보 탈취 — 이름·계좌번호·주민번호·신분증 번호, 8-K 중대 사고 공시",
        "summary": "인터내셔널 뱅크셰어스(IBOC)가 2026년 11월 26일 제3자 위협 행위자가 은행 고객의 민감 정보에 무단 접근·유출한 침해사고를 인지했다고 SEC 8-K Item 1.05로 공시했습니다. 회사는 위협 행위자가 고객 정보를 확보했다며 공개하지 않는 조건으로 금전을 요구하는 연락을 해온 뒤 사고를 알게 됐고, 위협 행위자가 회사 직원을 사칭하는 정교한 사회공학 수법으로 은행·고객 정보에 접근하려 한 것이 원인이었습니다. 유출 정보는 고객 이름·계좌번호·주소·주민번호(SSN)와 정부 발급 신분증의 식별번호이며, 사고는 회사가 사용하지 않는 외부 클라우드 계정에 보관된 일부 기록에 한정됐습니다. 고객 자금과 은행 핵심 운영 시스템은 영향을 받지 않았습니다. 회사는 2026년 12월 2일 이 사고가 연방 증권법상 중대(material)하다고 판단했고, 수사기관 통보와 규제기관·영향 개인 통지를 진행 중입니다.",
        "vector": block("회사 직원 사칭 사회공학 → 외부 클라우드 계정의 고객 기록 무단 접근·유출(2026-11-25~26)", IBOC_8K, "2026-12-08"),
        "cause": block("직원을 사칭한 정교한 사회공학 수법으로 무단 접근. 외부 클라우드 계정에 보관된 미사용 기록이 대상", IBOC_8K, "2026-12-08"),
        "impact": block("고객 이름·계좌번호·주소·주민번호(SSN)·정부 발급 신분증 식별번호. 고객 자금·핵심 운영 시스템 영향 없음. 피해 인원 미공개", IBOC_8K, "2026-12-08"),
        "remediation": block("사고대응계획 가동, 조사·봉쇄·교정, 외부 보안 전문가·법률 자문 선임, 연방 수사기관 통보, 규제기관·영향 개인 통지 예정", IBOC_8K, "2026-12-08"),
        "occurred_date": "2026-11-25",
        "occurred_precision": "day",
        "discovered_date": "2026-11-26",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-02",
        "disclosed_precision": "day",
        "decision_date": "2026-12-02",
        "decision_precision": "day",
        "incident_status": "대응 중",
        "incident_status_source_url": IBOC_8K,
        "incident_status_checked_on": TODAY,
        "evidence_level": "official",
        "evidence_note": "SEC EDGAR 8-K Item 1.05 원문(사건 보고일 2026-12-02, 서명 2026-12-08)을 직접 열람해 공식 근거로 분류했습니다.",
        "source_note": "SEC EDGAR의 IBOC 8-K 원문을 열람했습니다.",
        "regulatory_status": "조사",
        "regulatory_status_source_url": IBOC_8K,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "무단 접근·유출", "date": "2026-11-25", "date_label": "2026-11-25",
             "detail": "외부 클라우드 계정의 고객 기록에 무단 접근, 11-25~26 사이 유출", "source_url": IBOC_8K},
            {"key": "detected", "label": "사고 인지", "date": "2026-11-26", "date_label": "2026-11-26",
             "detail": "위협 행위자의 금전 요구 연락으로 사고 인지, 사고대응계획 가동", "source_url": IBOC_8K},
            {"key": "decision", "label": "중대성 판단·8-K 공시", "date": "2026-12-02", "date_label": "2026-12-02",
             "detail": "연방 증권법상 중대(material) 사고로 판단해 8-K Item 1.05 보고", "source_url": IBOC_8K},
        ],
        "sources": [
            {"label": "SEC EDGAR — International Bancshares Corporation Form 8-K (Item 1.05)",
             "url": IBOC_8K, "date": "2026-12-08", "kind": "공식"},
        ],
        "aliases": ["IBOC", "International Bancshares", "International Bank of Commerce", "IBC Bank"],
    },
    {
        "incident_id": "nestle-2026",
        "org": "네슬레",
        "org_en": "Nestlé S.A.",
        "region": "overseas",
        "country": "CH",
        "industry": "식품·음료",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 공식 성명서(2026-12-07)와 이를 인용한 보도로 확인했습니다.",
        "vector_type": "system",
        "headline": "사이버 침해 정황 조사 중 — 두 갈취 조직이 각각 데이터 유출·8천만 달러 요구 주장, 회사는 유출 미확인",
        "summary": "네슬레가 2026년 12월 7일 홈페이지에 사이버보안 사고 정황을 조사하고 있다고 밝혔습니다. 회사는 외부 보안 전문가와 함께 사고의 성격과 범위를 평가하고 있으며 현재까지 사업 운영에 영향은 확인되지 않았다고 설명했습니다. 앞서 12월 6일 밤 갈취 조직 '엠페라도르(Emperador)'가 네슬레를 침해했다고 주장하며 218.4KB의 데이터 표본을 공개하고 8천만 달러를 요구했고, 12월 7일에는 '더 카발(The CABAL)'도 987,400건의 마이크로소프트 엔트라 ID 디렉터리 레코드를 포함한 62MB 압축 파일을 공개하며 침해를 주장했습니다. 두 조직이 주장한 디렉터리 레코드 수(987,909건·987,400건)가 거의 같고, BleepingComputer가 양쪽 표본에서 동일한 계정 식별자·이름·이메일·직책·부서를 확인했다고 보도했습니다. 네슬레는 데이터 유출 여부와 침해 경위를 아직 확인하지 않았으며 조사가 진행 중입니다.",
        "vector": block("침해 경로 미확인 — 회사는 사고 정황만 확인, 갈취 조직은 엔트라 ID 디렉터리 등 내부 데이터 유출 주장", NESTLE_STATEMENT, "2026-12-07"),
        "cause": block("원인 미확인. 회사가 외부 전문가와 조사 중이며 침해 경로를 공개하지 않음", NESTLE_STATEMENT, "2026-12-07"),
        "impact": block("공식 확인 전 — 엠페라도르는 51GB·36만 파일(엔트라 ID, 임직원 사진, 결제 로그 등)과 8천만 달러 요구, 더 카발은 987,400건 엔트라 ID 레코드 유출을 주장. 회사는 유출 여부 미확인", NESTLE_BC, "2026-12-08"),
        "remediation": block("외부 사이버보안 전문가 투입, 사고 성격·범위 평가, 운영 영향 여부 모니터링, 추가 조치 예고", NESTLE_STATEMENT, "2026-12-07"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-12-07",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": NESTLE_STATEMENT,
        "incident_status_checked_on": TODAY,
        "evidence_level": "official",
        "evidence_note": "회사 공식 성명서 원문(2026-12-07)을 직접 열람했습니다. 다만 유출 규모·공격 조직 주장은 회사가 확인하지 않아 보도 기준으로 따로 표기했습니다.",
        "source_note": "네슬레 공식 성명서와 BleepingComputer 보도(2026-12-08)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": NESTLE_STATEMENT,
        "penalties": [],
        "stages": [
            {"key": "disclosed", "label": "회사 공식 성명", "date": "2026-12-07", "date_label": "2026-12-07",
             "detail": "사이버보안 사고 정황 조사 중·외부 전문가 투입 발표, 운영 영향 없음", "source_url": NESTLE_STATEMENT},
            {"key": "response", "label": "갈취 조직 데이터 유출 주장", "date": "2026-12-08", "date_label": "2026-12-08",
             "detail": "엠페라도르(8천만 달러 요구)·더 카발(987,400건) 주장, 언론이 양측 표본 대조", "source_url": NESTLE_BC},
        ],
        "sources": [
            {"label": "Nestlé — Investigating indications of a cybersecurity incident",
             "url": NESTLE_STATEMENT, "date": "2026-12-07", "kind": "공식"},
            {"label": "BleepingComputer — Nestlé investigates cyberattack claimed by two hacking groups",
             "url": NESTLE_BC, "date": "2026-12-08", "kind": "언론"},
        ],
        "aliases": ["Nestle", "Nestlé", "네슬레"],
    },
    {
        "incident_id": "fortra-2026",
        "org": "포트라",
        "org_en": "Fortra",
        "region": "overseas",
        "country": "US",
        "industry": "보안 소프트웨어",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 상태 페이지 사고 기록(2026-11-30~12-08) 원문으로 확인했습니다.",
        "vector_type": "system",
        "headline": "AI 기반 사이버 사고로 코발트 스트라이크 라이선스 전면 폐기 — 다운로드 서버 8일 중단, 고객 정보 유출 증거는 없음",
        "summary": "포트라가 'AI 기반(AI-driven) 사이버보안 사건'을 확인하고 2026년 11월 30일 15시 38분(UTC) 코발트 스트라이크 다운로드 서버를 오프라인으로 전환한 뒤 모든 코발트 스트라이크 라이선스 키를 폐기했습니다. 회사는 코발트 스트라이크와 브랜드 프로텍션, 의심 메일 분석(SEA), 클라우드 이메일 보호(CEP)의 외부 서비스를 일시 비활성화했고 외부 사고대응 업체를 선임해 조사하고 있습니다. 회사는 현재까지 고객 정보가 침해됐다는 증거가 없다고 밝혔습니다. 새 라이선스는 4.13.1 버전과 함께 고객에게 재발급됐고, 다운로드 서버는 12월 8일 21시 55분(UTC)경 다시 온라인에 올라왔습니다. 사고 경로와 공격자가 AI를 어떻게 이용했는지는 공개되지 않았습니다.",
        "vector": block("회사 시스템에 대한 외부 침해 — 11-30 다운로드 서버 오프라인, 외부 노출 서비스 일시 비활성화", FORTRA_STATUS, "2026-11-30"),
        "cause": block("회사가 'AI 기반 사이버보안 사건'으로 규정. 침해 경로·AI 이용 방식은 미공개", FORTRA_STATUS, "2026-11-30"),
        "impact": block("현재까지 고객 정보 침해 증거 없음. 코발트 스트라이크 다운로드 패키지·고객 데이터 영향 없음(회사 발표). 라이선스 키 전면 폐기·재발급", FORTRA_STATUS, "2026-12-08"),
        "remediation": block("다운로드 서버 오프라인 전환, 전 라이선스 키 폐기, 영향 서비스 외부 노출 중단, 외부 사고대응 업체 선임, 4.13.1 배포·신규 라이선스 재발급, 12-08 다운로드 서버 복구", FORTRA_STATUS, "2026-12-08"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-11-30",
        "discovered_precision": "day",
        "disclosed_date": "2026-11-30",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": FORTRA_STATUS,
        "incident_status_checked_on": TODAY,
        "evidence_level": "official",
        "evidence_note": "회사 상태 페이지의 사고 기록 원문(2026-11-30 최초 등록 ~ 12-08 갱신)을 직접 열람해 공식 근거로 분류했습니다.",
        "source_note": "Fortra 상태 페이지 사고 기록과 BleepingComputer 보도를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": FORTRA_STATUS,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "다운로드 서버 오프라인·라이선스 폐기", "date": "2026-11-30", "date_label": "2026-11-30",
             "detail": "15:38 UTC 다운로드 서버 오프라인, 외부 노출 서비스 비활성화, 전 라이선스 키 폐기", "source_url": FORTRA_STATUS},
            {"key": "disclosed", "label": "상태 페이지 공지", "date": "2026-11-30", "date_label": "2026-11-30",
             "detail": "AI 기반 사건·외부 사고대응 업체 선임·고객 정보 침해 증거 없음 발표", "source_url": FORTRA_STATUS},
            {"key": "recovered", "label": "다운로드 서버 복구", "date": "2026-12-08", "date_label": "2026-12-08",
             "detail": "21:55 UTC 다운로드 서버 재가동, 신규 라이선스 배포·4.13.1 안내", "source_url": FORTRA_STATUS},
        ],
        "sources": [
            {"label": "Fortra Status — Important Update Regarding Fortra Cobalt Strike",
             "url": FORTRA_STATUS, "date": "2026-12-08", "kind": "공식"},
            {"label": "BleepingComputer — Fortra revokes all Cobalt Strike license keys after cyberattack",
             "url": FORTRA_BC, "date": "2026-12-08", "kind": "언론"},
        ],
        "aliases": ["Fortra", "Cobalt Strike", "코발트 스트라이크", "포트라"],
    },
    {
        "incident_id": "latitude-sh-2026",
        "org": "래티튜드셰이치(모회사 메가포트)",
        "org_en": "Latitude.sh (Megaport)",
        "region": "overseas",
        "country": "AU",
        "industry": "클라우드 인프라",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 상태 페이지 업데이트를 인용한 The Hacker News 보도로 확인했습니다.",
        "vector_type": "system",
        "headline": "보안 사고로 가상머신 접속 중단·관리 API 오프라인 — 고객에 루트 비밀번호·시크릿 교체 요구, 모회사 메가포트 주식 거래 정지",
        "summary": "클라우드 인프라 사업자 래티튜드셰이치(Latitude.sh)가 보안 사고를 조사하면서 2026년 12월 8일 고객의 가상머신 접속을 중단하고 관리 서비스를 오프라인으로 전환했습니다. 회사는 모든 고객에게 루트 비밀번호 변경, SSH 키의 예상치 못한 항목 점검, 서버에 보관한 시크릿 교체, 계정·서버 이상행위 감시를 요구했습니다. 사고 대응은 12월 7일 관리 API를 오프라인으로 전환하면서 시작됐고, 대시보드·CLI·테라폼 프로바이더도 사용할 수 없게 됐으며 이후 가상머신이 꺼지고 접속이 정지됐습니다. 이미 가동 중인 베어메탈 서버는 온라인 상태를 유지했습니다. 호주 모회사 메가포트는 호주증권거래소(ASX)에서 '보안 사고 관련 공지'를 예고하며 주식 거래를 정지했고, 언론 보도에 따르면 정지 전 주가가 최대 15.6% 하락했습니다. 사고 원인과 고객 시스템 침해 여부는 아직 공개되지 않았습니다.",
        "vector": block("플랫폼 보안 사고 — 관리 API·대시보드 오프라인, 가상머신 전원 차단·접속 정지", LATITUDE_THN, "2026-12-08"),
        "cause": block("원인 미확인. 외부 보안 업체와 포렌식 조사 중이며 침해 경로를 공개하지 않음", LATITUDE_THN, "2026-12-08"),
        "impact": block("고객 시스템·계정 침해 여부 미확인. 가상머신 접속 전면 중단, 베어메탈은 유지. 모회사 메가포트 ASX 거래 정지(12-08), 주가 최대 15.6% 하락 보도", LATITUDE_THN, "2026-12-08"),
        "remediation": block("관리 API·가상머신 접속 중단, 루트 비밀번호·SSH 키·시크릿 교체 요구, 외부 보안업체 포렌식, 상태 페이지로 6시간 간격 업데이트, 복구 작업 진행", LATITUDE_THN, "2026-12-08"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-12-07",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-07",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": LATITUDE_THN,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 상태 페이지 업데이트를 인용한 The Hacker News 보도만 열람했고 회사 상태 페이지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "The Hacker News 보도(2026-12-08)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": LATITUDE_THN,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "관리 API 오프라인", "date": "2026-12-07", "date_label": "2026-12-07",
             "detail": "관리 API·대시보드·CLI·테라폼 프로바이더 사용 중단, 신규 배포·재설치 불가", "source_url": LATITUDE_THN},
            {"key": "detected", "label": "가상머신 전원 차단·접속 정지", "date": "2026-12-08", "date_label": "2026-12-08",
             "detail": "가상머신 전원 차단, 고객 접속 정지, 루트 비밀번호·SSH 키·시크릿 교체 요구", "source_url": LATITUDE_THN},
            {"key": "disclosed", "label": "모회사 거래 정지·공개 업데이트", "date": "2026-12-08", "date_label": "2026-12-08",
             "detail": "메가포트 ASX 거래 정지 공지, 상태 페이지 10:17 UTC 업데이트", "source_url": LATITUDE_THN},
        ],
        "sources": [
            {"label": "The Hacker News — Cloud Infra Provider Latitude Shuts Down VMs, Urges Credential Rotation After Security Incident",
             "url": LATITUDE_THN, "date": "2026-12-08", "kind": "언론"},
        ],
        "aliases": ["Latitude.sh", "래티튜드", "Megaport", "메가포트"],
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

    breach = sum(1 for i in incidents if i["incident_category"] == "breach")
    reg = sum(1 for i in incidents if i["incident_category"] == "regulatory")
    dom = sum(1 for i in incidents if i["region"] == "domestic")
    ovs = sum(1 for i in incidents if i["region"] == "overseas")
    total = len(incidents)
    data["meta"]["description"] = (
        "기관·기업 공지와 공시, 교차 확인한 보도로 확인된 국내외 침해사고 %d건과 규제·이전 위반 사례 %d건"
        "(합계 %d건, 국내 %d건·해외 %d건), 그리고 일일 공시 수집 결과를 함께 보는 아카이브."
        % (breach, reg, total, dom, ovs))
    data["meta"]["curated_checked_on"] = "2026-12-09"
    data["meta"]["curated_note"] = (
        "수록 %d건은 2026-12-09까지 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문·기업 공지·거래소 공시)과 교차 확인한 "
        "언론 보도를 직접 열람해 확인했습니다. 원문에서 확인되지 않은 날짜·금액은 비워 두고 '미확인'으로 표시하며, "
        "공식 확인 전인 보도 단계 사건은 근거 수준 '언론 보도 · 공식 확인 전'으로 구분합니다. 규제·이전 위반 사례 %d건은 "
        "유출·침해 없이 법령상 의무 위반으로 처분된 건으로, 침해사고 집계와 나누어 표시합니다. 2026년에 조사가 시작돼 "
        "아직 처분 전인 사건은 규제 상태 '조사' 또는 '미확인'으로 두고 처분 금액을 비웠습니다." % (total, reg))

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("추가 %d건 · 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (added, total, breach, reg, dom, ovs))


if __name__ == "__main__":
    main()
