# -*- coding: utf-8 -*-
"""2026-12-20 보안사고 아카이브 확충 — 원문 대조로 확인된 신규 사고만 추가한다.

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
TODAY = "2026-12-20"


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

# 1) 한컴위드 — 홈페이지·이메일 백업 서버 해킹
u = "https://www.boannews.com/news/articleView.html?idxno=148112"
NEW.append({
    "incident_id": "hancomwith-2026",
    "org": "한컴위드",
    "org_en": "Hancom WITH",
    "region": "domestic",
    "country": "KR",
    "industry": "보안·인증·소프트웨어",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 한컴위드가 2026-12-19 홈페이지 공지사항에 게재한 대표이사 명의 '개인정보 유출 안내 및 사과문' 내용을 전한 보안뉴스 보도(2026-12-19 17:39)로 확인했습니다.",
    "vector_type": "system",
    "headline": "홈페이지·이메일 백업 서버 해킹 — 제품 문의 158건·이메일 백업 2만5,903건 유출",
    "summary": "한컴위드는 2026년 12월 19일 홈페이지 공지사항에 대표이사 명의의 '개인정보 유출 안내 및 사과문'을 게재하고 외부의 불법적 접근으로 일부 개인정보가 유출된 사실을 확인했다고 밝혔습니다. 11월 26일부터 12월 8일 사이 홈페이지 서버에 보관된 제품 문의 관련 개인정보 158건이, 11월 25일부터 27일 사이에는 사용하지 않던 외부 이메일 백업 서버에 불법 접근해 일부 이메일 계정의 백업 자료 2만5,903건이 유출됐습니다. 회사는 12월 10일 유출 사실을 처음 인지했고, 1차 조사에서 이메일 백업 서버의 831건을 확인했으나 추가 조사에서 2만5,903건으로 늘었습니다. 유출 항목은 성명, 생년월일, 성별, 휴대전화번호, 유선전화번호, 이메일 주소, 회사명, 부서명, 직급, 주소 등이며 개인별로 다릅니다. 회사·부서·직급 등 업무 정보가 포함돼 거래처나 관계기관을 사칭한 스피어피싱·보이스피싱 등 2차 피해가 우려됩니다. 회사는 사고 인지 직후 공격 경로를 차단하고 서버를 격리하는 등 긴급 보호조치를 했으며 관계기관에 신고하고 조사에 협조하고 있습니다. 연락처가 확인되지 않거나 변경된 대상자에게는 홈페이지 공지로 유출 사실을 대신 안내하고 있습니다.",
    "vector": block("외부의 불법 접근 — 홈페이지 서버(제품 문의 158건)와 미사용 외부 이메일 백업 서버(2만5,903건)", u, TODAY),
    "cause": block("침투 경로·악용 취약점 미공개 — 1차 조사 831건에서 추가 조사 2만5,903건으로 확대(조사 중)", u, TODAY),
    "impact": block("개인정보 총 2만6,061건(홈페이지 문의 158건 + 이메일 백업 2만5,903건). 성명·생년월일·성별·휴대전화번호·유선전화번호·이메일 주소·회사명·부서명·직급·주소 등 개인별 상이", u, TODAY),
    "remediation": block("공격 경로 차단·서버 격리 등 긴급 보호조치, 관계기관 신고·조사 협조, 홈페이지 공지(연락처 미확인 대상자 대신 안내), 정보보호 관리체계 점검·보안조치 강화", u, TODAY),
    "occurred_date": "2026-11-25",
    "occurred_precision": "day",
    "discovered_date": "2026-12-10",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-19",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-19 17:39, 한세희 기자) 보도를 직접 열람했습니다. 한컴위드 홈페이지 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 기간은 보도에 적힌 이메일 백업 서버(11-25~27)와 홈페이지 서버(11-26~12-08) 침해 기간 중 시작일을 썼습니다. 인지일(12-10)과 유출 건수는 보도에 인용된 회사 공지를 근거로 삼았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "외부 불법 접근에 의한 정보 유출", "2026-11-25", "이메일 백업 서버 침해(11-25~27, 2만5,903건), 홈페이지 서버 침해(11-26~12-08, 제품 문의 158건)", u),
        stage("noticed", "유출 사실 최초 인지", "2026-12-10", "1차 조사에서 이메일 백업 서버 831건 확인, 추가 조사로 2만5,903건으로 확대", u),
        stage("disclosed", "대표이사 명의 사과문 게재·관계기관 신고", "2026-12-19", "공격 경로 차단·서버 격리, 관계기관 신고·조사 협조, 홈페이지 공지 안내", u),
    ],
    "sources": [press_src("보안뉴스 — 한컴위드, 홈페이지·이메일 백업 서버 해킹... 개인정보 2만6000여건 유출", u, "2026-12-19")],
    "aliases": ["한컴위드", "Hancom WITH", "한컴위드 해킹", "한컴위드 개인정보 유출"],
})

# 2) 서울대 텝스관리위원회 — 텝스 홈페이지 해킹
u = "https://www.boannews.com/news/articleView.html?idxno=148111"
NEW.append({
    "incident_id": "snu-teps-2026",
    "org": "서울대학교 텝스관리위원회(TEPS)",
    "org_en": "TEPS Management Committee (Seoul National University)",
    "region": "domestic",
    "country": "KR",
    "industry": "교육·어학시험",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 텝스관리위원회가 2026-12-19 공식 블로그에 게재한 유출 안내 내용을 전한 보안뉴스 보도(2026-12-19 14:45)로 확인했습니다.",
    "vector_type": "system",
    "headline": "텝스 홈페이지 해킹 — 아이디·성명·생년월일·휴대전화번호 유출, 홈페이지 폐쇄",
    "summary": "서울대학교 텝스관리위원회는 2026년 12월 19일 공식 블로그를 통해 외부의 비정상적 접근·공격으로 회원 개인정보가 유출됐다고 밝혔습니다. 유출은 12월 14일 오전 0시 17분부터 16일 오전 10시 30분까지 약 58시간 동안 발생했고, 위원회는 유출 종료 이틀 뒤인 17일 오후 3시께 침해·유출 정황을 인지했습니다. 유출된 정보는 아이디, 성명, 생년월일, 휴대전화번호, 회원가입 일시와 시스템 내부 관리용 고유번호이며 구체적 유출 건수는 공개되지 않았습니다. 위원회는 인지 직후 웹서비스 내외부 접근을 차단하고 한국인터넷진흥원(KISA) 등 관계기관에 신고했으며, 텝스 홈페이지는 보안 점검을 위해 폐쇄된 상태입니다. 홈페이지 폐쇄에 따른 응시생 피해를 줄이기 위해 다음 시험 정기 접수 기간을 12월 27일까지 연장했고, 위원회는 비밀번호 변경과 출처 불명 문자·링크 열람 자제를 권고했습니다.",
    "vector": block("외부의 비정상적 접근·공격 — 텝스 홈페이지 회원 정보 58시간(12-14 00:17~12-16 10:30) 유출", u, TODAY),
    "cause": block("침입 경로·악용 취약점 미공개 — 위원회가 관계기관에 신고하고 조사 중", u, TODAY),
    "impact": block("회원 아이디·성명·생년월일·휴대전화번호·회원가입 일시·내부 관리용 고유번호. 유출 건수 미공개", u, TODAY),
    "remediation": block("웹서비스 내외부 접근 차단, KISA 등 관계기관 신고, 홈페이지 보안 점검·폐쇄, 정기 접수 12-27까지 연장, 비밀번호 변경·스미싱 주의 권고", u, TODAY),
    "occurred_date": "2026-12-14",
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
    "evidence_note": "보안뉴스(2026-12-19 14:45, 한세희 기자) 보도를 직접 열람했습니다. 텝스관리위원회 공식 블로그 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생·인지 시각은 보도에 인용된 위원회 공지를 근거로 삼았습니다. 유출 건수와 침입 경로는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "텝스 홈페이지 비정상 접근·정보 유출", "2026-12-14", "12-14 00:17~12-16 10:30 약 58시간 동안 회원 정보 유출", u),
        stage("noticed", "침해·유출 정황 인지", "2026-12-17", "인지 직후 내외부 접근 차단, KISA 등 관계기관 신고", u),
        stage("disclosed", "공식 블로그 유출 공지·홈페이지 폐쇄", "2026-12-19", "홈페이지 보안 점검 폐쇄, 정기 접수 12-27까지 연장, 2차 피해 주의 권고", u),
    ],
    "sources": [press_src("보안뉴스 — 서울대 텝스(TEPS) 홈페이지 해킹... 개인정보 유출, 사이트 폐쇄", u, "2026-12-19")],
    "aliases": ["서울대 텝스", "텝스", "TEPS", "텝스관리위원회", "텝스 해킹"],
})

# 3) 교보문고 학술논문 서비스 — 학회 홈페이지 위탁 서비스 침해
u = "https://www.dailysecu.com/news/articleView.html?idxno=210366"
NEW.append({
    "incident_id": "kyobo-academic-society-2026",
    "org": "교보문고(학술논문 서비스)",
    "org_en": "Kyobo Book Centre (academic journal service)",
    "region": "domestic",
    "country": "KR",
    "industry": "출판·학술 서비스",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 교보문고 학술논문 서비스가 2026-12-19 학회 홈페이지에 게시한 개인정보 유출 공지 내용을 전한 데일리시큐 보도(2026-12-19 21:32 입력, 21:35 갱신)로 확인했습니다.",
    "vector_type": "system",
    "headline": "학회 홈페이지 위탁 서비스 침해 — 학회 회원 정보 유출, 일부 평문 비밀번호 포함",
    "summary": "교보문고가 운영하는 학술논문 서비스의 학회 홈페이지 시스템이 해킹당해 한국고고학회 등 해당 서비스를 이용하는 학회 회원들의 개인정보가 유출됐습니다. 교보문고는 12월 9일 외부 비인가 접근 등 이상 징후를 발견해 대응 조치하고 전문 보안기관에 분석·검증을 의뢰했으며, 16일 개인정보 유출 사실을 확인했습니다. 17일 한국인터넷진흥원(KISA)에 침해사고를 신고하고 18일 개인정보보호위원회에 유출 사실을 신고했으며, 19일 오후 12시 19분 학회 홈페이지를 통해 공지했습니다. 유출 항목은 회원번호, 학회 홈페이지 아이디, 암호화된 비밀번호(일부 평문 상태 포함), 이름, 영문이름, 이메일, 생년월일, 전화번호, 온라인논문투고서비스 아이디, 직위, 부서 등 11개입니다. 교보문고는 주민등록번호와 본인인증 정보는 수집하지 않았다고 밝혔습니다. 회사는 유출 인지 후 해당 IP와 우회 접속 IP를 차단하고 홈페이지 취약점 점검·보완 조치와 24시간 모니터링을 진행하고 있으며, 전체 피해 학회·회원 수와 공격 시점, 침입 경로, 악용 취약점은 공개하지 않았습니다.",
    "vector": block("외부의 비인가 접근 — 교보문고 학술논문 서비스가 위탁 운영하는 학회 홈페이지 시스템 침해", u, TODAY),
    "cause": block("침입 경로·악용 취약점 미공개(조사 중) — 12-09 이상 징후 탐지, 12-16 유출 확인", u, TODAY),
    "impact": block("학회 회원 정보 11개 항목(회원번호·홈페이지 아이디·비밀번호(일부 평문)·이름·영문이름·이메일·생년월일·전화번호·논문투고서비스 아이디·직위·부서). 전체 피해 학회·회원 수 미공개", u, TODAY),
    "remediation": block("이상 IP·우회 접속 IP 차단, 취약점 점검·보완, 24시간 모니터링, 12-17 KISA 신고·12-18 개인정보보호위원회 신고, 12-19 학회 홈페이지 공지", u, TODAY),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-09",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-19",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-19 21:32 입력·21:35 갱신, 길민권 기자) 보도를 직접 열람했습니다. 교보문고 학술논문 서비스의 학회 홈페이지 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "12-09 탐지·12-16 유출 확인·12-17 KISA 신고·12-18 개인정보보호위원회 신고·12-19 공지 일자와 유출 11개 항목은 보도에 인용된 회사 공지를 근거로 삼았습니다. 공격 발생 시점은 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("detected", "비인가 접근 등 이상 징후 발견", "2026-12-09", "대응 조치 실시 및 전문 보안기관에 분석·검증 의뢰", u),
        stage("confirmed", "개인정보 유출 사실 확인", "2026-12-16", "보안기관으로부터 유출 사실 확인", u),
        stage("reported", "KISA·개인정보보호위원회 신고", "2026-12-17", "12-17 KISA 침해사고 신고, 12-18 개인정보보호위원회에 유출 사실 신고", u),
        stage("disclosed", "학회 홈페이지 유출 공지", "2026-12-19", "한국고고학회 등 학회 홈페이지에 공지, IP 차단·취약점 보완·24시간 모니터링", u),
    ],
    "sources": [press_src("데일리시큐 — 교보문고 학술논문 서비스 해킹…한국고고학회 등 학회 회원 개인정보 유출", u, "2026-12-19")],
    "aliases": ["교보문고", "교보문고 학술논문", "한국고고학회", "학회 홈페이지 해킹", "Kyobo"],
})

# 4) 웹젠 뮤 모나크 — 운영관리 서버 해킹 의심
u = "https://www.dailysecu.com/news/articleView.html?idxno=210367"
NEW.append({
    "incident_id": "webzen-mu-monarch-2026",
    "org": "웹젠(뮤 모나크)",
    "org_en": "Webzen (MU Monarch)",
    "region": "domestic",
    "country": "KR",
    "industry": "게임",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 웹젠이 2026-12-18 뮤 모나크 공식 홈페이지에 게시한 유출 가능성 공지 내용을 전한 데일리시큐 보도(2026-12-19 21:55)로 확인했습니다.",
    "vector_type": "system",
    "headline": "뮤 모나크 운영관리 서버 비인가 접근 의심 — 유출 가능성 안내, 서버 운영 중단",
    "summary": "웹젠은 2026년 12월 17일 모바일 게임 '뮤 모나크'의 운영관리 서버에서 외부 불법 접근으로 의심되는 정황을 발견하고, 18일 오후 2시경 개인정보 유출 의심 정황을 인지해 같은 날 오후 8시 16분 공식 홈페이지에 유출 가능성을 공지했습니다. 침해 의심 시스템은 외부 수탁업체가 관리하는 서버이며 실제 유출 여부와 피해 규모는 아직 확인되지 않았습니다. 웹젠이 파악한 유출 가능 항목은 내부 식별용 계정번호, 서버, 캐릭터명, 레벨, 전투력, 접속기록, 포인트 변동내역, 상품 구매내역 등입니다. 상품 구매내역에는 결제 수단 정보가 포함되지 않으며 전화번호·이메일 유출은 없는 것으로 확인됐습니다. 웹젠은 18일 인지 직후 한국인터넷진흥원(KISA)에 신고하고 해당 서버의 외부 접근을 차단·운영 중지했으며, 접속기록을 확보해 개발사와 함께 무단 조회·데이터 반출 범위를 조사하고 있습니다. 수탁업체 명칭, 침입 시점·경로, 피해 고객 규모는 공개되지 않았습니다.",
    "vector": block("외부의 불법 접근 의심 — 외부 수탁업체가 관리하는 뮤 모나크 운영관리 서버", u, TODAY),
    "cause": block("침입 경로·악용 취약점 미확인 — 접근 제한·데이터 조회 기능의 취약점 점검 중", u, TODAY),
    "impact": block("유출 가능 항목: 내부 식별용 계정번호·서버·캐릭터명·레벨·전투력·접속기록·포인트 변동내역·상품 구매내역. 결제 수단 정보·전화번호·이메일은 미유출 확인, 실제 유출 여부·규모 미확인", u, TODAY),
    "remediation": block("12-18 KISA 신고, 해당 서버 외부 접근 차단·운영 중지, 접속기록 확보·개발사와 반출 범위 조사, 접근 제한·조회 기능 취약점 점검·보완, 비밀번호 변경·피싱 주의 권고", u, TODAY),
    "occurred_date": "2026-12-17",
    "occurred_precision": "day",
    "discovered_date": "2026-12-18",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-18",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-19 21:55, 길민권 기자) 보도를 직접 열람했습니다. 웹젠 공식 홈페이지 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발견·인지·공지 일시와 유출 가능 항목은 보도에 인용된 웹젠 공지를 근거로 삼았습니다. 실제 유출 여부와 피해 규모는 확인되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("noticed", "운영관리 서버 비인가 접근 의심 정황 발견", "2026-12-17", "외부 수탁업체가 관리하는 뮤 모나크 운영관리 서버에서 외부 불법 접근 의심 정황 확인", u),
        stage("disclosed", "유출 가능성 공지·KISA 신고·서버 중지", "2026-12-18", "18일 14시경 유출 의심 정황 인지, 20시 16분 공지, KISA 신고·서버 외부 접근 차단·운영 중지", u),
    ],
    "sources": [press_src("데일리시큐 — 웹젠 '뮤 모나크' 운영관리 서버 해킹 의심…고객 개인정보 유출 가능성", u, "2026-12-19")],
    "aliases": ["웹젠", "뮤 모나크", "MU Monarch", "Webzen", "웹젠 해킹"],
})

# 5) 한국수자원공사(K-water) — 전자조달·인사·지방상수도 시스템 정보 유출
u = "https://www.kwater.or.kr/news/repoView.do?brdId=KO26&s_mid=36&seq=141297"
u2 = "https://www.dailysecu.com/news/articleView.html?idxno=210365"
NEW.append({
    "incident_id": "kwater-2026",
    "org": "한국수자원공사",
    "org_en": "Korea Water Resources Corporation (K-water)",
    "region": "domestic",
    "country": "KR",
    "industry": "공공·수자원·상수도",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 한국수자원공사가 2026-12-18 배포한 보도자료 '한국수자원공사, 고객 정보 유출 긴급 대응체계 가동… 피해 예방에 주력' 원문으로 확인했습니다.",
    "vector_type": "web",
    "headline": "전자조달·인사·지방상수도 시스템 정보 유출 — 확인 1만5,602명, 주민등록번호 85명 포함",
    "summary": "한국수자원공사(K-water)는 2026년 12월 16일부터 전산시스템에 보관 중인 일부 고객·임직원 정보가 유출된 사실을 확인하고 18일 보도자료로 발표했습니다. 전자조달시스템 7,173명(일부 기업 고객의 성명·휴대전화번호·주민등록번호·생년월일·도장, 기업체 직원의 성명·소속·직위·일반전화번호·주소·이메일·서명 등 11개 항목), 인사시스템 8,429명(성명·사원번호·소속·직급·사내전화번호·사내이메일 6개 항목), 지방상수도시스템 1,000명(성명·수용가번호·휴대전화번호·주소 4개 항목)의 정보가 유출되거나 유출된 정황이 확인됐습니다. 주민등록번호가 유출된 인원은 85명입니다. 정보주체별로 유출된 항목은 다릅니다. 공사는 상황을 인지한 즉시 외부 IP의 시스템 접속을 차단하고 발견된 인터넷 서비스 취약점에 대한 긴급 보안조치를 했으며, 긴급대응반을 가동해 피해 규모를 파악·정밀 진단하고 있습니다. 국가정보원, 기후에너지환경부 사이버안전센터, 외부 전문가와 협력하고 있으며 대상 고객·직원에게 개별 안내하고 개인정보보호위원회에 신고할 예정입니다. 발표 다음 날인 12월 19일 다크웹 포럼에 전자조달 문서·설계도면 등 파일 20만여 개를 보유했다는 게시글이 올라왔으나 실제 파일 보유 여부와 이번 사고와의 연관성은 확인되지 않았습니다.",
    "vector": block("인터넷 서비스 취약점을 통한 외부 접근 추정 — 전자조달·인사·지방상수도 3개 시스템 침해(공식 발표는 인터넷 서비스 취약점 긴급 조치를 명시)", u, "2026-12-18"),
    "cause": block("침입 시점·경로·취약점 종류 미공개 — 외부 IP 접속 차단 및 인터넷 서비스 취약점 긴급 보안조치, 조사 중", u, "2026-12-18"),
    "impact": block("전자조달시스템 7,173명(11개 항목, 주민등록번호 85명 포함)·인사시스템 8,429명(6개 항목) 유출 확인, 지방상수도시스템 1,000명(4개 항목) 유출 정황. 합계 확인 1만5,602명", u, "2026-12-18"),
    "remediation": block("외부 IP 시스템 접속 차단, 인터넷 서비스 취약점 긴급 보안조치, 긴급대응반 가동·정밀 진단, 국가정보원·기후에너지환경부 사이버안전센터·외부 전문가 협력, 개별 안내 및 개인정보보호위원회 신고 예정", u, "2026-12-18"),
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
    "evidence_level": "official",
    "evidence_note": "한국수자원공사가 2026-12-18 배포한 보도자료 원문을 직접 열람했습니다. 다크웹 판매 주장은 데일리시큐 보도(2026-12-19)로 확인했으며 진위 미확인 사실로만 적었습니다.",
    "source_note": "유출 인원·항목·조치 사항은 보도자료 본문의 값을 그대로 썼습니다. 침입 시점·경로와 취약점 종류, 시스템 간 침투 경위는 보도자료에 없어 '미확인'으로 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "전산시스템 정보 유출 확인", "2026-12-16", "전자조달·인사·지방상수도 시스템 정보 유출 확인, 외부 IP 차단·취약점 긴급 조치", u),
        stage("disclosed", "보도자료 발표·긴급 대응체계 가동", "2026-12-18", "전자조달 7,173명·인사 8,429명 유출 확인, 지방상수도 1,000명 유출 정황, 긴급대응반 가동", u),
        stage("followup-claim", "다크웹 파일 보유 주장 보도(미확인)", "2026-12-19", "다크웹 포럼에 전자조달 문서·설계도면 등 20만여 개 보유 주장 게시, 실제 보유·사고 연관성은 확인되지 않음", u2),
    ],
    "sources": [
        press_src("한국수자원공사 보도자료 — 한국수자원공사, 고객 정보 유출 긴급 대응체계 가동… 피해 예방에 주력", u, "2026-12-18", kind="공식"),
        press_src("데일리시큐 — [단독] 한국수자원공사 정보유출 발표 하루 뒤…다크웹에 해커 \"조달·설계 파일 20만여 개 보유\" 주장", u2, "2026-12-19"),
    ],
    "aliases": ["한국수자원공사", "수자원공사", "K-water", "kwater", "수자원공사 해킹", "수자원공사 개인정보 유출"],
})

# 6) 코나미 — 온라인 스토어 '코나미 스타일' 불법 접근
u = "https://www.konami.com/games/corporate/ja/news/notice/20261217/"
u2 = "https://www.bleepingcomputer.com/news/security/konami-breach-impacts-up-to-224-million-accounts-dating-back-to-2003/"
NEW.append({
    "incident_id": "konami-style-2026",
    "org": "코나미 디지털 엔터테인먼트(코나미 스타일)",
    "org_en": "Konami Digital Entertainment (Konami Style)",
    "region": "overseas",
    "country": "JP",
    "industry": "게임·온라인 스토어",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 코나미 디지털 엔터테인먼트가 2026-12-17 19:30 게시한 고객 개인정보 유출 관련 공지 원문으로 확인했습니다.",
    "vector_type": "system",
    "headline": "온라인 스토어 '코나미 스타일' 불법 접근 — 최대 224만 계정·600만 배송 거래 정보 유출 가능성",
    "summary": "코나미 디지털 엔터테인먼트는 2026년 12월 17일 19시 30분 온라인 쇼핑 서비스 '코나미 스타일'에 대한 제3자 불법 접근으로 고객 정보가 외부에 유출됐을 가능성이 있다고 공지했습니다. 12월 16일 발생한 불법 접근으로 2003년 7월 24일부터 2026년 12월 16일까지의 고객 등록 정보 최대 약 224만 건(성명, 생년월일, 전화번호, 주소, 이메일 주소, 구매 이력, 로그인 ID — 비밀번호 미포함)과 같은 기간 배송 정보 최대 약 600만 건(성명, 전화번호, 주소)이 유출됐을 가능성이 있습니다. 판매가 끝난 게임과 추가 다운로드 콘텐츠의 디지털 코드 일부도 유출 가능성 항목에 포함됐습니다. 신용카드 정보 유출은 없었습니다. 회사는 불법 접근 발생 직후 외부 접근을 차단하고 서비스를 중지한 뒤 긴급 점검과 원인·영향 범위 조사를 진행 중이며, 같은 날 일본 개인정보보호위원회에 보고했습니다. 영향 범위가 확인되면 등록 이메일로 개별 안내하고, 회사를 사칭한 전화·메일·문자에 주의할 것을 당부했습니다.",
    "vector": block("제3자 불법 접근 — 공식 온라인 쇼핑 서비스 '코나미 스타일'(2026-12-16 발생)", u, "2026-12-17"),
    "cause": block("침입 경로·악용 취약점 미공개 — 외부 접근 차단·서비스 중지 후 원인 조사 중", u, "2026-12-17"),
    "impact": block("고객 등록 정보 최대 약 224만 건(성명·생년월일·전화번호·주소·이메일·구매 이력·로그인 ID, 비밀번호 미포함), 배송 정보 최대 약 600만 건(성명·전화번호·주소), 판매된 게임·DLC 디지털 코드 일부. 신용카드 정보 유출 없음", u, "2026-12-17"),
    "remediation": block("외부 접근 차단, 서비스 중지·긴급 메인터넌스, 원인·영향 범위 조사, 12-17 개인정보보호위원회 보고, 영향 고객 개별 이메일 안내 예정, 사칭 연락 주의 권고", u, "2026-12-17"),
    "occurred_date": "2026-12-16",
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
    "evidence_level": "official",
    "evidence_note": "코나미 디지털 엔터테인먼트 공식 공지(2026-12-17 19:30) 원문을 직접 열람했습니다. BleepingComputer 보도(2026-12-19 10:17, Bill Toulas)로 교차 확인했습니다.",
    "source_note": "공지에 적힌 대상 기간(2003-07-24~2026-12-16), 최대 건수, 유출 가능 항목을 그대로 썼습니다. 공격자·배후에 대한 정보는 공개되지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "온라인 스토어 불법 접근 발생·차단", "2026-12-16", "제3자 불법 접근으로 서비스 중지·긴급 메인터넌스, 원인·영향 조사 개시", u),
        stage("disclosed", "공식 공지·개인정보보호위원회 보고", "2026-12-17", "19:30 공지 게시, 최대 224만 계정·600만 배송 기록 유출 가능성, 일본 개인정보보호위원회에 보고", u),
    ],
    "sources": [
        press_src("코나미 디지털 엔터테인먼트 — オンラインショッピングサービスへの不正アクセスによるお客様の個人情報流出に関するお詫びとお知らせ", u, "2026-12-17", kind="공식"),
        press_src("BleepingComputer — Konami breach impacts up to 2.24 million accounts dating back to 2003", u2, "2026-12-19"),
    ],
    "aliases": ["코나미", "Konami", "코나미 스타일", "Konami Style", "코나미 해킹"],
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
    note = note.replace("수록 374건은 2026-12-19까지", "수록 %d건은 %s까지" % (len(incidents), TODAY))
    meta["curated_note"] = note

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("-> 추가 %d건: %s" % (len(added), ", ".join(added)))
    print("-> 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (len(incidents), breach, regulatory, domestic, overseas))


if __name__ == "__main__":
    main()
