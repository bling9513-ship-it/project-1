# -*- coding: utf-8 -*-
"""2026-12-19 보안사고 아카이브 확충 — 원문 대조로 확인된 신규 사고만 추가한다.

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
TODAY = "2026-12-19"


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

# 1) 저축은행중앙회 광고심의시스템 — 계정 탈취
u = "https://www.dailysecu.com/news/articleView.html?idxno=210356"
NEW.append({
    "incident_id": "fsb-central-ad-review-2026",
    "org": "저축은행중앙회",
    "org_en": "Korea Federation of Savings Banks",
    "region": "domestic",
    "country": "KR",
    "industry": "금융 협회·상호저축은행",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 저축은행중앙회가 2026-12-18 회원사에 개인정보 유출을 통지한 내용을 전한 데일리시큐 보도(2026-12-19 03:17 입력)로 확인했습니다.",
    "vector_type": "credential",
    "headline": "광고심의시스템 침해 — 회원 계정 탈취 후 비인가 로그인, 회원사 임직원 정보 8개 항목 유출",
    "summary": "저축은행중앙회는 2026년 11월 28일 광고심의시스템에서 발생한 침해사고와 관련해 12월 18일 회원사에 개인정보 유출 사실을 통지했습니다. 외부 공격자는 회원 계정을 탈취한 뒤 비인가 로그인으로 시스템에 접근한 것으로 파악됐고, 해당 시스템은 외부 위탁업체가 유지·관리하는 시스템으로 알려졌습니다. 유출된 개인정보는 저축은행명, 성명, 부서명, 직함, 아이디, 이메일 주소, 사무실 전화번호, 휴대전화번호 등 8개 항목이며 비밀번호는 유출되지 않은 것으로 파악됐습니다. 중앙회는 해킹 의심 계정과 해외 IP 접근을 차단하고 금융당국과 한국인터넷진흥원(KISA)에 신고했으며, 정확한 사고 경위와 유출 규모를 조사하고 있습니다. 전체 피해 회원사·임직원 규모와 최초 계정 탈취 경위는 공개되지 않았습니다.",
    "vector": block("외부 공격자의 회원 계정 탈취 후 비인가 로그인 — 외부 위탁업체가 관리하는 광고심의시스템", u, TODAY),
    "cause": block("계정 탈취 경위·악용 취약점 미공개(조사 중) — 외부 위탁업체 관리 시스템의 접근통제 문제로 추정되는 수준", u, TODAY),
    "impact": block("회원사 임직원 정보 8개 항목(저축은행명·성명·부서명·직함·아이디·이메일·사무실 전화번호·휴대전화번호). 비밀번호는 미유출. 전체 피해 규모 미공개", u, TODAY),
    "remediation": block("해킹 의심 계정·해외 IP 접근 차단, 금융당국·KISA 신고, 사고 경위·유출 규모 조사 중, 2026-12-18 회원사 통지", u, TODAY),
    "occurred_date": "2026-11-28",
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
    "evidence_note": "데일리시큐(2026-12-19 03:17 입력·03:19 갱신, 길민권 기자) 보도를 직접 열람했습니다. 저축은행중앙회의 회원사 통지문 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "사고 발생일(11-28)과 회원사 통지일(12-18)은 보도에 적힌 중앙회 통지 내용을 근거로 삼았습니다. 인지일·전체 피해 규모·탈취 경위는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "광고심의시스템 침해 발생", "2026-11-28", "회원 계정 탈취 후 비인가 로그인으로 접근, 회원사 임직원 개인정보 유출", u),
        stage("notified", "회원사 개인정보 유출 통지", "2026-12-18", "해킹 의심 계정·해외 IP 차단, 금융당국·KISA 신고, 경위·규모 조사 중", u),
    ],
    "sources": [press_src("데일리시큐 — 저축은행중앙회 광고심의시스템 해킹…회원사 임직원 개인정보 유출", u, TODAY)],
    "aliases": ["저축은행중앙회", "광고심의시스템", "저축은행중앙회 해킹", "Korea Federation of Savings Banks"],
})

# 2) 동성제약 — 랜섬웨어 조사 중 8개월 전 유출 확인
u = "https://www.boannews.com/news/articleView.html?idxno=148110"
NEW.append({
    "incident_id": "dongsung-pharm-2026",
    "org": "동성제약",
    "org_en": "Dongsung Pharmaceutical",
    "region": "domestic",
    "country": "KR",
    "industry": "제약·건강기능식품·화장품",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 동성제약이 2026-12-18 피해자에게 보낸 공지 내용을 전한 보안뉴스 보도(2026-12-19 00:46)로 확인했습니다.",
    "vector_type": "ransomware",
    "headline": "사내 파일서버 랜섬웨어 감염 조사 중 8개월 전(4월 21일경) 외부 접근·고객정보 반출 확인",
    "summary": "동성제약은 2026년 12월 14일 사내 파일서버의 랜섬웨어 감염 사실을 확인한 뒤 로그를 분석하는 과정에서, 약 8개월 전인 4월 21일경 외부에서 권한 없이 파일서버에 접속해 고객 개인정보가 포함된 파일을 내려받은 사실을 파악하고 12월 18일 피해자에게 공지했습니다. 유출된 개인정보는 이름, 전화번호, 안심번호, 이메일, 주소 등 5개 항목이며 실제 유출 항목은 개인별로 다를 수 있습니다. 회사는 정확한 침입 경로와 추가 피해 여부를 조사하고 있고 전체 유출 규모와 영향받은 고객 수는 공개하지 않았습니다. 랜섬웨어 감염 확인 직후 감염 서버를 네트워크에서 격리하고 외부 접근을 차단했으며 사내 업무용 PC를 전수 점검했고, 한국인터넷진흥원(KISA)에 침해사고를 신고하고 개인정보보호위원회 신고 등 후속 조치를 진행 중입니다.",
    "vector": block("사내 파일서버 랜섬웨어 감염(2026-12-14 확인)과 별개로 2026-04-21경 외부에서 권한 없이 파일서버 접속", u, TODAY),
    "cause": block("침입 경로·악용 취약점 미확인(조사 중) — 4월 무단 접속과 12월 랜섬웨어 감염의 연관성도 확인되지 않음", u, TODAY),
    "impact": block("고객 개인정보 5개 항목(이름·전화번호·안심번호·이메일·주소). 개인별 유출 항목 상이, 전체 유출 규모·고객 수 미공개", u, TODAY),
    "remediation": block("감염 서버 네트워크 격리·외부 접근 차단, 사내 업무용 PC 전수 점검, KISA 침해사고 신고, 개인정보보호위원회 신고 진행, 12-18 피해자 공지 및 2차 피해 주의 안내", u, TODAY),
    "occurred_date": "2026-04-21",
    "occurred_precision": "day",
    "discovered_date": "2026-12-14",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-18",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-19 00:46, 한세희 기자) 보도를 직접 열람했습니다. 회사가 피해자에게 보낸 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생일은 보도에 적힌 '4월 21일경'을 그대로 썼습니다. 전체 유출 규모와 침입 경로는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "파일서버 무단 접근·고객정보 반출", "2026-04-21", "외부에서 권한 없이 파일서버에 접속해 고객 개인정보 파일 반출(12월 로그 분석으로 확인)", u, "2026-04-21경"),
        stage("ransomware", "사내 파일서버 랜섬웨어 감염 확인", "2026-12-14", "감염 서버 격리·외부 접근 차단, 업무용 PC 전수 점검", u),
        stage("notified", "피해자 개인정보 유출 공지", "2026-12-18", "유출 항목 5개 공지, KISA·개인정보보호위원회 신고 진행, 2차 피해 주의 안내", u),
    ],
    "sources": [press_src("보안뉴스 — 동성제약, 개인정보 유출... 랜섬웨어 감염 조사하다 8개월 전 유출도 확인", u, TODAY)],
    "aliases": ["동성제약", "Dongsung Pharmaceutical", "동성제약 랜섬웨어", "동성제약 개인정보 유출"],
})

# 3) 한칸 — 서버 설정 오류 악용, DB·복호화 설정 파일 유출
u = "https://www.dailysecu.com/news/articleView.html?idxno=210351"
NEW.append({
    "incident_id": "hankan-rental-2026",
    "org": "한칸",
    "org_en": "Hankan",
    "region": "domestic",
    "country": "KR",
    "industry": "행사·전시 장비 렌탈 플랫폼",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 한칸이 고객용·입점업체용 홈페이지에 게시한 개인정보 유출 공지문을 데일리시큐가 확인한 보도(2026-12-18 14:54)로 확인했습니다.",
    "vector_type": "web",
    "headline": "서버 설정 오류 악용해 DB 반출 — 정산계좌 복호화용 보안 설정 파일까지 유출",
    "summary": "행사·전시 장비 렌탈 플랫폼 한칸이 외부 공격으로 회원·비회원 주문 고객·입점업체의 개인정보와 금융정보가 유출됐습니다. 회사가 홈페이지에 게시한 공지에 따르면 2026년 11월 20일 외부 공격자가 서버 설정 오류를 악용해 데이터베이스를 외부로 반출했습니다. 최초 유출 시점은 입점업체 서비스가 11월 20일 오후 1시 20분경, 쇼핑몰이 같은 날 오후 2시 24분경이고 회사는 오후 7시 40분경 유출 사실을 인지해 11월 22일 홈페이지에 사고를 공개했습니다. 회원 정보로는 이름·이메일·휴대전화번호·일방향 암호화된 비밀번호·회원 유형·로그인 상태 정보·사업자등록번호가, 비회원 주문 고객은 렌탈 품목·행사 일정·주문 금액·행사 규모·회사명·설치 장소 주소·현장 담당자 연락처·현장 도면·오픈채팅방 링크와 환불 신청 고객의 은행명·계좌번호가 유출됐습니다. 사업자등록증 등록 서류에 주민등록번호가 포함된 고객 2명에게는 별도 안내 후 관련 서류를 삭제했습니다. 입점업체 시스템에서는 데이터베이스와 함께 암호화 정보를 복호화하는 보안 설정 파일이 유출돼 암호화 보관하던 정산계좌번호도 원문이 유출된 것으로 간주해 통지했으며, 사고 기간 중 정산계좌가 임의 등록·변경된 흔적은 확인되지 않았습니다. 회사는 서비스 일시 중단, 공격 경로 차단, 비밀번호·로그인 세션 무효화, 주요 보안키 교체를 했고 무단 생성 계정·허위 게시물을 삭제한 뒤 개인정보보호위원회와 한국인터넷진흥원(KISA)에 신고했습니다.",
    "vector": block("서버 설정 오류를 악용한 데이터베이스 외부 반출 — 침해 2026-11-20 13:20경(입점업체)·14:24경(쇼핑몰), 19:40경 인지", u, TODAY),
    "cause": block("서버 설정 오류 악용 — 암호화 키 관리 실패로 복호화용 보안 설정 파일까지 함께 유출", u, TODAY),
    "impact": block("회원(이름·이메일·휴대전화·암호화 비밀번호·회원유형·사업자등록번호), 비회원 주문 고객(렌탈 품목·행사 일정·주문금액·설치 주소·현장 담당자 연락처·현장 도면·오픈채팅 링크), 환불 신청 고객(은행명·계좌번호), 입점업체 정산계좌번호. 사업자등록 서류에 주민등록번호가 있던 고객 2명 별도 안내. 전체 인원 미공개", u, TODAY),
    "remediation": block("서비스 일시 중단·공격 경로 차단, 기존 비밀번호·로그인 세션 무효화, 주요 보안키 교체, 무단 생성 계정·허위 게시물 삭제, 개인정보보호위원회·KISA 신고, 2026-11-22 홈페이지 공개 및 개별 안내", u, TODAY),
    "occurred_date": "2026-11-20",
    "occurred_precision": "day",
    "discovered_date": "2026-11-20",
    "discovered_precision": "day",
    "disclosed_date": "2026-11-22",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-18 14:54, 길민권 기자)가 한칸의 고객용·입점업체용 홈페이지 공지문을 확인해 보도한 내용을 열람했습니다. 공지 원문 자체는 직접 열람하지 않아 언론 보도 단계로 구분했습니다.",
    "source_note": "유출 시점·인지 시각·공개일은 보도에 인용된 공지 내용을 근거로 삼았습니다. 전체 유출 인원과 침해 조사 결과는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "데이터베이스 외부 반출", "2026-11-20", "입점업체 서비스 13:20경·쇼핑몰 14:24경 최초 유출, 19:40경 인지", u),
        stage("disclosed", "홈페이지 개인정보 유출 공지", "2026-11-22", "회원·비회원 주문 고객·입점업체 유출 항목 공개, 개인정보보호위원회·KISA 신고", u),
    ],
    "sources": [press_src("데일리시큐 — 행사장비 렌탈 플랫폼 '한칸' 해킹…고객정보·입점업체 정산계좌까지 유출", u, "2026-12-18")],
    "aliases": ["한칸", "한칸 렌탈", "Hankan", "한칸 해킹"],
})

# 4) 티머니모빌리티 — PG 결제서비스 유출
u = "https://www.boannews.com/news/articleView.html?idxno=148101"
NEW.append({
    "incident_id": "tmoney-mobility-pg-2026",
    "org": "티머니모빌리티",
    "org_en": "Tmoney Mobility",
    "region": "domestic",
    "country": "KR",
    "industry": "전자지급결제대행(PG)·모빌리티",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 티머니모빌리티가 2026-12-17 공지사항으로 밝힌 내용을 전한 보안뉴스 보도(2026-12-18 14:55)로 확인했습니다.",
    "vector_type": "system",
    "headline": "PG 결제서비스 해킹 — 결제내역 6만 2,659건·가맹점 정보 141건 유출(모두 암호화·비식별화 데이터)",
    "summary": "티머니모빌리티는 2026년 12월 17일 공지사항을 통해 PG 결제서비스를 이용하는 일부 고객의 개인정보가 유출됐다고 밝혔습니다. 유출 규모는 중복 항목을 제거한 기준 결제내역 6만 2,659개, 가맹점 정보 141건이며 유출된 데이터는 모두 암호화 또는 비식별화된 정보로 회사는 암호화 키는 유출되지 않았다고 설명했습니다. 회사는 사고 인지 즉시 공격 IP를 차단하고 관계기관에 신고했으며 사고 원인 규명과 재발 방지를 위한 후속 조치에 착수했습니다. 침해 경로와 사고 발생 시점, 영향받은 고객 수는 공개되지 않았습니다.",
    "vector": block("PG 결제서비스에 대한 외부 해킹 — 공격 IP 차단, 침해 경로 미공개", u, "2026-12-18"),
    "cause": block("침해 경로·악용 취약점 미공개 — 원인 규명 착수 단계", u, "2026-12-18"),
    "impact": block("결제내역 6만 2,659건·가맹점 정보 141건(중복 제거 기준). 모두 암호화·비식별화 데이터이며 암호화 키는 미유출", u, "2026-12-18"),
    "remediation": block("공격 IP 차단, 관계기관 신고, 원인 규명·재발 방지 조치 착수, 2026-12-17 공지", u, "2026-12-18"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-17",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-18 14:55, 김기찬 기자) 보도를 직접 열람했습니다. 회사 공지사항 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "공지일(12-17)과 유출 규모는 보도에 인용된 공지 내용을 근거로 삼았습니다. 사고 발생·인지 시점은 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("disclosed", "PG 결제서비스 개인정보 유출 공지", "2026-12-17", "결제내역 6만 2,659건·가맹점 정보 141건 유출, 공격 IP 차단·관계기관 신고", u),
    ],
    "sources": [press_src("보안뉴스 — 티머니모빌리티 PG 서비스 개인정보 유출... 암호화된 데이터", u, "2026-12-18")],
    "aliases": ["티머니모빌리티", "Tmoney Mobility", "티머니모빌리티 PG", "티머니모빌리티 개인정보 유출"],
})

# 5) 자이닉스 CMS → 장로회신학대학교
u = "https://www.dailysecu.com/news/articleView.html?idxno=210354"
NEW.append({
    "incident_id": "xinics-presbyterian-univ-2026",
    "org": "자이닉스(콘텐츠관리시스템) / 장로회신학대학교",
    "org_en": "Xinics / Presbyterian University and Theological Seminary",
    "region": "domestic",
    "country": "KR",
    "industry": "교육 솔루션·대학",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 장로회신학대학교가 2026-12-16 e강의실 콘텐츠관리시스템 개인정보 유출 공지를 통해 밝힌 내용을 전한 데일리시큐 보도(2026-12-18 17:15)로 확인했습니다.",
    "vector_type": "web",
    "headline": "교육 솔루션 자이닉스 CMS 소프트웨어 취약점 악용 — 장로회신학대 이용자 성명·아이디·이메일 유출",
    "summary": "교육 솔루션 공급업체 자이닉스의 콘텐츠관리시스템(CMS)이 해킹을 당해 장로회신학대학교 e강의실 이용자들의 개인정보가 유출됐습니다. 대학은 2026년 12월 16일 개인정보 유출 관련 공지를 통해 사고를 공개했습니다. 외부 공격자는 2026년 11월 16일부터 12월 2일까지 CMS의 소프트웨어 취약점을 악용해 비인가 접근했고 데이터베이스 사본을 외부로 반출한 것으로 파악됐으며, 침해 사실은 12월 11일 확인됐습니다. 유출된 개인정보는 성명, 아이디, 이메일 주소 등 3개 항목입니다. 대학은 해당 시스템에 이용자 비밀번호가 저장돼 있지 않았고 학사정보시스템과 학습관리시스템(LMS)은 침해된 CMS와 분리돼 있다고 설명했습니다. 자이닉스는 12월 12일까지 공격자 접근 권한을 회수하고 침입 경로를 차단했으며, 대학은 피해 대상·범위를 조사해 해당 이용자에게 개별 통지할 방침입니다. 전체 유출 인원은 공개되지 않았고 자이닉스 CMS를 쓰는 다른 대학·교육기관의 추가 피해 여부는 확인이 필요합니다.",
    "vector": block("콘텐츠관리시스템(CMS) 소프트웨어 취약점 악용 — 2026-11-16~12-02 비인가 접근, DB 사본 외부 반출", u, "2026-12-18"),
    "cause": block("교육 솔루션 CMS의 소프트웨어 취약점 — 공급업체 시스템을 통한 대학 이용자 정보 노출", u, "2026-12-18"),
    "impact": block("장로회신학대 e강의실 이용자 성명·아이디·이메일 3개 항목. 비밀번호 미저장. 전체 유출 인원 미공개, 다른 대학·기관 추가 피해 미확인", u, "2026-12-18"),
    "remediation": block("자이닉스가 2026-12-12까지 공격자 접근 권한 회수·침입 경로 차단, 대학이 피해 범위 조사·개별 통지 예정, 12-16 공지", u, "2026-12-18"),
    "occurred_date": "2026-11-16",
    "occurred_precision": "day",
    "discovered_date": "2026-12-11",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-16",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-18 17:15, 길민권 기자) 보도를 직접 열람했습니다. 대학 공지와 자이닉스 발표 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "공격 기간(11-16~12-02)과 침해 확인일(12-11)은 보도에 인용된 대학 공지를 근거로 삼았습니다. 전체 유출 인원은 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "CMS 비인가 접근·DB 반출", "2026-11-16", "2026-11-16~12-02 소프트웨어 취약점 악용, DB 사본 외부 반출", u),
        stage("discovered", "침해 사실 확인", "2026-12-11", "대학이 콘텐츠관리시스템 침해 정황 확인", u),
        stage("blocked", "공격자 접근 권한 회수·경로 차단", "2026-12-12", "자이닉스가 접근 권한 회수, 침입 경로 차단", u),
        stage("disclosed", "대학 개인정보 유출 공지", "2026-12-16", "성명·아이디·이메일 유출 공지, 피해 범위 조사·개별 통지 예정", u),
    ],
    "sources": [press_src("데일리시큐 — 자이닉스 콘텐츠관리시스템 해킹…장로회신학대학교 개인정보 유출 피해", u, "2026-12-18")],
    "aliases": ["자이닉스", "Xinics", "장로회신학대학교", "장로회신학대", "e강의실 개인정보 유출"],
})

# 6) 골프존클라우드 — 유출 가능성 확인
u = "https://www.boannews.com/news/articleView.html?idxno=148102"
NEW.append({
    "incident_id": "golfzon-cloud-2026",
    "org": "골프존클라우드",
    "org_en": "Golfzon Cloud",
    "region": "domestic",
    "country": "KR",
    "industry": "골프장 예약 플랫폼",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 골프존클라우드가 2026-12-15 공지사항으로 밝힌 내용을 전한 보안뉴스 보도(2026-12-18 14:59)로 확인했습니다.",
    "vector_type": "system",
    "headline": "서버 비정상 접근으로 개인정보 유출 가능성 확인 — 이름·휴대전화번호·골프장 이용 정보",
    "summary": "골프존클라우드는 2026년 12월 15일 공지사항을 통해 지난 12월 3일 서버에 외부로부터 비정상적인 접근이 있었고 일부 고객 개인정보가 유출됐을 가능성이 확인됐다고 밝혔습니다. 유출 가능성이 있는 항목은 이름, 휴대전화번호, 골프장 이용 정보 등입니다. 회사는 침해사고 직후 접근 IP와 공격 경로를 차단하고 취약점을 긴급 조치했으며 개인정보보호위원회와 한국인터넷진흥원 등 관계기관 신고를 마쳤습니다. 정확한 유출 여부는 정밀 조사 중이며 확인되는 대로 추가 안내할 계획입니다. 유출 규모와 공격 주체는 공개되지 않았습니다.",
    "vector": block("서버에 대한 외부 비정상 접근(2026-12-03) — 접근 IP·공격 경로 차단", u, "2026-12-18"),
    "cause": block("악용된 취약점은 공개되지 않았고 회사는 긴급 취약점 조치를 했다고만 밝힘 — 침투 경로 조사 중", u, "2026-12-18"),
    "impact": block("이름·휴대전화번호·골프장 이용 정보 등 유출 가능성. 실제 유출 여부·규모는 정밀 조사 중", u, "2026-12-18"),
    "remediation": block("접근 IP·공격 경로 차단, 취약점 긴급 조치, 개인정보보호위원회·KISA 등 관계기관 신고, 정밀 조사 후 추가 안내 예정", u, "2026-12-18"),
    "occurred_date": "2026-12-03",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-15",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-18 14:59, 김기찬 기자) 보도를 직접 열람했습니다. 회사 공지사항 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "회사가 '유출 가능성이 확인됐다'고 밝힌 단계로, 유출 건수와 실제 피해 범위는 아직 확정되지 않았습니다. 보도에 없는 인지일은 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "서버 비정상 접근", "2026-12-03", "외부로부터 서버에 비정상 접근, 개인정보 유출 가능성", u),
        stage("disclosed", "공지사항으로 유출 가능성 안내", "2026-12-15", "접근 IP·경로 차단, 취약점 긴급 조치, 관계기관 신고, 정밀 조사 예고", u),
    ],
    "sources": [press_src("보안뉴스 — 골프존클라우드 개인정보 유출 의심... 서버 노린 해킹 공격", u, "2026-12-18")],
    "aliases": ["골프존클라우드", "Golfzon Cloud", "골프존 개인정보 유출"],
})

# 7) 경희대학교 포털·인포21
u = "https://www.dailysecu.com/news/articleView.html?idxno=210355"
NEW.append({
    "incident_id": "kyunghee-univ-portal-2026",
    "org": "경희대학교",
    "org_en": "Kyung Hee University",
    "region": "domestic",
    "country": "KR",
    "industry": "대학·교육",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 경희대가 홈페이지에 게시한 '개인정보 유출 사고 안내'를 데일리시큐가 확인한 보도(2026-12-18 21:15)로 확인했습니다.",
    "vector_type": "system",
    "headline": "포털·인포21에 외부인 비정상 접근 — 주민등록번호·외국인등록번호까지 유출 항목에 포함",
    "summary": "경희대학교 포털과 인포21 시스템에 접근 권한이 없는 외부인이 비정상적인 방법으로 접근해 대학 구성원의 개인정보가 유출됐습니다. 대학이 홈페이지에 게시한 개인정보 유출 사고 안내에 따르면 외부인은 2026년 12월 11일 오후 5시부터 오후 11시 56분경까지 두 시스템에 접근했고, 대학은 나흘 뒤인 12월 15일 오후 5시 유출 정황을 확인했습니다. 유출 항목에는 성명, 사용자 ID, 암호화된 비밀번호, 교내 중복가입 확인정보(DI), 최근 로그인 IP 주소, 휴대전화·이메일·집·직장 전화번호, 신분 구분·신분 ID·소속명·재적 상태명·직급 구분·소속 캠퍼스·재직 구분과 함께 주민등록번호·외국인등록번호가 포함됐습니다. 실제 유출 항목은 개인마다 다르며 대학은 전체 피해 인원을 공개하지 않았습니다. 대학은 침투 경로와 공격에 사용된 IP 접근을 차단하고 모니터링을 강화했으며, 교육부·교육부 사이버안전센터·개인정보보호위원회에 신고하고 사이버수사대에 수사를 요청했습니다. 구성원은 홈페이지의 '유출 대상자 및 내역 조회 사이트'에서 본인 유출 여부를 확인할 수 있습니다.",
    "vector": block("포털·인포21 시스템에 대한 외부인 비정상 접근(2026-12-11 17:00~23:56) — 침투 경로 차단", u, "2026-12-18"),
    "cause": block("침투 경로·악용 취약점 미공개(조사 중) — 대학은 경로 차단과 모니터링 강화만 밝힘", u, "2026-12-18"),
    "impact": block("성명·사용자 ID·암호화 비밀번호·DI·최근 로그인 IP, 연락처, 신분·소속·재직 정보, 주민등록번호·외국인등록번호(개인별 상이). 전체 피해 인원 미공개", u, "2026-12-18"),
    "remediation": block("침투 경로·공격 IP 차단, 모니터링 강화, 교육부·교육부 사이버안전센터·개인정보보호위원회 신고, 사이버수사대 수사 요청, 유출 내역 조회 사이트 운영, 손해배상·분쟁조정 절차 안내", u, "2026-12-18"),
    "occurred_date": "2026-12-11",
    "occurred_precision": "day",
    "discovered_date": "2026-12-15",
    "discovered_precision": "day",
    "disclosed_date": None,
    "disclosed_precision": "unknown",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-18 21:15, 길민권 기자)가 경희대 홈페이지의 '개인정보 유출 사고 안내'를 확인해 보도한 내용을 열람했습니다. 공지 원문 자체는 직접 열람하지 않아 언론 보도 단계로 구분했습니다.",
    "source_note": "공지 게시일이 보도에 명시되지 않아 공개일은 비워 두었고, 12-18 보도로 사고가 공개된 사실만 기록했습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "포털·인포21 비정상 접근", "2026-12-11", "17:00~23:56 외부인 접근, 개인정보 유출", u),
        stage("discovered", "유출 정황 확인", "2026-12-15", "대학이 17:00 유출 정황 확인, 경로 차단·모니터링 강화", u),
        stage("disclosed", "유출 사고 안내 공개(보도로 확인)", "2026-12-18", "교육부·개인정보보호위원회 신고, 사이버수사대 수사 요청, 유출 내역 조회 사이트 운영", u, "2026-12-18 보도"),
    ],
    "sources": [press_src("데일리시큐 — 경희대 포털·인포21 개인정보 유출…주민등록번호·외국인등록번호도 유출 항목에", u, "2026-12-18")],
    "aliases": ["경희대학교", "경희대", "Kyung Hee University", "인포21", "경희대 개인정보 유출"],
})

# 8) 포스코이앤씨 더샵
u = "https://www.boannews.com/news/articleView.html?idxno=148090"
NEW.append({
    "incident_id": "posco-enc-thesharp-2026",
    "org": "포스코이앤씨(더샵)",
    "org_en": "POSCO E&C (THE SHARP)",
    "region": "domestic",
    "country": "KR",
    "industry": "건설·주택 분양",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 포스코이앤씨가 2026-12-18 더샵 홈페이지에 올린 개인정보 유출 사고 안내를 전한 보안뉴스 보도(2026-12-18 15:25)로 확인했습니다.",
    "vector_type": "system",
    "headline": "더샵 홈페이지 개인정보 유출 — ID·이름·생년월일·휴대전화번호·암호화 비밀번호 노출",
    "summary": "포스코이앤씨의 아파트 브랜드 더샵(THE SHARP) 홈페이지에서 개인정보 유출 사고가 발생했습니다. 회사는 개인정보보호위원회와 한국인터넷진흥원에 신고했고, 2026년 12월 18일 오후 홈페이지에 개인정보 유출 사고 안내를 올렸으며 현재 홈페이지는 시스템 점검으로 접속이 제한된 상태입니다. 유출이 확인된 개인정보 항목은 ID, 이름, 생년월일, 휴대전화번호, 암호화된 비밀번호 등입니다. 회사는 서비스 운영·홈페이지 관리 업무를 맡는 포스코DX 관제 인원을 송도 사옥으로 파견하고 보안업체를 통해 침해조사를 진행 중이지만 아직 뚜렷한 결과는 나오지 않았다고 합니다. 정확한 유출 규모와 침해 경로는 공개되지 않았습니다.",
    "vector": block("더샵 홈페이지 침해 — 2026-12-18 사고 안내 게시, 홈페이지 접속 제한", u, "2026-12-18"),
    "cause": block("침해 경로·악용 취약점 미확인 — 포스코DX 관제 인원 파견, 외부 보안업체 침해조사 진행 중", u, "2026-12-18"),
    "impact": block("ID·이름·생년월일·휴대전화번호·암호화된 비밀번호 등. 유출 규모 미공개", u, "2026-12-18"),
    "remediation": block("개인정보보호위원회·KISA 신고, 홈페이지 시스템 점검(접속 제한), 포스코DX 관제 인원 파견·외부 보안업체 침해조사, 사고 경위·유출 범위 조사", u, "2026-12-18"),
    "occurred_date": None,
    "occurred_precision": "unknown",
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
    "evidence_note": "보안뉴스(2026-12-18 15:25, 김기찬 기자) 단독 보도를 직접 열람했습니다. 회사가 홈페이지에 올린 안내문 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "유출 항목과 신고 사실은 보도에 인용된 홈페이지 안내를 근거로 삼았습니다. 발생·인지 시점과 유출 규모는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("disclosed", "더샵 홈페이지 개인정보 유출 사고 안내", "2026-12-18", "개인정보보호위원회·KISA 신고, 홈페이지 접속 제한, 포스코DX·외부 보안업체 침해조사 착수", u),
    ],
    "sources": [press_src("보안뉴스 — [단독] 포스코이앤씨 개인정보 유출... '더샵' 홈페이지 접속 불가", u, "2026-12-18")],
    "aliases": ["포스코이앤씨", "더샵", "THE SHARP", "POSCO E&C", "포스코이앤씨 개인정보 유출"],
})

# 9) 상상인플러스저축은행
u = "https://www.boannews.com/news/articleView.html?idxno=148100"
NEW.append({
    "incident_id": "sangsangin-plus-bank-2026",
    "org": "상상인플러스저축은행",
    "org_en": "Sangsangin Plus Savings Bank",
    "region": "domestic",
    "country": "KR",
    "industry": "저축은행",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 상상인플러스저축은행이 고객에게 보낸 문자 안내문을 전한 보안뉴스 보도(2026-12-18 12:45)로 확인했습니다.",
    "vector_type": "system",
    "headline": "고객 개인신용정보 유출 — 성명·사용자ID·계좌번호와 4자리 통장비밀번호까지 포함",
    "summary": "상상인플러스저축은행이 고객에게 보낸 문자메시지 안내문을 통해 개인(신용)정보 외부 유출 사실을 확인하고 사과했습니다. 유출 사실 확인 시점은 2026년 12월 16일이며 유출된 정보 항목은 성명, 사용자ID, 계좌번호, 통장비밀번호(4자리) 등입니다. 은행은 통장비밀번호(4자리)가 유출됐을 수 있다며 반드시 통장비밀번호를 변경해 달라고 당부했고, 크크크 디지털뱅킹 앱의 계좌 비밀번호 변경 메뉴나 저축은행중앙회 SB톡톡 앱에서 변경할 수 있다고 안내했습니다. 고객별 정확한 유출 항목은 은행 홈페이지의 '고객센터 - 개인(신용)정보 유출 조회'에서 확인할 수 있습니다. 유출 경로와 전체 피해 고객 수는 공개되지 않았습니다.",
    "vector": block("고객 개인(신용)정보 외부 유출 — 경로·수법 미공개(2026-12-16 유출 확인)", u, "2026-12-18"),
    "cause": block("유출 경로·악용 취약점 미공개 — 은행이 확인한 것은 유출 사실과 항목뿐", u, "2026-12-18"),
    "impact": block("성명·사용자ID·계좌번호·통장비밀번호(4자리) 등. 전체 피해 고객 수 미공개", u, "2026-12-18"),
    "remediation": block("고객 문자 안내, 통장비밀번호 변경 권고(크크크 디지털뱅킹·SB톡톡 앱), 홈페이지 유출 조회 메뉴 제공", u, "2026-12-18"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-16",
    "discovered_precision": "day",
    "disclosed_date": None,
    "disclosed_precision": "unknown",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-18 12:45, 원병철 기자) 단독 보도를 직접 열람했습니다. 은행의 문자 안내문과 홈페이지 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "유출 확인일(12-16)과 유출 항목은 보도에 인용된 은행 안내문을 근거로 삼았습니다. 유출 경로·규모와 고객 안내 발송일은 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("discovered", "고객 개인신용정보 유출 확인", "2026-12-16", "성명·사용자ID·계좌번호·통장비밀번호(4자리) 유출 확인, 고객 문자 안내·비밀번호 변경 권고", u),
    ],
    "sources": [press_src("보안뉴스 — [단독] 상상인플러스저축은행, 고객 개인신용정보 유출... 통장 비밀번호까지 털렸다", u, "2026-12-18")],
    "aliases": ["상상인플러스저축은행", "상상인플러스", "Sangsangin Plus Savings Bank", "상상인 저축은행 유출"],
})

# 10) Quest Diagnostics — 8-K로 245만 명 규모 확인
u = "https://www.bleepingcomputer.com/news/security/quest-diagnostics-breach-exposes-health-data-of-245-million-patients/"
NEW.append({
    "incident_id": "quest-diagnostics-2026",
    "org": "퀘스트 다이어그노스틱스",
    "org_en": "Quest Diagnostics",
    "region": "overseas",
    "country": "US",
    "industry": "임상검사·의료",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 퀘스트 다이어그노스틱스가 SEC에 제출한 8-K와 2026-12-18 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "검사 주문 시스템(Quanum LSM) 무단 접근 — 약 245만 명 개인·의료정보 노출",
    "summary": "미국 최대 임상검사 기업 중 하나인 퀘스트 다이어그노스틱스는 2026년 10월 21일 위협 행위자가 검사 주문·결과 조회에 쓰이는 Quanum Lab Services Manager(LSM) 시스템에 무단 접근한 사실을 확인했고, 2026년 12월 18일 SEC 8-K 제출을 통해 약 245만 명의 개인·의료정보가 노출됐다고 밝혔습니다. 노출 정보는 개인별로 다르며 이름·연락처·성별·생년월일, 사회보장번호(SSN), 주문된 검사 항목·진단 코드·검사 결과, 건강보험 플랜명과 그룹·회원 식별번호가 포함될 수 있습니다. 회사는 영향받은 약 245만 명에게 법령에 따라 우편으로 직접 통지하고 있고 규제기관에도 통지했으며, Kroll을 통해 무상 신원 모니터링 서비스를 제공합니다. 회사는 이번 사고로 영업이 중대하게 중단되지 않았고 현재로서는 중대한 영향을 예상하지 않는다고 밝혔습니다.",
    "vector": block("검사 주문·결과 조회 시스템(Quanum LSM)에 대한 위협 행위자 무단 접근 — 2026-10-21 확인", u, "2026-12-18"),
    "cause": block("침투 경로·악용 취약점 공개되지 않음 — 초기 공시 단계에서 노출 정보 유형·규모도 미확정이었음", u, "2026-12-18"),
    "impact": block("약 245만 명 — 이름·연락처·성별·생년월일, SSN, 검사 항목·진단 코드·검사 결과, 보험 플랜명·회원 식별번호(개인별 상이)", u, "2026-12-18"),
    "remediation": block("영향 대상자 우편 통지, 규제기관 통지, Kroll 무상 신원 모니터링 제공", u, "2026-12-18"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-10-21",
    "discovered_precision": "day",
    "disclosed_date": "2026-10",
    "disclosed_precision": "month",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-18 17:41, Lawrence Abrams) 보도를 직접 열람했고, 보도가 인용한 SEC 8-K 제출 사실을 확인했습니다. 8-K 원문 자체는 열람하지 않아 언론 보도 단계로 구분했습니다.",
    "source_note": "규모(약 245만 명)와 노출 항목은 보도에 인용된 8-K 내용을 근거로 삼았습니다. 최초 공개가 10월이었다는 사실만 보도에 있어 공개일은 월 단위로 기록했습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("discovered", "Quanum LSM 무단 접근 확인", "2026-10-21", "위협 행위자가 검사 주문 시스템에 무단 접근, 당시 노출 정보 유형·규모 미확정", u),
        stage("disclosed", "규모 확인·8-K 제출", "2026-12-18", "약 245만 명 노출 확인, 우편 통지·규제기관 통지·Kroll 신원 모니터링 제공", u),
    ],
    "sources": [press_src("BleepingComputer — Quest Diagnostics breach exposes health data of 2.45 million patients", u, "2026-12-18")],
    "aliases": ["퀘스트 다이어그노스틱스", "Quest Diagnostics", "Quanum", "Quanum LSM"],
})

# 11) Orlen
u = "https://www.bleepingcomputer.com/news/security/polish-energy-giants-hit-by-cyberattacks-disrupting-gas-station-sales/"
NEW.append({
    "incident_id": "orlen-cyberattack-2026",
    "org": "오를렌",
    "org_en": "Orlen",
    "region": "overseas",
    "country": "PL",
    "industry": "에너지·정유·주유소",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 오를렌이 2026-12-17 공지한 내용과 폴란드 정부 대변인 발언을 전한 BleepingComputer 보도(2026-12-18)로 확인했습니다.",
    "vector_type": "system",
    "headline": "심각한 사이버공격으로 주유소 카드결제 중단 — 정유·에너지 설비는 계속 가동",
    "summary": "중동부 유럽 최대 에너지 그룹인 폴란드 오를렌(Orlen)이 2026년 12월 17일 자사 인프라가 '심각한 사이버공격'을 받았다고 공지했습니다. 정유공장과 에너지 설비는 계속 가동됐지만 주유소 카드결제에 장애가 발생했고, 약 8시간 뒤 창고(디포) 연료 배송은 재개됐으며 전자 시스템 복구는 점진적으로 진행될 예정이라고 밝혔습니다. 체코와 리투아니아에서도 주유소와 연료 도매 주문 처리·배송에 제한적 영향이 보고됐습니다. 폴란드 에너지부 장관은 오를렌이 러시아를 유력 배후로 지목했지만 확정적 귀속은 이뤄지지 않았다고 밝혔습니다. 폴란드 정부 대변인은 이번 사안과 타우론 사고가 모두 심각하며 국가 차원의 위기관리 대응이 시작됐다고 했고, 두 공격의 연관성은 현재까지 확인되지 않았습니다. 폴란드 언론은 직원들에게 컴퓨터를 켜지 말고 지시를 기다리라고 안내됐다고 보도했습니다.",
    "vector": block("인프라 대상 '심각한 사이버공격'(2026-12-17 공지) — 주유소 카드결제 장애, 정유·발전 설비는 가동 유지", u, "2026-12-18"),
    "cause": block("침투 경로·악용 취약점 미공개 — 회사가 러시아를 유력 배후로 지목했으나 확정 귀속은 없음", u, "2026-12-18"),
    "impact": block("주유소 카드결제 중단, 체코·리투아니아 주유소 및 연료 도매 주문 처리·배송 제한적 영향. 정유공장·에너지 설비 가동 유지. 데이터 침해 여부 미확인", u, "2026-12-18"),
    "remediation": block("약 8시간 뒤 디포 연료 배송 재개, 전자 시스템 점진적 복구, 국가 위기관리 대응 가동, 직원 단말 사용 자제 안내(언론 보도)", u, "2026-12-18"),
    "occurred_date": "2026-12-17",
    "occurred_precision": "day",
    "discovered_date": "2026-12-17",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-17",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-18 15:12, Bill Toulas) 보도를 직접 열람했습니다. 오를렌 공지 원문과 폴란드 정부 발표 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "공지일·복구 경과는 보도에 인용된 회사 발표를 근거로 삼았습니다. 발생 시각과 데이터 침해 여부는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("attack", "주유소 카드결제 장애 발생", "2026-12-17", "인프라 대상 심각한 사이버공격 공지, 정유·에너지 설비는 가동 유지", u),
        stage("partial-recovery", "디포 연료 배송 재개", "2026-12-17", "약 8시간 뒤 연료 배송 재개, 전자 시스템은 점진 복구 예정", u),
    ],
    "sources": [press_src("BleepingComputer — Polish energy giants hit by cyberattacks disrupting gas station sales", u, "2026-12-18")],
    "aliases": ["오를렌", "Orlen", "PKN Orlen", "폴란드 오를렌 해킹"],
})

# 12) Tauron
NEW.append({
    "incident_id": "tauron-cyberattack-2026",
    "org": "타우론 폴스카 에네르기아",
    "org_en": "Tauron Polska Energia",
    "region": "overseas",
    "country": "PL",
    "industry": "전력·에너지",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 타우론이 낸 사고 공지와 BleepingComputer 보도(2026-12-18)로 확인했습니다.",
    "vector_type": "system",
    "headline": "판매 자회사 IT시스템 무단 접근 — 고객센터 오프라인, 상당수 고객 개인정보 취득 가능성",
    "summary": "폴란드 최대 전력 유틸리티 중 하나인 타우론(Tauron Polska Energia)은 공격자가 판매 자회사인 TAURON Sprzedaż와 TAURON Sprzedaż GZE가 사용하는 IT 시스템에 무단 접근했다고 공개했습니다. 회사는 위협을 차단하고 고객 데이터를 보호하기 위해 고객서비스 운영을 오프라인으로 전환했습니다. 예비 조사 결과 공격자가 '상당수 고객'의 개인정보를 취득했을 가능성이 있는 것으로 나타났습니다. 회사는 예방 조치로 고객에게 PESEL(폴란드 국가식별번호) 잠금 설정을 하고 피싱에 주의하며 자격증명·인증코드·은행 정보를 공유하지 말 것을 권고했고, 조사 결과 피해가 확인되면 영향받은 고객에게 직접 통지할 예정입니다. 폴란드 정부 대변인은 오를렌 사고와 함께 국가 차원의 위기관리 대응이 시작됐다고 밝혔으며 두 공격의 연관성은 확인되지 않았습니다.",
    "vector": block("판매 자회사(TAURON Sprzedaż·TAURON Sprzedaż GZE) IT 시스템에 무단 접근 — 고객서비스 오프라인 전환", u, "2026-12-18"),
    "cause": block("침투 경로·악용 취약점 미공개 — 예비 조사 단계", u, "2026-12-18"),
    "impact": block("'상당수 고객'의 개인정보 취득 가능성 — 확정 규모·항목 미공개. 고객서비스 운영 중단", u, "2026-12-18"),
    "remediation": block("고객서비스 오프라인 전환으로 확산 차단, PESEL 잠금·피싱 주의 권고, 조사 후 영향 고객 개별 통지 예정, 국가 위기관리 대응 가동", u, "2026-12-18"),
    "occurred_date": None,
    "occurred_precision": "unknown",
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
    "evidence_note": "BleepingComputer(2026-12-18 15:12, Bill Toulas) 보도를 직접 열람했습니다. 타우론 사고 공지 원문은 열람하지 못했고 보도에 공지 일자도 없어 언론 보도 단계로 구분했습니다.",
    "source_note": "공지 내용은 보도에 인용된 회사 발표를 근거로 삼았습니다. 사고 발생·공지 시점과 확정 피해 규모는 확인되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("containment", "판매 자회사 IT시스템 무단 접근 공개·확산 차단", "2026-12-18", "고객서비스 오프라인 전환, PESEL 잠금·피싱 주의 권고, 조사 후 개별 통지 예정", u, "2026-12-18 보도"),
    ],
    "sources": [press_src("BleepingComputer — Polish energy giants hit by cyberattacks disrupting gas station sales", u, "2026-12-18")],
    "aliases": ["타우론", "Tauron", "Tauron Polska Energia", "TAURON Sprzedaż"],
})

# 13) 폴란드 DPA — 주택공동체 과징금(규제 사례)
u = "https://www.edpb.europa.eu/news/polish-dpa-fines-housing-community-eur-1-155-for-failing-to-notify-data-breach_en"
NEW.append({
    "incident_id": "polish-dpa-housing-community-2026",
    "org": "폴란드 주택공동체(피해 단체)",
    "org_en": "Housing community (Poland)",
    "region": "overseas",
    "country": "PL",
    "industry": "주거·부동산 관리",
    "incident_category": "regulatory",
    "case_number": None,
    "case_number_note": "결정문 번호는 EDPB 게시 요약에서 확인되지 않았습니다. EDPB가 2026-12-17 회원국 소식으로 게시한 폴란드 DPA 결정 요약으로 확인했습니다.",
    "vector_type": "regulatory",
    "headline": "개인정보 유출을 72시간 안에 신고하지 않아 과징금 1,155유로 — GDPR 제33조 1항 위반",
    "summary": "폴란드 개인정보보호청(UODO)은 주택공동체(housing community)에 GDPR 제33조 1항 위반으로 과징금 1,155유로를 부과했습니다(최종 결정 2026년 4월 7일). 사건은 주택공동체와 부동산 관리업체 사이의 관리 용역 계약 이행 과정에서 주거 비용 정산 통지서에 담긴 공동체 구성원의 개인정보가 권한 없는 사람에게 부당하게 공개되면서 시작됐습니다. 청은 이런 공개가 개인정보 침해에 해당하고 폴란드 주거소유법이 이를 허용하지 않는다고 판단했습니다. 청은 침해가 단 한 명에 관한 것이고 공개된 정보의 성격이 제한적이더라도 권리·자유에 대한 위험을 충실히 평가할 의무를 면제받지 않으며, 침해의 잠재적 불이익이 실제로 발생하지 않아도 제33조 1항 신고 의무가 발생한다고 강조했습니다. 이에 따라 청은 침해를 알게 된 뒤 지체 없이, 가능하면 72시간 이내에 감독기관에 신고하지 않은 점에 대해 행정 과징금을 부과했습니다.",
    "vector": block("주거 비용 정산 통지서를 통한 구성원 개인정보의 권한 없는 자에 대한 공개", u, "2026-12-17"),
    "cause": block("GDPR 제33조 1항 위반 — 침해를 안 뒤 지체 없이(가능하면 72시간 내) 감독기관에 신고하지 않음", u, "2026-12-17"),
    "impact": block("공동체 구성원 1명의 개인정보가 권한 없는 자에게 공개 — 신고 의무 위반이 처분 사유", u, "2026-12-17"),
    "remediation": block("규제기관 처분 — 행정 과징금 1,155유로 부과(신고 절차 준수 의무 확인)", u, "2026-12-17"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-17",
    "disclosed_precision": "day",
    "decision_date": "2026-04-07",
    "decision_precision": "day",
    "incident_status": "미확인",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "EDPB가 2026-12-17 게시한 폴란드 DPA 결정 요약 원문을 직접 열람했습니다. 결정문 원문(폴란드어)은 열람하지 않았습니다.",
    "source_note": "최종 결정일과 과징금 액수, 위반 조항은 EDPB 요약에 적힌 값을 그대로 썼습니다. 침해 발생 시점은 요약에 없어 비워 두었습니다.",
    "regulatory_status": "결정",
    "regulatory_status_source_url": u,
    "penalties": [{
        "kind": "과징금",
        "currency": "EUR",
        "amount_min": 1155,
        "amount_max": 1155,
        "stage": "결정",
        "source_url": u,
        "source_date": "2026-12-17",
    }],
    "stages": [
        stage("decision", "폴란드 DPA 과징금 결정", "2026-04-07", "GDPR 제33조 1항 위반으로 1,155유로 과징금", u),
        stage("published", "EDPB 회원국 소식 게시", "2026-12-17", "결정 요약을 EDPB가 게시", u),
    ],
    "sources": [press_src("EDPB — Polish DPA fines housing community EUR 1 155 for failing to notify data breach", u, "2026-12-17", kind="공식")],
    "aliases": ["주택공동체", "housing community", "폴란드 DPA", "UODO", "EDPB 폴란드 주택공동체"],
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

    # 페이소프트 사고의 후속: 운영 솔루션 '에듀클릭' 홈페이지 축소 운영 (2026-12-18 보도)
    paysoft = next((i for i in incidents if i["incident_id"] == "paysoft-2026"), None)
    if paysoft and not any(s.get("key") == "educlick-followup" for s in paysoft["stages"]):
        paysoft["stages"].append(stage(
            "educlick-followup",
            "운영 솔루션 '에듀클릭' 홈페이지 축소 운영",
            "2026-12-18",
            "학원 관리 솔루션 에듀클릭이 이번 침해사고에 따른 전체 시스템 점검으로 홈페이지를 축소 운영, 기존 이용자는 별도 로그인 페이지 사용. 학원생·학부모 개인정보 실제 유출 여부는 미확인",
            "https://www.dailysecu.com/news/articleView.html?idxno=210352",
        ))
        paysoft["stages"].sort(key=lambda s: s.get("date") or "")
        paysoft["sources"].append(press_src(
            "데일리시큐 — 학원 관리 플랫폼 '에듀클릭', 개인정보 유출 사고 여파로 홈페이지 축소 운영",
            "https://www.dailysecu.com/news/articleView.html?idxno=210352",
            "2026-12-18",
        ))
        print("  [update] paysoft-2026 후속 단계 추가(에듀클릭)")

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

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("-> 추가 %d건: %s" % (len(added), ", ".join(added)))
    print("-> 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (len(incidents), breach, regulatory, domestic, overseas))


if __name__ == "__main__":
    main()
