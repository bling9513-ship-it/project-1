#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-05 보안사고 아카이브 확충.

incident_crawler.py 가 2026-12-05에 새로 잡은 보도 중 incidents_data.json 에 없던 사건을
원문(데일리시큐·보안뉴스·BleepingComputer·Woolworths 공식 발표·Krebs on Security)을
직접 열람해 확인한 사실만 넣는다.
더존비즈온 침해사고는 새빛회계법인 실제 유출 확인·전북문화관광재단 유출 미확인으로
현황이 갱신돼 기존 항목(douzone-apo-2026)의 근거와 영향 설명을 보강한다.
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "incidents_data.json")

FREETEL = "https://www.dailysecu.com/news/articleView.html?idxno=209971"
E9PAY = "https://www.dailysecu.com/news/articleView.html?idxno=209970"
TROST = "https://www.dailysecu.com/news/articleView.html?idxno=209965"
GREATBOOKS = "https://www.dailysecu.com/news/articleView.html?idxno=209968"
JEOLSE = "https://www.dailysecu.com/news/articleView.html?idxno=209969"
HYOSUNG = "https://www.dailysecu.com/news/articleView.html?idxno=209967"
WOOLWORTHS_OFFICIAL = ("https://www.woolworthsgroup.com.au/au/en/our-newsroom/media-releases/"
                       "latest-news/2026/woolworths-group-cyber-incident.html")
WOOLWORTHS_BC = ("https://www.bleepingcomputer.com/news/security/"
                 "woolworths-discloses-data-breach-affecting-14-million-australians/")
GSKILL = ("https://www.bleepingcomputer.com/news/security/"
          "gskill-website-hacked-to-distribute-malware-in-software-downloads/")
KREBS_SEP = "https://krebsonsecurity.com/2026/09/fbi-probes-service-selling-153m-drivers-licenses/"
KREBS_DEC = "https://krebsonsecurity.com/2026/12/lawmakers-probe-data-security-at-id-verification-firms/"
IDSCAN_KR = "https://www.boannews.com/news/articleView.html?idxno=147746"
DOUZONE = "https://www.boannews.com/news/articleView.html?idxno=147792"


def block(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


NEW = [
    {
        "incident_id": "freetel-2026",
        "org": "프리텔레콤(프리티)",
        "org_en": "Free Telecom Inc. (freet)",
        "region": "domestic",
        "country": "KR",
        "industry": "알뜰폰(MVNO)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 홈페이지 공지를 인용한 데일리시큐 보도(2026-12-05)로 확인한 건입니다.",
        "vector_type": "web",
        "headline": "업무시스템을 통한 DB 비인가 접근 — 고객 5만 7,731명 14개 항목 유출",
        "summary": "알뜰폰 서비스 '프리티(freeT)'를 운영하는 프리텔레콤이 해킹을 당해 고객 5만 7,731명의 개인정보가 유출됐습니다. 회사는 2026년 12월 5일 홈페이지에 유출 사실과 사고 경위, 대응 조치를 공개했습니다. 외부 공격자는 11월 30일 업무시스템을 통해 데이터베이스에 비인가 접근해 개인정보를 조회·반출했고, 회사는 12월 1일 서버 접속 기록을 분석하는 과정에서 유출을 확인했습니다. 피해자는 홈페이지 회원정보 5만 7,665명, 요금 납부정보 37명, 셀프개통 주문정보 29명입니다. 유출 항목은 아이디·암호화된 비밀번호·이름·이메일·CI·DI·생년월일·성별·주소·전화번호와 암호화된 주민등록번호·계좌번호·카드번호·운전면허번호 등 14개이며, 계좌번호·카드번호 유출 대상은 36명, 주민등록번호 유출 대상은 19명입니다. 회사는 주요 개인정보와 금융정보를 복호화하기 어려운 수준으로 암호화했다고 설명했지만 암호화 방식과 키 노출 여부, 침입 경로는 공개하지 않았습니다.",
        "vector": block("업무시스템을 경유한 데이터베이스 비인가 접근 — 조회·반출", FREETEL, "2026-12-05"),
        "cause": block("업무시스템 침입 경로와 취약점, 암호화 키 노출 여부는 미공개", FREETEL, "2026-12-05"),
        "impact": block("고객 5만 7,731명(홈페이지 회원 5만 7,665명·요금 납부 37명·셀프개통 29명) 14개 항목 — 계좌·카드번호 대상 36명, 주민등록번호 대상 19명, 모두 암호화 상태라고 회사는 설명", FREETEL, "2026-12-05"),
        "remediation": block("공격 IP·비인가 접근 경로 차단, 시스템 보안 점검·보완, KISA·개인정보보호위원회 신고, 유출내역 조회 페이지 제공, 비밀번호 변경 권고", FREETEL, "2026-12-05"),
        "occurred_date": "2026-11-30",
        "occurred_precision": "day",
        "discovered_date": "2026-12-01",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-05",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": FREETEL,
        "incident_status_checked_on": "2026-12-05",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 홈페이지 공지를 인용한 보도로 확인했으나 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-05 00:32)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": FREETEL,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "DB 비인가 접근·반출", "date": "2026-11-30", "date_label": "2026-11-30",
             "detail": "외부 공격자가 업무시스템을 통해 DB에 접근해 개인정보 조회·반출", "source_url": FREETEL},
            {"key": "discovered", "label": "유출 사실 확인", "date": "2026-12-01", "date_label": "2026-12-01",
             "detail": "서버 접속 기록 분석 과정에서 유출 확인, 공격 IP·경로 차단", "source_url": FREETEL},
            {"key": "disclosed", "label": "홈페이지 공지·기관 신고", "date": "2026-12-05", "date_label": "2026-12-05",
             "detail": "유출 항목·규모 공개, KISA·개인정보보호위원회 신고, 유출내역 조회 페이지 개설", "source_url": FREETEL},
        ],
        "sources": [
            {"label": "데일리시큐 — 알뜰폰 프리텔레콤 해킹…고객 5만7731명 개인정보 유출", "url": FREETEL, "date": "2026-12-05", "kind": "언론"},
        ],
        "aliases": ["프리텔레콤", "프리티", "freeT", "Free Telecom"],
    },
    {
        "incident_id": "e9pay-2026",
        "org": "이나인페이(E9Pay)",
        "org_en": "E9Pay Co., Ltd.",
        "region": "domestic",
        "country": "KR",
        "industry": "해외송금·전자금융",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사가 홈페이지에 게시한 1·2차 안내문을 인용한 데일리시큐 보도(2026-12-04)로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "운영자금 무단 이체에 이어 고객 258명 개인정보 유출 확인 — 1차 공지 뒤 추가 조사",
        "summary": "해외송금 서비스 기업 이나인페이(E9Pay)가 해킹으로 회사 운영자금을 탈취당한 데다 고객 개인정보까지 유출된 사실이 추가 조사에서 확인됐습니다. 회사는 2026년 11월 28일 1차 안내문에서 무단 이체된 자금이 고객자금이 아닌 회사 운영자금이며 손실은 회사가 부담한다고 밝히면서도 고객 개인정보 유출 정황은 확인되지 않았다고 설명했습니다. 그러나 12월 4일 추가 공지에서 개인정보 유출 시점이 11월 25일 오후 12시 42분, 인지 시점이 12월 1일 오전 11시라고 밝히며 고객 258명의 개인정보 407건이 유출됐다고 확인했습니다. 유출 항목은 이름·계좌번호·이메일·휴대전화번호·은행명·주소·주민등록번호 등 7개이며 고객별 유출 항목은 다릅니다. 구체적 해킹 수법과 자금 탈취 경로, 개인정보 반출 경위, 주민등록번호 암호화 여부, 피해 자금 회수 규모는 두 차례 공지에서 공개되지 않았습니다.",
        "vector": block("비인가 접근으로 운영자금 무단 이체·고객 개인정보 반출 — 침입 경로는 미공개", E9PAY, "2026-12-04"),
        "cause": block("구체적 해킹 수법·자금 탈취 경로·개인정보 반출 경위 미공개, 회사는 이체 승인 절차와 접근권한 관리 재점검 중", E9PAY, "2026-12-04"),
        "impact": block("고객 258명 개인정보 407건(이름·계좌번호·이메일·휴대전화번호·은행명·주소·주민등록번호, 고객별 항목 상이) + 회사 운영자금 무단 이체(금액 미공개)", E9PAY, "2026-12-04"),
        "remediation": block("이상거래 인지 후 관련 계좌·자금 흐름 긴급 조치, 금융감독원 등 관계기관 보고, 비인가 접근 경로 차단, 취약점 점검·이상행위 모니터링 강화, 피해 고객 개별 통지·상담, 내부통제 재점검", E9PAY, "2026-12-04"),
        "occurred_date": "2026-11-25",
        "occurred_precision": "day",
        "discovered_date": "2026-12-01",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-04",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": E9PAY,
        "incident_status_checked_on": "2026-12-05",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 홈페이지 안내문을 인용한 보도로 확인했으나 안내문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-04 23:50)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": E9PAY,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "개인정보 유출", "date": "2026-11-25", "date_label": "2026-11-25 12:42",
             "detail": "고객 개인정보 유출 발생(회사 공지 기준)", "source_url": E9PAY},
            {"key": "disclosed", "label": "1차 안내문 — 운영자금 탈취", "date": "2026-11-28", "date_label": "2026-11-28",
             "detail": "무단 이체 자금이 회사 운영자금임을 밝히고 고객 개인정보 유출 정황은 없다고 안내", "source_url": E9PAY},
            {"key": "discovered", "label": "개인정보 유출 인지", "date": "2026-12-01", "date_label": "2026-12-01 11:00",
             "detail": "추가 조사에서 고객 개인정보 유출 사실 확인", "source_url": E9PAY},
            {"key": "disclosed", "label": "2차 공지 — 유출 규모 공개", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "고객 258명·407건 유출 확인, 접근 경로 차단·개별 통지·내부통제 재점검 안내", "source_url": E9PAY},
        ],
        "sources": [
            {"label": "데일리시큐 — 해킹으로 운영자금 탈취당한 이나인페이...추가 조사서 258명 개인정보 유출 확인", "url": E9PAY, "date": "2026-12-04", "kind": "언론"},
        ],
        "aliases": ["이나인페이", "E9Pay", "이9페이"],
    },
    {
        "incident_id": "trost-2026",
        "org": "트로스트(운영사 다인)",
        "org_en": "Trost (Dain Co., Ltd.)",
        "region": "domestic",
        "country": "KR",
        "industry": "심리상담·정신건강 플랫폼",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사가 홈페이지에 게시한 회원·상담사 대상 안내문을 인용한 데일리시큐 보도(2026-12-04)로 확인한 건입니다.",
        "vector_type": "web",
        "headline": "닷새간 불법 접근 — 정신과 진료 경험·상담사 메모·감정일기까지 유출",
        "summary": "심리상담·정신건강 관리 플랫폼 트로스트가 외부 해킹으로 이용자의 개인정보와 정신건강 관련 민감정보가 유출됐습니다. 운영사 다인은 2026년 12월 4일 일반 회원과 상담사를 대상으로 각각 유출 안내와 사과문을 게시했습니다. 신원을 알 수 없는 외부 공격자가 11월 26일부터 30일까지 닷새간 시스템에 불법 접근해 개인정보를 조회·반출했고, 회사는 12월 1일 침해 사실을 인지해 침입 경로와 서비스 전체 접속을 차단했습니다. 일반 회원은 이름·이메일·휴대전화번호·성별·나이대·직업·암호화된 비밀번호·일부 임시 비밀번호·접속 IP·기기 식별정보 등이 유출됐고, 상담 고민·증상 키워드, 서술형 고민 내용, 심리상담·정신과 진료 경험, 상담사가 작성한 내담자 메모, 감정일기 본문, 감정 체크 기록, 상담사에게 받은 편지 본문, 상담 설문 응답 등 민감정보가 함께 반출됐습니다. 탈퇴 회원 가운데 정보가 남아 있던 이용자와 기업 고객 임직원, 기업 담당자·내부 관리자 계정 정보도 피해 범위에 포함됐고, 일부 상담사의 주민등록번호·계좌번호·은행명·신분증 및 통장 사본 파일 경로 등도 유출됐습니다. 전체 피해 인원과 데이터 반출 규모, 구체적 침입 경로는 공개되지 않았습니다.",
        "vector": block("외부 공격자의 시스템 불법 접근(2026-11-26~11-30) — 조회·반출, 침입 경로는 미공개", TROST, "2026-12-04"),
        "cause": block("구체적 침입 경로와 악용 취약점은 미공개, 회사는 침입 경로·서비스 전체 접속 차단", TROST, "2026-12-04"),
        "impact": block("일반·탈퇴 회원, 기업 고객 임직원·담당자, 상담사 정보 — 정신과 진료 경험·상담 고민 내용·상담사 내담자 메모·감정일기 본문 등 민감정보 포함, 일부 상담사 주민등록번호·계좌번호, 전체 피해 인원 미공개", TROST, "2026-12-04"),
        "remediation": block("서비스 전체 접속 차단, 유출 로그인·인증 토큰 무효화, 관련 계정 비밀번호 변경, 결제대행사 연동 해지·키 무효화, KISA(12-02)·개인정보보호위원회(12-04) 신고, 이용자 안내", TROST, "2026-12-04"),
        "occurred_date": "2026-11-26",
        "occurred_precision": "day",
        "discovered_date": "2026-12-01",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-04",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": TROST,
        "incident_status_checked_on": "2026-12-05",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 홈페이지 안내문·사과문을 인용한 보도로 확인했으나 안내문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-04 18:01)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": TROST,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "불법 접근·정보 반출", "date": "2026-11-26", "date_label": "2026-11-26~11-30",
             "detail": "닷새간 시스템 불법 접근, 개인정보·정신건강 관련 정보 조회·반출", "source_url": TROST},
            {"key": "discovered", "label": "침해 인지·차단", "date": "2026-12-01", "date_label": "2026-12-01",
             "detail": "침해 사실 인지 후 침입 경로와 서비스 전체 접속 차단", "source_url": TROST},
            {"key": "disclosed", "label": "이용자 안내·기관 신고", "date": "2026-12-04", "date_label": "2026-12-02~12-04",
             "detail": "KISA 신고(12-02), 개인정보보호위원회 신고(12-04), 회원·상담사 대상 유출 안내 게시", "source_url": TROST},
        ],
        "sources": [
            {"label": "데일리시큐 — 심리상담 플랫폼 트로스트 해킹…정신과 진료 경험·상담사 메모·감정일기까지 유출", "url": TROST, "date": "2026-12-04", "kind": "언론"},
        ],
        "aliases": ["트로스트", "Trost", "다인"],
    },
    {
        "incident_id": "greatbooks-2026",
        "org": "그레이트북스",
        "org_en": "Great Books",
        "region": "domestic",
        "country": "KR",
        "industry": "출판(영유아·어린이)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 홈페이지 안내·사과문을 인용한 데일리시큐 보도(2026-12-04)로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "회원 8개 항목 유출 — 아이디·암호화된 비밀번호 포함, 규모는 조사 중",
        "summary": "영유아·어린이 전문 출판기업 그레이트북스에서 회원 개인정보가 유출됐습니다. 회사는 2026년 12월 4일 홈페이지에 유출 안내와 사과문을 게시하고, 전날인 3일 유출 사실을 확인했으며 정확한 유출 시점과 사고 경위는 조사 중이라고 밝혔습니다. 유출 항목은 회원번호·이름·전화번호·주소·이메일·동의정보·로그인 아이디·암호화된 비밀번호 등 8개이며 전체 피해 인원과 비밀번호 암호화 방식은 공개하지 않았습니다. 회사는 외부 접근 차단, 보안 취약점 보완, 관계기관 신고 등의 조치를 했고 추가 조사에서 확인되는 사항은 홈페이지 공지와 개별 안내로 알릴 예정이라고 밝혔습니다.",
        "vector": block("외부 접근으로 회원정보 유출 — 침입 경로·유출 시점은 조사 중", GREATBOOKS, "2026-12-04"),
        "cause": block("정확한 유출 시점과 사고 경위는 조사 중, 회사는 외부 접근 차단·취약점 보완", GREATBOOKS, "2026-12-04"),
        "impact": block("회원번호·이름·전화번호·주소·이메일·동의정보·로그인 아이디·암호화된 비밀번호 8개 항목 — 전체 피해 인원 미공개", GREATBOOKS, "2026-12-04"),
        "remediation": block("외부 접근 차단, 보안 취약점 보완, 관계기관 신고, 비밀번호 변경 권고, 추가 확인 사항 개별 안내 예정", GREATBOOKS, "2026-12-04"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-12-03",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-04",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": GREATBOOKS,
        "incident_status_checked_on": "2026-12-05",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 홈페이지 안내·사과문을 인용한 보도로 확인했으나 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-04 23:18)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": GREATBOOKS,
        "penalties": [],
        "stages": [
            {"key": "discovered", "label": "유출 사실 확인", "date": "2026-12-03", "date_label": "2026-12-03",
             "detail": "개인정보 유출 사실 확인, 외부 접근 차단·취약점 보완", "source_url": GREATBOOKS},
            {"key": "disclosed", "label": "홈페이지 안내", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "유출 항목 공개, 관계기관 신고, 비밀번호 변경 권고", "source_url": GREATBOOKS},
        ],
        "sources": [
            {"label": "데일리시큐 — 그레이트북스 개인정보 유출…회원 아이디·암호화된 비밀번호까지", "url": GREATBOOKS, "date": "2026-12-04", "kind": "언론"},
        ],
        "aliases": ["그레이트북스", "Great Books"],
    },
    {
        "incident_id": "jeolse-robot-2026",
        "org": "절세로봇",
        "org_en": "Jeolse Robot",
        "region": "domestic",
        "country": "KR",
        "industry": "세무관리 서비스",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사가 게시한 유출 가능성 안내문과 개별 통지를 인용한 데일리시큐 보도(2026-12-04)로 확인한 건입니다.",
        "vector_type": "web",
        "headline": "운영 서버 약 11개월 비인가 접근 — DB 접속정보·암호화 키까지 보관",
        "summary": "세무관리 서비스 기업 절세로봇의 운영 서버가 외부 공격자 침입 이후 약 11개월간 비인가 접근이 가능한 상태였던 것으로 확인됐습니다. 회사는 2026년 12월 4일 개인정보 유출 가능성 안내와 사과문을 게시하고 회원에게 개별 통지했습니다. 외부 공격자는 2025년 12월경 운영 서버의 소프트웨어 취약점을 악용해 침입했고, 2026년 11월 8일 악성 프로그램을 완전히 제거할 때까지 서버에 접근할 수 있었습니다. 침해된 서버에 데이터베이스 접속정보와 암호화 키가 보관돼 있었고 데이터베이스 접근 차단 조치도 충분하지 않았습니다. 회사는 실제 데이터 반출 흔적은 확인하지 못했지만 해당 기간 접속 기록이 없어 유출 가능성을 배제할 수 없다고 밝혔습니다. 전체 회원의 이름·휴대전화번호·이메일과, 추가 정보를 등록한 회원의 주민등록번호·통신사 계정 비밀번호·사업용 카드번호·계좌번호·일부 홈택스 비밀번호가 노출됐을 가능성이 있습니다. 전체 회원 수와 항목별 피해 규모는 공개되지 않았습니다.",
        "vector": block("운영 서버 소프트웨어 취약점 악용 침입 — 약 11개월 접근 가능 상태", JEOLSE, "2026-12-04"),
        "cause": block("침해 서버에 DB 접속정보·암호화 키 보관, DB 접근 차단 미흡, 접속 기록 부재로 반출 여부 확인 불가", JEOLSE, "2026-12-04"),
        "impact": block("전체 회원 이름·휴대전화번호·이메일, 추가 등록 회원의 주민등록번호·통신사 계정 비밀번호·사업용 카드번호·계좌번호·일부 홈택스 비밀번호 노출 가능성 — 전체 회원 수·항목별 규모 미공개", JEOLSE, "2026-12-04"),
        "remediation": block("악성 프로그램·백도어 제거, 공격 서버 통신 차단, DB 접근 권한 제한·접속 기록 저장, 금융정보 암호화 강화, 인증정보·암호화 키 교체(12-04), KISA·개인정보보호위원회 신고", JEOLSE, "2026-12-04"),
        "occurred_date": "2025-12",
        "occurred_precision": "month",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-12-04",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": JEOLSE,
        "incident_status_checked_on": "2026-12-05",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 안내문과 개별 통지를 인용한 보도로 확인했으나 안내문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-04 23:39)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": JEOLSE,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "서버 취약점 악용 침입", "date": "2025-12", "date_label": "2025-12경",
             "detail": "운영 서버 소프트웨어 취약점 악용, 이후 장기간 접근 가능 상태", "source_url": JEOLSE},
            {"key": "discovered", "label": "악성 프로그램 제거", "date": "2026-11-08", "date_label": "2026-11-08",
             "detail": "악성 프로그램·백도어 완전 제거, 공격 서버 통신 차단", "source_url": JEOLSE},
            {"key": "disclosed", "label": "DB 노출 확인·공지", "date": "2026-12-04", "date_label": "2026-12-01~12-04",
             "detail": "12-01 DB 노출 사실 추가 확인·개인정보보호위원회 신고, 12-04 유출 가능성 안내·키 교체", "source_url": JEOLSE},
        ],
        "sources": [
            {"label": "데일리시큐 — [단독] 절세로봇 서버 11개월간 해킹 정황…주민등록번호·홈택스 비밀번호 유출 가능성", "url": JEOLSE, "date": "2026-12-04", "kind": "언론"},
        ],
        "aliases": ["절세로봇", "Jeolse Robot"],
    },
    {
        "incident_id": "hyosungfms-2026",
        "org": "효성에프엠에스(효성FMS)",
        "org_en": "Hyosung FMS",
        "region": "domestic",
        "country": "KR",
        "industry": "자동이체·전자결제",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 홈페이지 사과문을 인용한 데일리시큐 보도(2026-12-04)로 확인한 건입니다.",
        "vector_type": "credential",
        "headline": "연동 프로그램 접근정보 노출로 비인가 접근 — 마스킹된 계좌·카드번호 일부 유출",
        "summary": "자동이체·전자결제 서비스 기업 효성에프엠에스가 해킹으로 개인정보와 금융정보 일부가 유출됐습니다. 회사는 2026년 12월 4일 홈페이지에 개인정보 유출 사실 안내와 사과문을 게시했습니다. 11월 28일 오전 11시 9분경 회사와 연동된 프로그램의 접근 관련 정보가 외부에 노출됐고, 이를 통해 회사 시스템에 비정상적인 접근이 발생했습니다. 유출된 정보는 성명, 휴대전화번호 또는 전화번호, 일부 등록된 이메일·주소, 일부 숫자가 마스킹된 은행 계좌번호·신용카드 번호입니다. 사고 발생 6일 만에 홈페이지를 통해 유출 사실이 공개됐지만 전체 피해 인원과 고객사 규모, 구체적 침해 경로, 유출 확인 시점은 공개되지 않았습니다. 회사는 비정상 접근 경로를 차단하고 관련 시스템·연동 프로그램의 접근정보를 변경했으며 관계기관에 신고했습니다.",
        "vector": block("외부 연동 프로그램의 접근정보 노출 → 시스템 비정상 접근", HYOSUNG, "2026-12-04"),
        "cause": block("연동 프로그램 접근정보가 어떤 경로로 노출됐는지, 부여된 권한 수준은 미공개", HYOSUNG, "2026-12-04"),
        "impact": block("성명·휴대전화번호 또는 전화번호·일부 이메일·주소, 일부 숫자가 마스킹된 은행 계좌번호·신용카드 번호 — 전체 피해 인원·고객사 규모 미공개", HYOSUNG, "2026-12-04"),
        "remediation": block("비정상 접근 경로 차단, 시스템·연동 프로그램 접근정보 변경, 관계기관 신고, 추가 보안 점검·재발 방지 조치", HYOSUNG, "2026-12-04"),
        "occurred_date": "2026-11-28",
        "occurred_precision": "day",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-12-04",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": HYOSUNG,
        "incident_status_checked_on": "2026-12-05",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 홈페이지 사과문을 인용한 보도로 확인했으나 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-04 23:11)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": HYOSUNG,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "연동 프로그램 접근정보 노출", "date": "2026-11-28", "date_label": "2026-11-28 11:09",
             "detail": "연동 프로그램 접근정보가 외부에 노출돼 시스템 비정상 접근 발생", "source_url": HYOSUNG},
            {"key": "disclosed", "label": "홈페이지 사과문", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "유출 항목 공개, 접근정보 변경·경로 차단, 관계기관 신고", "source_url": HYOSUNG},
        ],
        "sources": [
            {"label": "데일리시큐 — [단독] 자동이체 서비스 효성에프엠에스 해킹…개인정보·계좌번호·신용카드 번호 일부 유출", "url": HYOSUNG, "date": "2026-12-04", "kind": "언론"},
        ],
        "aliases": ["효성에프엠에스", "효성FMS", "Hyosung FMS"],
    },
    {
        "incident_id": "woolworths-2026",
        "org": "울워스 그룹(Woolworths Group)",
        "org_en": "Woolworths Group Limited",
        "region": "overseas",
        "country": "AU",
        "industry": "대형 유통(슈퍼마켓)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사가 2026-12-04 게시한 공식 발표문을 직접 열람해 확인한 건입니다.",
        "vector_type": "db",
        "headline": "고객 데이터베이스 무단 접근 — 약 1,400만 건 보관, 피해 인원 산정 중",
        "summary": "호주·뉴질랜드 최대 슈퍼마켓 체인 울워스 그룹이 사이버 침해를 조사하고 있다고 2026년 12월 4일 공식 발표했습니다. 회사는 사이버 범죄자들이 울워스 그룹 고객 데이터베이스에 무단 접근한 사실을 확인했고, 고객 데이터와 리워드 포인트 잔액을 보호하기 위한 예방 조치로 Everyday Rewards 앱과 웹사이트 접속을 제한했다고 밝혔습니다. 해당 데이터베이스에는 약 1,400만 건의 호주 회원·고객 기록이 있으며 영향받은 회원·고객 수는 산정 중입니다. 접근된 정보는 이름·성, 생년월일, 주소, 이메일, 전화번호, Everyday Rewards 카드 번호이고 신용카드 정보·은행 계좌 정보·비밀번호와 운전면허증·여권 같은 정부 발급 신분증은 영향받지 않았으며 뉴질랜드 고객도 대상이 아니라고 회사는 설명했습니다. 데이터베이스는 격리돼 조사가 끝날 때까지 오프라인으로 유지되며, 회사는 호주 사이버보안센터(ACSC)와 호주 정보보호위원회(OAIC)에 통지하고 글로벌 보안 전문가들과 조사 중입니다. 침해 발견 시점과 몸값 요구 여부는 공개되지 않았습니다.",
        "vector": block("사이버 범죄자의 고객 데이터베이스 무단 접근 — 침해 경로는 미공개", WOOLWORTHS_OFFICIAL, "2026-12-04"),
        "cause": block("침해 경로·발견 시점 미공개, 데이터베이스는 격리 후 오프라인 유지", WOOLWORTHS_OFFICIAL, "2026-12-04"),
        "impact": block("약 1,400만 건의 호주 회원·고객 기록 보관 DB 접근 — 이름·생년월일·주소·이메일·전화번호·Everyday Rewards 카드번호, 영향 인원 산정 중. 카드·은행계좌·비밀번호·정부 발급 신분증은 미영향, 뉴질랜드 고객 미영향", WOOLWORTHS_OFFICIAL, "2026-12-04"),
        "remediation": block("고객 DB 격리·오프라인 유지, Everyday Rewards 앱·웹 접속 제한, ACSC·OAIC 통지, 글로벌 보안 전문가와 조사, 고객 안내", WOOLWORTHS_OFFICIAL, "2026-12-04"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-12-04",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-04",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": WOOLWORTHS_OFFICIAL,
        "incident_status_checked_on": "2026-12-05",
        "evidence_level": "official",
        "evidence_note": "울워스 그룹이 홈페이지에 게시한 공식 발표문(2026-12-04)을 직접 열람해 확인했습니다.",
        "source_note": "울워스 그룹 공식 발표문과 BleepingComputer 보도(2026-12-04)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": WOOLWORTHS_OFFICIAL,
        "penalties": [],
        "stages": [
            {"key": "discovered", "label": "무단 접근 확인·DB 격리", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "고객 DB 무단 접근 확인, DB 격리·Everyday Rewards 앱·웹 접속 제한", "source_url": WOOLWORTHS_OFFICIAL},
            {"key": "disclosed", "label": "공식 발표·규제기관 통지", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "공식 발표문 게시, ACSC·OAIC 통지, 고객 통지 예고", "source_url": WOOLWORTHS_OFFICIAL},
        ],
        "sources": [
            {"label": "Woolworths Group — Woolworths Group Investigating cyber security incident (공식 발표)", "url": WOOLWORTHS_OFFICIAL, "date": "2026-12-04", "kind": "공식"},
            {"label": "BleepingComputer — Woolworths discloses data breach affecting up to 14 million Australians", "url": WOOLWORTHS_BC, "date": "2026-12-04", "kind": "언론"},
        ],
        "aliases": ["울워스", "Woolworths", "Woolworths Group", "Everyday Rewards"],
    },
    {
        "incident_id": "gskill-2026",
        "org": "지스킬(G.SKILL)",
        "org_en": "G.SKILL International Enterprise",
        "region": "overseas",
        "country": "TW",
        "industry": "PC 하드웨어·주변기기",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. BleepingComputer가 직접 확인·분석한 보도(2026-12-04)로 확인한 건입니다.",
        "vector_type": "web",
        "headline": "공식 사이트 소프트웨어 다운로드 링크 변조 — 서명된 정상 실행 파일 악용한 백도어 배포",
        "summary": "PC 메모리·주변기기 제조사 지스킬(G.SKILL)의 공식 웹사이트가 해킹돼 소프트웨어 다운로드 링크가 악성코드를 배포하는 외부 도메인으로 바뀌었습니다. 2026년 12월 4일 독자가 BleepingComputer에 제보했고, 11월 23일 보관본에서는 파일이 회사 공식 도메인에 있었으나 이후 다운로드 링크가 gskill[.]cfd로 변조됐습니다. 해당 도메인은 12월 1일 등록돼 헝가리 IP에서 호스팅되고 있습니다. 변조된 링크는 서명되지 않은 MSI 설치 프로그램이 든 ZIP 파일을 받게 하며, 설치 프로그램은 정상 서명된 클라우드 동기화 프로그램(Twake Desktop)의 app.asar 아카이브에 심은 JavaScript를 실행해 감염 PC를 자동 시작에 등록하고 C2 서버(privatel11ayer[.]com)로 컴퓨터 이름·Windows 사용자명·감염 식별자·캠페인 식별자('gskill03')를 보냅니다. 악성코드는 약 3분마다 새 명령을 확인해 원격에서 JavaScript 실행과 추가 악성코드 설치가 가능합니다. BleepingComputer는 링크 변조와 외부 도메인의 악성코드 배포를 독립적으로 확인했습니다. 언제부터 사이트가 침해됐는지, 얼마나 많은 사용자가 내려받았는지는 확인되지 않았고 회사는 논평 요청에 답하지 않았습니다.",
        "vector": block("공식 사이트 다운로드 링크 변조 → 외부 도메인에서 백도어 설치 파일 배포", GSKILL, "2026-12-04"),
        "cause": block("사이트 침해 경로·시점 미확인, 정상 서명 실행 파일(Twake Desktop)의 app.asar 변조 방식 악용", GSKILL, "2026-12-04"),
        "impact": block("Trident Z 조명 제어 등 소프트웨어를 내려받은 사용자 — 감염 규모 미확인, 감염 PC에서 백도어 원격 제어·추가 악성코드 설치 가능", GSKILL, "2026-12-04"),
        "remediation": block("공식 사이트 소프트웨어 다운로드 중단 권고, 감염 의심 시 네트워크 분리·추가 악성코드 점검·깨끗한 기기에서 비밀번호 변경·Windows 재설치 권고, 회사에 논평 요청(미응답)", GSKILL, "2026-12-04"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-12-04",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-04",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": GSKILL,
        "incident_status_checked_on": "2026-12-05",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "BleepingComputer가 링크 변조와 악성코드 배포를 직접 확인해 보도했으나 회사는 논평하지 않아 언론 보도 단계로 구분했습니다.",
        "source_note": "BleepingComputer 보도(2026-12-04 16:56)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": GSKILL,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "다운로드 링크 변조", "date": "2026-11-23", "date_label": "2026-11-23 이후",
             "detail": "11-23 보관본은 공식 도메인, 이후 외부 도메인(gskill[.]cfd)으로 링크 변조(도메인 12-01 등록)", "source_url": GSKILL},
            {"key": "discovered", "label": "제보·악성코드 확인", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "독자 제보 후 BleepingComputer가 링크 변조와 백도어 배포를 독립 확인", "source_url": GSKILL},
            {"key": "disclosed", "label": "보도·이용자 주의 안내", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "다운로드 중단·감염 대응 권고 보도, 회사 논평 요청 미응답", "source_url": GSKILL},
        ],
        "sources": [
            {"label": "BleepingComputer — G.SKILL website hacked to distribute malware in software downloads", "url": GSKILL, "date": "2026-12-04", "kind": "언론"},
        ],
        "aliases": ["지스킬", "G.SKILL", "GSKILL"],
    },
    {
        "incident_id": "idscan-2026",
        "org": "아이디스캔닷넷(IDScan.net)",
        "org_en": "IDScan.net",
        "region": "overseas",
        "country": "US",
        "industry": "신분 확인(신원인증)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사가 인정한 클라우드 환경 무단 접근과 FBI 수사를 보도한 Krebs on Security(2026-09-01·2026-12-02)와 보안뉴스(2026-12-03)로 확인한 건입니다.",
        "vector_type": "db",
        "headline": "클라우드 환경 무단 접근으로 운전면허증 스캔본 1억 5,300만 건 유출 — 다크웹 신분도용 서비스에 판매",
        "summary": "미국 루이지애나주 신분 확인 업체 아이디스캔닷넷(IDScan.net)의 클라우드 환경이 무단 접근을 받아 미국·캐나다 운전면허증 스캔본 1억 5,300만 건 이상이 유출됐습니다. Krebs on Security는 2026년 9월 1일 다크웹 신분도용 서비스 '넥서스'가 북미 주민 1억 7,000만 명분이 넘는 신분증 스캔본을 판매하고 있으며, 자료가 아이디스캔닷넷에서 실시간으로 빠져나간 것으로 보인다고 보도했습니다. 판매 목록에는 피트 헤그세스 미국 국방장관과 FBI 국장보의 운전면허증 스캔본도 있었습니다. 보도 직후 넥서스는 폐쇄됐고 FBI 뉴올리언스 지부가 수사에 착수했습니다. 아이디스캔닷넷은 며칠 뒤 2026년 4월 4일부터 9월 2일까지 제3자가 클라우드 환경 일부에 무단 접근했다고 인정하고, 성명·운전면허증 등 정부 발급 신분증 번호가 포함된 고객 정보가 접근·복사됐을 수 있다며 영향 대상자 통지와 신용 보호 서비스를 제공한다고 밝혔습니다. 회사는 월 2,100만 건 이상 신분 확인을 처리하며, 기본 설정이 신규 고객 기록 전체를 클라우드에 보관하도록 돼 있고 보관 기간 제한·토큰화는 상위 요금제에서만 쓸 수 있습니다. 2026년 12월 2일에는 미국 상·하원 의원 6명이 아이디스캔닷넷 등 신분 확인 업체 5곳에 데이터 보관·공유 실태를 묻는 서한을 보냈습니다.",
        "vector": block("클라우드 환경 무단 접근(2026-04-04~09-02) — 신분증 스캔본 유출·다크웹 판매", KREBS_SEP, "2026-09-01"),
        "cause": block("클라우드 환경 접근 경로는 미공개, 기본 설정이 신분증 기록 전체를 보관하고 보관 제한·토큰화는 상위 요금제에만 제공", KREBS_DEC, "2026-12-02"),
        "impact": block("미·캐나다 운전면허증 스캔본 1억 5,300만 건 이상(신분증 1,000만 건 이상·여행증명 등 300만 건 이상 포함 주장), 넥서스가 판매한 북미 주민 신분증 스캔본 1억 7,000만 명분 이상 — 영향 대상자 수는 회사 통지 기준 미확인", KREBS_SEP, "2026-09-01"),
        "remediation": block("FBI 뉴올리언스 지부 수사 착수, 넥서스 폐쇄, 회사 영향 대상자 통지·신용 보호 서비스 제공, 미 상·하원 의원 5개 업체 데이터 보관 실태 질의", KREBS_DEC, "2026-12-02"),
        "occurred_date": "2026-04-04",
        "occurred_precision": "day",
        "discovered_date": "2026-09",
        "discovered_precision": "month",
        "disclosed_date": "2026-09-01",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": KREBS_DEC,
        "incident_status_checked_on": "2026-12-05",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사가 인정한 무단 접근 기간과 FBI 수사는 Krebs on Security가 회사·FBI 확인을 인용해 보도했고, 회사 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "Krebs on Security 보도(2026-09-01, 2026-12-02)와 보안뉴스 보도(2026-12-03)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": KREBS_DEC,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "클라우드 환경 무단 접근", "date": "2026-04-04", "date_label": "2026-04-04~09-02",
             "detail": "제3자가 클라우드 환경 일부에 무단 접근(회사 인정)", "source_url": KREBS_SEP},
            {"key": "disclosed", "label": "다크웹 판매 폭로·FBI 수사", "date": "2026-09-01", "date_label": "2026-09-01",
             "detail": "넥서스의 운전면허증 스캔본 판매 보도, 넥서스 폐쇄, FBI 뉴올리언스 지부 수사 착수", "source_url": KREBS_SEP},
            {"key": "disclosed", "label": "회사 인정·대상자 통지", "date": "2026-09-08", "date_label": "2026-09-08",
             "detail": "회사가 무단 접근 기간과 정보 유출 가능성을 인정, 영향 대상자 통지·신용 보호 서비스 제공", "source_url": KREBS_SEP},
            {"key": "decision", "label": "미 의회 데이터 보관 실태 질의", "date": "2026-12-02", "date_label": "2026-12-02",
             "detail": "상·하원 의원 6명이 아이디스캔닷넷 등 5개 업체에 서한, 제로트러스트·수집 최소화 촉구", "source_url": KREBS_DEC},
        ],
        "sources": [
            {"label": "Krebs on Security — FBI Probes Service Selling 153M+ Drivers Licenses", "url": KREBS_SEP, "date": "2026-09-01", "kind": "언론"},
            {"label": "Krebs on Security — Lawmakers Probe Data Security at ID Verification Firms", "url": KREBS_DEC, "date": "2026-12-02", "kind": "언론"},
            {"label": "보안뉴스 — 운전면허증 1억5300만 건 유출 여파... 미국 의원들, 신분 확인 업체 5곳 보관 실태 따져", "url": IDSCAN_KR, "date": "2026-12-03", "kind": "언론"},
        ],
        "aliases": ["아이디스캔닷넷", "IDScan.net", "IDScan", "넥서스", "Nexus"],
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

    # 더존비즈온: 보안뉴스(2026-12-04) 현황 갱신 — 새빛회계법인 실제 유출 확인, 전북문화관광재단 유출 미확인
    for inc in incidents:
        if inc["incident_id"] == "douzone-apo-2026":
            inc["impact"] = block(
                "고객사 백업데이터 일부 외부 반출 정황. 12월 4일 기준 새빛회계법인이 위탁 고객사(욜디벨로프먼트에쓰에이한국지점) 임직원 개인정보 실제 유출을 확인했고, 전북특별자치도문화관광재단은 12월 1일 기준 유출이 확인되지 않았다고 발표. 백업서버 데이터는 암호화 상태였고 확정된 전체 유출 범위는 미확인",
                DOUZONE, "2026-12-04")
            inc["incident_status"] = "대응 중"
            inc["incident_status_checked_on"] = "2026-12-05"
            srcs = inc.get("sources") or []
            if not any(s.get("url") == DOUZONE for s in srcs):
                srcs.append({"label": "보안뉴스 — [더존비즈온 사태] 12월4일 현황... 새빛회계법인 개인정보 3건 유출 확인",
                             "url": DOUZONE, "date": "2026-12-04", "kind": "언론"})
            inc["sources"] = srcs
            stages = inc.get("stages") or []
            if not any(s.get("date") == "2026-12-04" for s in stages):
                stages.append({"key": "disclosed", "label": "새빛회계법인 실제 유출 확인", "date": "2026-12-04",
                               "date_label": "2026-12-04",
                               "detail": "새빛회계법인이 ERP 위탁 업무 고객사 임직원 개인정보 유출을 공지(12-03), 보안뉴스 현황에 포함. 전북문화관광재단은 유출 미확인으로 제외",
                               "source_url": DOUZONE})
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
    data["meta"]["curated_checked_on"] = "2026-12-05"
    data["meta"]["curated_note"] = (
        "수록 %d건은 2026-12-05까지 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문·기업 공지)과 교차 확인한 "
        "언론 보도를 직접 열람해 확인했습니다. 원문에서 확인되지 않은 날짜·금액은 비워 두고 '미확인'으로 표시하며, "
        "공식 확인 전인 보도 단계 사건은 근거 수준 '언론 보도 · 공식 확인 전'으로 구분합니다. 규제·이전 위반 사례 %d건은 "
        "유출·침해 없이 법령상 의무 위반으로 처분된 건으로, 침해사고 집계와 나누어 표시합니다. 2026년에 조사가 시작돼 "
        "아직 처분 전인 사건은 규제 상태 '조사' 또는 '미확인'으로 두고 처분 금액을 비웠습니다." % (total, reg))

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("추가 %d건 · 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (added, total, breach, reg, dom, ovs))


if __name__ == "__main__":
    main()
