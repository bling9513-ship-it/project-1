# -*- coding: utf-8 -*-
"""2026-12-21 보안사고 아카이브 확충 — 원문 대조로 확인된 신규 사고만 추가한다.

추가 원칙
  - 원문(기사·기관 공개 문서)을 직접 열람해 확인된 사실만 적는다.
  - 확인되지 않은 날짜·규모·원인은 비우고 '미확인'으로 둔다.
  - 언론 보도 단계만 확인된 건은 evidence_level='press_unconfirmed', sources는 '언론'만.
  - 일반 취약점 경보·제품 홍보·단순 지원사업 공지는 사고가 아니므로 넣지 않는다.
"""
import json
import os
from datetime import datetime, timedelta, timezone

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "incidents_data.json")
KST = timezone(timedelta(hours=9))
TODAY = "2026-12-21"


def stage(key, label, date, detail, url, date_label=None):
    return {
        "key": key,
        "label": label,
        "date": date,
        "date_label": date_label or date,
        "detail": detail,
        "source_url": url,
    }


def block(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


def press_src(label, url, date, kind="언론"):
    return {"label": label, "url": url, "date": date, "kind": kind}


NEW = []

# 1) 팬박스 — 모바일 상품 검색 취약점 악용, 관리자 계정 도용
u = "https://www.dailysecu.com/news/articleView.html?idxno=210378"
NEW.append({
    "incident_id": "fanbox-2026",
    "org": "팬박스",
    "org_en": "Fanbox",
    "region": "domestic",
    "country": "KR",
    "industry": "크리에이터·커머스 플랫폼",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 팬박스가 2026-12-17 공식 홈페이지에 게재한 개인정보 유출 공지 내용을 전한 데일리시큐 보도(2026-12-20 13:36)로 확인했습니다.",
    "vector_type": "web",
    "headline": "모바일 상품 검색 취약점 악용 — 관리자 계정 도용, 회원·주문·판매자 정보 유출",
    "summary": "크리에이터와 팬의 소통·상품 거래 플랫폼 팬박스는 2026년 12월 17일 공식 홈페이지를 통해 외부 해킹 공격으로 개인정보가 유출됐다고 공개하고 사과했습니다. 공격자는 12월 3일 오전 6시 12분부터 오후 5시 1분까지 모바일 상품 검색 기능의 보안 취약점을 악용해 개인정보를 조회하고, 관리자 계정을 도용해 회원·주문·정산·판매자 정보를 열람하거나 내려받았습니다. 유출 대상은 12월 3일 오후 3시 3분 이전 가입한 회원 전원과 일부 비회원 주문 수령인이며 전체 피해 인원은 공개되지 않았습니다. 회원 정보에는 아이디, 이름, 닉네임, 전화번호, 이메일, 주소, 회원등급, 가입일, 최근 접속일, 접속 횟수, 포인트, 총구매금액, 관리자 메모 등이 포함됐고 일부 회원의 암호화된 비밀번호도 조회됐습니다. 11월 11일부터 12월 3일까지 접수된 일부 주문의 주문자·수령인 이름, 연락처, 배송 주소, 주문 상품, 결제금액, 결제수단, 고객 요청사항과 9월 1일 이후 구매 확정 주문의 정산 정보·판매자 개인·사업자 정보도 유출됐습니다. 특히 관리자 계정의 아이디·이름과 암호화되지 않은 비밀번호, 계정 등록 일시까지 유출됐습니다. 주민등록번호 등 고유식별정보, 민감정보, 카드 정보는 유출되지 않았다고 회사는 밝혔습니다. 팬박스는 같은 날 오후 11시 22분 공격 사실을 인지해 6분 뒤 공격 경로를 차단했고, 12월 4일 한국인터넷진흥원(KISA)에 침해사고를 신고했습니다. 취약점을 보완하고 관리자 비밀번호를 변경했으며 비밀번호 암호화와 2단계 인증을 적용했고, 데이터베이스·관리자 화면 접근 권한 제한과 이상 징후 모니터링·백업 파일 관리 강화도 추진하고 있습니다.",
    "vector": block("모바일 상품 검색 기능의 보안 취약점 악용 — 관리자 계정 도용 후 회원·주문·정산·판매자 정보 조회", u, TODAY),
    "cause": block("모바일 상품 검색 기능의 보안 취약점 악용(정확한 결함 유형·관리자 계정 탈취 경위는 조사 중)", u, TODAY),
    "impact": block("12-03 15:03 이전 가입 회원 전원·일부 비회원 주문 수령인(전체 인원 미공개). 회원 13개 항목·암호화 비밀번호 일부, 주문·배송·정산·판매자 정보, 관리자 평문 비밀번호 유출. 고유식별·민감정보·카드 정보는 미유출", u, TODAY),
    "remediation": block("12-03 공격 경로 차단, 12-04 KISA 신고, 취약점 보완·관리자 비밀번호 변경·암호화 및 2단계 인증 적용, DB·관리자 화면 접근 권한 제한·모니터링·백업 관리 강화", u, TODAY),
    "occurred_date": "2026-12-03",
    "occurred_precision": "day",
    "discovered_date": "2026-12-03",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-17",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-20 13:36, 길민권 기자) 보도를 직접 열람했습니다. 팬박스 공식 홈페이지 공지(12-17) 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "공격 시각·유출 항목·인지 시각·조치는 보도에 인용된 팬박스 공지 내용을 근거로 삼았습니다. 전체 피해 인원·정확한 취약점은 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "모바일 상품 검색 취약점 악용·관리자 계정 도용", "2026-12-03", "06:12~17:01 개인정보 조회, 회원·주문·정산·판매자 정보 열람·다운로드", u),
        stage("noticed", "공격 사실 인지·공격 경로 차단", "2026-12-03", "23:22 인지, 6분 뒤 공격 경로 차단, 다음 날 관리자 화면 무단 접근 확인", u),
        stage("reported", "KISA 침해사고 신고", "2026-12-04", "취약점 보완·관리자 비밀번호 변경·암호화 및 2단계 인증 적용", u),
        stage("disclosed", "공식 홈페이지 유출 공지", "2026-12-17", "유출 사실 공개·사과, 회원 비밀번호 변경 및 후속 보안 조치 안내", u),
    ],
    "sources": [press_src("데일리시큐 — 팬박스 해킹…기존 회원 전원 개인정보 유출 대상, 관리자 평문 비밀번호까지 노출", u, "2026-12-20")],
    "aliases": ["팬박스", "Fanbox", "팬박스 해킹", "팬박스 개인정보 유출"],
})

# 2) e-hon — 일본 온라인 서점, 회원 약 300만명 유출 가능성
u = "https://www.dailysecu.com/news/articleView.html?idxno=210382"
NEW.append({
    "incident_id": "e-hon-2026",
    "org": "e-hon(도한/TOHAN 운영 온라인 서점)",
    "org_en": "e-hon (TOHAN)",
    "region": "overseas",
    "country": "JP",
    "industry": "출판·온라인 서점",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. e-hon 운영사 도한(TOHAN)이 2026-12-18 공식 공지에서 밝힌 내용을 전한 데일리시큐 보도(2026-12-20 14:22)로 확인했습니다.",
    "vector_type": "system",
    "headline": "일본 온라인 서점 e-hon 해킹 — 회원 약 300만 명 정보 유출 가능성",
    "summary": "일본 전국 서점 네트워크와 연계된 온라인 도서 판매 플랫폼 e-hon 운영사 도한(TOHAN)은 2026년 12월 18일 공식 공지를 통해 외부인의 무단 접근으로 회원정보가 추출된 흔적을 확인했다고 밝혔습니다. 침해 사고는 12월 14일 발생했으며, 유출 가능성이 있는 개인정보는 회원 이름, 주소, 전화번호, 생년월일, 성별, 이메일, 로그인 비밀번호입니다. 현재까지 파악된 잠재적 피해 대상은 약 300만 명이지만 실제 외부로 반출된 규모는 확정되지 않았고, 비밀번호의 암호화 여부와 구체적인 공격 경위도 추가 확인이 필요합니다. 회사는 추가 피해 방지를 위해 온라인 서비스 운영을 중단하고 사고 원인과 피해 범위를 조사하고 있으며, 일본 개인정보보호위원회와 경찰에도 관련 사실을 보고했습니다. 로그인 비밀번호가 유출 가능 항목에 포함된 만큼 동일한 비밀번호를 다른 서비스에서 사용하는 회원은 비밀번호를 변경하도록 권고했습니다.",
    "vector": block("외부인의 무단 접근 — 12-14 온라인 서비스 회원정보 추출 흔적 확인", u, TODAY),
    "cause": block("공격 경위·악용 취약점 미공개 — 비밀번호 암호화 여부도 추가 확인 필요", u, TODAY),
    "impact": block("잠재 피해 약 300만 명(실제 반출 규모 미확정). 회원 이름·주소·전화번호·생년월일·성별·이메일·로그인 비밀번호", u, TODAY),
    "remediation": block("온라인 서비스 운영 중단·원인 및 피해 범위 조사, 일본 개인정보보호위원회·경찰 보고, 비밀번호 변경 권고", u, TODAY),
    "occurred_date": "2026-12-14",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-18",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-20 14:22, 우진영 기자) 보도를 직접 열람했습니다. 도한(TOHAN) 공식 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생일·유출 가능 항목·잠재 피해 규모는 보도에 인용된 도한 공지를 근거로 삼았습니다. 인지일과 실제 반출 규모는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "e-hon 외부 무단 접근", "2026-12-14", "회원정보 추출 흔적 확인, 유출 가능 항목은 이름·주소·전화번호·생년월일·성별·이메일·비밀번호", u),
        stage("disclosed", "공식 공지·개인정보보호위원회·경찰 보고", "2026-12-18", "온라인 서비스 운영 중단·조사, 잠재 피해 약 300만 명, 비밀번호 변경 권고", u),
    ],
    "sources": [press_src("데일리시큐 — 일본 온라인 서점 'e-hon' 해킹…회원 300만명 개인정보 유출 가능성", u, "2026-12-20")],
    "aliases": ["e-hon", "이혼", "도한", "TOHAN", "e-hon 해킹"],
})

# 3) 돈키호테 그룹 PPIH — 전자결제 마지카 서버 해킹
u = "https://www.dailysecu.com/news/articleView.html?idxno=210379"
NEW.append({
    "incident_id": "ppih-majica-2026",
    "org": "팬퍼시픽 인터내셔널 홀딩스(PPIH·돈키호테 그룹)",
    "org_en": "Pan Pacific International Holdings (PPIH)",
    "region": "overseas",
    "country": "JP",
    "industry": "유통·전자결제",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. PPIH와 금융서비스 계열사가 2026-12-18 공식 공지에서 밝힌 내용을 전한 데일리시큐 보도(2026-12-20 13:57)로 확인했습니다.",
    "vector_type": "web",
    "headline": "돈키호테 그룹 전자결제 '마지카' 서버 해킹 — 고객 상담 기록 약 74만8,515건 유출",
    "summary": "일본 대형 할인점 돈키호테를 운영하는 팬퍼시픽 인터내셔널 홀딩스(PPIH)의 전자화폐 서비스 마지카(majica) 서버가 외부 공격을 받아 고객 상담 기록·회원정보·거래업체 정보 일부가 유출됐습니다. PPIH와 금융서비스 계열사는 2026년 12월 18일 공식 공지를 통해 12월 16일 마지카 서버에 대한 비인가 접근을 탐지하고 복수의 데이터베이스 무단 접근을 확인했다고 밝혔습니다. 고객 상담 기록 관련 피해 규모는 총 74만8,515건으로, 항목별로는 전화번호 56만6,967건, 이름 26만1,457건, 마지카 회원번호 25만6,815건, 이메일 12만4,181건, 주소 2만6,654건, 생년월일 2만4,894건, 비자(VISA) 선불카드 번호 1,212건, 은행 계좌번호 582건, 신용카드 번호 547건, 여권번호 169건입니다. 항목별 건수에는 중복이 포함되며 신용카드 보안코드·유효기간·여권 사진은 유출 항목에 포함되지 않았습니다. 별도로 캠페인 관리 시스템에 저장된 마지카 회원번호 36건과 거래업체 645개사 담당자의 이름·전화번호·이메일도 유출됐습니다. 회사는 공격자가 서버의 보안 취약점을 악용해 내부 시스템에 침입한 것으로 보고 있으나 구체적인 취약점, 최초 침입 시점, 공격 주체는 공개하지 않았습니다. PPIH는 16일 서버를 중단하고 비정상적인 통신을 차단했으며, 접근 권한과 운영 체계 재검토, 보안 모니터링 강화 및 취약점 진단을 실시할 방침입니다. 한국인 고객의 피해 여부는 공개된 자료에서 확인되지 않았습니다.",
    "vector": block("마지카 서버 보안 취약점 악용 추정 — 복수 데이터베이스 무단 접근", u, TODAY),
    "cause": block("서버 보안 취약점 악용으로 판단(구체적 취약점·최초 침입 시점·공격 주체 미공개)", u, TODAY),
    "impact": block("고객 상담 기록 74만8,515건(전화번호 56만6,967·이름 26만1,457·회원번호 25만6,815·이메일 12만4,181·주소 2만6,654·생년월일 2만4,894·VISA 선불카드 1,212·계좌 582·신용카드 547·여권 169, 중복 포함). 거래업체 645개사 담당자 정보·마지카 회원번호 36건 별도 유출. 한국인 피해 여부 미확인", u, TODAY),
    "remediation": block("12-16 서버 중단·비정상 통신 차단, 접근 권한·운영 체계 전면 재검토, 보안 모니터링·취약점 진단 예정, 대상 고객 개별 통지 예정", u, TODAY),
    "occurred_date": "2026-12-16",
    "occurred_precision": "day",
    "discovered_date": "2026-12-16",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-18",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-20 13:57, 우진영 기자) 보도를 직접 열람했습니다. PPIH·계열사 공식 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "탐지·공지일과 유출 항목·건수는 보도에 인용된 PPIH 공지를 근거로 삼았습니다. 최초 침입 시점과 공격 주체는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "마지카 서버 비인가 접근 탐지·서버 중단", "2026-12-16", "복수 데이터베이스 무단 접근 확인, 비정상 통신 차단", u),
        stage("disclosed", "공식 공지·유출 규모 공개", "2026-12-18", "고객 상담 기록 74만8,515건·거래업체 645개사 정보 유출, 개별 통지 예정", u),
    ],
    "sources": [press_src("데일리시큐 — 일본 돈키호테 그룹 전자결제 서비스 해킹…고객정보 약 75만건 유출", u, "2026-12-20")],
    "aliases": ["돈키호테", "PPIH", "마지카", "majica", "돈키호테 해킹"],
})

# 4) 도쿄전력 위탁 법률사무소 — 핵물질 방호 독립검증위 설문 대상자 정보 유출
u = "https://www.dailysecu.com/news/articleView.html?idxno=210381"
NEW.append({
    "incident_id": "tepco-law-firm-2026",
    "org": "도쿄전력홀딩스(TEPCO) 위탁 법률사무소(나가시마·오노·츠네마츠)",
    "org_en": "Tokyo Electric Power Company Holdings (TEPCO)",
    "region": "overseas",
    "country": "JP",
    "industry": "에너지·전력",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 도쿄전력이 2026-12-18 공식 공지에서 밝힌 내용을 전한 데일리시큐 보도(2026-12-20 14:16)로 확인했습니다.",
    "vector_type": "web",
    "headline": "도쿄전력 위탁 법률사무소 해킹 — 핵물질 방호 독립검증위 설문 대상자 이름·이메일 유출",
    "summary": "도쿄전력홀딩스(TEPCO)가 업무를 위탁한 나가시마·오노·츠네마츠 법률사무소 시스템이 외부 공격을 받아 핵물질 방호 관련 독립검증위원회 설문조사 대상자의 개인정보가 유출됐습니다. 도쿄전력은 2026년 12월 18일 공식 공지를 통해 유출 정보가 2021년 6월 설치한 핵물질 방호에 관한 독립검증위원회가 같은 해 7월부터 8월까지 진행한 설문조사 대상자의 이름과 이메일이라고 밝혔습니다. 설문 응답 내용의 유출은 확인되지 않았고 전체 피해 인원은 공개되지 않았습니다. 해당 법률사무소는 11월 9일 밤부터 10일 새벽까지 외부 업체가 제공한 공통 플랫폼 기반의 웹 애플리케이션 시스템 4개가 취약점으로 침해됐다고 11월 20일 발표했습니다. 피해 시스템은 뉴스레터·세미나 회원 사이트, 전직 구성원 대상 사이트, 변호사 채용 사이트, 대량 이메일 발송 시스템이며, 11월 10일 오전 침해 사실을 확인하고 운영을 중단했습니다. 일반 법률 사건 처리 시스템에서는 무단 접근이나 정보 유출이 확인되지 않았고, 원자력발전소 운영 시스템·핵물질 방호 기술자료 침해도 이번 발표에서 확인되지 않았습니다. 도쿄전력은 대상자에게 순차적으로 개별 통지하고 위탁업체에 재발 방지 대책을 요구하고 정보관리 체계를 강화할 방침입니다.",
    "vector": block("외부 업체 제공 공통 플랫폼 기반 웹 애플리케이션 시스템 4개 취약점 침해(위탁 법률사무소)", u, TODAY),
    "cause": block("외부 업체 공통 플랫폼 기반 웹 애플리케이션 취약점 — 구체적 결함 유형은 미공개", u, TODAY),
    "impact": block("핵물질 방호 독립검증위원회 2021년 7~8월 설문조사 대상자의 이름·이메일. 설문 응답 유출 미확인, 전체 피해 인원 미공개", u, TODAY),
    "remediation": block("11-10 침해 확인 후 해당 시스템 운영 중단, 도쿄전력 대상자 순차 개별 통지, 위탁업체 재발 방지 요구·정보관리 체계 강화", u, TODAY),
    "occurred_date": "2026-11-09",
    "occurred_precision": "day",
    "discovered_date": "2026-11-10",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-18",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-20 14:16, 우진영 기자) 보도를 직접 열람했습니다. 도쿄전력·법률사무소 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "침해·확인 시각, 1차 발표일(11-20), 대상 설문 기간·항목은 보도에 인용된 법률사무소·도쿄전력 발표를 근거로 삼았습니다. 전체 피해 인원은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "법률사무소 웹 애플리케이션 시스템 4개 침해", "2026-11-09", "11-09 밤~11-10 새벽 외부 업체 공통 플랫폼 기반 시스템 취약점 침해", u),
        stage("noticed", "침해 사실 확인·시스템 운영 중단", "2026-11-10", "일반 법률 사건 처리 시스템의 무단 접근·유출은 미확인", u),
        stage("disclosed", "법률사무소 1차 발표", "2026-11-20", "외부 업체 공통 플랫폼 기반 웹 애플리케이션 4개 시스템 침해 발표", u),
        stage("notified", "도쿄전력 공식 공지·개별 통지", "2026-12-18", "핵물질 방호 독립검증위 설문 대상자 이름·이메일 유출 확인, 위탁업체 재발 방지 요구", u),
    ],
    "sources": [press_src("데일리시큐 — 일본 도쿄전력 위탁 법률사무소 해킹…핵물질 방호 조사 대상자 개인정보 유출", u, "2026-12-20")],
    "aliases": ["도쿄전력", "TEPCO", "나가시마·오노·츠네마츠", "핵물질 방호 독립검증위원회", "도쿄전력 해킹"],
})

# 5) 노지마 — 일본 가전유통, 고객정보 최대 1,848만건 유출
u = "https://www.dailysecu.com/news/articleView.html?idxno=210380"
NEW.append({
    "incident_id": "nojima-2026",
    "org": "노지마(Nojima)",
    "org_en": "Nojima Corporation",
    "region": "overseas",
    "country": "JP",
    "industry": "가전 유통",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 노지마가 2026-12-18 공식 공지에서 밝힌 내용을 전한 데일리시큐 보도(2026-12-20 14:10 입력, 14:12 갱신)로 확인했습니다.",
    "vector_type": "system",
    "headline": "일본 가전유통 노지마 해킹 — 고객정보 최대 1,848만건·직원 398명 정보 유출",
    "summary": "일본 대형 가전제품 유통기업 노지마(Nojima)가 해킹 공격을 받아 최대 1,848만건의 고객정보와 직원 398명의 개인정보가 유출됐습니다. 노지마는 2026년 12월 18일 공식 공지를 통해 12월 16일 내부 데이터 분석 시스템에 대한 외부인의 비인가 접근을 탐지해 즉시 접속을 차단했고, 17일 조사 과정에서 개인정보 유출 사실을 확인했다고 밝혔습니다. 유출된 고객정보는 노지마 모바일 회원의 이메일, 생년월일, 성별, 우편번호 및 일부 주소, 포인트카드 번호이며 고객의 이름·전화번호·상세 주소·신용카드 정보·로그인 비밀번호는 유출 항목에 포함되지 않았습니다. 직원 398명의 이름, 판매원 식별코드, 소속 매장, 사내 이메일, 암호화된 비밀번호도 유출됐습니다. 회사는 외부 접근을 차단하고 보안 조치를 강화했으며 내부 정보관리 체계 전반을 재검토하고 있고, 일본 개인정보보호위원회 등 관계기관 보고와 경찰 상담을 순차적으로 진행할 방침입니다. 현재까지 구체적인 2차 피해는 확인되지 않았고 모바일 서비스와 애플리케이션 운영에는 영향이 없다고 회사는 설명했습니다. 공격에 이용된 취약점과 구체적인 침입 경위는 공개되지 않았습니다.",
    "vector": block("내부 데이터 분석 시스템에 대한 외부인 비인가 접근 — 즉시 접속 차단", u, TODAY),
    "cause": block("침입 경위·악용 취약점 미공개 — 조사 지속", u, TODAY),
    "impact": block("고객정보 최대 1,848만건(이메일·생년월일·성별·우편번호 및 일부 주소·포인트카드 번호)과 직원 398명 정보(이름·판매원 식별코드·소속 매장·사내 이메일·암호화된 비밀번호). 이름·전화번호·상세 주소·신용카드 정보·로그인 비밀번호는 미포함", u, TODAY),
    "remediation": block("외부 접근 차단·보안 조치 강화·내부 정보관리 체계 재검토, 일본 개인정보보호위원회 등 관계기관 보고·경찰 상담 예정, 피싱 주의 당부", u, TODAY),
    "occurred_date": "2026-12-16",
    "occurred_precision": "day",
    "discovered_date": "2026-12-16",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-18",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-20 14:10 입력, 14:12 갱신, 우진영 기자) 보도를 직접 열람했습니다. 노지마 공식 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "탐지·확인·공지일과 유출 항목·규모는 보도에 인용된 노지마 공지를 근거로 삼았습니다. 침입 경위·취약점은 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "내부 데이터 분석 시스템 비인가 접근 탐지·접속 차단", "2026-12-16", "외부인의 비인가 접근 탐지 후 즉시 접속 차단", u),
        stage("confirmed", "개인정보 유출 사실 확인", "2026-12-17", "조사 과정에서 고객정보·직원 398명 정보 유출 확인", u),
        stage("disclosed", "공식 공지·기관 보고 예정", "2026-12-18", "보안 조치 강화·정보관리 체계 재검토, 일본 개인정보보호위원회 보고·경찰 상담 예정", u),
    ],
    "sources": [press_src("데일리시큐 — 일본 가전유통 대기업 노지마 해킹…고객정보 최대 1,848만건 유출", u, "2026-12-20")],
    "aliases": ["노지마", "Nojima", "노지마 해킹", "노지마 개인정보 유출"],
})

# 6) 님블바이츠 '슈퍼비' — 게임 서버 해킹
u = "https://www.dailysecu.com/news/articleView.html?idxno=210376"
NEW.append({
    "incident_id": "nimblebites-super-b-2026",
    "org": "님블바이츠(슈퍼비)",
    "org_en": "Nimblebites (Super-B)",
    "region": "domestic",
    "country": "KR",
    "industry": "게임",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 님블바이츠가 2026-12-17 개인정보 유출 사실을 공지하고 12-18 안내 대상을 확대한 내용을 전한 데일리시큐 보도(2026-12-20 13:08 입력, 13:10 갱신)로 확인했습니다.",
    "vector_type": "system",
    "headline": "게임 '슈퍼비' 서버 해킹 — 스팀·에픽 계정 정보, 암호화폐 지갑 주소·채팅·결제정보 유출",
    "summary": "국내 게임 개발사 님블바이츠(Nimblebites)가 운영하는 게임 슈퍼비(Super-B) 서버가 외부 공격을 받아 이용자 개인정보가 유출됐습니다. 회사는 2026년 12월 17일 개인정보 유출 사실을 공지하고 18일 유출 안내 대상 범위를 12월 16일까지 슈퍼비 계정을 생성한 모든 이용자로 확대했습니다. 회사에 따르면 12월 12일 오후부터 16일 공격 차단 전까지 게임 서버에 저장된 개인정보가 외부로 유출됐으며 16일 유출 사실을 확인했습니다. 유출 항목은 스팀(Steam) 또는 에픽게임즈(Epic Games) 계정 고유번호와 표시 이름, 게임 닉네임, 국가·언어 설정, 게임 접속 IP 주소·접속 일시이며, 관련 기능을 이용한 경우 암호화폐 지갑 주소, 게임 내 채팅 내용, 주문번호, 결제대행사 이용자 번호, 구매 상품, 결제 금액·일시도 포함됐습니다. 회사는 이용자 비밀번호와 신용카드 정보, 은행 계좌정보는 서버에 저장하지 않아 유출되지 않았다고 밝혔으며 전체 피해 인원은 공개하지 않았습니다. 님블바이츠는 사고 확인 후 공격에 악용된 기능의 외부 호출을 제한하고 공격자 접속을 차단했으며, 데이터베이스 비밀번호와 서버 접근 키를 교체하고 17일 한국인터넷진흥원(KISA)에 신고했습니다. 이용자에게 2단계 인증 활성화와 암호화폐 지갑 복구 문구·개인 키 제공 금지, 출처 불분명한 서명 요청 승인 주의를 당부했습니다.",
    "vector": block("외부 공격 — 공격에 악용된 기능의 외부 호출 제한·공격자 접속 차단", u, TODAY),
    "cause": block("악용된 기능의 정확한 결함·침해 경위 미공개 — 조사 중", u, TODAY),
    "impact": block("12-16까지 슈퍼비 계정 생성 이용자(전체 인원 미공개). 스팀·에픽 계정 고유번호·표시 이름, 게임 닉네임, 국가·언어 설정, 접속 IP·일시. 관련 기능 이용자는 암호화폐 지갑 주소·채팅·주문번호·결제대행사 이용자 번호·구매 상품·결제 금액·일시 추가. 비밀번호·신용카드·계좌정보는 미유출", u, TODAY),
    "remediation": block("악용 기능 외부 호출 제한·공격자 접속 차단, DB 비밀번호·서버 접근 키 교체, 12-17 KISA 신고, 2단계 인증·지갑 키 보호 당부, 추가 조사·공지 예정", u, TODAY),
    "occurred_date": "2026-12-12",
    "occurred_precision": "day",
    "discovered_date": "2026-12-16",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-17",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-20 13:08 입력, 13:10 갱신, 길민권 기자) 보도를 직접 열람했습니다. 님블바이츠 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 기간·유출 항목·조치는 보도에 인용된 회사 공지를 근거로 삼았습니다. 정확한 공격 경위와 전체 피해 인원은 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "게임 서버 외부 공격·개인정보 유출", "2026-12-12", "12-12 오후~12-16 공격 차단 전까지 서버 저장 개인정보 유출", u),
        stage("noticed", "유출 사실 확인·공격 차단", "2026-12-16", "악용 기능 외부 호출 제한, 공격자 접속 차단", u),
        stage("disclosed", "유출 공지·KISA 신고", "2026-12-17", "DB 비밀번호·서버 접근 키 교체, KISA 침해사고 신고, 2단계 인증 당부", u),
        stage("updated", "유출 안내 대상 범위 확대", "2026-12-18", "12-16까지 계정 생성한 모든 이용자로 안내 대상 확대", u),
    ],
    "sources": [press_src("데일리시큐 — 님블바이츠 '슈퍼비' 게임 서버 해킹…암호화폐 지갑 주소·채팅·결제정보 유출", u, "2026-12-20")],
    "aliases": ["님블바이츠", "Nimblebites", "슈퍼비", "Super-B", "슈퍼비 해킹"],
})


def main():
    with open(DATA_PATH, encoding="utf-8") as f:
        data = json.load(f)
    incidents = data["incidents"]
    existing = {i["incident_id"] for i in incidents}
    added = []
    for inc in NEW:
        if inc["incident_id"] in existing:
            print("  [skip] 이미 있음: %s" % inc["incident_id"])
            continue
        incidents.append(inc)
        added.append(inc["incident_id"])

    # 집계 갱신
    breach = sum(1 for i in incidents if i["incident_category"] == "breach")
    regulatory = sum(1 for i in incidents if i["incident_category"] == "regulatory")
    domestic = sum(1 for i in incidents if i["region"] == "domestic")
    overseas = sum(1 for i in incidents if i["region"] == "overseas")
    meta = data["meta"]
    meta["description"] = (
        "기관·기업 공지와 공시, 교차 확인한 보도로 확인된 국내외 침해사고 %d건과 "
        "규제·이전 위반 사례 %d건(합계 %d건, 국내 %d건·해외 %d건), 그리고 일일 공시 수집 결과를 함께 보는 아카이브."
        % (breach, regulatory, len(incidents), domestic, overseas)
    )
    meta["curated_checked_on"] = TODAY
    note = meta.get("curated_note") or ""
    note = note.replace("수록 380건은 2026-12-20까지", "수록 %d건은 %s까지" % (len(incidents), TODAY))
    meta["curated_note"] = note

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("-> 추가 %d건: %s" % (len(added), ", ".join(added)))
    print("-> 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (len(incidents), breach, regulatory, domestic, overseas))


if __name__ == "__main__":
    main()
