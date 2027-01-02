# -*- coding: utf-8 -*-
"""2027-01-02 보안사고 아카이브 확충 — 원문 대조로 확인된 신규 사고만 반영한다.

추가 원칙
  - 원문(기사·기관·기업 공개 문서)을 직접 열람해 확인된 사실만 적는다.
  - 확인되지 않은 날짜·규모·원인은 비우고 '미확인'으로 둔다.
  - 공식 원문을 직접 열람한 건만 evidence_level='official' + '공식' 출처를 둔다.
  - 일반 취약점·악성코드 경보, 기획·칼럼, 공식 확인 없는 피싱 캠페인·위협 보고는 넣지 않는다.
"""
import json
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "incidents_data.json")
TODAY = "2027-01-02"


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


def press_src(label, url, date):
    return {"label": label, "url": url, "date": date, "kind": "언론"}


def official_src(label, url, date):
    return {"label": label, "url": url, "date": date, "kind": "공식"}


NEW = []

# 1) 서울대 구글 워크스페이스 — 유지보수 업체 침해로 관리 연동 정보 악용
u_boan_snu = "https://www.boannews.com/news/articleView.html?idxno=148385"
NEW.append({
    "incident_id": "snu-gmail-2026",
    "org": "서울대학교(구글 워크스페이스)",
    "org_en": "Seoul National University",
    "region": "domestic",
    "country": "KR",
    "industry": "대학·교육",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 서울대 정보화본부가 학내 구성원에게 보낸 공지를 인용한 보안뉴스 보도(2027-01-01 14:41)로 확인했습니다.",
    "vector_type": "credential",
    "headline": "유지보수 업체 침해로 구글 워크스페이스 관리 환경 비정상 접근 — 전체 사용자 목록 유출",
    "summary": "서울대학교 구글 이메일(구글 워크스페이스) 이용자의 개인정보가 외부 침해 사고로 유출됐습니다. 2027년 1월 1일 서울대와 언론 보도에 따르면 서울대 정보화본부는 학내 구성원에게 이메일 서비스 유지보수 사업자인 에쓰비씨테크놀러지에서 발생한 침해 사고로 개인정보가 유출됐다고 공지했습니다. 유출 시점은 2026년 12월 30일 오후 3시 11분경입니다. 공격자는 유지보수 사업자의 관리 연동 정보를 악용해 서울대 구글 워크스페이스 관리 환경에 비정상적으로 접근한 뒤 전체 사용자 목록 파일을 빼돌린 것으로 파악됐습니다. 유출 항목은 구글 메일 이용자의 이름, 이메일 주소, 소속(학과·부서 등), 학생·교직원 구분 정보이며 비밀번호는 유출되지 않았고 구체적인 피해 인원은 확인되지 않았습니다. 서울대는 사고 인지 직후 공격자의 IP 주소와 개인정보 유출 경로를 차단하고 유지보수 업체의 연동 권한을 회수했으며 시스템 보안 점검을 완료했다고 밝혔습니다. 정보화본부는 구글 메일 2단계 인증 설정과 교수·학회 사무국·금융기관 사칭 피싱 이메일 주의를 당부했습니다. 이번 사고는 2026년 11월 20일 서울대 중앙도서관 홈페이지 해킹이 발생한 지 한 달여 만에 재발한 것으로, 연세대·경희대 등 대학가 연쇄 침해가 이어지고 있습니다.",
    "vector": block("유지보수 사업자의 관리 연동 정보를 악용해 서울대 구글 워크스페이스 관리 환경에 비정상 접근 — 2026-12-30 오후 3시 11분경", u_boan_snu, "2027-01-01"),
    "cause": block("유지보수 사업자 에쓰비씨테크놀러지 침해로 관리 연동 정보 유출·악용. 사업자 측 침해 경로는 미공개", u_boan_snu, "2027-01-01"),
    "impact": block("구글 메일 이용자 이름, 이메일 주소, 소속(학과·부서 등), 학생·교직원 구분 정보. 비밀번호는 미유출. 구체적 피해 인원 미공개", u_boan_snu, "2027-01-01"),
    "remediation": block("공격자 IP·유출 경로 차단, 유지보수 업체 연동 권한 회수, 시스템 보안 점검 완료, 구글 메일 2단계 인증 설정·피싱 주의 안내", u_boan_snu, "2027-01-01"),
    "occurred_date": "2026-12-30",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": None,
    "disclosed_precision": "unknown",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_boan_snu,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2027-01-01 14:41)가 서울대 정보화본부 학내 공지를 인용해 보도했습니다. 학교·업체 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "유출 시점·항목·조치와 서울대 발표 내용은 보안뉴스 보도를 근거로 삼았습니다. 공지 게시일과 최초 인지 시점, 피해 인원은 확인되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_boan_snu,
    "penalties": [],
    "stages": [
        stage("occurred", "구글 워크스페이스 관리 환경 비정상 접근·사용자 목록 유출", "2026-12-30",
              "오후 3시 11분경 유지보수 사업자 관리 연동 정보를 악용해 관리 환경에 접근, 전체 사용자 목록 파일 탈취", u_boan_snu),
        stage("reported", "보안뉴스 보도", "2027-01-01",
              "서울대 정보화본부 공지 인용 보도 — 공격자 IP·유출 경로 차단, 연동 권한 회수, 보안 점검 완료, 2단계 인증 당부", u_boan_snu),
    ],
    "sources": [
        press_src("보안뉴스 — 서울대 구글 메일도 뚫렸다... 유지보수 업체 침해로 전체 사용자 목록 유출", u_boan_snu, "2027-01-01"),
    ],
    "aliases": ["서울대", "서울대학교", "SNU", "구글 워크스페이스", "에쓰비씨테크놀러지"],
})

# 2) 연세대 미래캠퍼스 — 12-29 홈페이지 불법 접근, 12-31 공지
u_ds_yonsei_mirae = "https://www.dailysecu.com/news/articleView.html?idxno=210651"
NEW.append({
    "incident_id": "yonsei-future-campus-2026",
    "org": "연세대학교 미래캠퍼스",
    "org_en": "Yonsei University Mirae Campus",
    "region": "domestic",
    "country": "KR",
    "industry": "대학·교육",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 연세대 미래캠퍼스가 2026-12-31 홈페이지에 게시한 '개인정보 유출 사실 안내 및 사과문(미래캠퍼스)'을 데일리시큐가 확인한 보도(2027-01-01 12:56)로 확인했습니다.",
    "vector_type": "system",
    "headline": "미래캠퍼스 교내 홈페이지에 외부 비인가 접근 — 주민등록번호·학적정보 등 9개 항목 유출",
    "summary": "연세대학교 미래캠퍼스에서 외부 해킹 공격으로 구성원들의 주민등록번호와 학적정보 등이 유출된 사실이 확인됐습니다. 데일리시큐가 미래캠퍼스 공식 홈페이지를 확인한 결과 대학 측은 2026년 12월 31일 '개인정보 유출 사실 안내 및 사과문(미래캠퍼스)'을 게시하고 외부 비인가자의 교내 홈페이지 불법 접근으로 일부 구성원의 개인정보가 유출됐다고 밝혔습니다. 유출 발생 시점은 2026년 12월 29일 오전 4시 30분부터 오전 11시 57분까지 약 7시간 27분이며, 앞서 12월 24일 발생한 연세대 대표 홈페이지·연세포털 침해사고와는 시점이 다릅니다. 유출 항목은 주민등록번호, 학번, 국문 성명, 생년월일, 소속, 연락처, 이메일, 주소, 기본학적정보 등 9개이며 구성원별로 유출 항목이 다릅니다. 대학은 2027년 1월 5일 오전 10시부터 개인별 유출 항목을 확인할 수 있도록 할 예정입니다. 전체 피해 인원과 공격 방식, 악용된 취약점, 데이터 반출 규모는 공개하지 않았습니다. 미래캠퍼스는 사고 인지 후 서버 격리와 공격자 IP·유출 경로 차단 등 긴급 조치를 했고 교육부와 개인정보보호위원회에 신고했으며 강원 원주경찰서 사이버수사대에 수사를 요청했습니다. 대상자에게 문자메시지·이메일 개별 통지와 시스템 보안점검·이상행위 모니터링 강화를 진행합니다. 이 사고가 12월 24일 사고나 다크웹 탈취 주장과 연관됐는지는 확인되지 않았습니다.",
    "vector": block("교내 홈페이지에 외부 비인가자 불법 접근(2026-12-29 04:30~11:57) — 공격 방식·악용 취약점 미공개", u_ds_yonsei_mirae, "2027-01-01"),
    "cause": block("외부 비인가자의 교내 홈페이지 불법 접근 — 구체적 침투 경로·취약점은 미공개", u_ds_yonsei_mirae, "2027-01-01"),
    "impact": block("주민등록번호, 학번, 국문 성명, 생년월일, 소속, 연락처, 이메일, 주소, 기본학적정보 등 9개 항목(구성원별 상이). 전체 피해 인원·반출 규모 미공개", u_ds_yonsei_mirae, "2027-01-01"),
    "remediation": block("서버 격리, 공격자 IP·유출 경로 차단, 교육부·개인정보보호위원회 신고, 원주경찰서 사이버수사대 수사 요청, 문자·이메일 개별 통지, 보안점검·이상행위 모니터링 강화, 1-5 개인별 유출 항목 확인 제공 예정", u_ds_yonsei_mirae, "2027-01-01"),
    "occurred_date": "2026-12-29",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-31",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_ds_yonsei_mirae,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2027-01-01 12:56)가 미래캠퍼스 공식 홈페이지 공지·사과문을 직접 확인해 보도했습니다. 대학 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 시점·유출 항목·조치는 미래캠퍼스 공지를 인용한 데일리시큐 보도를 근거로 삼았습니다. 최초 인지 시점과 전체 피해 인원은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_ds_yonsei_mirae,
    "penalties": [],
    "stages": [
        stage("occurred", "미래캠퍼스 홈페이지 불법 접근", "2026-12-29",
              "오전 4시 30분~11시 57분 약 7시간 27분간 외부 비인가자 접근", u_ds_yonsei_mirae),
        stage("disclosed", "미래캠퍼스 개인정보 유출 안내 및 사과문 게시", "2026-12-31",
              "유출 9개 항목·조치 안내, 교육부·개인정보보호위원회 신고·원주경찰서 수사 의뢰", u_ds_yonsei_mirae),
        stage("reported", "데일리시큐 보도", "2027-01-01",
              "미래캠퍼스 공지 확인 보도 — 1-5 개인별 유출 항목 확인 제공 예정", u_ds_yonsei_mirae),
    ],
    "sources": [
        press_src("데일리시큐 — 연세대, 31일 미래캠퍼스도 해킹 피해 공식 확인…주민등록번호·학적정보 유출", u_ds_yonsei_mirae, "2027-01-01"),
    ],
    "aliases": ["연세대", "연세대학교", "미래캠퍼스", "원주", "Yonsei"],
})

# 3) 볼보자동차코리아 — 딜러관리시스템(DMS) 외부 비인가 접근
u_ds_volvo = "https://www.dailysecu.com/news/articleView.html?idxno=210647"
NEW.append({
    "incident_id": "volvo-korea-2026",
    "org": "볼보자동차코리아",
    "org_en": "Volvo Car Korea",
    "region": "domestic",
    "country": "KR",
    "industry": "자동차·딜러",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 볼보자동차코리아가 2026-12-31 고객에게 보낸 개인정보 유출 가능성 안내를 데일리시큐가 확인한 보도(2027-01-01 11:32)로 확인했습니다.",
    "vector_type": "system",
    "headline": "딜러관리시스템(DMS) 외부 비인가 접근 — 12-30 침해, 12-31 고객 유출 가능성 안내",
    "summary": "볼보자동차코리아가 이용하는 딜러관리시스템(DMS)에서 외부 비인가 접근에 따른 침해사고가 발생했습니다. 볼보자동차코리아는 2026년 12월 31일 고객에게 개인정보 유출 가능성을 안내했습니다. 침해사고 발생 시점은 12월 30일로 알려졌으며 실제 개인정보 유출 여부와 구체적인 피해 규모는 추가 확인이 필요한 상태입니다. 안내된 유출 가능 항목은 성명, 이메일 주소, 전화번호, 성별, 생년월일 등이며 다른 항목의 영향 여부도 조사 중입니다. 회사는 사고 인지 후 관련 접근 경로를 차단하는 등 긴급 보안 조치를 하고 원인과 영향 범위를 조사하면서 재발 방지 대책을 마련하고 있다고 밝혔습니다. 또 관계기관 신고와 고객 안내 절차를 완료했고 실제 유출이 확인되면 유출 항목과 경위를 추가로 통지할 방침입니다. 구체적 해킹 수법, 최초 침투 경로, 공격자의 데이터베이스 접근 범위, 전체 피해 고객 수는 공개되지 않았습니다. 볼보자동차코리아는 자사와 공식 딜러사를 사칭한 전화·문자·이메일에 주의하고 출처가 불분명한 링크 접속이나 개인정보·금융정보 제공을 하지 말라고 당부했습니다. 딜러관리시스템 개발·공급·운영 주체와 동일 시스템을 쓰는 다른 자동차 브랜드·딜러사의 추가 피해 여부는 확인되지 않았습니다.",
    "vector": block("딜러관리시스템(DMS)에 외부 비인가 접근(2026-12-30) — 해킹 수법·최초 침투 경로 미공개", u_ds_volvo, "2027-01-01"),
    "cause": block("외부 비인가 접근 — 구체적 원인·침투 경로·시스템 개발·운영 주체 미공개", u_ds_volvo, "2027-01-01"),
    "impact": block("성명, 이메일 주소, 전화번호, 성별, 생년월일 등 유출 가능성. 실제 유출 여부·피해 규모·피해 고객 수 조사 중", u_ds_volvo, "2027-01-01"),
    "remediation": block("접근 경로 차단 등 긴급 보안 조치, 원인·영향 범위 조사·재발 방지 대책 마련, 관계기관 신고·고객 안내 절차 완료, 유출 확인 시 추가 통지, 사칭 피싱·스미싱 주의 안내", u_ds_volvo, "2027-01-01"),
    "occurred_date": "2026-12-30",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-31",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_ds_volvo,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2027-01-01 11:32)가 볼보자동차코리아의 12-31 고객 안내 내용을 보도했습니다. 회사 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 시점·유출 가능 항목·조치는 고객 안내를 인용한 데일리시큐 보도를 근거로 삼았습니다. 실제 유출 여부와 피해 규모는 확인되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_ds_volvo,
    "penalties": [],
    "stages": [
        stage("occurred", "딜러관리시스템 외부 비인가 접근", "2026-12-30",
              "딜러관리시스템(DMS)에서 외부 비인가 접근에 따른 침해사고 발생", u_ds_volvo),
        stage("disclosed", "고객 대상 개인정보 유출 가능성 안내", "2026-12-31",
              "성명·이메일·전화번호·성별·생년월일 등 유출 가능 항목 안내, 관계기관 신고·고객 안내 절차 완료", u_ds_volvo),
        stage("reported", "데일리시큐 보도", "2027-01-01",
              "고객 안내 확인 보도 — 실제 유출 여부·피해 규모 조사 중", u_ds_volvo),
    ],
    "sources": [
        press_src("데일리시큐 — 볼보자동차코리아 딜러관리시스템 해킹…고객 개인정보 유출 가능성", u_ds_volvo, "2027-01-01"),
    ],
    "aliases": ["볼보자동차코리아", "Volvo", "딜러관리시스템", "DMS"],
})

# 4) hy(옛 한국야쿠르트) — 전자서명 시스템 해킹, 임직원·프레시 매니저 약 24,000명
u_ds_hy = "https://www.dailysecu.com/news/articleView.html?idxno=210648"
NEW.append({
    "incident_id": "hy-esign-2026",
    "org": "hy(옛 한국야쿠르트)",
    "org_en": "hy",
    "region": "domestic",
    "country": "KR",
    "industry": "식품·유통",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. hy가 2026-12-31 피해 대상자에게 보낸 안내 문자와 회사 발표를 데일리시큐가 보도(2027-01-01 11:42)한 내용으로 확인했습니다.",
    "vector_type": "system",
    "headline": "전자서명 시스템 외부 비정상 접근 — 임직원·프레시 매니저 약 24,000명 개인정보 유출",
    "summary": "옛 한국야쿠르트인 hy에서 전자서명 시스템에 대한 외부 비정상 접근으로 임직원과 프레시 매니저 등 약 24,000명의 개인정보가 유출됐습니다. 외부 비정상 접근은 2026년 11월 14일부터 15일까지 이틀간 발생했습니다. 회사는 전자서명 시스템에 저장된 개인정보가 외부로 유출된 사실을 확인하고 2026년 12월 31일 피해 대상자에게 문자메시지로 유출 사실을 안내했습니다. 유출 항목은 이름, 임직원 사번, 프레시 매니저 식별코드, 주소, 휴대전화번호, 근로계약 정보, 암호화된 비밀번호 등이며 대상자별로 다를 수 있습니다. 현재까지 파악된 피해 인원은 약 24,000명이고 일반 고객의 개인정보 유출은 확인되지 않았습니다. hy는 비정상 접속 경로를 차단하고 시스템 보안점검을 했으며 한국인터넷진흥원(KISA)에 신고를 완료했다고 밝혔습니다. 유출 마지막 날인 11월 15일부터 안내 문자가 발송된 12월 31일까지 46일이 걸렸고, 최초 인지 시점과 정확한 신고 날짜는 공개되지 않았습니다. 회사는 동일 비밀번호를 쓰는 다른 서비스의 비밀번호 변경과 출처가 불분명한 문자·이메일·URL 주의를 당부했습니다. 전자서명 시스템의 개발·공급·운영 주체와 외부 위탁 여부는 공개되지 않았습니다.",
    "vector": block("전자서명 시스템에 외부 비정상 접근(2026-11-14~15) — 침투 경로·공급·운영 구조 미공개", u_ds_hy, "2027-01-01"),
    "cause": block("외부 비정상 접근 — 구체적 침투 경로·취약점·시스템 공급·운영 주체 미공개", u_ds_hy, "2027-01-01"),
    "impact": block("임직원·프레시 매니저 등 약 24,000명 — 이름, 임직원 사번, 프레시 매니저 식별코드, 주소, 휴대전화번호, 근로계약 정보, 암호화된 비밀번호 등(대상자별 상이). 일반 고객 유출 미확인", u_ds_hy, "2027-01-01"),
    "remediation": block("비정상 접속 경로 차단, 시스템 보안점검, KISA 신고, 12-31 피해 대상자 문자 안내, 비밀번호 변경·피싱 주의 당부", u_ds_hy, "2027-01-01"),
    "occurred_date": "2026-11-14",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-31",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_ds_hy,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2027-01-01 11:42)가 hy의 대상자 안내 문자와 회사 발표를 보도했습니다. 회사 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 기간·유출 항목·규모·조치는 데일리시큐 보도를 근거로 삼았습니다. 최초 인지·신고 시점과 전자서명 시스템 공급·운영 주체는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_ds_hy,
    "penalties": [],
    "stages": [
        stage("occurred", "전자서명 시스템 외부 비정상 접근", "2026-11-14",
              "11월 14일부터 15일까지 이틀간 외부 비정상 접근으로 개인정보 유출", u_ds_hy),
        stage("notified", "피해 대상자 문자 안내·KISA 신고", "2026-12-31",
              "약 24,000명 대상 유출 항목 안내, 비정상 접속 경로 차단·보안점검·KISA 신고 완료", u_ds_hy),
        stage("reported", "데일리시큐 보도", "2027-01-01",
              "안내 문자·회사 발표 확인 보도 — 유출 마지막 날부터 46일 뒤 안내", u_ds_hy),
    ],
    "sources": [
        press_src("데일리시큐 — hy 전자서명 시스템 해킹…임직원·프레시 매니저 약 24,000명 개인정보 유출", u_ds_hy, "2027-01-01"),
    ],
    "aliases": ["hy", "한국야쿠르트", "프레시 매니저", "전자서명", "야쿠르트"],
})

# 5) 비단(Bdan) — 디지털 상품거래 플랫폼 해킹 정황
u_ds_bdan = "https://www.dailysecu.com/news/articleView.html?idxno=210653"
NEW.append({
    "incident_id": "bdan-2026",
    "org": "비단골드(비단, Bdan)",
    "org_en": "Bdan Gold",
    "region": "domestic",
    "country": "KR",
    "industry": "디지털 자산·상품거래 플랫폼",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 비단골드가 2026-12-31 공식 홈페이지에 게시한 개인정보 유출 안내문을 데일리시큐가 확인한 단독 보도(2027-01-01 13:07)로 확인했습니다.",
    "vector_type": "system",
    "headline": "디지털 상품거래 플랫폼 '비단' 해킹 정황 — 계좌·자산정보·로그인 인증 토큰 유출 가능성",
    "summary": "누적회원 124만 명, 누적 거래금액 2조 원 규모의 디지털 상품거래 플랫폼 '비단(Bdan)'에서 외부 해킹으로 고객 개인정보와 거래·자산정보 등이 유출됐을 가능성이 제기됐습니다. 운영사 비단골드는 2026년 12월 31일 공식 홈페이지에 개인정보 유출 관련 안내문을 게시하고 외부의 불법적인 시스템 접근으로 일부 고객의 개인정보가 유출됐을 가능성이 있다고 밝혔습니다. 침해사고는 2026년 12월 28일 발생한 것으로 추정되며 회사는 같은 날 사고를 인지했습니다. 유출 가능 정보는 로그인 ID, 이름(계좌 표시 이름), 생년월일, 성별, 계좌정보, 거래·자산정보, 암호화된 연계정보(CI), 로그인 인증 토큰 등입니다. 일부 계좌정보는 암호화되거나 가려진 상태였다고 회사는 설명했습니다. 고객정보가 저장된 운영 데이터베이스에 직접 접근한 정황은 확인되지 않았고 실제 데이터 반출 여부와 구체적 피해 범위를 조사 중입니다. 전체 피해 고객 수와 침투 경로, 부정거래 발생 여부는 공개하지 않았습니다. 비단골드는 불법 접근 경로를 차단하고 접속통제·인증 절차를 강화했으며 한국인터넷진흥원(KISA)에 침해사고와 개인정보 유출을 신고하고 서울경찰청 사이버수사대에 수사를 의뢰했습니다. 이용자에게 비밀번호 변경과 로그아웃 후 재로그인을 권고하고 거래내역·보유자산 점검을 당부했습니다.",
    "vector": block("외부 불법 시스템 접근(2026-12-28 추정) — 침투 경로 미공개, 운영 DB 직접 접근 정황은 미확인", u_ds_bdan, "2027-01-01"),
    "cause": block("외부 불법 시스템 접근 — 침투 경로·취약점 미공개, 운영 DB 직접 접근 정황은 현재까지 미확인", u_ds_bdan, "2027-01-01"),
    "impact": block("유출 가능: 로그인 ID, 이름(계좌 표시 이름), 생년월일, 성별, 계좌정보, 거래·자산정보, 암호화된 CI, 로그인 인증 토큰 등. 피해 고객 수·실제 반출 여부 조사 중", u_ds_bdan, "2027-01-01"),
    "remediation": block("불법 접근 경로 차단, 접속통제·인증 절차 강화, KISA 신고·개인정보 유출 신고, 서울경찰청 사이버수사대 수사 의뢰, 비밀번호 변경·로그아웃 후 재로그인 권고, 거래내역·자산 점검 안내", u_ds_bdan, "2027-01-01"),
    "occurred_date": "2026-12-28",
    "occurred_precision": "day",
    "discovered_date": "2026-12-28",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-31",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_ds_bdan,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2027-01-01 13:07)가 비단 공식 홈페이지 안내문을 직접 확인해 단독 보도했습니다. 회사 안내문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 추정일·인지일·유출 가능 항목·조치는 비단골드 안내문을 인용한 데일리시큐 보도를 근거로 삼았습니다. 누적회원 124만 명·누적 거래금액 2조 원은 2026-09-30 기준 전체 서비스 규모이며 이번 사고 피해 인원이 아닙니다. 피해 규모는 확인되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_ds_bdan,
    "penalties": [],
    "stages": [
        stage("occurred", "비단 해킹·침해사고 인지(추정)", "2026-12-28",
              "회사는 12-28 침해사고가 발생한 것으로 추정하며 같은 날 인지", u_ds_bdan),
        stage("disclosed", "비단 공식 홈페이지 개인정보 유출 안내문 게시", "2026-12-31",
              "유출 가능 항목 안내, KISA 신고·서울경찰청 사이버수사대 수사 의뢰, 비밀번호 변경 권고", u_ds_bdan),
        stage("reported", "데일리시큐 단독 보도", "2027-01-01",
              "비단 공식 홈페이지 안내문 확인 보도 — 운영 DB 직접 접근 정황 미확인, 조사 중", u_ds_bdan),
    ],
    "sources": [
        press_src("데일리시큐 — [단독] 누적회원 124만 명 디지털 상품거래 플랫폼 '비단' 해킹 정황…계좌·자산정보 유출 가능성", u_ds_bdan, "2027-01-01"),
    ],
    "aliases": ["비단", "비단골드", "Bdan", "Bdan Gold"],
})

# 6) 웅진(웅진IT) — 전·현직 임직원 WPMS 계정 비밀번호 추가 유출
u_ds_woongjin = "https://www.dailysecu.com/news/articleView.html?idxno=210652"
NEW.append({
    "incident_id": "woongjin-it-2026",
    "org": "웅진(웅진IT)",
    "org_en": "Woongjin IT",
    "region": "domestic",
    "country": "KR",
    "industry": "IT 서비스",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 웅진IT 공식 홈페이지의 개인정보 유출 안내문(2026-12-23 게시, 12-31 수정)을 데일리시큐가 확인한 단독 보도(2027-01-01 13:02)로 확인했습니다.",
    "vector_type": "system",
    "headline": "웅진 전·현직 임직원 정보 유출 — 12-31 공지 수정으로 WPMS 계정 암호화 비밀번호 추가 확인",
    "summary": "IT 서비스 전문기업 웅진에서 전·현직 임직원의 업무시스템 계정 비밀번호까지 유출된 사실이 추가로 확인됐습니다. 데일리시큐가 웅진IT 공식 홈페이지를 확인한 결과 회사는 2026년 12월 23일 게시한 개인정보 유출 안내문을 12월 31일 수정하고 WPMS 계정의 암호화된 비밀번호가 추가로 유출됐다고 밝혔습니다. 개인정보 유출은 2026년 12월 10일 발생한 것으로 추정되며 외부 공격자의 불법적인 접근으로 회사가 관리하던 일부 전·현직 임직원의 개인정보가 유출됐습니다. 확인된 유출 항목은 성명, 사번, WPMS 계정의 암호화된 비밀번호, 일부 임직원의 회사 이메일 주소 등입니다. 웅진은 사고 대응 과정에서 서버를 격리하고 외부 접속 경로와 악성 의심 IP를 차단했으며 관계기관에 신고했다고 밝혔습니다. 12월 30일에는 WPMS 전체 사용자의 비밀번호를 초기화하고 기존 비밀번호와 동일·유사한 다른 업무시스템·외부 서비스 비밀번호도 변경하도록 안내했습니다. 전체 유출 인원, 침투 경로, 비밀번호 암호화 방식, 반출 데이터 규모는 공개되지 않았습니다. 회사는 전문 보안업체를 통해 원인을 분석하고 개인정보보호·정보보안 관리체계를 재점검하겠다고 밝혔습니다. 고객사 정보나 고객사 시스템 침해 사실은 공개된 공지에 명시되지 않았습니다.",
    "vector": block("외부 공격자의 불법 접근(2026-12-10 추정) — 침투 경로·비밀번호 암호화 방식 미공개", u_ds_woongjin, "2027-01-01"),
    "cause": block("외부 공격자의 불법 접근 — 구체적 침투 경로·취약점 미공개", u_ds_woongjin, "2027-01-01"),
    "impact": block("전·현직 임직원 일부 — 성명, 사번, WPMS 계정의 암호화된 비밀번호, 일부 회사 이메일 주소. 전체 유출 인원·반출 규모 미공개", u_ds_woongjin, "2027-01-01"),
    "remediation": block("서버 격리, 외부 접속 경로·악성 의심 IP 차단, 관계기관 신고, 12-30 WPMS 전체 사용자 비밀번호 초기화·유사 비밀번호 변경 안내, 전문 보안업체 원인 분석 예정, 관리체계 재점검", u_ds_woongjin, "2027-01-01"),
    "occurred_date": "2026-12-10",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-23",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_ds_woongjin,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2027-01-01 13:02)가 웅진IT 공식 홈페이지 안내문(12-23 게시, 12-31 수정)을 직접 확인해 단독 보도했습니다. 회사 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 추정일·유출 항목·조치는 웅진IT 안내문을 인용한 데일리시큐 보도를 근거로 삼았습니다. 최초 인지 시점과 전체 피해 인원은 공개되지 않아 비워 두었습니다. 웅진씽크빅 등 계열사 사고(woongjin-thinkbig-2026 등)와는 별개 회사 항목입니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_ds_woongjin,
    "penalties": [],
    "stages": [
        stage("occurred", "웅진 임직원 개인정보 유출(추정)", "2026-12-10",
              "외부 공격자 불법 접근으로 전·현직 임직원 개인정보 유출 추정", u_ds_woongjin),
        stage("disclosed", "웅진IT 개인정보 유출 안내문 게시", "2026-12-23",
              "성명·사번·일부 회사 이메일 등 유출 안내, 서버 격리·경로 차단·관계기관 신고", u_ds_woongjin),
        stage("updated", "안내문 수정 — WPMS 비밀번호 추가 유출 확인", "2026-12-31",
              "WPMS 계정 암호화된 비밀번호 추가 유출 확인, 12-30 전체 사용자 비밀번호 초기화", u_ds_woongjin),
        stage("reported", "데일리시큐 단독 보도", "2027-01-01",
              "웅진IT 홈페이지 안내문 확인 보도", u_ds_woongjin),
    ],
    "sources": [
        press_src("데일리시큐 — [단독] 웅진 해킹, 임직원 계정 비밀번호도 유출…31일 추가 확인 공식 공지", u_ds_woongjin, "2027-01-01"),
    ],
    "aliases": ["웅진", "웅진IT", "Woongjin IT", "WPMS"],
})

# 7) Zapier — 내부 분석 도구 Looker 무단 접근
u_zapier = "https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool"
u_thn_zapier = "https://thehackernews.com/2027/01/zapier-breach-exposes-customer-records.html"
NEW.append({
    "incident_id": "zapier-2026",
    "org": "Zapier",
    "org_en": "Zapier, Inc.",
    "region": "overseas",
    "country": "US",
    "industry": "업무 자동화·SaaS",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Zapier 공식 Security Bulletin(2026-12-31 22:21 갱신)을 직접 열람하고 The Hacker News 보도(2027-01-01)를 대조해 확인했습니다.",
    "vector_type": "credential",
    "headline": "Zapier 팀 구성원 계정으로 내부 분석 도구 Looker 접근 — 고객 기록·Zap 설정 조회, 평문 자격증명 노출 가능",
    "summary": "Zapier는 2026년 12월 31일 공식 Security Bulletin에서 고객 기록과 설정 데이터가 관련된 보안 사고를 알렸습니다. 무단 제3자가 Zapier 팀 구성원의 계정을 이용해 내부 분석 도구인 Looker에 접근했고, 계정에 있던 기존 권한으로 2026년 3월 30일부터 7월 27일 사이 고객 기록과 Zap 설정 데이터를 조회했습니다. Zapier는 해당 계정 접근을 정지하고 관련 세션을 폐기했으며 내부 분석 도구 인증을 SSO·다중 인증(MFA)으로 예외 없이 강화했습니다. 조사에서 고객 이름, 이메일 주소, 해시 처리된 비밀번호(읽을 수 있는 비밀번호는 아님), 일부 고객 지원 티켓 내용에 대한 무단 조회가 확인됐고 정확한 범위는 계속 확인 중입니다. 고객이 Zap 단계에 API 키, 베어러 토큰, 인증 헤더, Webhooks·Code by Zapier 단계·URL의 비밀번호 등을 직접 입력한 경우 해당 평문 자격증명은 노출됐다고 간주해야 합니다. Zapier의 표준 App Connections로 저장한 자격증명은 영향 증거가 없고, Zap 실행 중 처리된 고객 데이터·페이로드 접근이나 개별 고객 Zapier 계정 직접 로그인 증거도 없습니다. Zapier는 자격증명 정리 도구(Credential Cleanup Tool)를 출시해 평문 자격증명이 있는 Zap 단계를 찾아 교체하도록 돕고, 해당 조직에 직접 통지하며 외부 자문·통합 파트너와 포렌식 조사를 진행 중입니다. 영향을 받은 사용자 수는 공개되지 않았습니다. The Hacker News는 같은 기사에서 Datadog 파트너 네트워크와 Crypto.com 거래 데이터 관련 사고도 함께 보도했습니다.",
    "vector": block("Zapier 팀 구성원 계정을 이용해 내부 분석 도구 Looker에 접근, 기존 권한으로 고객 기록·Zap 설정 데이터 조회(2026-03-30~07-27)", u_zapier, "2026-12-31"),
    "cause": block("Zapier 팀 구성원 계정 탈취 — 계정 침해 경로는 공지에 미공개", u_zapier, "2026-12-31"),
    "impact": block("고객 이름·이메일 주소·해시 비밀번호·일부 고객 지원 티켓 내용 무단 조회. Zap 단계에 직접 입력한 평문 자격증명(API 키·베어러 토큰·인증 헤더·비밀번호) 노출 가능 — 표준 App Connections 자격증명·Zap 실행 데이터·고객 계정 직접 로그인은 영향 증거 없음. 영향 규모 미공개", u_zapier, "2026-12-31"),
    "remediation": block("계정 접근 정지·세션 폐기, 내부 분석 도구 SSO·MFA 강제, Credential Cleanup Tool 출시·평문 자격증명 교체 안내, 영향 조직 직접 통지, 외부 자문·통합 파트너와 포렌식 조사 계속, 내부 분석 도구 접근·이상 활동 경보 강화", u_zapier, "2026-12-31"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-31",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_zapier,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "Zapier 공식 Security Bulletin(2026-12-31 22:21 갱신) 원문을 직접 열람하고 The Hacker News 보도(2027-01-01)로 대조했습니다.",
    "source_note": "사고 경위·무단 조회 기간(2026-03-30~07-27)·노출 가능·미노출 항목·조치는 Zapier 공식 공지 원문에서 확인했습니다. 계정 침해 경로와 영향 사용자 수는 공지에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_zapier,
    "penalties": [],
    "stages": [
        stage("occurred", "Looker 무단 조회 기간", "2026-03-30",
              "2026-03-30~07-27 팀 구성원 계정으로 Looker에 접근해 고객 기록·Zap 설정 데이터 조회(공지에 범위만 공개)", u_zapier, date_label="2026-03-30~07-27"),
        stage("disclosed", "Zapier Security Bulletin 게시", "2026-12-31",
              "무단 접근 정지·세션 폐기, SSO·MFA 강제, Credential Cleanup Tool 출시, 영향 조직 통지, 포렌식 조사 계속", u_zapier),
        stage("reported", "The Hacker News 보도", "2027-01-01",
              "Zapier 공지 보도 — 평문 자격증명 노출 가능성·회전 권고", u_thn_zapier),
    ],
    "sources": [
        official_src("Zapier — Security Bulletin December 31, 2026: Unauthorized access to internal analytics tool", u_zapier, "2026-12-31"),
        press_src("The Hacker News — Zapier Breach Exposes Customer Records and May Have Compromised API Keys and Access Tokens", u_thn_zapier, "2027-01-01"),
    ],
    "aliases": ["Zapier", "Looker", "Credential Cleanup Tool"],
})

# 8) Foxit — Admin Console 교차 테넌트 권한 취약점 악용
u_foxit = "https://www.foxit.com/support/security-advisories/"
u_thn_foxit = "https://thehackernews.com/2027/01/foxit-confirms-admin-console-breach.html"
NEW.append({
    "incident_id": "foxit-2026",
    "org": "Foxit Software",
    "org_en": "Foxit Software",
    "region": "overseas",
    "country": "US",
    "industry": "PDF·문서 소프트웨어",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Foxit 공식 Security Advisory(2026-12-31) 원문을 직접 열람하고 The Hacker News 보도(2027-01-01)를 대조해 확인했습니다.",
    "vector_type": "web",
    "headline": "Foxit Admin Console 교차 테넌트 권한 취약점 악용 — 고객 통합 설정·자격증명 접근, Entra ID 무단 로그인 확인",
    "summary": "Foxit은 2026년 12월 31일 공식 Security Advisory에서 Foxit Admin Console을 포함한 시스템이 조율된 사이버 공격을 받았다고 알렸습니다. 공격자는 Foxit Admin Console의 교차 테넌트(tenant 간) 권한 부여 취약점을 악용해 일부 고객의 통합 설정과 자격증명에 접근했습니다. Foxit은 사고 억제와 조사를 진행하면서 Admin Console 취약점에 대한 긴급 핫픽스를 배포했고 일부 내부 시스템 접근 제한, 일부 Foxit 계정 비밀번호 초기화, 일부 서비스 자격증명 교체를 했습니다. 다만 핫픽스는 기존 자격증명을 회수하지 않으므로 고객이 Microsoft Entra ID 디렉터리 동기화 client secret을 삭제하고 동기화를 중지한 뒤, Entra 로그인·감사 로그와 Microsoft Graph 활동 로그, 애플리케이션 권한을 점검하도록 요구했습니다. Foxit은 Microsoft Entra ID 애플리케이션에 대한 무단 로그인도 확인했으며 노출된 client secret은 권한에 따라 Microsoft Graph를 통한 디렉터리 정보 접근이 가능하다고 설명했습니다. 타임라인은 11월 24일 최초 무단 활동, 12월 29일 오후 2시 52분(PT) Admin Console 이상 활동 탐지, 12월 31일 공격 사용 IP 차단·고객 통지 시작입니다. 영향을 받은 고객과 다른 데이터·통합·Foxit 시스템 접근 여부는 조사 중이며 사용자 수는 공개되지 않았습니다. The Hacker News는 보안업체 Huntress가 12월 31일 07:18~07:34 UTC 한 IP(149.88.98.71)에서 100개 테넌트의 Foxit 앱에 591회 로그인을 시도해 400회 시도 중 237회 성공을 확인했다고 전했습니다. Foxit은 이번 사고가 이전 CVE-2026-149298 등과 관련됐다는 증거를 찾지 못했다고 밝혔습니다.",
    "vector": block("Foxit Admin Console의 교차 테넌트 권한 부여 취약점 악용 — 고객 통합 설정·자격증명 접근, Microsoft Entra ID 앱 무단 로그인", u_foxit, "2026-12-31"),
    "cause": block("Foxit Admin Console 교차 테넌트 권한 부여 취약점 악용 — 긴급 핫픽스 배포, 취약점 상세·초기 침투 경로는 미공개", u_foxit, "2026-12-31"),
    "impact": block("일부 고객 통합 설정·자격증명 접근, Entra ID 앱 무단 로그인 확인. 노출 client secret 권한에 따라 디렉터리 정보 접근 가능. 영향 고객·다른 데이터 접근 여부 조사 중", u_foxit, "2026-12-31"),
    "remediation": block("긴급 핫픽스 배포, 일부 내부 시스템 접근 제한·계정 비밀번호 초기화·서비스 자격증명 교체, 공격 IP 차단, 고객 통지, 디렉터리 동기화 client secret 삭제·동기화 중지·로그·권한 점검 안내, SAML SSO 설정 검토 안내", u_foxit, "2026-12-31"),
    "occurred_date": "2026-11-24",
    "occurred_precision": "day",
    "discovered_date": "2026-12-29",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-31",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_foxit,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "Foxit 공식 Security Advisories 페이지의 'Security Advisory: Coordinated Cyberattack Affecting Foxit Systems, Including Foxit Admin Console'(2026-12-31) 원문을 직접 열람하고 The Hacker News 보도(2027-01-01)로 대조했습니다.",
    "source_note": "타임라인·취약점·조치·고객 권고는 Foxit 공식 권고에서 확인했습니다. Huntress의 로그인 시도·성공 횟수와 공격자 IP는 The Hacker News가 Huntress 발표를 인용한 내용입니다. 영향을 받은 고객 수는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_foxit,
    "penalties": [],
    "stages": [
        stage("occurred", "사고와 연결된 최초 무단 활동", "2026-11-24",
              "Foxit 조사에서 이번 사고와 연결된 최초 무단 활동 시점 확인", u_foxit),
        stage("discovered", "Admin Console 이상 활동 탐지", "2026-12-29",
              "오후 2시 52분(PT) Foxit Admin Console에서 비정상 활동 탐지", u_foxit),
        stage("disclosed", "공격 IP 차단·고객 통지·보안 권고 게시", "2026-12-31",
              "긴급 핫픽스 배포, 공격 사용 IP 차단, 고객 통지 시작, Entra 동기화 secret 삭제 등 권고 게시", u_foxit),
        stage("reported", "The Hacker News 보도", "2027-01-01",
              "Huntress 관측(12-31 07:18~07:34 UTC, 100개 테넌트 591회 로그인 시도) 인용 보도", u_thn_foxit),
    ],
    "sources": [
        official_src("Foxit — Security Advisory: Coordinated Cyberattack Affecting Foxit Systems, Including Foxit Admin Console", u_foxit, "2026-12-31"),
        press_src("The Hacker News — Foxit Confirms Admin Console Breach, Urges Microsoft Entra Users to Revoke App Secrets", u_thn_foxit, "2027-01-01"),
    ],
    "aliases": ["Foxit", "Foxit Admin Console", "Microsoft Entra", "Huntress"],
})

# 9) Datadog Partner Network — 파트너 조직 무단 접근
u_datadog = "https://trust.datadoghq.com/?tcuUid=0d092cfd-1dca-41d5-b3e6-f35e1d4ebb59"
u_thn_dd = "https://thehackernews.com/2027/01/zapier-breach-exposes-customer-records.html"
NEW.append({
    "incident_id": "datadog-2026",
    "org": "Datadog(파트너 네트워크)",
    "org_en": "Datadog, Inc.",
    "region": "overseas",
    "country": "US",
    "industry": "클라우드 모니터링",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Datadog Trust Center의 'Datadog Security Notification - Unauthorized Access to Datadog Partner Network Organizations' 공지 원문을 직접 열람하고 The Hacker News 보도(2027-01-01)를 대조해 확인했습니다.",
    "vector_type": "credential",
    "headline": "Datadog 파트너 네트워크 조직 무단 접근 — API·애플리케이션 키로 제한적 데이터 열람",
    "summary": "Datadog은 2026년 12월 29일 무단 제3자가 Datadog 파트너 네트워크(Datadog Partner Network) 조직을 프로비저닝·관리하는 데 쓰이는 Datadog API 키와 애플리케이션 키가 있는 시스템에 접근한 사실을 탐지했습니다. 제3자는 그 키로 영향받은 Datadog 조직의 제한된 데이터를 읽었습니다. Datadog은 해당 키가 회수·사용된 유일한 자격증명이며 백엔드 인프라는 영향을 받지 않았다고 밝혔습니다. 이 활동은 파트너 네트워크 환경과 그에 연결된 조직에만 영향을 줬고 GovCloud 고객은 영향을 받지 않았으며 다른 Datadog 시스템 접근 증거도 발견되지 않았습니다. Datadog은 무단 시스템 접근을 제거하고 영향받은 애플리케이션 키를 회수했으며 관련 IP 주소를 차단했고 이후 활동은 확인되지 않았습니다. 통지를 받은 조직은 API 키 교체 등 안내된 조치를 따르도록 권고했으며 통지를 받지 않은 조직은 영향을 받지 않은 것입니다. The Hacker News는 로이터를 인용해 Datadog 직원의 자격증명이 유출되면서 파트너 네트워크 계정에 영향이 생겼다는 회사 성명을 함께 보도했습니다. 영향 규모는 공개되지 않았습니다.",
    "vector": block("파트너 네트워크 조직 프로비저닝·관리용 Datadog API·애플리케이션 키가 있던 시스템에 무단 제3자 접근(2026-12-29 탐지)", u_datadog, "2026-12-31"),
    "cause": block("파트너 네트워크 키가 있던 시스템 무단 접근 — 직원 자격증명 유출이 계기라는 로이터 보도(회사 성명 인용). 상세 경로 미공개", u_datadog, "2026-12-31"),
    "impact": block("영향받은 Datadog 파트너 네트워크 조직의 제한된 데이터 열람. 백엔드 인프라·GovCloud·다른 Datadog 시스템 미영향. 영향 조직·규모 미공개", u_datadog, "2026-12-31"),
    "remediation": block("무단 시스템 접근 제거, 영향받은 애플리케이션 키 회수, 관련 IP 차단, 통지 조직에 API 키 교체 안내, 추가 접근 여부 모니터링", u_datadog, "2026-12-31"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-29",
    "discovered_precision": "day",
    "disclosed_date": None,
    "disclosed_precision": "unknown",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "복구 확인",
    "incident_status_source_url": u_datadog,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "Datadog Trust Center 보안 공지 원문을 직접 열람하고 The Hacker News 보도(2027-01-01)를 대조했습니다.",
    "source_note": "탐지일·영향 범위·조치는 Datadog Trust Center 공지에서 확인했습니다. 공지 게시일과 영향 규모는 명시되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_datadog,
    "penalties": [],
    "stages": [
        stage("discovered", "Datadog, 파트너 네트워크 조직 무단 접근 탐지", "2026-12-29",
              "API·애플리케이션 키가 있던 시스템 무단 접근 탐지 — 영향 조직 제한적 데이터 열람", u_datadog),
        stage("remediation", "접근 제거·키 회수·IP 차단", "2026-12-29",
              "무단 접근 제거, 영향받은 애플리케이션 키 회수, 관련 IP 차단, 통지 조직에 API 키 교체 안내", u_datadog),
        stage("reported", "The Hacker News 보도", "2027-01-01",
              "로이터 인용 보도 — Datadog 직원 자격증명 유출이 계기라는 회사 성명", u_thn_dd),
    ],
    "sources": [
        official_src("Datadog Trust Center — Datadog Security Notification: Unauthorized Access to Datadog Partner Network Organizations", u_datadog, "2026-12-31"),
        press_src("The Hacker News — Zapier Breach Exposes Customer Records and May Have Compromised API Keys and Access Tokens (Datadog 파트너 네트워크 관련 보도 포함)", u_thn_dd, "2027-01-01"),
    ],
    "aliases": ["Datadog", "Datadog Partner Network", "GovCloud"],
})

# 10) Crypto.com — 제3자 ScyllaDB 침해로 Exchange 거래 데이터 영향 가능성
u_thn_cdc = "https://thehackernews.com/2027/01/zapier-breach-exposes-customer-records.html"
NEW.append({
    "incident_id": "cryptocom-2026",
    "org": "Crypto.com",
    "org_en": "Crypto.com",
    "region": "overseas",
    "country": "SG",
    "industry": "암호화폐 거래소",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. The Hacker News 보도(2027-01-01)가 Crypto.com 발표를 인용한 내용으로 확인했습니다.",
    "vector_type": "system",
    "headline": "제3자 서비스 ScyllaDB 침해로 Exchange 고객 거래 데이터 영향 가능성 — 고객 자금은 안전 발표",
    "summary": "The Hacker News는 2027년 1월 1일 보도에서 Crypto.com이 Exchange 고객의 거래 데이터가 제3자 서비스 제공업체인 ScyllaDB의 침해로 영향을 받았을 수 있다고 밝혔다고 전했습니다. ScyllaDB는 클라우드 데이터베이스 서비스 운영사로, 2026년 12월 16~19일 공격자가 탈취한 자격증명으로 클라우드 플랫폼에 침입해 여러 고객 클러스터의 자격증명·비공개 소스 코드·데이터에 접근했다고 공지한 바 있습니다(별도 항목 scylla-cloud-2026). Crypto.com은 싱가포르에 본사를 둔 암호화폐 거래소로, 잠재적으로 영향을 받은 모든 고객에게 연락했으며 고객 자금은 안전하고 위험에 노출된 적이 없다고 밝혔습니다. 영향을 받은 고객 수와 유출 데이터 범위는 공개되지 않았습니다. Crypto.com의 공식 발표 원문은 직접 열람하지 못했습니다.",
    "vector": block("제3자 서비스 제공업체 ScyllaDB 클라우드 침해 경유 영향 가능성 — 정확한 경로·범위 미공개", u_thn_cdc, "2027-01-01"),
    "cause": block("제3자 서비스 ScyllaDB 침해(Scylla Cloud 2026-12-16~19) — Crypto.com에 대한 직접 침해 여부·경로 미확인", u_thn_cdc, "2027-01-01"),
    "impact": block("Exchange 고객 거래 데이터 영향 가능성. 고객 자금은 안전 발표. 영향 고객 수·데이터 범위 미공개", u_thn_cdc, "2027-01-01"),
    "remediation": block("잠재적 영향 고객 전원 연락, 상황 공개 — 상세 조치 미공개", u_thn_cdc, "2027-01-01"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-31",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_thn_cdc,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "The Hacker News(2027-01-01)가 Crypto.com 발표를 인용해 보도했습니다. Crypto.com 공식 발표 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "보도에 인용된 Crypto.com 입장만 근거로 삼았습니다. 영향 규모·발생 시점·상세 조치는 확인되지 않아 비워 두었습니다. 보도는 공표 시점을 '목요일'(2026-12-31)로 적었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_thn_cdc,
    "penalties": [],
    "stages": [
        stage("disclosed", "Crypto.com, Exchange 거래 데이터 영향 가능성 발표", "2026-12-31",
              "제3자 ScyllaDB 침해로 Exchange 고객 거래 데이터 영향 가능성, 고객 자금 안전·영향 고객 연락 완료 발표", u_thn_cdc, date_label="2026-12-31(보도상 목요일)"),
        stage("reported", "The Hacker News 보도", "2027-01-01",
              "Crypto.com 발표 인용 보도", u_thn_cdc),
    ],
    "sources": [
        press_src("The Hacker News — Zapier Breach Exposes Customer Records and May Have Compromised API Keys and Access Tokens (Crypto.com 발표 인용)", u_thn_cdc, "2027-01-01"),
    ],
    "aliases": ["Crypto.com", "ScyllaDB", "크립토닷컴"],
})


def apply_updates(by_id):
    # 연세대 대표 홈페이지 사고 — 미래캠퍼스 별도 항목(x) 상호 참조
    yonsei = by_id.get("yonsei-dec-2026")
    mirae = by_id.get("yonsei-future-campus-2026")
    if yonsei and mirae:
        cross = " 2026년 12월 29일에는 미래캠퍼스에서도 별도의 외부 비인가 접근 사고가 발생해 12월 31일 공지됐습니다(별도 항목 yonsei-future-campus-2026)."
        if "yonsei-future-campus-2026" not in (yonsei.get("summary") or ""):
            yonsei["summary"] = (yonsei.get("summary") or "").rstrip() + cross
        yonsei["incident_status_checked_on"] = TODAY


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
    by_id = {i["incident_id"]: i for i in incidents}
    apply_updates(by_id)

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
    note = re.sub(r"수록 \d+건은 [0-9-]+까지", "수록 %d건은 %s까지" % (len(incidents), TODAY), note)
    meta["curated_note"] = note

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("-> 추가 %d건: %s" % (len(added), ", ".join(added)))
    print("-> 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (len(incidents), breach, regulatory, domestic, overseas))


if __name__ == "__main__":
    main()
