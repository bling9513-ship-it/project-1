# -*- coding: utf-8 -*-
"""2026-12-22 보안사고 아카이브 확충 — 원문 대조로 확인된 신규 사고만 추가한다.

추가 원칙
  - 원문(기사·기관 공개 문서)을 직접 열람해 확인된 사실만 적는다.
  - 확인되지 않은 날짜·규모·원인은 비우고 '미확인'으로 둔다.
  - 언론 보도 단계만 확인된 건은 evidence_level='press_unconfirmed', sources는 '언론'만.
  - 일반 취약점 경보·제품 홍보·단순 지원사업 공지·공식 확인 전 '주장'만 있는 건은 넣지 않는다.
"""
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "incidents_data.json")
TODAY = "2026-12-22"


def stage(key, label, date, detail, url, date_label=None):
    return {
        "key": key,
        "label": label,
        "date": date,
        "date_label": date_label if date_label is not None else (date or "미확인"),
        "detail": detail,
        "source_url": url,
    }


def block(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


def press_src(label, url, date, kind="언론"):
    return {"label": label, "url": url, "date": date, "kind": kind}


NEW = []

# 1) 메가존 호스팅케이알 — 도메인 소유자·관리자 변경 신청 고객 정보 유출
u = "https://www.dailysecu.com/news/articleView.html?idxno=210411"
NEW.append({
    "incident_id": "hostingkr-2026",
    "org": "메가존 호스팅케이알(호스팅케이알)",
    "org_en": "Megazone HostingKR",
    "region": "domestic",
    "country": "KR",
    "industry": "도메인 등록·웹호스팅",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 호스팅케이알이 공식 홈페이지에 게재한 개인정보 유출 안내·사과문 내용을 전한 데일리시큐 보도(2026-12-22 02:26)로 확인했습니다.",
    "vector_type": "web",
    "headline": "도메인 소유자·관리자 변경 신청 고객 정보 유출 — 이름·이메일·도메인명 노출",
    "summary": "국내 도메인 등록·관리 및 웹호스팅 서비스 업체인 메가존 호스팅케이알(호스팅케이알)은 2026년 12월 17일 외부의 불법적인 접근 시도가 있었고, 조사 결과 도메인 소유자 및 관리자 변경을 신청한 일부 고객의 정보가 외부로 유출된 사실을 확인했습니다. 회사는 최근 공식 홈페이지에 개인정보 유출 사실 안내와 사과문을 게시했습니다. 유출된 개인정보는 이름, 이메일, 도메인명 등 3개 항목이며, 회사는 해당 변경 신청 과정에서 다른 개인정보를 수집하지 않아 전화번호·계좌번호·비밀번호 등은 유출되지 않았다고 설명했습니다. 전체 피해 고객 수, 구체적인 침입 경로, 최초 침해·인지 시각, 개인정보보호위원회·한국인터넷진흥원(KISA) 신고 여부는 공개되지 않았습니다. 회사는 외부 접근 시도를 인지한 직후 접속 경로 차단과 긴급 보안 패치를 실시하고 정확한 사고 경위와 유출 범위를 조사 중이며, 피해 고객에게 유출 항목 등을 이메일로 개별 통지하고 있습니다. 또한 자사를 사칭한 이메일과 출처가 불분명한 링크에 주의하고 도메인 무단 이전 방지를 위한 도메인 잠금(Lock) 설정을 권고했습니다. 실제 도메인 탈취나 DNS 설정 변조가 발생했는지는 확인되지 않았습니다.",
    "vector": block("외부의 불법적인 접근 시도 — 도메인 소유자·관리자 변경 신청 고객 정보 유출(구체 경로 미공개)", u, TODAY),
    "cause": block("구체적인 침입 경로·악용 취약점 미공개 — 조사 중", u, TODAY),
    "impact": block("도메인 소유자·관리자 변경을 신청한 일부 고객(전체 규모 미공개). 이름·이메일·도메인명 3개 항목 유출, 전화번호·계좌번호·비밀번호 등은 미유출(변경 신청 과정에서 미수집)", u, TODAY),
    "remediation": block("접근 경로 차단·긴급 보안 패치, 경위·유출 범위 조사, 피해 고객 이메일 개별 통지, 피싱 주의·도메인 잠금 설정 권고", u, TODAY),
    "occurred_date": "2026-12-17",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": None,
    "disclosed_precision": "unknown",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-22 02:26, 길민권 기자) 보도를 직접 열람했습니다. 호스팅케이알 공식 홈페이지 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "외부 접근 시도 인지일·유출 항목·조치는 보도에 인용된 공지를 근거로 삼았습니다. 공지 게시일, 인지 시각, 전체 피해 규모, 기관 신고 여부는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "외부 불법 접근 시도", "2026-12-17", "외부의 불법적인 접근 시도, 도메인 소유자·관리자 변경 신청 일부 고객 정보 유출 확인", u),
        stage("response", "경로 차단·긴급 패치·개별 통지", "", "접속 경로 차단·긴급 보안 패치, 경위·범위 조사, 피해 고객 이메일 통지, 도메인 잠금·피싱 주의 권고", u),
    ],
    "sources": [press_src("데일리시큐 — 메가존 호스팅케이알 해킹…고객 이름·이메일·도메인 정보 유출", u, "2026-12-22")],
    "aliases": ["호스팅케이알", "HostingKR", "메가존 호스팅케이알", "메가존", "호스팅케이알 해킹"],
})

# 2) 현대차증권 — 홈페이지 비로그인 조회 서비스 비정상 접속
u = "https://www.boannews.com/news/articleView.html?idxno=148140"
NEW.append({
    "incident_id": "hyundai-motor-securities-2026",
    "org": "현대차증권",
    "org_en": "Hyundai Motor Securities",
    "region": "domestic",
    "country": "KR",
    "industry": "증권·금융투자",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 현대차증권 배형근 대표 명의 공지(2026-12-21) 내용을 전한 보안뉴스 보도(2026-12-21 15:15)로 확인했습니다.",
    "vector_type": "web",
    "headline": "홈페이지 비로그인 조회 서비스 반복 비정상 접속 — 고객 10개 항목 정보 유출, 외부 IP 차단",
    "summary": "현대차증권은 2026년 12월 21일 배형근 대표 명의 공지를 통해 12월 19일 오후 3시 30분 고객 정보 유출 정황을 확인했다고 밝혔습니다. 회사 홈페이지 비로그인 조회 서비스에 외부로부터 단시간 내 반복적인 비정상 접속 시도가 발생한 것으로 파악됐습니다. 현재까지 확인된 유출 정보는 ID, 계좌번호, 성명(한글·영문), 생년월일, 휴대전화번호, 자택전화번호, 자택상세주소, 이메일, 암호화된 실명번호, 암호화된 계좌비밀번호 등 10개 항목으로 고객마다 다르며, 대상자에게는 문자로 개별 안내했습니다. 회사는 이번 유출 정보만으로는 별도 금융거래를 할 수 없는 것으로 확인됐다고 설명했습니다. 현대차증권은 전사적 비상체계를 가동해 외부 IP를 차단하고 관련 서비스를 중단하는 등 긴급 조치를 마쳤으며, 유사 사례를 막을 대책과 고객 보상안을 최대한 이른 시일 내 마련할 방침입니다. 회사는 계좌비밀번호가 복호화할 수 없는 암호화 상태라는 설명과 별개로 계좌비밀번호 변경을 권장했고, 현대차증권을 사칭한 전화·이메일·문자(스미싱·피싱)에 주의하도록 당부했습니다. 전체 피해 인원과 구체적인 침입 경로는 공개되지 않았습니다.",
    "vector": block("홈페이지 비로그인 조회 서비스에 외부로부터 단시간 내 반복적 비정상 접속", u, TODAY),
    "cause": block("비로그인 조회 서비스 반복 접속 경로·악용 취약점 미공개", u, TODAY),
    "impact": block("고객마다 유출 항목 다름(전체 인원 미공개). ID·계좌번호·성명(한글·영문)·생년월일·휴대전화번호·자택전화번호·자택상세주소·이메일·암호화 실명번호·암호화 계좌비밀번호 10개 항목. 유출 정보만으로 별도 금융거래 불가로 회사 확인", u, TODAY),
    "remediation": block("전사 비상체계 가동·외부 IP 차단·관련 서비스 중단, 문자 개별 안내, 재발 방지 대책·고객 보상안 마련 예정, 계좌비밀번호 변경·피싱 주의 권고", u, TODAY),
    "occurred_date": "2026-12-19",
    "occurred_precision": "day",
    "discovered_date": "2026-12-19",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-21",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-21 15:15, 조재호 기자) 보도를 직접 열람했습니다. 현대차증권 대표 명의 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "확인 시각·유출 항목·조치는 보도에 인용된 대표 공지를 근거로 삼았습니다. 전체 피해 인원·정확한 침입 경로는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "비로그인 조회 서비스 반복 비정상 접속", "2026-12-19", "외부로부터 단시간 내 반복적 비정상 접속 시도, 고객 정보 유출", u),
        stage("noticed", "유출 정황 확인·긴급 차단", "2026-12-19", "오후 3시 30분 유출 정황 확인, 전사 비상체계·외부 IP 차단·관련 서비스 중단", u),
        stage("disclosed", "대표 명의 공지·개별 안내", "2026-12-21", "유출 10개 항목 공개, 문자 개별 안내, 계좌비밀번호 변경·보상안 예고", u),
    ],
    "sources": [press_src("보안뉴스 — 현대차증권, 외부 해킹 시도로 개인정보 유출... 긴급 차단·보상 추진", u, "2026-12-21")],
    "aliases": ["현대차증권", "Hyundai Motor Securities", "현대차증권 해킹", "현대차증권 개인정보 유출"],
})

# 3) 비트윈 — 데이터 저장소 무단 접근
u = "https://www.dailysecu.com/news/articleView.html?idxno=210410"
NEW.append({
    "incident_id": "between-2026",
    "org": "비트윈(디엘티파트너스)",
    "org_en": "Between (DLT Partners)",
    "region": "domestic",
    "country": "KR",
    "industry": "커플·커뮤니케이션 앱",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 운영사 디엘티파트너스가 2026-12-18 공식 공지에서 밝힌 내용을 전한 데일리시큐 보도(2026-12-21 19:51)로 확인했습니다.",
    "vector_type": "system",
    "headline": "데이터 저장소 무단 접근 — 계정 상태·이용·구매 정보 유출, KISA 신고",
    "summary": "커플 전용 모바일 앱 비트윈(Between)을 운영하는 디엘티파트너스는 2026년 12월 18일 공식 공지를 통해 외부 공격자가 데이터 저장소에 무단으로 접근해 이용자 정보가 유출된 사실을 확인했다고 밝혔습니다. 유출은 12월 15일 오후 1시경부터 오후 5시경 사이에 발생했으며 회사는 같은 날 오후 2시 24분 사고를 인지했습니다. 현재까지 회사가 공개한 유출 항목은 계정 상태와 서비스 이용 및 구매 관련 정보이며, 전체 피해 인원과 구체적인 침입 경로는 공개되지 않았습니다. 회사는 사고 당일 공격자의 IP와 해당 데이터 저장소에 대한 외부 접근을 차단했고, 12월 16일 한국인터넷진흥원(KISA)에 신고해 피해 이용자에게 이메일로 개별 통지했습니다. 비트윈은 연인 간 채팅, 사진 공유, 기념일 관리, 일정 기록 기능을 제공하는 커플 전용 플랫폼으로 구글플레이 기준 누적 다운로드 1,000만 건 이상을 기록하고 있습니다. 사진과 채팅 내용의 유출 여부는 회사 공식 공지에서 별도로 밝히지 않았습니다.",
    "vector": block("외부 공격자의 데이터 저장소 무단 접근 — 공격자 IP·외부 접근 차단", u, TODAY),
    "cause": block("구체적인 침입 경로·악용 취약점 미공개", u, TODAY),
    "impact": block("계정 상태, 서비스 이용 및 구매 관련 정보. 전체 피해 인원 미공개, 사진·채팅 내용 유출 여부는 공지에 미언급", u, TODAY),
    "remediation": block("12-15 공격자 IP·데이터 저장소 외부 접근 차단, 12-16 KISA 신고, 이메일 개별 통지, 정보보호 체계·재발 방지 강화", u, TODAY),
    "occurred_date": "2026-12-15",
    "occurred_precision": "day",
    "discovered_date": "2026-12-15",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-18",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-21 19:51, 길민권 기자) 보도를 직접 열람했습니다. 디엘티파트너스 공식 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 시각·인지 시각·유출 항목·조치는 보도에 인용된 공지 내용을 근거로 삼았습니다. 전체 피해 인원·구체적인 침입 경로는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "데이터 저장소 외부 무단 접근", "2026-12-15", "오후 1시경~오후 5시경 이용자 정보 유출", u),
        stage("noticed", "사고 인지·접근 차단", "2026-12-15", "오후 2시 24분 인지, 공격자 IP·데이터 저장소 외부 접근 차단", u),
        stage("reported", "KISA 신고·개별 통지", "2026-12-16", "한국인터넷진흥원(KISA) 신고, 피해 이용자 이메일 개별 통지", u),
        stage("disclosed", "공식 공지·사과", "2026-12-18", "유출 사실 공지·사과, 재발 방지·정보보호 체계 강화 예고", u),
    ],
    "sources": [press_src("데일리시큐 — 커플 앱 ‘비트윈’ 해킹…이용자 개인정보 유출", u, "2026-12-21")],
    "aliases": ["비트윈", "Between", "디엘티파트너스", "비트윈 해킹"],
})

# 4) 노는법 — 관리자 계정 탈취 후 운영 서버 침입
u = "https://www.dailysecu.com/news/articleView.html?idxno=210409"
NEW.append({
    "incident_id": "noneunbeop-2026",
    "org": "노는법(바바그라운드)",
    "org_en": "Noneunbeop (Baba Ground)",
    "region": "domestic",
    "country": "KR",
    "industry": "로컬 여행 플랫폼",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 운영사 바바그라운드가 2026-12-19 공식 발표한 내용을 전한 데일리시큐 보도(2026-12-21 19:48)로 확인했습니다.",
    "vector_type": "credential",
    "headline": "관리자 계정 탈취 후 운영 서버 침입 — 주민등록번호·환불계좌 등 고객 정보 유출",
    "summary": "로컬 여행 서비스 노는법을 운영하는 바바그라운드는 2026년 12월 19일 외부 해킹 공격으로 고객 개인정보가 유출됐다고 공식 밝혔습니다. 회사에 따르면 공격자는 12월 16일 오후부터 17일 낮 사이 외부에서 접근 가능한 시스템의 관리자 계정을 탈취한 뒤 운영 서버에 침입해 고객 정보를 무단으로 조회했습니다. 유출된 정보는 이메일, 이름, 휴대전화번호, 생년월일, 성별, 주소, 본인확인정보(CI·DI), 닉네임, 간편로그인 정보와 예약·결제 내역, 고객 문의 내용, 일부 고객의 환불계좌 등입니다. 특히 2025년 4월부터 9월까지 접수된 일부 예약 건에서는 여행자보험 가입을 위해 수집한 참가자의 주민등록번호도 유출됐습니다. 회사 측은 현재까지 비밀번호와 신용카드 번호는 유출되지 않은 것으로 파악했습니다. 바바그라운드는 12월 17일 오전 11시경 사고를 인지하고 공격 경로 차단, 관리자 권한 회수, 서버 보안 키 교체, 전체 회원 로그아웃 등의 긴급 보안조치를 실시했습니다. 또 개인정보보호위원회와 한국인터넷진흥원(KISA)에 사고를 신고하고 피해 고객에게 문자와 이메일로 개별 통지하고 있으며, 주민등록번호는 관계기관 조사·협의가 종료되는 대로 파기할 방침입니다. 전체 개인정보 유출 규모와 관리자 계정이 탈취된 구체적인 경위는 아직 공개되지 않았습니다.",
    "vector": block("외부에서 접근 가능한 시스템의 관리자 계정 탈취 후 운영 서버 침입", u, TODAY),
    "cause": block("관리자 계정 탈취 경위·악용 취약점 미공개 — 추가 조사 중", u, TODAY),
    "impact": block("이메일·이름·휴대전화번호·생년월일·성별·주소·본인확인정보(CI·DI)·닉네임·간편로그인 정보, 예약·결제 내역, 고객 문의 내용, 일부 고객 환불계좌. 2025-04~09 예약 건 일부 참가자 주민등록번호 포함. 비밀번호·신용카드 번호는 미유출. 전체 규모 미공개", u, TODAY),
    "remediation": block("12-17 사고 인지 후 공격 경로 차단·관리자 권한 회수·서버 보안 키 교체·전체 회원 로그아웃, 개인정보위·KISA 신고, 문자·이메일 개별 통지, 주민등록번호 파기 예정", u, TODAY),
    "occurred_date": "2026-12-16",
    "occurred_precision": "day",
    "discovered_date": "2026-12-17",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-19",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-21 19:48, 길민권 기자) 보도를 직접 열람했습니다. 바바그라운드 공식 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 기간·인지 시각·유출 항목·조치는 보도에 인용된 공식 발표를 근거로 삼았습니다. 전체 유출 규모·계정 탈취 경위는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "관리자 계정 탈취·운영 서버 침입", "2026-12-16", "16일 오후~17일 낮 외부 접근 가능 시스템 관리자 계정 탈취 후 고객 정보 무단 조회", u),
        stage("noticed", "사고 인지·긴급 보안조치", "2026-12-17", "오전 11시경 인지, 공격 경로 차단·관리자 권한 회수·서버 보안 키 교체·전체 회원 로그아웃", u),
        stage("disclosed", "공식 발표·기관 신고·개별 통지", "2026-12-19", "개인정보위·KISA 신고, 문자·이메일 개별 통지, 주민등록번호 파기 예정", u),
    ],
    "sources": [press_src("데일리시큐 — 여행 플랫폼 ‘노는법’ 해킹…주민등록번호·환불계좌 등 개인정보 유출", u, "2026-12-21")],
    "aliases": ["노는법", "바바그라운드", "Noneunbeop", "노는법 해킹"],
})

# 5) 유로스타 — 협력사 앱 침해
u = "https://www.bleepingcomputer.com/news/security/european-railway-operator-eurostar-discloses-data-breach/"
NEW.append({
    "incident_id": "eurostar-2026",
    "org": "유로스타(Eurostar)",
    "org_en": "Eurostar",
    "region": "overseas",
    "country": "GB",
    "industry": "철도·여객운송",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 유로스타가 2026-12-19(현지 토요일) 보도자료에서 밝힌 내용을 전한 BleepingComputer 보도(2026-12-21 06:38)로 확인했습니다.",
    "vector_type": "system",
    "headline": "협력사 앱 침해로 고객 정보 유출 — 결제·여권·비밀번호 정보는 미유출",
    "summary": "서유럽 최대 고속철도 네트워크를 운영하는 유로스타(Eurostar)는 2026년 12월 17일 익명의 협력사 앱이 해킹되면서 고객 정보가 유출됐다고 12월 19일(현지 토요일) 보도자료로 공개했습니다. 회사는 고객 결제 정보, 여권, 비밀번호 같은 자격증명과 여행 문서는 침해되지 않았다고 밝혔으며, 침해 사실을 인지한 즉시 사고를 격리하고 사이버보안팀과 조사를 시작했고 영향받은 모든 고객에게 통지했다고 설명했습니다. 유출된 구체적인 정보 항목과 전체 피해 고객 수는 조사가 진행 중이라 공개되지 않았습니다. 유로스타는 공격 주체나 랜섬웨어·갈취 조직의 책임 주장을 아직 확인하지 않았습니다. 유로스타는 고객에게 여정을 언급하거나 결제·비밀번호·개인정보 확인을 요구하는 예상치 못한 이메일·문자·전화에 주의하고, 예약 확인은 링크 대신 공식 웹사이트나 앱을 직접 이용하도록 당부했습니다. 유로스타는 지난해 20개 유럽 도시 사이에서 승객 2,000만 명을 수송했습니다.",
    "vector": block("익명의 협력사 앱 해킹 — 공격자가 협력사 앱을 침해한 뒤 고객 데이터에 접근", u, TODAY),
    "cause": block("협력사 앱 침해 경로·악용 취약점 미공개 — 조사 중", u, TODAY),
    "impact": block("공개된 고객 정보 일부(항목·규모 미공개). 결제 정보·여권·비밀번호·자격증명·여행 문서는 미유출로 회사 밝힘", u, TODAY),
    "remediation": block("즉시 사고 격리·사이버보안팀 조사, 영향 고객 통지, 피싱·사기 주의 당부", u, TODAY),
    "occurred_date": "2026-12-17",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-19",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-21 06:38, Sergiu Gatlan) 보도를 직접 열람했습니다. 유로스타 보도자료 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생일·조치·미유출 항목은 보도에 인용된 유로스타 보도자료를 근거로 삼았습니다. 구체적 유출 항목·전체 피해 규모는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "협력사 앱 해킹·고객 데이터 접근", "2026-12-17", "익명의 협력사 앱이 해킹돼 고객 정보 유출", u),
        stage("response", "사고 격리·조사 착수·고객 통지", "", "즉시 사고 격리 조치, 사이버보안팀과 조사, 영향 고객 통지, 피싱 주의 당부", u),
        stage("disclosed", "보도자료 공개", "2026-12-19", "협력사 앱 침해로 고객 정보 유출 공개, 결제·여권·비밀번호 미침해 강조", u),
    ],
    "sources": [press_src("BleepingComputer — European railway operator Eurostar discloses data breach", u, "2026-12-21")],
    "aliases": ["유로스타", "Eurostar", "유로스타 해킹", "Eurostar data breach"],
})

# 6) 야지오(Yazio) — 내부 데이터 분석 환경 침해
u = "https://www.bleepingcomputer.com/news/security/yazio-data-breach-exposes-personal-data-of-265-million-users/"
NEW.append({
    "incident_id": "yazio-2026",
    "org": "야지오(Yazio GmbH)",
    "org_en": "Yazio GmbH",
    "region": "overseas",
    "country": "DE",
    "industry": "건강·식단 관리 앱",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Yazio가 2026-12-02 사고를 처음 공개하고 캘리포니아·텍사스 이용자에게 통지서를 보낸 내용을 전한 BleepingComputer 보도(2026-12-21 18:00)로 확인했습니다.",
    "vector_type": "system",
    "headline": "내부 데이터 분석 환경 침해 — 이용자 약 2,650만 명 개인정보 노출",
    "summary": "독일의 건강·식단 관리 앱 야지오(Yazio GmbH)는 내부 데이터 분석 환경이 침해돼 2,600만 명이 넘는 이용자의 개인정보가 노출됐다고 밝혔습니다. 야지오는 2026년 12월 2일 이 사고를 처음 공개하며 침해가 11월 15일에 발생했고 사흘 뒤인 11월 18일 발견했다고 설명했습니다. 이후 캘리포니아·텍사스주 이용자에게 보낸 통지서에서 잠재적으로 침해된 정보는 성명, 이메일 주소, 생년월일, 체중·신장·식단 목표, 구독 및 청구 정보, 도시·우편번호, Polar 등 연동 서비스 관련 데이터이고 최소 2,650만 명 규모라고 밝혔습니다. 비밀번호, 신용카드 번호 전체, 은행 계좌번호는 침해되지 않았고 이용자 데이터가 수정·삭제된 징후도 없다고 합니다. 야지오는 무단 접근을 차단하고 침해된 자격증명과 키를 교체했으며 Polar 연동 토큰을 회수하고 관계 감독기관에 통지했습니다. 보안 모니터링을 강화하고 외부 보안 전문가를 투입했으며, 노출 데이터가 온라인에 공개되거나 오용됐다는 증거는 아직 발견되지 않았지만 실제 거래·청구 정보를 언급하는 피싱·사기에 악용될 수 있어 주의를 당부했습니다. 침해 경로와 공격 주체는 공개되지 않았습니다.",
    "vector": block("내부 데이터 분석 환경 침해 — 구체 경로·취약점 미공개", u, TODAY),
    "cause": block("침해 경로·공격 주체 미공개 — 조사 지속", u, TODAY),
    "impact": block("최소 2,650만 명(캘리포니아·텍사스 통지서 기준). 성명·이메일·생년월일·체중·신장·식단 목표·구독 및 청구 정보·도시·우편번호·Polar 등 연동 서비스 데이터. 비밀번호·신용카드 전체 번호·계좌번호는 미침해", u, TODAY),
    "remediation": block("무단 접근 차단, 침해 자격증명·키 교체, Polar 연동 토큰 회수, 감독기관 통지, 모니터링 강화·외부 전문가 투입, 이용자 피싱 주의 당부", u, TODAY),
    "occurred_date": "2026-11-15",
    "occurred_precision": "day",
    "discovered_date": "2026-11-18",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-02",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-21 18:00, Bill Toulas) 보도를 직접 열람했습니다. Yazio 공지·통지서 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생일·발견일·노출 항목·조치는 보도에 인용된 Yazio 공지와 통지서를 근거로 삼았습니다. 침해 경로·공격 주체는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "내부 데이터 분석 환경 침해", "2026-11-15", "내부 데이터 분석 환경에서 이용자 정보 침해 발생", u),
        stage("noticed", "침해 발견", "2026-11-18", "침해 발생 사흘 뒤 발견, 무단 접근 차단·자격증명 교체", u),
        stage("disclosed", "첫 공개", "2026-12-02", "사고 공개, 감독기관 통지·외부 전문가 투입", u),
        stage("notified", "보도 기준 규모 확인 — 2,650만 명 이상", "", "캘리포니아·텍사스에 통지서 표본 제출, 잠재 영향 2,650만 명 이상으로 확인(2026-12-21 보도)", u),
    ],
    "sources": [press_src("BleepingComputer — Yazio data breach exposes personal data of 26.5 million users", u, "2026-12-21")],
    "aliases": ["야지오", "Yazio", "Yazio data breach", "야지오 해킹"],
})

# 7) 코인베이스 — 신원확인 위탁사 AU10TIX 침해
u = "https://www.bleepingcomputer.com/news/security/coinbase-discloses-vendor-data-breach-exposing-kyc-verification-info/"
NEW.append({
    "incident_id": "coinbase-au10tix-2026",
    "org": "코인베이스(신원확인 위탁사 AU10TIX 경유)",
    "org_en": "Coinbase (via AU10TIX)",
    "region": "overseas",
    "country": "US",
    "industry": "가상자산 거래소",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 코인베이스가 2026-12-18(현지 금요일) 영향 대상자에게 보낸 통지서와 텍사스주 법무장관 신고 내용을 전한 BleepingComputer 보도(2026-12-21 10:26)로 확인했습니다.",
    "vector_type": "web",
    "headline": "신원확인 위탁사 AU10TIX 침해 — 신분증 정보·ID 이미지 링크 노출, 텍사스 주민 1만7,382명 통지",
    "summary": "가상자산 거래소 코인베이스(Coinbase)는 신원확인(KYC) 위탁사 AU10TIX가 침해돼 일부 고객의 신원확인 정보가 유출됐다고 2026년 12월 18일(현지 금요일) 영향 대상자에게 보낸 통지서에서 밝혔습니다. AU10TIX는 12월 5일 자사 플랫폼의 취약점을 악용한 공격자가 고객사의 정보에 접근했다고 공개했습니다. 코인베이스에 따르면 AU10TIX는 11월 25일 비인가 주체가 자사 시스템 한 곳의 취약점을 악용해 AU10TIX 고객사들의 신원확인 기록에 접근한 사실을 확인했으며, 공격은 전적으로 AU10TIX가 소유·운영하는 시스템에서 발생해 코인베이스 시스템과는 무관하다고 밝혔습니다. 노출된 정보에는 이름, 정부 발급 신분증의 번호·생년월일 등 정보, 고객이 제출한 신분증 이미지·사진 링크가 포함됩니다. 주민등록번호·신용카드·계좌번호·아이디·비밀번호 등 코인베이스 계정 접근에 직접 쓰일 정보는 포함되지 않았다고 합니다. 코인베이스는 텍사스주 법무장관청 신고에서 텍사스 주민 1만 7,382명의 정보가 접근됐다고 밝혔으며 전체 영향 인원은 공개하지 않았습니다. 코인베이스는 개인정보 오용 징후는 아직 없지만 이름으로 계좌를 개설하거나 코인베이스를 사칭한 피싱에 악용될 수 있어 주의를 당부했습니다.",
    "vector": block("신원확인 위탁사 AU10TIX 플랫폼 취약점 악용 — 신원확인 기록 무단 접근(코인베이스 시스템은 미침해)", u, TODAY),
    "cause": block("AU10TIX 시스템 한 곳의 취약점 악용 — 구체 취약점·공격 주체 미공개", u, TODAY),
    "impact": block("텍사스 주민 17,382명 포함(전체 규모 미공개). 이름, 정부 발급 신분증 번호·생년월일 등, 신분증 이미지·사진 링크. SSN·신용카드·계좌번호·아이디·비밀번호는 미포함으로 회사 밝힘", u, TODAY),
    "remediation": block("AU10TIX 자격증명 교체·조사(12-05 공개), 코인베이스 영향 대상 통지·텍사스 법무장관 신고, 피싱 주의 당부", u, TODAY),
    "occurred_date": "2026-11-25",
    "occurred_precision": "day",
    "discovered_date": "2026-11-25",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-18",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-21 10:26, Sergiu Gatlan) 보도를 직접 열람했습니다. 코인베이스 통지서·텍사스주 신고 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생일·노출 항목·통지 규모는 보도에 인용된 AU10TIX·코인베이스 통지를 근거로 삼았습니다. 전체 영향 인원·구체 취약점은 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "AU10TIX 플랫폼 취약점 악용·신원확인 기록 접근", "2026-11-25", "비인가 주체가 AU10TIX 시스템 한 곳의 취약점 악용, 고객사 신원확인 기록 접근", u),
        stage("disclosed", "AU10TIX 침해 공개", "2026-12-05", "AU10TIX, 플랫폼 취약점 악용으로 고객사 정보 접근 발표", u),
        stage("notified", "코인베이스 통지서 발송·텍사스주 신고", "2026-12-18", "영향 대상자 통지서 발송, 텍사스 법무장관청에 주민 17,382명 정보 접근 신고", u),
    ],
    "sources": [press_src("BleepingComputer — Coinbase discloses vendor data breach exposing KYC verification info", u, "2026-12-21")],
    "aliases": ["코인베이스", "Coinbase", "AU10TIX", "오텐틱스", "Coinbase data breach"],
})

# 8) 아이반티 — 클라우드 ITSM 서비스 선제 중단
u = "https://thehackernews.com/2026/12/ivanti-takes-cloud-itsm-offline-after.html"
NEW.append({
    "incident_id": "ivanti-itsm-2026",
    "org": "아이반티(클라우드 ITSM)",
    "org_en": "Ivanti (Cloud ITSM)",
    "region": "overseas",
    "country": "US",
    "industry": "IT 서비스 관리(ITSM)·소프트웨어",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 아이반티 고객 권고·클라우드 상태 페이지 공지와 파트너사 노미오스(Nomios UK) SOC 권고를 전한 The Hacker News 보도(2026-12-21)로 확인했습니다.",
    "vector_type": "credential",
    "headline": "클라우드 ITSM 서비스 선제 중단 — 통합 자격증명 DB 접근, 고객사 Microsoft 365 로그인 악용",
    "summary": "IT 서비스 관리(ITSM) 소프트웨어 기업 아이반티(Ivanti)는 클라우드 호스팅 ITSM 서비스에서 공격자들이 고객이 플랫폼에 공유한 자격증명 데이터베이스에 접근한 사실을 확인하고 서비스를 선제 중단했습니다. 회사는 2026년 12월 20일 03:22 UTC 클라우드 상태 페이지에 보안 사고 격리를 위해 ITSM 서비스를 중단한다고 공지했으며 복구 시점은 밝히지 않았습니다. 회사에 따르면 최초 의심 활동은 12월 17일(목)에 시작돼 18일 VPN 장애와 WAZ 지역 전 환경 접근 차단, 19일 전 환경 잠금을 거쳐 20일 다른 환경으로 확산됐습니다. 침해된 자격증명은 이메일·디렉터리 등 고객 시스템과 호스팅 서비스 데스크를 잇는 통합(integration)용 애플리케이션 자격증명으로, 이를 이용한 로그인 시도가 일부 고객 환경에서 확인됐고 보안업체이자 파트너사인 노미오스(Nomios UK)는 고객사 마이크로소프트 365 로그인에 악용된 사례를 탐지했습니다. 노미오스는 12월 20일 01:38 UTC부터 통합 애플리케이션 자격증명을 이용한 마이크로소프트 엔트라 애플리케이션 로그인 시도·성공과 마이크로소프트 그래프 요청을 확인했습니다. 아이반티는 데이터가 영향을 받았을 수 있는 고객은 소수에 불과하다고 보고 직접 연락했으며 실제 데이터 유출 여부는 아직 확인되지 않았다고 밝혔습니다. 초기 의심 로그인은 홍콩·중국·싱가포르에서 발생했고 의심 IP 23개가 공개됐습니다. 회사는 고객에게 공유된 통합 자격증명·API 키·서비스 계정 회전, 12월 17일 이후 비정상 로그인·마이크로소프트 그래프 활동 추적, 애플리케이션 권한 최소화를 권고했습니다.",
    "vector": block("ITSM 통합용 자격증명 데이터베이스 접근 — 탈취 자격증명으로 고객사 Microsoft Entra·365 로그인 시도", u, TODAY),
    "cause": block("자격증명 데이터베이스 접근 경위·악용 취약점 미공개 — 조사 중", u, TODAY),
    "impact": block("영향 가능 고객은 소수로 회사는 파악(실제 데이터 유출 미확인). 통합용 애플리케이션 자격증명으로 고객사 Microsoft 365·Graph 접근 사례 확인. 초기 의심 로그인 출발지 홍콩·중국·싱가포르", u, TODAY),
    "remediation": block("12-20 ITSM 서비스·VPN 등 선제 중단, 12-17부터의 의심 활동 조사, 고객에 통합 자격증명·API 키·서비스 계정 회전 및 이상 로그인 추적·권한 최소화 권고, 의심 IP 23개 공개", u, TODAY),
    "occurred_date": "2026-12-17",
    "occurred_precision": "day",
    "discovered_date": "2026-12-20",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-20",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "The Hacker News(2026-12-21, Swati Khandelwal) 보도를 직접 열람했습니다. 아이반티 고객 권고·상태 페이지 공지와 노미오스 권고 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "타임라인·자격증명 성격·확인 범위·권고는 보도에 인용된 아이반티 고객 권고와 노미오스 SOC 권고를 근거로 삼았습니다. 실제 유출 규모는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "최초 의심 활동", "2026-12-17", "최초 의심 활동 시작 — 18일 VPN 장애·WAZ 지역 전 환경 접근 차단, 19일 전 환경 잠금, 20일 다른 환경 확산", u),
        stage("response", "VPN 장애·WAZ 지역 접근 차단", "2026-12-18", "글로벌 VPN 장애, 22:19 UTC WAZ 지역 전 환경 접근 차단", u),
        stage("contained", "전 환경 잠금·프로덕션 수정", "2026-12-19", "전 환경 잠금, 프로덕션 수정 보고, WAZ 지역으로 제한된 것으로 판단", u),
        stage("noticed", "ITSM 서비스 선제 중단", "2026-12-20", "노미오스 01:38 UTC 애플리케이션 자격증명 남용 탐지, 아이반티 03:22 UTC ITSM 서비스 중단 공지", u),
        stage("response", "고객 권고 발표", "2026-12-21", "통합 자격증명 회전·12-17 이후 이상 로그인 추적·권한 최소화 권고, 의심 IP 23개 공개", u),
    ],
    "sources": [press_src("The Hacker News — Ivanti Takes Cloud ITSM Offline After Attackers Use Stolen Credentials to Access Microsoft 365", u, "2026-12-21")],
    "aliases": ["아이반티", "Ivanti", "Ivanti Cloud ITSM", "Ivanti ITSM", "아이반티 해킹"],
})


def update_nestle(data):
    """네슬레: 2026-12-21 HIBP 분석으로 100만여 계정의 고유 이메일 확인을 보강한다(기존 수록 건 갱신)."""
    by_id = {i["incident_id"]: i for i in data["incidents"]}
    inc = by_id.get("nestle-2026")
    if not inc:
        return False
    url = "https://www.bleepingcomputer.com/news/security/nestl-data-breach-exposed-information-of-1-million-accounts/"
    if any(s.get("url") == url for s in inc.get("sources") or []):
        return False
    inc["summary"] += (" 이후 침해 통지 서비스 Have I Been Pwned(HIBP)는 12월 20일 더 카발이 공개한 마이크로소프트 엔트라 ID 디렉터리 데이터를 분석해 100만 개가 넘는 고유 이메일 주소와 이름·직책·전화번호·소속·지역 정보가 포함됐다고 확인했습니다.")
    inc["impact"]["label"] += ". HIBP 분석 — 더 카발 공개 데이터에서 100만 개 넘는 고유 이메일과 이름·직책·전화번호·소속·지역 확인(2026-12-20)"
    inc["stages"].append(stage(
        "updated", "HIBP, 유출 데이터 분석 — 100만여 계정 확인", "2026-12-20",
        "Have I Been Pwned, 더 카발이 공개한 엔트라 ID 디렉터리에서 100만 개 넘는 고유 이메일 주소와 임직원·외부 게스트 계정 정보 확인", url))
    inc["sources"].append(press_src("BleepingComputer — Nestlé data breach exposed information of 1 million accounts", url, "2026-12-21"))
    inc["source_note"] = (inc.get("source_note") or "") + " 2026-12-21에는 HIBP 분석 결과를 보도한 BleepingComputer 기사를 추가로 열람했습니다."
    return True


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

    if update_nestle(data):
        print("  [update] nestle-2026 HIBP 100만여 계정 보강")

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
    note = note.replace("수록 386건은 2026-12-21까지", "수록 %d건은 %s까지" % (len(incidents), TODAY))
    meta["curated_note"] = note

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("-> 추가 %d건: %s" % (len(added), ", ".join(added)))
    print("-> 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (len(incidents), breach, regulatory, domestic, overseas))


if __name__ == "__main__":
    main()
