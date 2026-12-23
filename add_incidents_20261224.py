# -*- coding: utf-8 -*-
"""2026-12-24 보안사고 아카이브 확충 — 원문 대조로 확인된 신규 사고만 추가한다.

추가 원칙
  - 원문(기사·기관·기업 공개 문서)을 직접 열람해 확인된 사실만 적는다.
  - 확인되지 않은 날짜·규모·원인은 비우고 '미확인'으로 둔다.
  - 공식 원문을 직접 열람하지 못한 건은 evidence_level='press_unconfirmed', sources는 '언론'만.
  - 일반 취약점 경보·제품 홍보·단순 지원사업 공지·공식 확인 전 '주장'만 있는 건은 넣지 않는다.
"""
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "incidents_data.json")
TODAY = "2026-12-24"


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

# 1) 한국신용카드결제(KOCES) — 스마트RPA 관리자 계정 탈취로 신용카드번호·일부 병원 환자정보 유출
u = "https://www.dailysecu.com/news/articleView.html?idxno=210469"
u2 = "https://www.boannews.com/news/articleView.html?idxno=148203"
NEW.append({
    "incident_id": "koces-2026",
    "org": "한국신용카드결제(주)(KOCES)",
    "org_en": "Korea Credit Card Payment Service (KOCES)",
    "region": "domestic",
    "country": "KR",
    "industry": "지급결제·VAN·PG",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 한국신용카드결제가 2026-12-23 홈페이지에 게시한 침해사고 안내를 인용한 데일리시큐·보안뉴스 보도로 확인했습니다.",
    "vector_type": "credential",
    "headline": "가맹점 정산 시스템 '스마트RPA' 관리자 계정 탈취 — 신용카드번호·일부 병원 환자정보 유출",
    "summary": "국내 지급결제 전문기업 한국신용카드결제(KOCES)가 일부 가맹점의 결제·정산 업무에 쓰는 '스마트RPA' 시스템에서 외부 공격자의 비인가 접근으로 개인정보·개인신용정보가 유출됐다고 2026년 12월 23일 공지했습니다. 공지에 따르면 12월 12일 오전 11시 24분경 외부 공격자가 스마트RPA 시스템의 관리자 계정을 탈취해 비인가 접근했고, 회사는 나흘여 뒤인 12월 16일 오후 6시 51분경 침해 사실을 인지했습니다. 17일 금융감독원·개인정보보호위원회·한국인터넷진흥원(KISA)에 신고했습니다. 현재까지 파악된 유출 항목은 고객번호·이름·신용카드번호·현금영수증 발급 관련 휴대전화번호 등입니다. 신용카드번호는 암호화된 상태로 관리됐으나 사고 조사에서 복호화 관련 함수가 실행된 사실이 확인돼 실제 카드번호까지 유출됐을 가능성을 배제할 수 없으며, 카드 유효기간과 카드 뒷면 보안코드(CVC)는 유출 항목에 포함되지 않았습니다. 이 사고로 결제 업무를 위탁한 일부 의료기관의 환자 정보(환자번호·이름 등)도 유출된 것으로 파악됐습니다. 회사는 전체 피해 규모와 복호화된 카드번호 유출 여부는 아직 확인 중이라고 밝혔습니다.",
    "vector": block("스마트RPA 시스템 관리자 계정 탈취 후 외부 비인가 접근(2026-12-12 11:24). 스마트RPA는 회사가 자체 자산으로 보유하고 외주로 운영하는 시스템으로 VAN 시스템과 별도 운영", u, "2026-12-23"),
    "cause": block("관리자 계정 탈취 — 계정을 어떻게 탈취했는지는 공지에 없어 미확인", u, "2026-12-23"),
    "impact": block("고객번호·이름·신용카드번호(암호화)·현금영수증 발급 관련 휴대전화번호(개인별 상이). 시스템 내 복호화 관련 함수 실행이 확인돼 실제 카드번호 유출 가능성. 카드 유효기간·CVC는 유출 항목에 미포함. 결제 위탁 의료기관 환자 정보(환자번호·이름 등)도 유출. 전체 피해 규모 미공개", u, "2026-12-23"),
    "remediation": block("탈취된 관리자 계정 삭제·외부 접근 차단·해외 IP 차단·허용 IP 화이트리스트 적용, 취약점 점검·모의해킹, 카드사 협조로 피해 고객 개별 통지·해외 결제 차단·이상거래탐지(FDS) 강화, 12-17 금감원·개인정보위·KISA 신고", u, "2026-12-23"),
    "occurred_date": "2026-12-12",
    "occurred_precision": "day",
    "discovered_date": "2026-12-16",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-23",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-23 19:56, 길민권 기자)와 보안뉴스(2026-12-23 16:27, 조재호 기자) 보도를 직접 열람했습니다. 회사가 홈페이지에 게시한 침해사고 안내를 인용한 보도로, 회사 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생·인지 일시, 유출 항목, 조치는 보도에 인용된 한국신용카드결제 공지를 근거로 삼았습니다. 보도 간 위탁 병원명 표기가 달라 병원명은 적지 않았고, 전체 피해 규모와 복호화된 카드번호 유출 여부는 확인 중으로 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "스마트RPA 관리자 계정 탈취·비인가 접근", "2026-12-12", "오전 11시 24분경 외부 공격자가 스마트RPA 관리자 계정을 탈취해 비인가 접근", u, "2026-12-12 11:24"),
        stage("noticed", "침해 사실 인지", "2026-12-16", "사고 발생 4일 7시간여 후인 18시 51분경 침해 사실 인지, 탈취 계정 삭제·외부 접근 차단", u, "2026-12-16 18:51"),
        stage("reported", "금감원·개인정보위·KISA 신고", "2026-12-17", "금융감독원, 개인정보보호위원회, 한국인터넷진흥원에 사고 신고", u),
        stage("disclosed", "홈페이지 침해사고 안내 게시·보도", "2026-12-23", "유출 항목·대응 조치를 안내하는 공지 게시, 언론 보도", u),
    ],
    "sources": [
        press_src("데일리시큐 — 한국신용카드결제 해킹…신용카드번호 유출, 의료기관 환자정보까지 피해", u, "2026-12-23"),
        press_src("보안뉴스 — 한국신용카드결제 정산 시스템 침해... 결제 관련 정보 등 유출", u2, "2026-12-23"),
    ],
    "aliases": ["한국신용카드결제", "KOCES", "스마트RPA 해킹", "한국신용카드결제 해킹"],
})

# 2) 스마트카라 — A/S 접수 관리시스템 접속 정보 노출로 고객정보 유출
u = "https://www.dailysecu.com/news/articleView.html?idxno=210454"
NEW.append({
    "incident_id": "smartcara-2026",
    "org": "주식회사 스마트카라",
    "org_en": "SmartCara Co., Ltd.",
    "region": "domestic",
    "country": "KR",
    "industry": "생활가전(음식물처리기)",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 스마트카라가 2026-12-21 홈페이지에 게시한 대표이사 명의 개인정보 유출 안내 및 사과문을 인용한 데일리시큐 보도로 확인했습니다.",
    "vector_type": "credential",
    "headline": "A/S 접수 관리시스템 접속 정보 노출로 고객정보 유출 — 기존 시스템 폐쇄·고객정보 파기 결정",
    "summary": "음식물처리기 전문기업 스마트카라가 A/S 접수 관리시스템에 대한 외부 해킹 공격으로 고객 개인정보가 유출되는 사고를 당했습니다. 회사는 2026년 12월 21일 대표이사 명의의 개인정보 유출 안내 및 사과문을 공식 홈페이지에 게시하고 사고 경위와 유출 항목, 대응 조치를 공개했습니다. 회사에 따르면 12월 18일 A/S 접수 관리시스템의 접속 정보가 외부에 노출되면서 비인가 접근이 발생했고, 같은 날 고객정보가 외부로 유출된 사실을 확인했습니다. 유출 대상은 2022년 1월 1일부터 2026년 9월 11일까지 스마트카라에 A/S를 신청한 고객입니다. 유출된 정보는 이름·휴대전화번호·우편번호·주소·A/S 문의 내용·처리 상태·신청일 등입니다. 주민등록번호와 신용카드·계좌정보는 A/S 접수 과정에서 수집하지 않아 유출되지 않았고, 접수 때 첨부한 사진·영상도 현재까지 확인된 유출 항목에 포함되지 않았습니다. 다만 고객이 A/S 문의란에 직접 작성한 추가 개인정보가 함께 유출됐을 가능성도 있습니다. 회사는 기존 A/S 접수 시스템을 다시 가동하지 않고 영구 종료하고, 보관 중인 고객정보도 관련 법령에 따라 파기하기로 했습니다.",
    "vector": block("A/S 접수 관리시스템 접속 정보가 외부에 노출돼 비인가 접근 발생(2026-12-18)", u, "2026-12-23"),
    "cause": block("A/S 접수 관리시스템 접속 정보의 외부 노출 — 접속 정보가 어떻게 노출됐는지는 공지에 없어 미확인", u, "2026-12-23"),
    "impact": block("2022-01-01~2026-09-11 A/S 신청 고객. 이름·휴대전화번호·우편번호·주소·A/S 문의 내용·처리 상태·신청일 등(문의란에 직접 적은 추가 정보 유출 가능). 주민등록번호·카드·계좌정보는 수집하지 않아 미유출, 첨부 사진·영상은 현재까지 미포함. 피해 고객 수 미공개", u, "2026-12-23"),
    "remediation": block("노출 접속 정보 폐기, A/S 접수 시스템 운영 중단·외부 접속 차단·고객정보 DB 운영 중지, 접속 기록 보존, 개인정보보호위원회·KISA 신고, 기존 시스템 재운영하지 않고 종료·고객정보 파기 예정, 관리자 권한 최소화·운영 로그 관리 개선·이상 접근 탐지 강화·전체 시스템 보안 점검", u, "2026-12-23"),
    "occurred_date": "2026-12-18",
    "occurred_precision": "day",
    "discovered_date": "2026-12-18",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-21",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-23 11:35, 길민권 기자) 보도를 직접 열람했습니다. 회사 홈페이지 사과문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생·확인일, 유출 대상·항목, 조치는 보도에 인용된 스마트카라 홈페이지 공지를 근거로 삼았습니다. 피해 고객 수·개별 통지 여부·접속 정보 노출 경위는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "A/S 접수 관리시스템 접속 정보 노출·비인가 접근", "2026-12-18", "접속 정보가 외부에 노출돼 비인가 접근이 시작되고 같은 날 유출 사실 확인", u),
        stage("contained", "시스템·DB 중단, 접속 정보 폐기", "2026-12-18", "노출 접속 정보 폐기, A/S 접수 시스템 운영 중단, 외부 접속 차단, DB 운영 중지, 접속 기록 보존", u),
        stage("disclosed", "홈페이지 사과문 게시·개인정보위·KISA 신고", "2026-12-21", "대표이사 명의 개인정보 유출 안내 및 사과문 게시, 개인정보보호위원회·KISA 신고, 기존 시스템 종료·정보 파기 방침 발표", u),
    ],
    "sources": [
        press_src("데일리시큐 — 스마트카라, A/S 관리시스템 해킹으로 고객정보 유출…기존 시스템 폐쇄 결정", u, "2026-12-23"),
    ],
    "aliases": ["스마트카라", "SmartCara", "스마트카라 A/S 해킹", "스마트카라 개인정보 유출"],
})

# 3) itch.io — 2015년 구 서버 침해로 11년 전 DB 사본 유출
u = "https://itch.io/docs/general/security-incident-2026"
u2 = "https://www.bleepingcomputer.com/news/security/game-marketplace-itchio-discloses-data-breach-affecting-early-users/"
NEW.append({
    "incident_id": "itch-io-2026",
    "org": "잇치(itch.io, itch corp.)",
    "org_en": "itch.io (itch corp.)",
    "region": "overseas",
    "country": "US",
    "industry": "게임 마켓플레이스",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. itch.io 창립자 겸 CEO Leaf Corcoran의 공식 'Notice of Security Incident' 공지 원문을 직접 열람했습니다.",
    "vector_type": "system",
    "headline": "2015년 구 서버 침해로 11년 전 DB 사본·2013년 소스코드 유출 — 2015년 4월 이전 계정 영향",
    "summary": "인디 게임 마켓플레이스 itch.io가 2026년 12월 15일 공격자가 오래된 서버 한 대를 침해해 2015년 4월 당시의 11년 전 데이터베이스 사본과 2013년 스테이징 소스코드를 탈취했다고 공식 공지했습니다. 사본에는 당시 계정의 사용자명·이메일 주소·bcrypt 비밀번호 해시와 비회원 구매자의 이메일·구매 내역이 담겼고, 사용 방식에 따라 IP 주소, 이름·주소·일부 카드번호, 판매자 판매·지급 내역과 PayPal 이메일, 일부 판매자의 은행명·계좌번호 끝 4자리, 구매자에게 지급된 개발자 API 키·외부 키(Steam 키 등)도 포함됐습니다. 2015년 4월 이후의 활동·데이터는 사본에 포함되지 않았고 현재 인프라·DB에 접근한 증거는 없다고 밝혔습니다. 다만 공격자는 사본에 남아 있던 아직 유효한 API 키로 일부 계정의 프로필·게임 목록·수익 정보를 읽고, 2015년 이메일 인증 링크로 10개 계정에 로그인했으며(25분 미만, 계정 변경 없음), 575건의 오래된 구매를 되찾고, 결제 대행사가 보관한 일부 고객·판매자 기록을 열람했습니다.",
    "vector": block("2015년 4월 DB 사본과 2013년 소스코드가 있던 구 서버 침해 — 서버 침해 경로는 공지에 없어 미확인", u, "2026-12-24"),
    "cause": block("오래된 서버 침해 — 침해 경로·공격 주체 미공개. 2015년 계정의 bcrypt 해시는 작업 계수가 낮아 크래킹 가능성 있음", u, "2026-12-24"),
    "impact": block("2015-04-14 이전 계정의 사용자명·이메일·bcrypt 비밀번호 해시·구매 내역. 일부 IP, 이름·주소·일부 카드번호, 판매자 판매·지급 내역·PayPal 이메일·은행명·계좌 끝 4자리, 개발자 API 키·외부 키. 유효 API 키로 일부 계정 정보 열람, 10개 계정 로그인(25분 미만), 575건 구매 회수, 결제 대행사 일부 기록 열람. 2015년 4월 이후 데이터는 미포함", u, "2026-12-24"),
    "remediation": block("사본에 있던 모든 API 키·로그인 링크·액세스 토큰 취소, 약 43,000개 계정의 옛 비밀번호 비활성화·세션 종료, 탈취된 외부 키(Steam 등) 제거, 2015년 이전 다운로드 링크·키 교체, 피해자 개별 통지, 2단계 인증 권고", u, "2026-12-24"),
    "occurred_date": "2026-12-15",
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
    "evidence_level": "official",
    "evidence_note": "itch.io 공식 'Notice of Security Incident' 페이지 원문을 직접 열람했습니다. 공지와 BleepingComputer 보도(2026-12-23 08:54, Sergiu Gatlan)를 함께 확인했습니다. 공지에는 게시 일자가 표기되지 않아 공개·인지 일자는 비워 두었습니다.",
    "source_note": "발생일(2026-12-15)·유출 범위·대응 조치는 공지 원문을 근거로 삼았습니다. 공격자·침해 경로와 공지 게시일은 공지에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "구 서버 침해·2015년 DB 사본 탈취", "2026-12-15", "공격자가 오래된 서버 한 대를 침해해 2015년 4월 DB 사본과 2013년 스테이징 소스코드 탈취", u),
        stage("disclosed", "공식 사고 공지 게시", "", "itch.io CEO 명의 'Notice of Security Incident' 게시(BleepingComputer는 주말 게시로 전함)", u, "주말(보도 기준)"),
        stage("notified", "키·토큰 취소, 계정 조치, 개별 통지", "", "API 키·토큰 취소, 약 43,000개 계정 옛 비밀번호 비활성화, 다운로드 링크·키 교체", u),
    ],
    "sources": [
        press_src("itch.io 공식 — Notice of Security Incident (Leaf Corcoran)", u, "2026-12-23", kind="공식"),
        press_src("BleepingComputer — Game marketplace itch.io discloses data breach affecting early users", u2, "2026-12-23"),
    ],
    "aliases": ["itch.io", "잇치", "itch.io breach", "itchio 해킹"],
})

# 4) Voya Financial — 온라인 포털 2곳 무단 접근, 금융자문가 8,400명 이상 정보 유출
u = "https://www.sec.gov/Archives/edgar/data/1535929/000153592926000202/voya-20261221.htm"
u2 = "https://www.bleepingcomputer.com/news/security/voya-financial-discloses-data-breach-exposing-financial-advisors-info/"
NEW.append({
    "incident_id": "voya-2026",
    "org": "보야 파이낸셜(Voya Financial, Inc.)",
    "org_en": "Voya Financial, Inc.",
    "region": "overseas",
    "country": "US",
    "industry": "보험·퇴직연금·자산운용",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Voya Financial이 2026-12-21 SEC에 제출한 Form 8-K(Item 8.01) 원문을 직접 열람했습니다.",
    "vector_type": "system",
    "headline": "온라인 포털 2곳 무단 접근 — 금융자문가 8,400명 이상 이름·주민번호 유출",
    "summary": "미국 보험·퇴직연금·자산운용 기업 보야 파이낸셜(Voya Financial)이 2026년 10월 29일 온라인 포털 2곳에 대한 무단 접근이 포함된 사이버 보안 사고를 확인했다고 12월 21일 SEC Form 8-K로 공시했습니다. 회사는 사고를 즉시 격리했고 추가 무단 활동 증거는 없었으며, 고객 자금의 안전은 유지됐고 영업시간 중 회사 운영이나 고객 계정 접근에도 지장이 없었다고 밝혔습니다. 외부 포렌식 업체와 조사 중인 가운데 상당수 금융자문가(financial advisor)의 개인정보가 취해진 사실을 확인했고, 영향을 받은 개인에게 직접 통지하고 관련 주 당국에 규제 보고를 하고 있다고 설명했습니다. BleepingComputer 보도에 따르면 회사는 텍사스·매사추세츠 주 법무장관실 제출 서류에서 금융자문가 8,400명 이상의 이름과 사회보장번호(SSN)가 노출됐다고 밝혔습니다. 공격 주체와 침해 경로, 고객 데이터 유출 여부는 공개되지 않았습니다.",
    "vector": block("온라인 포털 2곳에 대한 무단 접근 — 침해 경로·공격 주체 미공개", u, "2026-12-21"),
    "cause": block("회사가 공개하지 않음 — 온라인 포털 2곳 무단 접근, 즉시 격리", u, "2026-12-21"),
    "impact": block("금융자문가 상당수 개인정보 취해짐. 주 법무장관실 제출 서류 기준 금융자문가 8,400명 이상의 이름·사회보장번호(SSN)(보도 인용). 고객 자금·회사 운영·계정 접근 영향 없음. 전체 규모·고객 데이터 유출 여부 미공개", u, "2026-12-21"),
    "remediation": block("사고 즉시 격리, 외부 포렌식 업체와 조사, 영향 개인 직접 통지·주 당국 규제 보고, 무료 신용 모니터링 제공", u, "2026-12-21"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-10-29",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-21",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "Voya Financial의 SEC Form 8-K(2026-12-21, Item 8.01) 원문을 직접 열람했습니다. 유출 인원·항목은 BleepingComputer(2026-12-23 05:40, Sergiu Gatlan) 보도를 함께 확인했습니다.",
    "source_note": "인지일·공시 내용·조치는 8-K 원문을 근거로 삼았습니다. 8-K는 '상당수(significant number)'만 밝히므로 구체 인원(8,400명 이상)과 SSN 노출은 주 법무장관실 제출 서류를 인용한 보도로 표시했습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("noticed", "온라인 포털 2곳 무단 접근 확인·격리", "2026-10-29", "온라인 포털 2곳에 대한 무단 접근 확인, 즉시 격리·외부 포렌식 조사 착수", u),
        stage("disclosed", "SEC Form 8-K 공시", "2026-12-21", "상당수 금융자문가 개인정보 취득 확인, 개인 통지·주 당국 보고 진행 중이라고 공시", u),
        stage("notified", "영향 개인 통지·신용 모니터링 제공", "", "영향받은 개인에게 직접 통지, 관련 주 당국 규제 보고, 무료 신용 모니터링 제공", u),
    ],
    "sources": [
        press_src("SEC EDGAR — Voya Financial Form 8-K (2026-12-21, Item 8.01)", u, "2026-12-21", kind="공식"),
        press_src("BleepingComputer — Financial services giant Voya discloses data breach affecting advisors", u2, "2026-12-23"),
    ],
    "aliases": ["Voya", "Voya Financial", "보야 파이낸셜", "Voya data breach"],
})

# 5) 카시오 — 위탁사 Yotpo 침해로 온라인몰 고객 135만 867건 노출 가능
u = "https://www.casio.co.jp/release/2026/1222-yotpo/"
u2 = "https://www.bleepingcomputer.com/news/security/casio-says-yotpo-breach-exposed-135-million-customer-records/"
NEW.append({
    "incident_id": "casio-yotpo-2026",
    "org": "카시오계산기(주)(Casio Computer Co., Ltd.)",
    "org_en": "Casio Computer Co., Ltd.",
    "region": "overseas",
    "country": "JP",
    "industry": "시계·전자기기",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 카시오가 2026-12-22 공식 발표한 '위탁처 Yotpo사 무단 접근에 따른 정보 유출 안내' 원문을 직접 열람했습니다.",
    "vector_type": "system",
    "headline": "위탁사 Yotpo 침해로 온라인몰 고객 135만 867건 정보 노출 가능 — 이메일·이름·전화번호",
    "summary": "일본 카시오계산기(주)(Casio)가 자사와 그룹사 온라인 판매 서비스에서 쓰는 리뷰·마케팅 도구 'yotpo.'를 제공하는 미국 Yotpo사 서버에 제3자가 부정 접근한 결과, Yotpo에 제공했던 고객 개인정보 일부가 외부에 유출됐을 가능성이 있다고 2026년 12월 22일 발표했습니다. 카시오 자사 및 그룹사 시스템에 대한 부정 접근은 확인되지 않았습니다. 유출 가능성이 있는 정보는 이메일 주소·이름·전화번호이고, 온라인 판매 서비스에서 신용카드 정보를 보유하지 않아 카드 정보는 대상에 포함되지 않았습니다. 대상은 카시오 및 그룹사가 운영하는 일본·미국·영국 온라인 판매 서비스이며, 발표 시점 기준 1,350,867건(3국 합계)입니다. 카시오는 12월 14일 Yotpo로부터 보고를 받아 인지한 뒤 리뷰 게시 기능과 마케팅 정보 수집을 즉시 중지했고, 12월 17일 개인정보보호위원회에 보고했습니다.",
    "vector": block("위탁 리뷰·마케팅 도구 'yotpo.' 제공사 Yotpo 서버에 제3자 부정 접근 — 카시오 자사 시스템 침해는 미확인", u, "2026-12-22"),
    "cause": block("외부 위탁사 Yotpo 서버의 제3자 부정 접근 — 접근 경로는 발표에 없어 미확인", u, "2026-12-22"),
    "impact": block("일본·미국·영국 온라인 판매 서비스 고객 정보 1,350,867건(발표 시점 합계): 이메일 주소·이름·전화번호(일부 또는 전부). 신용카드 정보는 보유하지 않아 미포함. 부정 접근은 Yotpo 서버에서 발생", u, "2026-12-22"),
    "remediation": block("보고 접수(12-14) 후 yotpo. 리뷰 게시·마케팅 정보 수집 즉시 중지, 12-17 개인정보보호위원회 보고, 영향 고객 이메일 개별 통지, Yotpo에 원인 조사·재발 방지 요구·자사 대책 강구", u, "2026-12-22"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-14",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-22",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "카시오 공식 발표(2026-12-22) 원문을 직접 열람했습니다. Yotpo 측 피해 범위·다른 피해 기업은 BleepingComputer(2026-12-23 15:56, Bill Toulas) 보도로 함께 확인했습니다.",
    "source_note": "인지일·유출 항목·건수·조치는 카시오 공식 발표를 근거로 삼았습니다. 침해 발생 시점과 Yotpo 측 침해 경로는 발표에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("noticed", "Yotpo로부터 유출 가능성 보고 받아 인지", "2026-12-14", "위탁사 Yotpo로부터 고객 정보 유출 가능성 보고 접수", u),
        stage("contained", "yotpo. 리뷰·마케팅 수집 즉시 중지, 개인정보보호위원회 보고", "2026-12-17", "리뷰 게시 기능·마케팅 정보 수집 중지, 일본 개인정보보호위원회 보고", u),
        stage("disclosed", "공식 발표·고객 개별 통지 예정", "2026-12-22", "유출 가능 정보·건수·대응 조치 공식 발표, 영향 고객 이메일 개별 통지 예정", u),
    ],
    "sources": [
        press_src("CASIO 공식 — 業務委託先Yotpo社への不正アクセスによる情報漏えいに関するお知らせ", u, "2026-12-22", kind="공식"),
        press_src("BleepingComputer — Casio says Yotpo breach exposed 1.35 million customer records", u2, "2026-12-23"),
    ],
    "aliases": ["카시오", "Casio", "Yotpo", "카시오 Yotpo 유출"],
})

# 6) QuickFetch 공급망 카드 스키머 — DigiCert 장바구니 감염, Barnes & Noble 등 제3자 스크립트 변조
u = "https://www.bleepingcomputer.com/news/security/digicert-barnes-and-noble-sites-compromised-to-steal-credit-cards/"
u2 = "https://sansec.io/research/quickfetch-supply-chain-attacks"
NEW.append({
    "incident_id": "quickfetch-skimmer-2026",
    "org": "DigiCert·반스앤노블 등 퀵페치(QuickFetch) 공급망 공격 피해 사이트",
    "org_en": "DigiCert, Barnes & Noble and other QuickFetch supply-chain victims",
    "region": "overseas",
    "country": "US",
    "industry": "클라우드·전자상거래·소매",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Sansec 연구팀 보고(2026-12-22)와 BleepingComputer 보도(2026-12-23)로 확인했습니다.",
    "vector_type": "web",
    "headline": "제3자 스크립트 변조 카드 스키머 — DigiCert 장바구니 감염, Barnes & Noble 등 스크립트 변조",
    "summary": "위협 행위자 '퀵페치(QuickFetch)'가 여러 기업 웹사이트가 불러오는 제3자 스크립트를 변조해 결제 카드 정보를 탈취하는 공급망 공격을 감행했다고 보안업체 Sansec이 2026년 12월 22일 공개했습니다. Sansec은 12월 21일 공격자가 프라이버시 소프트웨어 업체 Clarip이 호스팅하는 스크립트 2개를 변조해 이를 불러오던 Barnes & Noble·SparkNotes·Paper Source·Music & Arts·Musician's Friend 등 5개 사이트가 영향을 받았고 같은 날 정리됐다고 밝혔습니다. 12월 22일에는 DigiCert 장바구니에서 TransPerfect의 번역 서비스 OneLink를 통해 주입된 결제 카드 스키머를 발견했습니다. 이 스키머는 카드번호·유효기간·CVC·이름·주소·전화번호·이메일을 RSA 공개키로 암호화해 WebRTC로 공격자에게 전송하는 방식이었습니다. Sansec은 QuickFetch가 최소 2026년 6월부터 활동하며 Fandango·Gap·Lowe's·Spectrum·The Children's Place·PacSun 등을 공격했다고 밝혔으나, Fandango를 제외하면 스키머 설치와 정보 탈취 성공은 확인되지 않았다고 덧붙였습니다. BleepingComputer 보도에 따르면 DigiCert·Barnes & Noble 측의 공식 확인은 나오지 않았습니다.",
    "vector": block("제3자·공급망 스크립트 변조: Clarip 호스팅 스크립트 2개 변조(12-21, Barnes & Noble 등 5개 사이트), TransPerfect OneLink 번역 서비스 경유 DigiCert 장바구니에 스키머 주입(12-22)", u, "2026-12-23"),
    "cause": block("클라우드 저장소(S3·Azure·GCP) 파일 변조 추정 — 탈취·유출된 자격증명 또는 설정 오류 악용 가능성(Sansec 추정). 확정되지 않음", u, "2026-12-23"),
    "impact": block("DigiCert 장바구니에서 카드번호·유효기간·CVC·이름·주소·전화번호·이메일 탈취 스키머 확인. Barnes & Noble 등 5개 사이트 스크립트 변조(같은 날 정리). 다른 브랜드의 스키머 성공 여부는 확인되지 않음(Fandango는 11월 고객 통지)", u, "2026-12-23"),
    "remediation": block("변조 스크립트 신고·정리(12-21), Sansec이 침해 지표(IOC) 공개. DigiCert·Barnes & Noble의 공식 조치 발표는 확인되지 않음", u, "2026-12-23"),
    "occurred_date": "2026-12-21",
    "occurred_precision": "day",
    "discovered_date": "2026-12-21",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-22",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-23 12:40, Bill Toulas) 보도와 Sansec 연구팀 보고(2026-12-22)를 직접 열람했습니다. 피해 기업의 공식 확인이 없어 언론·연구 보고 단계로 구분했습니다.",
    "source_note": "변조 일자·대상 사이트·스키머 동작은 Sansec 보고와 보도를 근거로 삼았습니다. 침해 경로는 Sansec의 추정으로, 기업 공식 확인이 없어 확정하지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "Clarip 호스팅 스크립트 변조 — Barnes & Noble 등 5개 사이트 영향", "2026-12-21", "공격자가 Clarip 스크립트 2개를 변조, 같은 날 신고·정리", u2),
        stage("discovered", "DigiCert 장바구니 카드 스키머 발견", "2026-12-22", "OneLink 경유로 주입된 스키머를 Sansec이 발견·공개", u, "2026-12-22"),
    ],
    "sources": [
        press_src("BleepingComputer — DigiCert, Barnes & Noble sites compromised to steal credit cards", u, "2026-12-23"),
        press_src("Sansec — QuickFetch supply chain attacks hit DigiCert and Barnes & Noble", u2, "2026-12-22"),
    ],
    "aliases": ["QuickFetch", "퀵페치", "DigiCert 스키머", "Barnes & Noble 스키머", "카드 스키밍"],
})

# 7) ScyllaDB Scylla Cloud — 제어면 침해, 고객 클러스터 11개 데이터 열람
u = "https://www.scylladb.com/2026/12/19/scylla-cloud-security-incident/"
u2 = "https://thehackernews.com/2026/12/scylla-attacker-got-back-in-using.html"
NEW.append({
    "incident_id": "scylla-cloud-2026",
    "org": "스키아디비(ScyllaDB)",
    "org_en": "ScyllaDB Ltd.",
    "region": "overseas",
    "country": "IL",
    "industry": "클라우드 데이터베이스",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. ScyllaDB CEO Dor Laor의 공식 사고 안내문(2026-12-19, 이후 갱신) 원문을 직접 열람했습니다.",
    "vector_type": "credential",
    "headline": "Scylla Cloud 제어면 침해 — 고객 클러스터 11개 데이터 열람, 삭제한 자격증명으로 재침입",
    "summary": "클라우드 데이터베이스 서비스 Scylla Cloud 운영사 ScyllaDB가 2026년 12월 16~17일 공격자가 탈취한 자격증명으로 내부 개발·테스트 환경에 들어와 제어면(control plane) 일부에 접근하고 클러스터 운영 자격증명을 읽은 뒤 일부 고객 클러스터에 자기 IP에서 접근할 수 있도록 방화벽 규칙을 추가했다고 공식 안내했습니다. 회사는 12월 18일 낮 고객 클라우드 계정에 낯선 보안 그룹 항목이 나타나면서 사고를 선언했고, 지난주 일부 클러스터 데이터를 읽은 공격자는 12월 19일(토) ScyllaDB가 젠킨스에서 이미 삭제한 탈취 자격증명을 여전히 받아주는 서비스로 다시 접근한 것으로 포렌식 업체 NebuSec 조사에서 확인됐습니다. 회사는 데이터가 읽힌 고객 11곳에 모두 통지했고 데이터 변경·삭제 증거는 없다고 밝혔습니다. ScyllaDB 오픈소스·엔터프라이즈 자체 설치 고객은 영향받지 않았으며, FBI와 이스라엘 국가사이버청에 신고했습니다. 서비스는 주말에 단계적으로 복구돼 12월 21일 해결 처리됐습니다.",
    "vector": block("탈취 자격증명으로 내부 개발·테스트 환경 침입 후 제어면 접근. 인터넷에 노출된 젠킨스 빌드 상태 조회 도구의 SSRF 결함으로 젠킨스 관리자 토큰 탈취(NebuSec 보고)", u, "2026-12-19"),
    "cause": block("탈취 자격증명·인터넷 노출 내부 도구의 SSRF 결함·삭제된 자격증명 미폐기 — ScyllaDB 데이터베이스 소프트웨어 자체의 취약점은 아님", u, "2026-12-19"),
    "impact": block("고객 클러스터 11곳 데이터 열람(일부는 네트워크 지표상 데이터 유출). 데이터 변경·삭제 증거 없음. 자체 설치 ScyllaDB는 영향 없음", u, "2026-12-19"),
    "remediation": block("공격자 주소 차단, 방화벽 규칙·SSH 키 제거, 제어면 시크릿·DB 자격증명·SSH 비밀번호 일괄 교체, 콘솔·API 선제 오프라인 후 재개, NebuSec 포렌식, FBI·이스라엘 국가사이버청 신고, 12-21 해결", u, "2026-12-19"),
    "occurred_date": "2026-12-16",
    "occurred_precision": "day",
    "discovered_date": "2026-12-18",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-19",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "복구 확인",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "ScyllaDB 공식 사고 안내문(Dor Laor, 2026-12-19 및 갱신) 원문을 직접 열람했습니다. 재침입·NebuSec 조사 내용은 The Hacker News(2026-12-23, Swati Khandelwal) 보도를 함께 확인했습니다.",
    "source_note": "침해 시점·대상·조치는 공식 안내문을 근거로 삼았습니다. 재침입 시점(12-19)과 12-21 해결 처리는 보도를 근거로 표시했습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "탈취 자격증명으로 내부 환경 침입·제어면 접근", "2026-12-16", "12월 16~17일 탈취 자격증명으로 개발·테스트 환경 침입, 제어면 자격증명 읽고 일부 클러스터 방화벽 규칙 추가", u),
        stage("declared", "사고 선언·격리", "2026-12-18", "고객 계정에 낯선 보안 그룹 항목 출현, 09:00 UTC경 사고 선언, NebuSec 선임·콘솔·API 오프라인", u),
        stage("returned", "삭제된 자격증명으로 재접근", "2026-12-19", "이미 삭제한 탈취 자격증명을 수용한 서비스로 공격자 재접근(추가 고객 데이터 접근은 미보고)", u2),
        stage("disclosed", "공식 사고 안내문 게시", "2026-12-19", "CEO 명의 안내문 게시, 고객 11곳에 데이터 유출 통지", u),
        stage("resolved", "서비스 복구·해결 처리", "2026-12-21", "주말 단계적 복구 후 12월 21일 해결 처리", u2),
    ],
    "sources": [
        press_src("ScyllaDB 공식 — A Letter from Dor Laor on the Scylla Cloud Security Incident", u, "2026-12-19", kind="공식"),
        press_src("The Hacker News — Scylla Attacker Got Back In Using Stolen Credentials ScyllaDB Had Already Deleted From Jenkins", u2, "2026-12-23"),
    ],
    "aliases": ["ScyllaDB", "Scylla Cloud", "스키아디비", "ScyllaDB breach"],
})

# 8) PyMilvus 3.0.6 — PyPI 배포 파이프라인 악용, 자격증명 탈취 코드 삽입
u = "https://thehackernews.com/2026/12/hackers-abuse-pymilvus-release-pipeline.html"
NEW.append({
    "incident_id": "pymilvus-2026",
    "org": "파이밀버스(PyMilvus, 밀버스 파이썬 SDK)",
    "org_en": "PyMilvus (milvus-io)",
    "region": "overseas",
    "country": "US",
    "industry": "오픈소스 벡터 DB SDK",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Aikido·Endor Labs·JFrog·OX Security·SafeDep·Socket·StepSecurity 연구 보고를 인용한 The Hacker News 보도로 확인했습니다.",
    "vector_type": "credential",
    "headline": "PyPI 배포 파이프라인 악용 — PyMilvus 3.0.6에 자격증명 탈취 코드 삽입(약 30분 노출)",
    "summary": "Zilliz의 오픈소스 벡터 데이터베이스 Milvus용 공식 파이썬 SDK인 PyMilvus의 3.0.6 버전이 프로젝트 자체 배포 파이프라인을 통해 자격증명 탈취 코드를 싣고 PyPI에 올라간 사실이 2026년 12월 22일 여러 보안업체 조사로 공개됐습니다. 악성 버전은 PyPI에 약 30분간 노출된 뒤 삭제됐고, 마지막 안전 버전은 3.0.5입니다. 프로젝트 워크플로는 3.0.6보다 먼저 3.1.0rc122도 TestPyPI에 올렸습니다. 탈취 코드는 'import pymilvus' 시 실행되며 클라우드 자격증명·소스 관리 토큰·환경 변수와 Claude Code·Gemini CLI·OpenCode·OpenClaw 등 AI 개발 도구 인증 정보를 노렸습니다. 다만 SafeDep 연구원에 따르면 수집 단계의 구현 오류로 파일을 모으다 충돌해 데이터를 전송하는 코드까지 도달하지 않았고, 게시된 버전은 데이터를 유출하지 않은 것으로 보입니다. 공격은 프로젝트 GitHub 자동화 계정(sre-ci-robot)이 만든 단일 커밋으로 추적되며, 공격자는 기존 릴리스 워크플로와 PyPI Trusted Publishing을 악용했습니다.",
    "vector": block("GitHub 자동화 계정(sre-ci-robot)의 단일 커밋으로 프로젝트 릴리스 워크플로·PyPI Trusted Publishing을 악용해 악성 패키지 배포", u, "2026-12-22"),
    "cause": block("배포 파이프라인(GitHub 자동화 계정·릴리스 워크플로) 악용 — 자동화 계정이 어떻게 장악됐는지는 미확인", u, "2026-12-22"),
    "impact": block("PyPI PyMilvus 3.0.6 약 30분 노출 후 제거(3.1.0rc122 TestPyPI 업로드). 탈취 코드는 구현 오류로 충돌해 데이터 전송 미도달, 게시 버전의 데이터 유출은 없는 것으로 평가. 대상: 클라우드 자격증명·소스 관리 토큰·AI 개발 도구 인증 정보", u, "2026-12-22"),
    "remediation": block("악성 버전 제거, 3.0.5로 고정·영향 환경 재구축·자격증명 교체 권고, 조사 기관(Aikido·Endor Labs·JFrog·OX Security·SafeDep·Socket·StepSecurity) 권고 발표", u, "2026-12-22"),
    "occurred_date": "2026-12-22",
    "occurred_precision": "day",
    "discovered_date": "2026-12-22",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-22",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "복구 확인",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "The Hacker News(2026-12-22, Ravie Lakshmanan) 보도를 직접 열람했습니다. 프로젝트·보안업체 보고서 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "악성 버전·노출 시간·탈취 대상·평가는 보도에 인용된 보안업체 보고를 근거로 삼았습니다. 자동화 계정 장악 경로는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "자동화 계정 커밋으로 악성 버전 3.0.6 배포", "2026-12-22", "sre-ci-robot 계정 커밋이 pymilvus/__init__.py에 160여 줄 추가, 릴리스 워크플로로 PyPI에 3.0.6 게시(약 30분 후 제거)", u),
        stage("disclosed", "보안업체 조사 공개", "2026-12-22", "여러 보안업체가 공급망 공격 분석·권고 발표", u),
    ],
    "sources": [
        press_src("The Hacker News — Hackers Abuse PyMilvus Release Pipeline to Target Cloud and AI Developer Credentials", u, "2026-12-22"),
    ],
    "aliases": ["PyMilvus", "pymilvus", "밀버스", "Milvus"],
})

# 9) Open Interpreter CI — 쓰기 권한 계정으로 CI 시크릿 덤프 워크플로 푸시
u = "https://thehackernews.com/2026/12/hackers-abuse-pymilvus-release-pipeline.html"
NEW.append({
    "incident_id": "open-interpreter-2026",
    "org": "오픈 인터프리터(Open Interpreter)",
    "org_en": "Open Interpreter (openinterpreter)",
    "region": "overseas",
    "country": "US",
    "industry": "오픈소스 AI 코딩 도구",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. SafeDep 연구 보고를 인용한 The Hacker News 보도로 확인했습니다.",
    "vector_type": "credential",
    "headline": "쓰기 권한 GitHub 계정으로 CI 시크릿 덤프 워크플로 푸시 — 릴리스 환경 포함 22개 시크릿 노출 시도",
    "summary": "SafeDep이 2026년 12월 22일 공개한 바에 따르면, Open Interpreter 프로젝트 저장소 3곳(openinterpreter/openinterpreter, openinterpreter/interpreter-workstation, openinterpreter/oo-editors)에 쓰기 권한이 있던 GitHub 계정이 CI 시크릿을 출력하는 워크플로를 푸시했습니다. 푸시는 프로젝트의 기존 기여자 계정(KillianLucas)에서 이뤄져 계정이 침해됐을 가능성이 제기됩니다. 워크플로는 Apple·Azure·AWS 릴리스용 자격증명을 포함해 22개 시크릿을 지정했고, 5회 실행이 모두 25분 안에 성공했습니다. 브랜치를 푸시하는 것만으로 실행됐고 병합·검토는 없었으며, 한 실행은 프로덕션 릴리스 환경에 도달해 13개 시크릿을 요청했고 GitHub는 배포를 성공으로 기록했습니다. 워크플로는 로그 마스킹을 우회하려 시크릿을 HEX로 출력하도록 작성됐고, 브랜치는 몇 분 안에 삭제돼 실행 로그가 남아 있지 않아 실제로 어떤 시크릿이 출력됐는지는 확인하기 어렵습니다.",
    "vector": block("쓰기 권한이 있던 기여자 GitHub 계정에서 임시 브랜치로 CI 시크릿 덤프 워크플로 푸시", u, "2026-12-22"),
    "cause": block("기여자 GitHub 계정 장악 의심 — 계정이 어떻게 침해됐는지는 미확인", u, "2026-12-22"),
    "impact": block("저장소 3곳에 22개 시크릿 지정 워크플로 5회 실행 성공(25분 내), 1회는 프로덕션 릴리스 환경에서 13개 시크릿 요청. 실제 유출된 시크릿은 로그 삭제로 미확인", u, "2026-12-22"),
    "remediation": block("브랜치 삭제(몇 분 내), SafeDep 분석 공개. 프로젝트의 공식 대응 발표는 보도에 없음", u, "2026-12-22"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-22",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "The Hacker News(2026-12-22, Ravie Lakshmanan) 보도를 직접 열람했습니다. SafeDep 보고 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "저장소·워크플로 내용·실행 결과는 보도에 인용된 SafeDep 보고를 근거로 삼았습니다. 발생 시점과 실제 유출 시크릿은 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("disclosed", "SafeDep 보고 공개", "2026-12-22", "CI 시크릿 덤프 워크플로 푸시 사실 공개, 브랜치는 몇 분 내 삭제됨", u),
    ],
    "sources": [
        press_src("The Hacker News — Hackers Abuse PyMilvus Release Pipeline to Target Cloud and AI Developer Credentials", u, "2026-12-22"),
    ],
    "aliases": ["Open Interpreter", "오픈 인터프리터", "Open Interpreter CI"],
})

# 10) 카네기멜런대 — AI 기반 공격 탐지, 기본 보호(default-protect) 태세 전환
u = "https://www.cmu.edu/computing/verify/12.21.26_campus_update.pdf"
u2 = "https://www.darkreading.com/cyberattacks-data-breaches/carnegie-mellon-duke-ai-assisted-cyberattacks"
NEW.append({
    "incident_id": "cmu-ai-attack-2026",
    "org": "카네기멜런대학교(Carnegie Mellon University)",
    "org_en": "Carnegie Mellon University",
    "region": "overseas",
    "country": "US",
    "industry": "고등교육",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. CMU Computing Services가 2026-12-21 커뮤니티에 보낸 사고·서비스 복구 업데이트 원문을 직접 열람했습니다.",
    "vector_type": "system",
    "headline": "AI 기반 공격 탐지 — 원격 접속 제한 등 '기본 보호' 태세 전환, 데이터 유출 증거 없음",
    "summary": "카네기멜런대학교(CMU)는 2026년 12월 18일 오전 8시(ET) 계획대로 '기본 보호(default-protect)' 태세로 전환해 일부 서비스·웹사이트의 원격 접속을 제거했고, 같은 날 정오(ET) 컴퓨팅 시스템에 대한 AI 기반 공격을 탐지해 즉시 원격 접속을 제한하고 영향을 평가했습니다. 총정보책임자(CISO) Stan Waddell의 12월 21일 업데이트에 따르면 당시 평가는 거의 완료됐고 개인적·기관적 데이터가 유출됐다는 증거는 없었습니다. Gmail·Google 캘린더·Canvas·Slate·Workday 등 클라우드 서비스는 접근 제한이나 중단이 없었습니다. 대학은 주말 동안 침해 격리를 확인하고 새 VPN 등 추가 보호 조치를 도입한 뒤 학내 컴퓨팅 서비스와 학과 웹사이트의 원격 접속을 단계적으로 복구했습니다. CMU는 AI 지원 공격은 예외적으로 빠르게 움직이고 확산될 수 있다며 레거시 소프트웨어가 특히 취약하다고 밝혔습니다.",
    "vector": block("2026-12-18 정오(ET) AI 기반 공격 탐지 — 공격 경로·구체 수법은 공개되지 않음", u, "2026-12-21"),
    "cause": block("AI 기반(AI-assisted) 공격으로 밝힘 — 구체 침해 경로·악용 취약점은 미공개", u, "2026-12-21"),
    "impact": block("개인적·기관적 데이터 유출 증거 없음. 원격 접속이 제한된 컴퓨팅 서비스·일부 웹사이트와 학과 사이트 일시 제한. 클라우드 서비스(Gmail·캘린더·Canvas·Slate·Workday) 영향 없음", u, "2026-12-21"),
    "remediation": block("즉시 원격 접속 제한으로 격리, 주말간 침해 격리 확인·새 VPN 등 추가 보호 조치, 시스템별 보안 요구 검토 후 단계적 원격 접속 복구", u, "2026-12-21"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-18",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-21",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "복구 확인",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "CMU Computing Services의 2026-12-21 커뮤니티 업데이트 원문을 직접 열람했습니다. Dark Reading(2026-12-23, Tara Seals) 보도로 맥락을 함께 확인했습니다.",
    "source_note": "탐지 시각·조치·유출 증거 없음은 CMU 공식 업데이트를 근거로 삼았습니다. 침해 경로·공격 주체는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("noticed", "AI 기반 공격 탐지·원격 접속 제한", "2026-12-18", "오전 8시(ET) 기본 보호 태세 전환, 정오(ET) AI 기반 공격 탐지 후 즉시 원격 접속 제한", u),
        stage("contained", "침해 격리 확인·새 VPN 등 보호 조치", "", "주말간 침해 격리 확인, 새 VPN 등 추가 보호 조치 도입", u),
        stage("disclosed", "커뮤니티 업데이트·단계적 복구", "2026-12-21", "데이터 유출 증거 없다고 발표, 서비스 단계적 원격 복구", u),
    ],
    "sources": [
        press_src("Carnegie Mellon University Computing Services — Update on CMU's Cybersecurity Incident and Service Restoration (2026-12-21)", u, "2026-12-21", kind="공식"),
        press_src("Dark Reading — Carnegie Mellon, Duke Face AI-Assisted Cyberattacks", u2, "2026-12-23"),
    ],
    "aliases": ["Carnegie Mellon", "CMU", "카네기멜런", "카네기멜런대"],
})

# 11) 듀크대 — AI 기반 공격으로 Duke Stores·Fuqua School 온라인 서비스 제한
u = "https://today.duke.edu/2026/12/access-duke-online-resources-restricted-due-cyberattacks"
u2 = "https://www.darkreading.com/cyberattacks-data-breaches/carnegie-mellon-duke-ai-assisted-cyberattacks"
NEW.append({
    "incident_id": "duke-ai-attack-2026",
    "org": "듀크대학교(Duke University)",
    "org_en": "Duke University",
    "region": "overseas",
    "country": "US",
    "industry": "고등교육",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Duke Today가 2026-12-20 게시한 사이버 보안 사고 공지를 직접 열람했습니다.",
    "vector_type": "system",
    "headline": "AI 기반 공격으로 Duke Stores·Fuqua School 온라인 서비스 제한 — '기본 차단' 태세 조기 전환",
    "summary": "미국 듀크대학교가 2026년 12월 주말 사이버 보안 사고로 Duke Stores와 Fuqua School of Business의 온라인 접근을 제한했다고 12월 20일 Duke Today에 공지했습니다. Duke Stores 웹사이트는 일요일 밤 10시 기준 접속 불가 상태였고 복구 시점은 미정이었으며, Fuqua가 호스팅하는 웹사이트와 서비스는 듀크 네트워크나 듀크 VPN 사용자로 제한됐습니다. 듀크 정보보안팀은 안전이 확인되면 접근을 복구하겠다고 밝혔습니다. 다크리딩 보도에 따르면 듀크 CISO Nick Tripp은 최근 몇 달간 사고 빈도가 크게 늘어 지난 한 주에만 과거 몇 년치에 맞먹는 사고를 겪었고 Trinity College of Arts & Sciences와 듀크 GitLab 인스턴스도 공격을 받았다고 전했습니다. 듀크는 당초 2027년 초로 예정했던 '기본 차단(default deny)' 태세를 12월 21일로 앞당겨 시행했습니다. 듀크는 공격이 AI 도구로 점점 강화되고 있다고 밝혔습니다.",
    "vector": block("주말 사이 사이버 보안 사고로 Duke Stores·Fuqua School 온라인 접근 제한 — 침해 경로·수법은 공개되지 않음", u, "2026-12-20"),
    "cause": block("공개되지 않음. 듀크는 최근 사고 빈도 급증과 AI 도구 기반 공격을 언급", u, "2026-12-20"),
    "impact": block("Duke Stores 웹사이트 접속 불가, Fuqua School 웹사이트·서비스는 듀크 네트워크·VPN으로 제한. Trinity College of Arts & Sciences·GitLab 인스턴스도 최근 공격(보도 인용). 데이터 유출 여부 미공개", u, "2026-12-20"),
    "remediation": block("온라인 접근 제한, 안전 확인 후 복구, '기본 차단(default deny)' 태세를 12월 21일로 조기 시행, VPN 경유 접속 등", u, "2026-12-20"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-20",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-20",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "Duke Today 공지(2026-12-20) 원문을 직접 열람했습니다. CISO 발언·다른 공격 사례·기본 차단 조기 시행은 Dark Reading(2026-12-23, Tara Seals) 보도를 함께 확인했습니다.",
    "source_note": "서비스 영향·조치는 듀크 공지를 근거로 삼았습니다. 침해 경로·데이터 유출 여부·발생 시점은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("disclosed", "Duke Today 공지 — 온라인 접근 제한", "2026-12-20", "Duke Stores 웹사이트 접속 불가, Fuqua School 서비스는 듀크 네트워크·VPN으로 제한", u),
        stage("contained", "기본 차단(default deny) 태세 조기 시행", "2026-12-21", "당초 2027년 초 예정이던 기본 차단 태세를 12월 21일로 앞당겨 시행", u2),
    ],
    "sources": [
        press_src("Duke Today — Access to Duke Online Resources Restricted Due to Cybersecurity Incident (2026-12-20)", u, "2026-12-20", kind="공식"),
        press_src("Dark Reading — Carnegie Mellon, Duke Face AI-Assisted Cyberattacks", u2, "2026-12-23"),
    ],
    "aliases": ["Duke University", "듀크대", "듀크대학교", "Duke"],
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
    note = note.replace("수록 404건은 2026-12-23까지", "수록 %d건은 %s까지" % (len(incidents), TODAY))
    meta["curated_note"] = note

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("-> 추가 %d건: %s" % (len(added), ", ".join(added)))
    print("-> 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (len(incidents), breach, regulatory, domestic, overseas))


if __name__ == "__main__":
    main()
