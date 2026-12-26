# -*- coding: utf-8 -*-
"""2026-12-27 보안사고 아카이브 확충 — 원문 대조로 확인된 신규 사고만 추가한다.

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
TODAY = "2026-12-27"


def stage(key, label, date, detail, url, date_label=None):
    return {
        "key": key,
        "label": label,
        "date": date,
        "date_label": date_label if date_label is not None else (date or "미확인"),
        "detail": detail,
        "source_url": url,
    }


def block(label, url, date, source_date=None):
    return {"label": label, "source_url": url, "source_date": source_date or date}


def press_src(label, url, date, kind="언론"):
    return {"label": label, "url": url, "date": date, "kind": kind}


NEW = []

# 1) 중원대학교 — 학사 DB 외부 서버 조회 흔적, 개인정보 유출 추정
u = "https://www.boannews.com/news/articleView.html?idxno=148246"
u2 = "https://www.dailysecu.com/news/articleView.html?idxno=210502"
NEW.append({
    "incident_id": "jungwon-univ-2026",
    "org": "중원대학교",
    "org_en": "Jungwon University",
    "region": "domestic",
    "country": "KR",
    "industry": "교육·대학",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 중원대학교 홈페이지 개인정보 유출 안내문을 인용한 보안뉴스·데일리시큐 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "학사 DB에서 외부 서버의 개인정보 조회 흔적 확인 — 주민등록번호·계좌번호 등 유출 추정",
    "summary": "중원대학교가 2026년 12월 22일 오전 10시 37분경 학사 데이터베이스(DB) 접근 기록을 점검하던 중 외부 서버에서 개인정보를 조회한 기록을 발견하고 개인정보 유출 가능성을 확인했습니다. 대학은 12월 24일 총장 명의의 개인정보 유출 안내문과 사과문을 홈페이지에 게시했으며, 유출이 추정되는 항목으로 이름·주민등록번호·휴대전화번호·일반전화번호·이메일·주소·계좌번호·보호자 정보(이름·관계·전화번호)·사진·아이디·비밀번호 등 12개 항목을 제시했습니다. 중원대학교는 사고 인지 직후 공격자 IP와 관련 시스템의 통신을 차단하고 관련 로그를 확보해 원인을 조사 중이며, 교육부와 개인정보보호위원회에 사고를 신고했습니다. 대학은 구성원에게 통합정보시스템·포털 비밀번호와 동일 비밀번호를 쓰는 외부 서비스의 비밀번호 변경, 기관 사칭 전화·문자 주의, 명의도용방지서비스 확인을 권고했습니다. 정확한 공격 발생 시점과 침투 경로, 실제 유출 여부와 피해 인원, 비밀번호 암호화 여부는 공개되지 않았습니다.",
    "vector": block("학사 DB 접근 기록 점검 중 외부 서버에서 개인정보를 조회한 기록 발견(2026-12-22 오전 10시 37분경) — 침투 경로는 미공개", u2, "2026-12-26"),
    "cause": block("외부 서버에서 학사 DB의 개인정보를 조회 — 구체적인 침투 경로·취약점은 공개되지 않음", u2, "2026-12-26"),
    "impact": block("유출 추정 항목 12개: 이름, 주민등록번호, 휴대전화번호, 일반전화번호, 이메일, 주소, 계좌번호, 보호자 정보(이름·관계·전화번호), 사진, 아이디, 비밀번호. 실제 유출 여부·피해 인원은 조사 중", u, "2026-12-26"),
    "remediation": block("공격자 IP·관련 시스템 통신 차단, 로그 확보·원인 조사, 교육부·개인정보보호위원회 신고, 비밀번호 변경·명의도용방지서비스 확인 안내", u2, "2026-12-26"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-22",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-24",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u2,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-26 09:31)·데일리시큐(2026-12-26 18:03) 보도를 직접 열람했습니다. 데일리시큐가 중원대 홈페이지 안내문 게시 내용을 확인했다고 전했지만 안내문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "인지 일시·유출 추정 항목·조치는 두 보도에 인용된 대학 안내문을 근거로 삼았습니다. 공격 발생 시점·피해 규모는 대학이 공개하지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u2,
    "penalties": [],
    "stages": [
        stage("occurred", "학사 DB 외부 조회 흔적 발견", "2026-12-22",
              "오전 10시 37분경 학사 DB 접근 기록 점검 중 외부 서버에서 개인정보를 조회한 기록 발견, 유출 가능성 확인", u2, "2026-12-22 10:37"),
        stage("responding", "공격자 IP 차단·관계기관 신고", "2026-12-22",
              "공격자 IP·관련 시스템 통신 차단, 관련 로그 확보·원인 조사, 교육부·개인정보보호위원회 신고", u),
        stage("disclosed", "총장 명의 안내문·사과문 게시 및 보도", "2026-12-24",
              "12월 24일 홈페이지 공지사항에 총장 명의 개인정보 유출 안내문·사과문 게시, 12월 26일 보도", u),
    ],
    "sources": [
        press_src("보안뉴스 — 중원대학교, 외부 해킹으로 개인정보 유출 추정... 긴급 보안조치 착수", u, "2026-12-26"),
        press_src("데일리시큐 — 중원대학교 학사시스템 해킹…주민등록번호·계좌번호·보호자 정보 유출 추정", u2, "2026-12-26"),
    ],
    "aliases": ["중원대", "중원대학교", "Jungwon University", "중원대 해킹"],
})

# 2) 광주과학기술원(GIST) — 슈퍼컴퓨팅센터 OpenHPC AI 플랫폼 침해
u = "https://www.boannews.com/news/articleView.html?idxno=148249"
NEW.append({
    "incident_id": "gist-openhpc-2026",
    "org": "광주과학기술원(GIST) 슈퍼컴퓨팅센터",
    "org_en": "Gwangju Institute of Science and Technology (GIST)",
    "region": "domestic",
    "country": "KR",
    "industry": "교육·대학",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. GIST 홈페이지 공지사항을 인용한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "슈퍼컴퓨팅센터 AI 플랫폼(OpenHPC) DB 무단 복사 — 회원 329명 개인정보 유출",
    "summary": "광주과학기술원(GIST)이 운영하는 슈퍼컴퓨팅센터 AI 플랫폼(OpenHPC)에 외부 해킹 공격이 발생해 회원 329명의 개인정보가 유출됐습니다. 공격자는 2026년 12월 20일 오후 5시 45분부터 6시 15분까지 약 30분간 플랫폼에 무단 접근해 회원정보가 저장된 데이터베이스(DB)를 복사했으며, 현재와 탈퇴회원을 포함해 329명의 정보가 유출된 것으로 확인됐습니다. 유출 항목은 이름·아이디·비밀번호 변환값·휴대전화 번호·이메일 주소·소속이고 이용자별로 차이가 있을 수 있습니다. 복사된 데이터가 플랫폼 외부로 실제 반출됐는지는 조사 중입니다. GIST는 12월 21일 침해 정황을 처음 확인하고 의심 접속 차단·의심 계정 비활성화·권한 회수·관리자 인증정보와 서버 인증키 교체를 진행했으며, 12월 22일에는 피해 시스템 전체의 네트워크를 차단하고 개인정보보호위원회 등 관계기관에 신고했습니다. GIST는 12월 24일 홈페이지 공지사항으로 이 사실을 알렸고, 관계기관 조사에 협조한 뒤 시스템 안전성 점검을 마치면 서비스를 재개할 계획입니다.",
    "vector": block("슈퍼컴퓨팅센터 AI 플랫폼(OpenHPC)에 외부 무단 접근(2026-12-20 17:45~18:15 약 30분), 회원정보 DB 복사", u, "2026-12-26"),
    "cause": block("외부 해킹 공격 — 구체적인 침투 경로·취약점은 공개되지 않음", u, "2026-12-26"),
    "impact": block("회원·탈퇴회원 329명의 이름, 아이디, 비밀번호 변환값, 휴대전화 번호, 이메일 주소, 소속. DB 외부 반출 여부는 조사 중", u, "2026-12-26"),
    "remediation": block("12월 21일 의심 접속 차단·의심 계정 비활성화·권한 회수, 관리자 인증정보·서버 인증키 교체, 12월 22일 피해 시스템 전체 네트워크 차단, 개인정보보호위원회 등 신고, 서비스 재개 일정은 추후 안내", u, "2026-12-26"),
    "occurred_date": "2026-12-20",
    "occurred_precision": "day",
    "discovered_date": "2026-12-21",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-24",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-26 15:10) 보도를 직접 열람했습니다. GIST 12월 24일 홈페이지 공지사항 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "침해 시각·피해 인원·유출 항목·조치는 보도에 인용된 GIST 공지사항을 근거로 삼았습니다. DB의 실제 외부 반출 여부는 확인되지 않아 '조사 중'으로 적었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "OpenHPC 플랫폼 무단 접근·DB 복사", "2026-12-20",
              "오후 5시 45분~6시 15분 약 30분간 무단 접근, 회원정보 DB 복사(회원 329명)", u, "2026-12-20 17:45"),
        stage("responding", "침해 정황 확인·차단 조치", "2026-12-21",
              "침해 정황 확인, 의심 접속 차단·의심 계정 비활성화·권한 회수, 관리자 인증정보·서버 인증키 교체", u),
        stage("responding", "피해 시스템 네트워크 차단·신고", "2026-12-22",
              "피해 시스템 전체 네트워크 차단, 개인정보보호위원회 등 관계기관 신고", u),
        stage("disclosed", "홈페이지 공지·보도", "2026-12-24",
              "GIST 홈페이지 공지사항 게시, 12월 26일 보도", u),
    ],
    "sources": [
        press_src("보안뉴스 — GIST AI 플랫폼 해킹... 회원 329명 개인정보 유출", u, "2026-12-26"),
    ],
    "aliases": ["GIST", "광주과학기술원", "지스트", "OpenHPC", "GIST 슈퍼컴퓨팅센터"],
})

# 3) 일본골프협회 — 웹사이트 서버 무단 접근, 선수 1만 2,400명 정보 유출
u = "https://www.boannews.com/news/articleView.html?idxno=148247"
NEW.append({
    "incident_id": "jga-2026",
    "org": "일본골프협회",
    "org_en": "Japan Golf Association",
    "region": "overseas",
    "country": "JP",
    "industry": "스포츠·협회",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 교도통신을 인용한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "일본골프협회 웹사이트 서버 무단 접근 — 선수 약 1만 2,400명 주소·계좌 정보 유출",
    "summary": "일본골프협회가 사이버 공격을 받아 프로·아마추어 골프 선수 약 1만 2,400명의 개인정보가 유출됐습니다. 교도통신에 따르면 협회는 공식 웹사이트 서버에서 무단 접근이 확인돼 선수들의 개인정보가 외부로 유출됐다고 2026년 12월 25일 밝혔습니다. 유출된 정보는 경기관리 시스템에 등록된 데이터로 선수들의 주소·전화번호·이메일 주소가 포함됐고, 경기 상금 지급에 쓰이는 은행 계좌 정보도 포함된 것으로 파악됐습니다. 협회는 신용카드 정보와 계정 비밀번호는 유출되지 않았다고 설명했습니다. 협회는 현재 웹사이트 운영을 중단한 상태이며 추가 피해 방지를 위해 시스템 보안을 점검하고 개인정보 관리 체계를 개선하고 있습니다. 최초 침입 시점과 침투 경로는 공개되지 않았습니다.",
    "vector": block("공식 웹사이트 서버에서 무단 접근 확인 — 경기관리 시스템에 등록된 선수 정보 유출", u, "2026-12-26"),
    "cause": block("웹사이트 서버 무단 접근 — 최초 침입 시점·경로·취약점은 공개되지 않음", u, "2026-12-26"),
    "impact": block("프로·아마추어 선수 약 1만 2,400명의 주소, 전화번호, 이메일, 상금 지급용 은행 계좌 정보. 신용카드 정보·계정 비밀번호는 유출되지 않았다고 협회 발표", u, "2026-12-26"),
    "remediation": block("웹사이트 운영 중단, 시스템 보안 점검·개인정보 관리 체계 개선", u, "2026-12-26"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-25",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-26 09:49) 보도를 직접 열람했습니다. 교도통신 보도·일본골프협회 발표 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발표일·피해 인원·유출 항목·조치는 보도에 인용된 교도통신·협회 발표를 근거로 삼았습니다. 발생·인지 시점은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("disclosed", "협회 발표·보도", "2026-12-25",
              "12월 25일 협회가 웹사이트 서버 무단 접근·선수 정보 유출 발표(교도통신), 12월 26일 보도", u),
        stage("responding", "웹사이트 운영 중단·보안 점검", "2026-12-25",
              "웹사이트 운영 중단, 시스템 보안 점검·개인정보 관리 체계 개선", u),
    ],
    "sources": [
        press_src("보안뉴스 — 일본골프협회 해킹... 선수 1만2400명 개인정보 유출", u, "2026-12-26"),
    ],
    "aliases": ["일본골프협회", "Japan Golf Association", "JGA", "일본 골프협회"],
})

# 4) 일본 디지털청 — 마이나포털 연계 전자민원 시스템 무단 접근, 약 30만 명 정보 유출 가능성
u = "https://www.dailysecu.com/news/articleView.html?idxno=210505"
NEW.append({
    "incident_id": "jp-digital-agency-2026",
    "org": "일본 디지털청(마이나포털 연계 전자신청·법인설립 원스톱 서비스)",
    "org_en": "Digital Agency of Japan",
    "region": "overseas",
    "country": "JP",
    "industry": "정부·공공",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 일본 디지털청 발표를 인용한 데일리시큐 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "마이나포털 연계 전자민원 시스템 무단 접근 — 약 30만 명 개인정보 유출 가능성",
    "summary": "일본 디지털청이 행정 포털 '마이나포털'과 연결된 전자민원 시스템에서 외부의 무단 접근을 확인했다고 2026년 12월 25일 밝혔습니다. 개인정보가 유출됐을 가능성이 있는 사람은 약 30만 명이며, 조사 대상에는 이용자가 신청서를 작성하다 제출을 중단했을 때 시스템에 남은 자료도 포함됐습니다. 디지털청은 12월 19일 신청 시스템에서 여러 건의 오류를 감지해 조사에 착수했고, 무단 접근을 확인한 뒤 당일 외부 접근을 차단하고 지방자치단체 전자신청과 법인설립 원스톱 서비스를 중단했습니다. 유출 가능 정보는 이름·주소·이메일 주소·전화번호 등이고, 약 30만 명 가운데 마이넘버가 포함된 경우가 약 9,000명, 계좌번호가 포함된 경우가 약 1만 1,000명입니다. 계좌번호는 이용자가 신청서에 직접 입력한 정보이며 예금 잔액은 유출되지 않았고 공금 수령 계좌 서비스에도 영향이 없다고 디지털청은 설명했습니다. 디지털청은 25일까지 개인정보 악용에 따른 2차 피해를 확인하지 못했으며 대상자를 파악하는 대로 개별 통지하고 2027년 1월 중 최대한 이른 시기에 서비스를 복구할 계획입니다. 최초 침입 시점과 구체적인 침입 경로는 공개하지 않았습니다.",
    "vector": block("마이나포털과 연결된 전자신청 시스템에 외부 무단 접근(12월 19일 오류 감지·조사 중 확인, 당일 차단)", u, "2026-12-26"),
    "cause": block("외부 무단 접근 — 최초 침입 시점·구체적 침입 경로는 미공개", u, "2026-12-26"),
    "impact": block("약 30만 명 개인정보 유출 가능성 — 이름, 주소, 이메일, 전화번호 등. 마이넘버 약 9,000명분, 계좌번호 약 1만 1,000명분 포함. 미제출 신청서 자료 포함. 예금 잔액 유출 없음", u, "2026-12-26"),
    "remediation": block("12월 19일 외부 접근 차단, 지자체 전자신청·법인설립 원스톱 서비스 중단, 개별 통지, 2027년 1월 중 조기 복구 계획", u, "2026-12-26"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-19",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-25",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-26 19:19) 보도를 직접 열람했습니다. 일본 디지털청 발표 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "감지·차단 시점, 유출 가능 인원·항목, 복구 계획은 보도에 인용된 디지털청 발표를 근거로 삼았습니다. 최초 침입 시점은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "전자신청 시스템 오류 감지·조사 착수", "2026-12-19",
              "신청 시스템에서 여러 건의 오류 감지, 조사 착수 후 무단 접근 확인·당일 외부 접근 차단, 지자체 전자신청·법인설립 원스톱 서비스 중단", u),
        stage("disclosed", "디지털청 발표·보도", "2026-12-25",
              "약 30만 명 유출 가능성 발표, 12월 26일 보도", u),
    ],
    "sources": [
        press_src("데일리시큐 — 일본 정부 전자민원 시스템 침해…미제출 신청서 등 약 30만 명 개인정보 유출 가능성", u, "2026-12-26"),
    ],
    "aliases": ["일본 디지털청", "마이나포털", "マイナポータル", "Digital Agency", "일본 전자민원"],
})

# 5) 스미토모생명 — Vitality 포인트 사이트 침해, 회원 2만 9,000명 정보 유출
u = "https://www.dailysecu.com/news/articleView.html?idxno=210508"
NEW.append({
    "incident_id": "sumitomo-vitality-2026",
    "org": "스미토모생명(住友生命) Vitality 포인트 사이트",
    "org_en": "Sumitomo Life Insurance Company",
    "region": "overseas",
    "country": "JP",
    "industry": "보험·금융",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 스미토모생명 발표를 인용한 데일리시큐 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "Vitality 포인트 사이트 위탁 시스템 침해 — 회원 2만 9,000명 정보 유출, 9,000명 포인트 무단 교환",
    "summary": "일본 스미토모생명은 건강관리 프로그램 '바이탈리티(Vitality)'의 포인트 전용 사이트에서 회원 약 2만 9,000명의 정보가 유출됐다고 2026년 12월 25일 밝혔습니다. 이 가운데 약 9,000명은 보유 포인트가 전자상품권 등으로 무단 교환되는 피해를 입었습니다. 스미토모생명은 12월 20일 외부 업체가 개발·유지보수를 맡은 사이트의 로그인 인증 기능에서 무단 접근을 확인했고, 당일 조사에서 회원정보 유출과 포인트 무단 교환이 드러나자 사이트 운영을 중단했습니다. 유출 항목은 회원번호·포인트 잔액·교환 이력(교환 일시·금액·교환처·기프트코드)이며 현재 회원뿐 아니라 과거 가입자도 영향을 받았습니다. 회사는 해당 사이트에 이름·주소·전화번호·신용카드 정보를 보관하지 않았고 보험계약과 바이탈리티의 다른 서비스에는 영향이 없었다고 설명했습니다. 스미토모생명은 무단 교환된 포인트를 모두 복구해 고객 잔액을 원상회복했으며, 25일 발표 당시 포인트 무단 교환 이외의 추가 악용이나 유출 정보의 인터넷 공개는 확인되지 않았습니다. 회사는 피해 고객에게 순차적으로 안내하고 인증 기능에 적용한 대책의 효과를 확인한 뒤 사이트를 재개할 방침입니다.",
    "vector": block("외부 업체가 개발·유지보수한 Vitality 포인트 사이트 로그인 인증 기능에서 무단 접근(2026-12-20 확인)", u, "2026-12-26"),
    "cause": block("위탁 사이트 로그인 인증 기능의 무단 접근 — 구체적 경로·취약점은 공개되지 않음", u, "2026-12-26"),
    "impact": block("회원 약 2만 9,000명의 회원번호·포인트 잔액·교환 이력(교환 일시·금액·교환처·기프트코드) 유출. 이 중 약 9,000명 포인트가 전자상품권 등으로 무단 교환. 이름·주소·전화번호·신용카드 정보는 보관하지 않았다고 회사 발표", u, "2026-12-26"),
    "remediation": block("12월 20일 사이트 운영 중단, 무단 교환 포인트 전액 복구·잔액 원상회복, 피해 고객 순차 안내, 인증 대책 효과 확인 후 사이트 재개", u, "2026-12-26"),
    "occurred_date": "2026-12-20",
    "occurred_precision": "day",
    "discovered_date": "2026-12-20",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-25",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-26 20:12) 보도를 직접 열람했습니다. 스미토모생명 발표 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "탐지 일시·피해 인원·유출 항목·조치는 보도에 인용된 회사 발표를 근거로 삼았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "Vitality 포인트 사이트 무단 접근 확인·운영 중단", "2026-12-20",
              "위탁 사이트 로그인 인증 기능 무단 접근 확인, 당일 회원정보 유출·포인트 무단 교환 확인 후 사이트 운영 중단", u),
        stage("responding", "무단 교환 포인트 복구", "2026-12-20",
              "무단 교환된 포인트 전액 복구, 고객 잔액 원상회복", u),
        stage("disclosed", "회사 발표·보도", "2026-12-25",
              "회원 약 2만 9,000명 유출·약 9,000명 포인트 무단 교환 발표, 12월 26일 보도", u),
    ],
    "sources": [
        press_src("데일리시큐 — 일본 스미토모생명 위탁 시스템 침해…회원 2만9,000명 정보 유출, 9,000명 포인트 무단 교환", u, "2026-12-26"),
    ],
    "aliases": ["스미토모생명", "住友生命", "Sumitomo Life", "바이탈리티", "Vitality"],
})

# 6) 호주 Supré — 결제 페이지 WebRTC 스키머로 고객 3만 2,000명 카드 정보 유출 가능성
u = "https://thehackernews.com/2026/12/webrtc-skimmer-may-have-stolen-32000.html"
NEW.append({
    "incident_id": "supre-skimmer-2026",
    "org": "Supré (호주 패션 소매)",
    "org_en": "Supré",
    "region": "overseas",
    "country": "AU",
    "industry": "유통·소매",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 회사 성명을 인용한 ABC News 보도를 The Hacker News가 전해 확인했습니다.",
    "vector_type": "web",
    "headline": "결제 페이지 WebRTC 스키머로 고객 3만 2,000명 신용카드 정보 유출 가능성",
    "summary": "호주 패션 소매업체 Supré가 3만 2,000명이 넘는 고객의 신용카드 정보가 스키밍 공격으로 탈취됐을 수 있다고 밝혔습니다. ABC News에 따르면 스키머는 2026년 11월 10일부터 12월 24일까지 해당 업체 결제 페이지에 존재했으며 현재 제거됐습니다. 회사 대변인은 호주 공영방송에 공유한 성명에서 스키머가 이미 사이트에서 제거됐다고 말했습니다. Ohey와 Sansec은 이 웹사이트 침해를 KghRtc(일명 QuickFetch)로 추적되는 위협 행위자에 귀속시켰으며, 스키머는 WebRTC를 이용해 카드 정보를 탈취하는 방식이었습니다. The Hacker News는 여러 스키머 조직이 최근 온라인 소매·티켓·접근성·가구 플랫폼을 대상으로 공격을 크게 늘렸다고 전했습니다. 이런 공격은 해당 웹사이트 자체를 직접 침해하기보다 jsDelivr 같은 오픈소스 CDN, 접근성 위젯, 광고·분석 스크립트, 악성 Google Tag Manager 컨테이너 등을 통해 스키머를 배포하는 방식입니다.",
    "vector": block("결제 페이지에 스키머 설치(2026-11-10~12-24, 현재 제거) — WebRTC 데이터 채널로 카드 정보 전송", u, "2026-12-26"),
    "cause": block("KghRtc(일명 QuickFetch)로 추적되는 위협 행위자 귀속(Ohey·Sansec) — 제3자 스크립트·CDN 경유 배포", u, "2026-12-26"),
    "impact": block("고객 3만 2,000명 이상의 신용카드 정보가 탈취됐을 가능성. 결제 페이지 스키머는 2026-11-10~12-24 존재", u, "2026-12-26"),
    "remediation": block("사이트에서 스키머 제거(회사 대변인 성명)", u, "2026-12-26"),
    "occurred_date": "2026-11-10",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-24",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "The Hacker News(2026-12-26, Ravie Lakshmanan) 보도를 직접 열람했습니다. ABC News 보도·회사 성명 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "스키머 존재 기간·노출 규모·제거는 보도에 인용된 ABC News·회사 대변인 성명을, 공격자 귀속은 Ohey·Sansec 분석을 근거로 삼았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "결제 페이지 스키머 가동", "2026-11-10",
              "스키머가 결제 페이지에 2026-11-10부터 12-24까지 존재", u),
        stage("disclosed", "회사 확인·보도", "2026-12-24",
              "ABC News 보도로 공개(회사 성명), 스키머 제거, 12월 26일 The Hacker News 보도", u),
    ],
    "sources": [
        press_src("The Hacker News — WebRTC Skimmer May Have Stolen 32,000+ Supré Customers’ Credit Card Data", u, "2026-12-26"),
    ],
    "aliases": ["Supré", "Supre", "슈프레", "Supré 스키머", "KghRtc", "QuickFetch"],
})

# 7) 미국 Orlando Health — AI 기반 공격 도구 ARTEX 공격으로 IT 시스템 오프라인
u = "https://www.bleepingcomputer.com/news/security/orlando-health-confirms-ai-powered-artex-cyberattack/"
NEW.append({
    "incident_id": "orlando-health-2026",
    "org": "올랜도 헬스(Orlando Health)",
    "org_en": "Orlando Health, Inc.",
    "region": "overseas",
    "country": "US",
    "industry": "의료",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Orlando Health 홈페이지 업데이트를 인용한 BleepingComputer 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "AI 기반 공격 도구 ARTEX 공격으로 일부 IT 시스템 오프라인 — 환자 포털 부분 복구",
    "summary": "미국 플로리다주 의료 시스템 Orlando Health가 AI 기반 공격 도구 ARTEX를 이용한 사이버 공격으로 피해를 입었다고 홈페이지 업데이트에서 확인했습니다. Orlando Health는 2026년 12월 20일 저녁 환자·직원·조직을 보호하기 위해 일부 기술 시스템을 자발적으로 오프라인으로 전환했다고 밝혔습니다. 조직은 사이버보안 전문가와 함께 공격을 봉쇄하고 시스템을 복구 중이며 복구에 며칠에서 몇 주가 걸릴 수 있다고 경고했습니다. Orlando Health는 계속 환자 진료를 제공하고 플로리다 내 모든 응급실을 정상 운영했지만, 의료진은 종이와 펜으로 업무를 전환했고 이미징 센터 환자에게는 종이 영상의뢰서를 지참하도록 안내했으며 정부 기관 승인을 받아 워터마크가 있는 종이 처방전을 임시로 사용했습니다. 12월 24일(목) MyChart 환자 포털 접근을 부분 복구했지만 예약·청구서 결제·처방 리필 요청은 이용할 수 없었습니다. 12월 25일 업데이트에서 IT팀은 ARTEX 위협 봉쇄를 진행하고 직원 비밀번호 재설정을 요구했으며, EHR 업체 Epic이 Chromebook 400대를 지원했습니다. 12월 26일(토) 업데이트에서 Orlando Health는 공격이 봉쇄됐다고 믿으며 시스템이 안전한지 확인하는 중이라고 밝혔습니다. 침입 경로와 환자·직원 데이터 접근·유출 여부는 공개되지 않았습니다. ARTEX는 2026년 7월 공개된 오픈소스 AI 기반 침투 테스트 프레임워크로, FBI는 11월 여러 위협 행위자가 ARTEX를 이용해 정부·의료·기술·국방·금융 분야를 대상으로 공격하고 있다고 경고했습니다.",
    "vector": block("AI 기반 공격 도구 ARTEX를 이용한 사이버 공격 — 12월 20일 저녁 일부 IT 시스템 오프라인 전환", u, "2026-12-26"),
    "cause": block("ARTEX(AI 기반 침투 테스트 프레임워크)를 이용한 공격 — 침입 경로는 공개되지 않음", u, "2026-12-26"),
    "impact": block("일부 IT 시스템 오프라인 전환, MyChart 포털 부분 중단·예약·결제·처방 리필 불가, 종이 기반 진료 전환. 환자·직원 데이터 접근·유출 여부는 미공개", u, "2026-12-26"),
    "remediation": block("12월 20일 일부 시스템 자발적 오프라인, 사이버보안 전문가와 봉쇄·복구, 직원 비밀번호 재설정 요구, 12월 24일 MyChart 부분 복구, 12월 26일 공격 봉쇄 판단·시스템 안전 확인 중", u, "2026-12-26"),
    "occurred_date": "2026-12-20",
    "occurred_precision": "day",
    "discovered_date": "2026-12-20",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-26",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "복구 확인",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-26, Lawrence Abrams) 보도를 직접 열람했습니다. Orlando Health 홈페이지 업데이트 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "오프라인 전환·복구 경과·조치는 보도에 인용된 Orlando Health 홈페이지 업데이트를 근거로 삼았습니다. 침입 경로와 데이터 유출 여부는 회사가 밝히지 않아 '미공개'로 적었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "ARTEX 공격 대응 위해 일부 IT 시스템 오프라인", "2026-12-20",
              "12월 20일 저녁 환자·직원·조직 보호를 위해 일부 기술 시스템 자발적 오프라인 전환", u),
        stage("responding", "MyChart 부분 복구·직원 비밀번호 재설정", "2026-12-24",
              "12월 24일 MyChart 부분 복구(예약·결제·처방 리필 불가), 12월 25일 직원 비밀번호 재설정 요구, Epic Chromebook 400대 지원", u),
        stage("disclosed", "공격 봉쇄 판단·보도", "2026-12-26",
              "12월 26일 업데이트: 공격이 봉쇄됐다고 믿으며 시스템 안전 확인 중, BleepingComputer 보도", u),
    ],
    "sources": [
        press_src("BleepingComputer — Orlando Health confirms disruption caused by AI-powered ARTEX cyberattack", u, "2026-12-26"),
    ],
    "aliases": ["Orlando Health", "올랜도 헬스", "올랜도헬스", "ARTEX", "아텍스"],
})

# 8) 이탈리아 Nexi — 결제 시스템 무단 접근, 약 42,000건 거래 카드 데이터 노출
u = "https://thehackernews.com/2026/12/nexi-breach-exposes-card-data-from.html"
NEW.append({
    "incident_id": "nexi-2026",
    "org": "넥시(Nexi S.p.A.)",
    "org_en": "Nexi S.p.A.",
    "region": "overseas",
    "country": "IT",
    "industry": "결제·핀테크",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 넥시 성명을 인용한 The Hacker News 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "결제 시스템 무단 접근 — 약 42,000건 거래의 카드 데이터 노출, 일부 CVV 포함",
    "summary": "이탈리아 결제 그룹 Nexi가 시스템에 대한 무단 접근을 탐지해 일부 고객의 민감한 결제 거래 데이터가 탈취됐다고 밝혔습니다. 회사는 2026년 12월 10일 이 사고를 탐지했으며, 공격자는 카드 정보를 포함한 결제 거래 데이터를 탈취했습니다. 소수의 경우 카드 확인값(CVV)이 노출됐고 더 제한적인 사례에서는 연락처 정보도 함께 노출됐습니다. Nexi는 스마트폰 앱 알림·생체인식 같은 강한 결제 인증 프로토콜 덕분에 노출된 데이터만으로는 해당 인증을 거치는 거래를 완료할 수 없다고 설명했습니다. 2026년 12월 25일 후속 성명에서 Nexi는 영향이 '극히 제한적인 거래와 고객'에 미쳤다고 강조하며, 영향을 받은 카드 데이터가 약 42,000건의 거래와 관련된 것으로 추정된다고 밝혔습니다. 이는 Nexi 그룹이 연간 처리하는 약 420억 건 거래의 0.0001%에 해당합니다. Nexi는 영향을 받은 고객과 결제 스킴에 이미 통보했으며, 부정거래 대응·모니터링 통제를 강화하고 이탈리아 개인정보 감독기구 등 관련 당국에 신고했습니다. 회사는 결제 네트워크에도 통보해 추가 보안 조치를 취하도록 하고 고객에게 의심 거래를 주의 깊게 살펴 발급 은행에 즉시 신고하라고 권고했습니다.",
    "vector": block("Nexi 시스템에 대한 무단 접근(2026-12-10 탐지) — 결제 거래 데이터·카드 정보 탈취", u, "2026-12-26"),
    "cause": block("시스템 무단 접근 — 침입 경로·취약점은 공개되지 않음", u, "2026-12-26"),
    "impact": block("약 42,000건 거래 관련 카드 데이터 노출(연간 약 420억 건 거래의 0.0001%). 소수 카드의 CVV, 더 제한적 사례에서는 연락처 정보도 노출", u, "2026-12-26"),
    "remediation": block("부정거래 대응·모니터링 통제 강화, 영향 고객·결제 스킴·결제 네트워크 통보, 이탈리아 개인정보 감독기구 등 당국 신고, 고객 의심 거래 신고 권고", u, "2026-12-26"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-10",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-25",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "The Hacker News(2026-12-26, Ravie Lakshmanan) 보도를 직접 열람했습니다. Nexi 성명 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "탐지일·영향 규모·조치는 보도에 인용된 Nexi 성명(12월 25일 후속 성명 포함)을 근거로 삼았습니다. 최초 침해 시점은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "조사",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "결제 시스템 무단 접근 탐지", "2026-12-10",
              "2026-12-10 시스템 무단 접근 탐지, 결제 거래 데이터·카드 정보 탈취 확인", u),
        stage("disclosed", "회사 성명·후속 성명", "2026-12-25",
              "12월 25일 후속 성명: 약 42,000건 거래 관련 추정, 고객·결제 스킴·당국 통보", u),
    ],
    "sources": [
        press_src("The Hacker News — Nexi Breach Exposes Card Data From About 42,000 Transactions, Including Some CVVs", u, "2026-12-26"),
    ],
    "aliases": ["Nexi", "넥시", "Nexi S.p.A.", "Nexi breach"],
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
    import re
    note = re.sub(r"수록 \d+건은 [0-9-]+까지", "수록 %d건은 %s까지" % (len(incidents), TODAY), note)
    meta["curated_note"] = note

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("-> 추가 %d건: %s" % (len(added), ", ".join(added)))
    print("-> 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (len(incidents), breach, regulatory, domestic, overseas))


if __name__ == "__main__":
    main()
