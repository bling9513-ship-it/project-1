# -*- coding: utf-8 -*-
"""2027-01-01 보안사고 아카이브 확충 — 원문 대조로 확인된 신규 사고·후속 확인만 반영한다.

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
TODAY = "2027-01-01"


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

# 1) 티맥스티베로·티맥스소프트 — GTIMS 웹 검색 기능 통한 비인가 DB 조회
u_boan_tmax = "https://www.boannews.com/news/articleView.html?idxno=148378"
NEW.append({
    "incident_id": "tmax-tibero-2026",
    "org": "티맥스티베로·티맥스소프트",
    "org_en": "TmaxTibero · TmaxSoft",
    "region": "domestic",
    "country": "KR",
    "industry": "DBMS·기업용 소프트웨어",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 티맥스티베로·티맥스소프트가 각각 홈페이지에 게시한 안내문을 인용한 보안뉴스 보도(2026-12-31 12:22)로 확인했습니다.",
    "vector_type": "web",
    "headline": "사내 업무 시스템 GTIMS 웹 검색 기능 통한 비인가 DB 조회 — 임직원·협력사 개인정보 유출 가능성",
    "summary": "데이터베이스관리시스템 기업 티맥스티베로와 기업용 소프트웨어 기업 티맥스소프트에서 시스템 침해 사고 여파로 임직원·협력사 개인정보 유출 가능성이 제기됐습니다. 티맥스티베로는 12월 24일 공지에서 사내 업무용 시스템 GTIMS에서 비인가 DB 조회 정황이 확인돼 임직원과 협력사 계정 정보가 유출됐을 가능성이 있다고 밝혔습니다. 같은 날 티맥스소프트도 공식 홈페이지에 안내·사과문을 올리고 22일 관계사로부터 침해사고 사실을 통보받았다고 밝혔는데, 관계사 사명은 밝히지 않았으나 사고 시점·침해 수법·유출 가능 항목이 GTIMS 사고와 일치합니다. 양사 공지상 사고 의심 시점은 21일 오후 11시 3분경으로 같고, 침해 방식도 웹 서비스 검색 기능을 통한 비인가 DB 조회로 같습니다. 유출 가능 항목은 이름, 사번, 회사 이메일, 휴대전화번호, 단방향 해시 처리된 비밀번호 등입니다. 티맥스티베로는 사내 업무용 시스템에 국한된 문제이며 자사가 공급하는 상용 제품·고객사 시스템과는 무관하다고 밝혔고, 실제 유출 여부와 정확한 영향 범위는 외부 전문기관·당국과 조사 중입니다. 회사는 GTIMS 운영을 중단하고 DB 계정 권한을 회수·비밀번호를 변경했으며 한국인터넷진흥원(KISA)과 개인정보보호위원회에 신고하고 23일 피해가 확인된 대상자에게 개별 통지를 마쳤습니다. 티맥스소프트는 앞서 18일에도 17일 사내 서버 점검 중 외부의 비인가 접근 흔적을 확인했다고 밝혔으나 실제 조회·유출 정황은 확인되지 않았다고 설명했습니다.",
    "vector": block("웹 서비스 검색 기능을 통한 비인가 데이터베이스(DB) 조회 — 2026-12-21 오후 11시 3분경", u_boan_tmax, "2026-12-31"),
    "cause": block("사내 업무용 시스템 GTIMS의 웹 검색 기능을 통한 비인가 DB 조회. 취약점 상세·침입 경로는 미공개", u_boan_tmax, "2026-12-31"),
    "impact": block("임직원·협력사 계정 정보 유출 가능성 — 이름, 사번, 회사 이메일, 휴대전화번호, 단방향 해시 처리된 비밀번호 등. 실제 유출 여부·영향 범위·규모는 조사 중", u_boan_tmax, "2026-12-31"),
    "remediation": block("GTIMS 운영 중단, DB 계정 권한 회수·비밀번호 변경, KISA·개인정보보호위원회 신고, 12-23 피해 확인 대상자 개별 통지, 홈페이지 공지, 외부 전문기관·당국 조사 협조", u_boan_tmax, "2026-12-31"),
    "occurred_date": "2026-12-21",
    "occurred_precision": "day",
    "discovered_date": "2026-12-22",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-24",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_boan_tmax,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-31 12:22)가 양사 홈페이지 공지사항을 인용해 보도했습니다. 양사 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "사고 의심 시점·침해 방식·유출 가능 항목은 양사 공지에 적힌 내용을 보도가 인용한 것을 근거로 삼았습니다. 실제 유출 여부·영향 범위는 확인되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_boan_tmax,
    "penalties": [],
    "stages": [
        stage("occurred", "GTIMS 비인가 DB 조회 의심", "2026-12-21",
              "오후 11시 3분경 웹 서비스 검색 기능을 통한 비인가 DB 조회 — 티맥스소프트에도 같은 시점·수법의 침해 통보", u_boan_tmax),
        stage("notified", "티맥스소프트 관계사 통보", "2026-12-22",
              "티맥스소프트가 관계사로부터 침해사고 발생 사실 통보(관계사 사명은 미공개)", u_boan_tmax),
        stage("notified", "피해 확인 대상자 개별 통지·신고", "2026-12-23",
              "피해 확인 대상자 개별 통지 완료, KISA·개인정보보호위원회 신고, GTIMS 운영 중단·DB 계정 권한 회수·비밀번호 변경", u_boan_tmax),
        stage("disclosed", "티맥스티베로·티맥스소프트 공지 게시", "2026-12-24",
              "티맥스티베로 GTIMS 비인가 DB 조회 정황 공지, 티맥스소프트 안내·사과문 게시", u_boan_tmax),
        stage("reported", "보안뉴스 보도", "2026-12-31",
              "양사 공지 인용 보도 — 사고 시점·침해 방식·유출 가능 항목 일치", u_boan_tmax),
    ],
    "sources": [
        press_src("보안뉴스 — 티맥스티베로 DB 비인가 조회 여파로 티맥스소프트도 개인정보 유출 가능성… 발생 시점·공격 방식 일치", u_boan_tmax, "2026-12-31"),
    ],
    "aliases": ["티맥스티베로", "티맥스소프트", "TmaxTibero", "TmaxSoft", "GTIMS"],
})

# 2) 소노인터내셔널 — 시스템 권한 설정 오류로 일부 고객 정보 조회 가능 상태
u_boan_sono = "https://www.boannews.com/news/articleView.html?idxno=148382"
NEW.append({
    "incident_id": "sono-international-2026",
    "org": "소노인터내셔널(소노호텔앤리조트)",
    "org_en": "Sono International",
    "region": "domestic",
    "country": "KR",
    "industry": "호텔·리조트",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 소노인터내셔널이 2026-12-31 소노호텔앤리조트 홈페이지에 게시한 공지를 인용한 보안뉴스 보도(2026-12-31 18:19)로 확인했습니다.",
    "vector_type": "system",
    "headline": "시스템 권한 설정 오류로 일정 기간 일부 고객 정보 비정상 조회 가능 상태 — 28일 인지·차단",
    "summary": "소노 호텔과 리조트를 운영하는 소노인터내셔널에서 내부 시스템 설정 오류로 고객 개인정보가 유출됐습니다. 소노인터내셔널은 12월 31일 소노호텔앤리조트 홈페이지에 올린 공지에서 시스템 설정 오류로 고객 개인정보 유출이 확인돼 사과한다고 밝혔습니다. 유출된 개인정보 항목은 입·퇴실일자, 호텔·리조트명, 일부 차량번호와 온라인 회원번호, 이름 등이며 비밀번호 등 인증 정보는 유출되지 않았다고 설명했습니다. 구체적 유출 규모와 기간은 밝히지 않았습니다. 회사는 시스템 운영 과정에서 권한 설정 오류로 일정 기간 일부 고객 정보가 비정상적으로 조회될 수 있는 상태가 발생했고, 28일 이 문제를 인지해 외부 접근 경로를 차단한 뒤 설정을 정상화했다고 밝혔습니다. 외부 공격이 아니라 내부 실수에 따른 사고로 파악된다고 전했습니다. 현재 실제 열람·유출 여부를 조사 중이며 개인정보보호위원회에도 신고했습니다. 회사는 비밀번호 변경과 소노인터내셔널이나 공공기관을 사칭한 개인정보·금전 요구 전화·문자·이메일에 주의해 달라고 요청했습니다.",
    "vector": block("시스템 운영 과정의 권한 설정 오류로 일정 기간 일부 고객 정보가 비정상 조회될 수 있는 상태 발생 — 외부 공격 아님", u_boan_sono, "2026-12-31"),
    "cause": block("내부 시스템 권한 설정 오류(외부 공격 아닌 내부 실수로 파악) — 설정 오류가 언제부터 존재했는지는 미공개", u_boan_sono, "2026-12-31"),
    "impact": block("입·퇴실일자, 호텔·리조트명, 일부 차량번호, 온라인 회원번호, 이름 등. 비밀번호 등 인증 정보는 미유출 발표. 유출 규모·기간·실제 열람 여부는 미공개(조사 중)", u_boan_sono, "2026-12-31"),
    "remediation": block("12-28 문제 인지 후 외부 접근 경로 차단·설정 정상화, 실제 열람·유출 여부 조사, 개인정보보호위원회 신고, 비밀번호 변경·사칭 피싱 주의 안내", u_boan_sono, "2026-12-31"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-28",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-31",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_boan_sono,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-31 18:19)가 소노인터내셔널의 12월 31일 홈페이지 공지를 인용해 보도했습니다. 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "유출 항목·인지 시점·조치는 보도에 인용된 회사 공지를 근거로 삼았습니다. 유출 기간·규모는 비공개라 occurred_date를 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_boan_sono,
    "penalties": [],
    "stages": [
        stage("detected", "권한 설정 오류 인지·차단", "2026-12-28",
              "일정 기간 고객 정보가 비정상 조회될 수 있는 상태 인지, 외부 접근 경로 차단·설정 정상화", u_boan_sono),
        stage("disclosed", "홈페이지 공지 게시", "2026-12-31",
              "시스템 설정 오류로 고객 개인정보 유출 확인 공지, 개인정보보호위원회 신고, 비밀번호 변경 당부", u_boan_sono),
    ],
    "sources": [
        press_src("보안뉴스 — 소노인터내셔널 고객 정보 유출... 내부 설정 오류가 원인", u_boan_sono, "2026-12-31"),
    ],
    "aliases": ["소노인터내셔널", "소노호텔앤리조트", "Sono International", "소노", "비발디파크"],
})

# 3) 세아그룹 브이엔티지(VNTG) — 그룹 보안 포털 '시큐센터' 해킹
u_ds_seah = "https://www.dailysecu.com/news/articleView.html?idxno=210633"
NEW.append({
    "incident_id": "seah-vntg-2026",
    "org": "세아그룹 브이엔티지(VNTG) — 그룹 보안 포털 '시큐센터'",
    "org_en": "SeAH Group VNTG (SecuCenter)",
    "region": "domestic",
    "country": "KR",
    "industry": "그룹 IT·보안 서비스",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 데일리시큐 단독 보도(2026-12-31 16:10)가 브이엔티지(VNTG) 공식 홈페이지의 2026-12-30 안내문을 확인해 보도했습니다.",
    "vector_type": "credential",
    "headline": "그룹 보안 포털 '시큐센터' 해킹 — 외부에 공개된 개발 서버 인증정보로 운영 서버 관리자 권한 확보",
    "summary": "세아그룹의 정보보안 업무를 지원하는 그룹 보안 포털 '시큐센터'가 외부 해킹 공격을 받아 계열사 임직원과 퇴직자의 개인정보가 유출된 것으로 확인됐습니다. 데일리시큐가 12월 31일 세아그룹 계열 IT 전문기업 브이엔티지(VNTG) 공식 홈페이지를 확인한 결과, 회사는 12월 30일 그룹 보안 포털 침해사고에 따른 개인정보 유출 안내문을 게시했습니다. 브이엔티지는 12월 28일 오후 2시 모니터링 시스템을 통해 외부 공격 유입을 확인했고, 공격자 IP를 조사하는 과정에서 시큐센터 침해 사실을 파악했습니다. 조사 결과 외부 공격자는 외부에 공개된 개발 서버에서 발급받은 인증정보를 운영 서버에서 사용해 관리자 권한으로 임직원 정보를 조회하고 탈취한 것으로 확인됐습니다. 탈취는 12월 24일 오후 6시 37분부터 25일 오전 9시 21분 사이에 이뤄졌습니다. 재직자 정보는 회사명, 부서, 이름, 이메일 주소, 악성메일 모의훈련 결과가, 퇴직자 정보는 회사명, 부서, 이름, 이메일 주소, PC IP 주소, 최종 로그인 일시, 미사용 USB 현황 등이 유출됐습니다. 회사는 비밀번호와 주민등록번호, 금융정보, 이메일 본문은 유출 항목에 포함되지 않았다고 밝혔습니다. 피해 계열사 명단과 전체 유출 인원은 공개되지 않았습니다. 브이엔티지는 사고 확인 후 개발 서버를 중지하고 운영 서버의 외부 접속을 차단했으며 인증 키와 데이터베이스 비밀번호를 교체했습니다. 한국인터넷진흥원(KISA)에 침해사고를 신고하고 개인정보보호위원회에도 개인정보 유출 사실을 신고했으며, 접속 기록 분석으로 유출 범위·침투 경로를 확인하고 개발·운영 환경 분리와 보안 점검을 진행하고 있습니다.",
    "vector": block("외부에 공개된 개발 서버에서 발급받은 인증정보를 운영 서버에서 사용해 관리자 권한으로 임직원 정보 조회·탈취 — 2026-12-24 18:37~12-25 09:21", u_ds_seah, "2026-12-31"),
    "cause": block("개발 환경에서 발급된 인증정보가 운영 환경에서도 사용 가능 — 개발·운영 환경 간 접근통제·인증정보 관리 문제", u_ds_seah, "2026-12-31"),
    "impact": block("재직자: 회사명·부서·이름·이메일·악성메일 모의훈련 결과. 퇴직자: 회사명·부서·이름·이메일·PC IP 주소·최종 로그인 일시·미사용 USB 현황. 비밀번호·주민등록번호·금융정보·이메일 본문은 미포함 발표. 피해 계열사·전체 유출 인원 미공개", u_ds_seah, "2026-12-31"),
    "remediation": block("개발 서버 중지·운영 서버 외부 접속 차단, 인증 키·DB 비밀번호 교체, KISA 침해사고 신고·개인정보보호위원회 신고, 접속 기록 분석, 개발·운영 환경 분리와 보안 점검", u_ds_seah, "2026-12-31"),
    "occurred_date": "2026-12-24",
    "occurred_precision": "day",
    "discovered_date": "2026-12-28",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-30",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_ds_seah,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐 단독 보도(2026-12-31 16:10)가 브이엔티지 공식 홈페이지의 12월 30일 안내문을 확인해 보도했습니다. 안내문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "탈취 시간대·유출 항목·조치는 보도에 인용된 회사 안내문을 근거로 삼았습니다. 피해 계열사·전체 유출 인원은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_ds_seah,
    "penalties": [],
    "stages": [
        stage("occurred", "시큐센터 임직원·퇴직자 정보 탈취", "2026-12-24",
              "12-24 18:37~12-25 09:21 외부 공격자가 개발 서버 인증정보로 운영 서버 관리자 권한 확보 후 정보 조회·탈취", u_ds_seah, "2026-12-24 18:37~12-25 09:21"),
        stage("detected", "모니터링으로 공격 유입 확인·시큐센터 침해 파악", "2026-12-28",
              "오후 2시 모니터링 시스템에서 외부 공격 유입 확인, 공격자 IP 조사 중 시큐센터 침해 파악", u_ds_seah, "2026-12-28 14:00"),
        stage("disclosed", "브이엔티지 안내문 게시", "2026-12-30",
              "그룹 보안 포털 침해사고에 따른 개인정보 유출 안내문 게시, KISA·개인정보보호위원회 신고", u_ds_seah),
        stage("reported", "데일리시큐 단독 보도", "2026-12-31",
              "브이엔티지 홈페이지 안내문 확인 보도", u_ds_seah),
    ],
    "sources": [
        press_src("데일리시큐 — [단독] 세아그룹 보안 포털 해킹…계열사 임직원·퇴직자 개인정보 유출", u_ds_seah, "2026-12-31"),
    ],
    "aliases": ["세아그룹", "SeAH", "브이엔티지", "VNTG", "시큐센터", "SecuCenter"],
})

# 4) 에이클런(AICLRUN) — 구글 클라우드 국내 총판 파트너 포털 비인가 접근
u_ds_ai = "https://www.dailysecu.com/news/articleView.html?idxno=210635"
NEW.append({
    "incident_id": "aiclrun-2026",
    "org": "에이클런(AICLRUN) — 구글 클라우드 국내 총판",
    "org_en": "AICLRUN (Google Cloud VAD, Korea)",
    "region": "domestic",
    "country": "KR",
    "industry": "클라우드 총판·IT 서비스",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 데일리시큐 단독 보도(2026-12-31 16:27)가 에이클런 공식 홈페이지의 2026-12-29 공지를 확인해 보도했습니다.",
    "vector_type": "system",
    "headline": "파트너 포털 비인가 접근으로 파트너사 담당자 정보 유출 — 포털 접속 전면 제한",
    "summary": "구글 클라우드 국내 공식 총판인 에이클런(AICLRUN)이 외부 해킹 공격을 받아 파트너사 관련 정보가 유출된 것으로 확인됐습니다. 데일리시큐가 에이클런 공식 홈페이지를 확인한 결과 회사는 12월 29일 '개인정보 유출 사고 및 파트너 포털 접속 제한 안내' 공지문을 게시했습니다. 공지에 따르면 회사가 자체 운영하는 파트너 포털에 외부 공격자의 비인가 접근이 발생해 파트너사 및 담당자 관련 정보가 유출됐습니다. 현재까지 공개된 유출 또는 유출 가능 개인정보 항목은 담당자 성명, 이메일 주소, 전화번호 등입니다. 회사는 주민등록번호 등 고유식별정보와 계좌번호, 로그인 비밀번호는 유출되지 않았고 구글 클라우드와 구글 워크스페이스 시스템 자체에 대한 침해도 발생하지 않았다고 설명했습니다. 정확한 침해 시점·공격 경로·피해 파트너사 수·전체 유출 규모는 공개하지 않았습니다. 에이클런은 구글 클라우드 코리아의 공식 부가가치 총판(VAD)으로 국내 파트너사에 클라우드 인프라·생성형 AI·구글 워크스페이스 등을 공급·기술지원합니다. 회사는 보안 강화와 시스템 안전성 검증이 완료될 때까지 파트너 포털을 통한 사업 등록·기술지원·문의 접속을 모두 제한했고, 사업 등록과 기술지원은 담당 영업·기술지원 이메일로 처리하도록 안내했습니다. 거래처 사칭이나 입금계좌 변경 요청 등 기업 이메일 침해(BEC)형 2차 피해 주의도 당부했습니다. 한국인터넷진흥원·개인정보보호위원회 신고 여부는 기사 시점에 추가 확인이 필요한 사항으로 남아 있습니다.",
    "vector": block("자체 운영 파트너 포털에 외부 공격자의 비인가 접근 — 침해 시점·경로는 미공개", u_ds_ai, "2026-12-31"),
    "cause": block("파트너 포털 비인가 접근. 공격 경로·취약점 등 상세 원인은 미공개", u_ds_ai, "2026-12-31"),
    "impact": block("파트너사 및 담당자의 성명·이메일 주소·전화번호(유출 또는 유출 가능). 고유식별정보·계좌번호·로그인 비밀번호는 미유출 발표. 피해 파트너사 수·유출 규모·침해 시점 미공개. 구글 클라우드·구글 워크스페이스 시스템 자체 침해는 없다고 발표", u_ds_ai, "2026-12-31"),
    "remediation": block("파트너 포털 접속 전면 제한(사업 등록·기술지원·문의), 담당자 이메일로 대체 처리, 보안 강화·시스템 안전성 검증 후 재개 예정, 거래처 사칭·계좌 변경 요청 주의 안내", u_ds_ai, "2026-12-31"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-29",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_ds_ai,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐 단독 보도(2026-12-31 16:27)가 에이클런 공식 홈페이지의 12월 29일 공지문을 확인해 보도했습니다. 공지문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "유출 항목·조치는 보도에 인용된 회사 공지를 근거로 삼았습니다. 침해 시점·규모·신고 여부는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_ds_ai,
    "penalties": [],
    "stages": [
        stage("disclosed", "에이클런 공지문 게시·파트너 포털 접속 제한", "2026-12-29",
              "'개인정보 유출 사고 및 파트너 포털 접속 제한 안내' 게시, 파트너 포털 모든 접속 제한", u_ds_ai),
        stage("reported", "데일리시큐 단독 보도", "2026-12-31",
              "에이클런 공식 홈페이지 공지 확인 보도", u_ds_ai),
    ],
    "sources": [
        press_src("데일리시큐 — [단독] 구글 클라우드 국내 총판 에이클런 해킹…파트너사 정보 유출·포털 접속 전면 제한", u_ds_ai, "2026-12-31"),
    ],
    "aliases": ["에이클런", "AICLRUN", "구글 클라우드 총판", "Google Cloud", "파트너 포털"],
})

# 5) LG AI연구원 — LG CNS G-CSS 기술지원 시스템 침해 여파
u_ds_lgai = "https://www.dailysecu.com/news/articleView.html?idxno=210634"
NEW.append({
    "incident_id": "lg-ai-research-2026",
    "org": "LG AI연구원 — LG CNS 기술지원 시스템(G-CSS) 경유",
    "org_en": "LG AI Research (via LG CNS G-CSS)",
    "region": "domestic",
    "country": "KR",
    "industry": "AI 연구·IT 서비스 위탁",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 데일리시큐 단독 보도(2026-12-31 16:18)가 LG AI연구원 공식 홈페이지의 2026-12-29 공지를 확인해 보도했습니다.",
    "vector_type": "system",
    "headline": "LG CNS G-CSS 기술지원 시스템 침해로 전·현직 임직원 개인정보 유출 — 주민등록번호·연봉·건강정보 포함",
    "summary": "LG CNS에서 발생한 사이버 침해사고의 여파가 LG그룹의 핵심 AI 연구기관인 LG AI연구원으로까지 확산됐습니다. 데일리시큐가 12월 31일 LG AI연구원 공식 홈페이지를 확인한 결과, 연구원은 12월 29일 '임직원(전·현직) 개인정보 유출 안내' 공지문을 게시하고 사고 경위·유출 항목·대응 조치를 공개했습니다. 사고는 인사시스템 위탁 운영사인 LG CNS의 기술지원 문의응대 시스템(G-CSS)에 외부 공격자가 불법적으로 접근하면서 발생했습니다. 개인정보 유출 시점은 12월 19일경으로 파악됐고, LG CNS는 26일경 유출 사실을 인지했으며 LG AI연구원은 27일 사고 사실을 파악해 29일 공지했습니다. LG AI연구원은 이번 침해로 자사를 포함한 복수 고객사 임직원 개인정보가 유출됐다고 밝혔습니다. 유출 항목은 이름·사번·생년월일·성별·사진, 주민등록번호, 주소·이메일·휴대전화번호·전화번호, 근로경력·직급·근태기록·상벌기록·인사평가기록, 급여·상여금·현재 연봉·계좌번호, 건강상태·임신정보·진료기록, 회사명·회사 주소·교육과정 목록·가족 이름 등입니다. 실제 유출 항목은 개인별로 차이가 있으며 전체 피해 인원과 외부 반출 데이터 규모는 공개되지 않았습니다. 연구원은 비인가 접근 의심 경로 차단, 관련 시스템 보안 강화, 유출 범위 정밀 조사, 추가 피해 방지 모니터링을 진행하고 있다고 밝혔습니다. 앞서 LG CNS G-CSS 침해로 투썸플레이스 전·현직 임직원 개인정보가 유출됐으며, AI 연구자료나 엑사원 관련 핵심 기술정보가 유출됐는지는 확인되지 않았습니다.",
    "vector": block("인사시스템 위탁 운영사 LG CNS의 기술지원 문의응대 시스템(G-CSS)에 외부 공격자 불법 접근 — 유출 시점 2026-12-19경", u_ds_lgai, "2026-12-31"),
    "cause": block("LG CNS G-CSS 기술지원 시스템 비인가 접근. 인사정보가 기술지원 시스템에 저장된 경위·침입 경로는 조사 중", u_ds_lgai, "2026-12-31"),
    "impact": block("전·현직 임직원 개인정보 — 이름·사번·생년월일·성별·사진, 주민등록번호, 주소·이메일·연락처, 근로경력·직급·근태·상벌·인사평가 기록, 급여·상여금·연봉·계좌번호, 건강상태·임신정보·진료기록, 회사명·회사 주소·교육과정·가족 이름 등(개인별 상이). 전체 피해 인원·반출 규모 미공개", u_ds_lgai, "2026-12-31"),
    "remediation": block("비인가 접근 의심 경로 차단, 관련 시스템 보안 강화, 유출 범위 정밀 조사, 추가 피해 방지 모니터링, 접속 기록·보안 로그 분석", u_ds_lgai, "2026-12-31"),
    "occurred_date": "2026-12-19",
    "occurred_precision": "day",
    "discovered_date": "2026-12-27",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-29",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_ds_lgai,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐 단독 보도(2026-12-31 16:18)가 LG AI연구원 공식 홈페이지의 12월 29일 공지문을 확인해 보도했습니다. 공지문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "유출 시점은 보도에 인용된 공지의 '12월 19일경'을 대표 날짜로 적었습니다. LG CNS의 인지 시점(26일경)은 투썸플레이스 침해와 같은 LG CNS G-CSS 시스템 침해 건으로 보도된 내용입니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_ds_lgai,
    "penalties": [],
    "stages": [
        stage("occurred", "LG CNS G-CSS 침해로 임직원 개인정보 유출", "2026-12-19",
              "12월 19일경 LG CNS 기술지원 문의응대 시스템(G-CSS) 비인가 접근으로 개인정보 유출", u_ds_lgai),
        stage("detected", "LG CNS 유출 사실 인지·LG AI연구원 사고 파악", "2026-12-27",
              "LG CNS 12-26경 유출 인지, LG AI연구원 12-27 사고 사실 파악", u_ds_lgai),
        stage("disclosed", "LG AI연구원 공지 게시", "2026-12-29",
              "'임직원(전·현직) 개인정보 유출 안내' 공지 — 사고 경위·유출 항목·대응 조치 공개", u_ds_lgai),
        stage("reported", "데일리시큐 단독 보도", "2026-12-31",
              "LG AI연구원 공식 홈페이지 공지 확인 보도", u_ds_lgai),
    ],
    "sources": [
        press_src("데일리시큐 — [단독] LG AI연구원도 LG CNS 해킹 피해…임직원 주민등록번호·연봉·건강정보 유출", u_ds_lgai, "2026-12-31"),
    ],
    "aliases": ["LG AI연구원", "LG AI Research", "LG CNS", "G-CSS", "엑사원"],
})

# 6) KG스틸 — 외부 공격으로 3개 사내 시스템 개인정보 유출
u_boan_kg = "https://www.boannews.com/news/articleView.html?idxno=148377"
NEW.append({
    "incident_id": "kg-steel-2026",
    "org": "KG스틸",
    "org_en": "KG Steel",
    "region": "domestic",
    "country": "KR",
    "industry": "철강·제조",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. KG스틸이 최근 게시한 공지를 인용한 보안뉴스 보도(2026-12-31 10:19)로 확인했습니다.",
    "vector_type": "system",
    "headline": "외부 공격으로 비즈플라자·전자구매·안전보건시스템 3개 시스템 개인정보 유출 — 주민등록번호·계좌번호 포함",
    "summary": "KG스틸이 외부 공격자의 비정상적 시스템 접근으로 고객·협력사 관계자 개인정보와 업무 관련 정보가 유출되는 침해사고를 당했습니다. KG스틸은 12월 24일 외부의 불법적 접근으로 일부 시스템에서 개인정보가 유출된 사실을 확인했다며 사고를 엄중히 인식하고 추가 피해 방지·피해 구제에 최선을 다하겠다고 공지했습니다. 유출은 비즈플라자, 전자구매, 안전보건시스템 등 사내 3개 시스템에서 발생했습니다. 비즈플라자에서는 아이디, 성명, 상호, 대표자명, 사업자등록번호, 부서명, 전화번호, 휴대폰번호, 이메일, 주소 등과 구 경매회원의 비밀번호 및 일부 회원의 주민등록번호·생년월일이, 전자구매에서는 업체명·대표자명·사업자등록번호·법인등록번호·주민등록번호·이메일·전화번호·주소·계좌번호·예금주 등이, 안전보건시스템에서는 성명·전화번호·이메일·업체명·주민등록번호·생년월일·주소·사업자등록번호 등이 유출됐습니다. KG스틸은 사고 인지 직후 긴급 보안 조치를 시행하고 유출 경위·피해 범위를 조사 중이며, 비정상 접근 IP를 차단하고 관련 계정에 보안 조치를 하는 등 대응에 나섰습니다. 개인정보보호위원회에 개인정보 유출 사실을 신고하고 유출 대상자에게 개별 통지를 진행하고 있으며, 고객사·협력사 피해 시스템 사용자에 비밀번호 변경을 권고했습니다. 임직원·거래처를 사칭한 송금·계좌 변경·자료 요청에 주의해 달라고 당부했습니다.",
    "vector": block("외부 공격자의 비정상적 시스템 접근 — 비즈플라자·전자구매·안전보건시스템 3개 사내 시스템", u_boan_kg, "2026-12-31"),
    "cause": block("외부의 불법적 접근. 침입 경로·취약점은 공지에 미기재", u_boan_kg, "2026-12-31"),
    "impact": block("고객·협력사 관계자 개인정보와 업무 정보 — 주민등록번호, 계좌번호, 일부 비밀번호, 사업자등록번호·법인등록번호, 연락처·주소 등. 유출 규모·인원 미공개", u_boan_kg, "2026-12-31"),
    "remediation": block("비정상 접근 IP 차단·관련 계정 보안 조치, 유출 경위·피해 범위 조사, 개인정보보호위원회 신고, 유출 대상자 개별 통지, 비밀번호 변경 권고, 거래처 사칭 피싱 주의 안내", u_boan_kg, "2026-12-31"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-24",
    "discovered_precision": "day",
    "disclosed_date": None,
    "disclosed_precision": "unknown",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_boan_kg,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-31 10:19)가 KG스틸 공지를 인용해 보도했습니다. 공지 게시 원문은 직접 열람하지 못했고 게시 날짜도 기사에 '최근'으로만 표기돼 언론 보도 단계로 구분했습니다.",
    "source_note": "24일은 유출을 '확인'한 날로 기사에 적혀 있어 discovered_date로 두고, 실제 침해 발생 시점과 공지 게시일은 확인되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_boan_kg,
    "penalties": [],
    "stages": [
        stage("discovered", "외부 불법 접근에 따른 개인정보 유출 확인", "2026-12-24",
              "24일 외부의 불법적 접근으로 3개 시스템에서 개인정보 유출 확인, 비정상 접근 IP 차단·계정 보안 조치", u_boan_kg),
        stage("disclosed", "공지·개인정보보호위원회 신고·개별 통지", None,
              "공지 게시(정확한 날짜 미공개), 개인정보보호위원회 신고, 유출 대상자 개별 통지·비밀번호 변경 권고", u_boan_kg, "2026년 12월(정확한 날짜 미공개)"),
        stage("reported", "보안뉴스 보도", "2026-12-31",
              "KG스틸 공지 인용 보도", u_boan_kg),
    ],
    "sources": [
        press_src("보안뉴스 — KG스틸, 외부 공격으로 사내 일부 시스템 개인정보 유출", u_boan_kg, "2026-12-31"),
    ],
    "aliases": ["KG스틸", "KG Steel", "비즈플라자", "전자구매", "안전보건시스템"],
})

# 7) KFC코리아 — 계정정보 악용 그룹웨어 무단 접속·문서 탈취
u_boan_kfc = "https://www.boannews.com/news/articleView.html?idxno=148383"
u_ds_kfc = "https://www.dailysecu.com/news/articleView.html?idxno=210636"
NEW.append({
    "incident_id": "kfc-korea-2026",
    "org": "KFC코리아(주식회사 케이에프씨코리아)",
    "org_en": "KFC Korea",
    "region": "domestic",
    "country": "KR",
    "industry": "외식·프랜차이즈",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. KFC코리아가 2026-12-31 게시한 공지를 인용한 보안뉴스(2026-12-31 18:37)·데일리시큐(2026-12-31 17:21) 보도로 확인했습니다.",
    "vector_type": "credential",
    "headline": "외부 공격자가 계정정보로 그룹웨어 무단 접속·문서 다운로드 — 전·현직 임직원 급여·계좌번호·주민등록번호 일부 유출",
    "summary": "KFC를 운영하는 KFC코리아에서 외부 공격으로 전·현직 임직원과 협력사 관계자 개인정보가 유출되는 사고가 났습니다. KFC코리아는 12월 31일 내부 그룹웨어 시스템이 외부 비인가 접근을 받아 일부 개인정보가 유출된 사실을 확인했다며 정확한 원인과 전체 유출 범위를 파악 중이라고 공지했습니다. 12월 26일부터 28일 사이 외부에서 계정정보를 이용해 사내 그룹웨어에 무단 접속하고 문서를 내려받았으며, 유출된 일부 문서에 전·현직 임직원과 협력사 관계자 개인정보가 포함돼 있었습니다. 임직원 정보는 성명, 주민등록번호 일부, 직책·근무지, 입사일·퇴사일·근속기간, 인사발령 내역, 급여·퇴직급여 지급 및 세금·공제 내역, 은행명·계좌번호 등이고 협력사 관계자 정보는 성명·전화번호·이메일입니다. 공격자가 내려받은 문서 중 내용이 확인되지 않은 문서가 있어 추가 개인정보 유출 가능성도 남아 있습니다. 전체 피해 인원과 공격자의 계정정보 확보 경위는 공개되지 않았습니다. KFC코리아는 무단 접속에 이용된 계정을 차단하고 그룹웨어 관리자 페이지에 대한 외부 접근을 막았으며 한국인터넷진흥원(KISA)에 침해사고를 신고하고 개별 통지를 진행할 예정입니다. 일본 KFC가 12월 23일 클라우드 기반 데이터 분석 서비스 비인가 접근으로 앱 회원 최대 약 1,745만 명의 개인정보 유출 가능성을 발표했으나, 한국과 일본 KFC 사고의 연관성은 확인되지 않았습니다.",
    "vector": block("외부 공격자가 계정정보를 이용해 사내 그룹웨어에 무단 접속·문서 다운로드 — 2026-12-26~28", u_boan_kfc, "2026-12-31"),
    "cause": block("그룹웨어 계정정보 악용. 계정정보 확보 경위·침입 경로는 미공개", u_boan_kfc, "2026-12-31"),
    "impact": block("전·현직 임직원: 성명, 주민등록번호 일부, 직책·근무지, 입사일·퇴사일·근속기간, 인사발령 내역, 급여·퇴직급여 지급·세금·공제 내역, 은행명·계좌번호. 협력사 관계자: 성명·전화번호·이메일. 전체 피해 인원 미공개, 미확인 문서의 추가 유출 가능성", u_boan_kfc, "2026-12-31"),
    "remediation": block("무단 접속 이용 계정 차단, 그룹웨어 관리자 페이지 외부 접근 차단, KISA 침해사고 신고, 유출 범위 조사, 개별 통지 예정", u_boan_kfc, "2026-12-31"),
    "occurred_date": "2026-12-26",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-31",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_boan_kfc,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-31 18:37)·데일리시큐(2026-12-31 17:21)가 KFC코리아 12월 31일 공지를 인용해 보도했습니다. 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "무단 접속 기간·유출 항목·조치는 보도에 인용된 회사 공지를 근거로 삼았습니다. 침해 인지 시점·전체 피해 인원·계정정보 확보 경위는 공개되지 않아 비워 두었습니다. 일본 KFC 사고와의 연관성은 확인되지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_boan_kfc,
    "penalties": [],
    "stages": [
        stage("occurred", "그룹웨어 무단 접속·문서 탈취", "2026-12-26",
              "12-26~28 외부에서 계정정보를 이용해 사내 그룹웨어에 무단 접속, 문서 다운로드", u_boan_kfc),
        stage("disclosed", "KFC코리아 공지 게시·KISA 신고", "2026-12-31",
              "그룹웨어 비인가 접근에 따른 개인정보 유출 공지, 이용 계정 차단·관리자 페이지 외부 접근 차단, KISA 신고", u_boan_kfc),
        stage("reported", "보안뉴스·데일리시큐 보도", "2026-12-31",
              "KFC코리아 공지 인용 보도 — 피해 인원·계정정보 확보 경위는 미공개", u_ds_kfc),
    ],
    "sources": [
        press_src("보안뉴스 — KFC코리아, 그룹웨어 해킹으로 임직원 및 협력사 개인정보 유출", u_boan_kfc, "2026-12-31"),
        press_src("데일리시큐 — KFC코리아 해킹…전·현직 임직원 급여·계좌번호·주민등록번호 일부 유출", u_ds_kfc, "2026-12-31"),
    ],
    "aliases": ["KFC코리아", "KFC Korea", "케이에프씨코리아", "KFC", "그룹웨어"],
})

# 8) Zoho — 임직원 2명 소셜 엔지니어링으로 계정 탈취, 고객 상호작용 기록 복사 (공식 블로그 직접 열람)
u_zoho = "https://blog.zoho.com/general/security-notice.html"
u_zoho_me = "https://www.manageengine.com/blog/general/manageengine-customers-are-not-affected-by-the-zoho-security-incident.html"
u_bc_zoho = "https://www.bleepingcomputer.com/news/security/zoho-confirms-data-breach-after-hackers-compromise-employee-accounts/"
u_thn_zoho = "https://thehackernews.com/2026/12/zoho-confirms-hackers-stole-customer.html"
NEW.append({
    "incident_id": "zoho-2026",
    "org": "Zoho Corporation",
    "org_en": "Zoho Corporation",
    "region": "overseas",
    "country": "US",
    "industry": "기업용 소프트웨어·클라우드",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Zoho 공식 블로그 보안 공지(2026-12-30 게시, 12-31 갱신) 원문을 직접 열람해 확인했습니다.",
    "vector_type": "credential",
    "headline": "미국 임직원 2명 소셜 엔지니어링으로 계정 탈취 — 고객 상호작용 기록 복사, 앱 데이터·로그인은 영향 없어",
    "summary": "Zoho는 2026년 12월 30일 공식 블로그 보안 공지에서 고객 정보와 관련된 보안 사고를 알렸습니다. 미국에서 고객 대응 역할을 맡던 임직원 2명이 소셜 엔지니어링 공격에 속아 Zoho 로그인 자격증명을 공격자에게 넘겼고, 공격자는 그 접근 권한으로 Zoho가 보유한 고객 상호작용 기록(보유 고객 이메일 주소·전화번호, 구매 제품 상세 등)을 복사했습니다. 두 직원은 고객 소유 데이터에 접근 권한이 없었고, 공격자는 Zoho 앱에 저장된 고객 데이터에 접근하지 못했습니다. Zoho는 미국 수사기관에 이 사실을 통보했습니다. 노출될 수 있는 정보는 이름·직책·이메일·전화번호·회사명·주소, Zoho 구독·갱신·인보이스·결제·계약 상세, 영업·지원팀과의 상호작용 기록입니다. Zoho 앱에 저장된 데이터, 카드번호·계좌번호, 비밀번호 해시·토큰 등 Zoho 자격증명은 노출되지 않았다고 밝혔습니다. ManageEngine 등 다른 Zoho 브랜드 고객은 별도 시스템으로 관리돼 이번 사고의 영향을 받지 않았다고 합니다. Zoho는 침해된 직원 계정을 보호하고 추가 이상 활동을 점검 중이며 법령상 필요한 당국에 통지하고 조사를 계속하고 있습니다. 영향받은 고객 수는 공개하지 않았고 해당 고객에 직접 통지합니다. 회사는 공격자가 실제 인보이스·갱신일을 언급하며 결제를 요구하거나 공급사·동료를 사칭하는 피싱·결제 사기에 이용할 수 있다고 주의를 당부했습니다. BleepingComputer는 공격자가 한 직원 계정의 접근 권한을 이용해 고객 상호작용 기록을 보관하는 내부 시스템에 이르렀고 Zoho가 침해를 탐지한 뒤 접근을 차단했다고 전했습니다.",
    "vector": block("임직원 2명 대상 소셜 엔지니어링으로 Zoho 로그인 자격증명 탈취 → 고객 상호작용 기록 내부 시스템 접근·복사", u_zoho, "2026-12-30"),
    "cause": block("미국 고객 대응 역할 임직원 2명이 소셜 엔지니어링에 속아 로그인 자격증명을 제공 — 두 직원은 고객 소유 데이터 접근 권한 없음", u_zoho, "2026-12-30"),
    "impact": block("Zoho가 보유한 고객 상호작용 기록 — 이름·직책·이메일·전화번호·회사명·주소, 구독·갱신·인보이스·결제·계약 상세, 영업·지원 상호작용 기록. 앱 데이터, 카드·계좌번호, 비밀번호 해시·토큰은 미노출 발표. 영향 고객 수 미공개", u_zoho, "2026-12-30"),
    "remediation": block("침해 직원 계정 보호·추가 이상 활동 점검, 미국 수사기관 통보, 법령상 필요한 당국 통지, 고객 직접 통지, 결제·계좌 변경 요청 확인 등 피싱 주의 안내, 조사 계속", u_zoho, "2026-12-30"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-30",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_zoho,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "source_note": "Zoho 공식 블로그 'Security incident involving some customers' information: application data and logins unaffected'(2026-12-30 게시, 12-31 갱신) 원문을 직접 열람해 사고 경위·노출·미노출 항목·조치를 확인했습니다. ManageEngine 고객 미영향은 Zoho 공지와 ManageEngine 블로그를 참조했습니다. 침해 시점·영향 고객 수는 공지에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_zoho,
    "penalties": [],
    "stages": [
        stage("disclosed", "Zoho 공식 블로그 보안 공지 게시", "2026-12-30",
              "임직원 2명 소셜 엔지니어링 피해·고객 상호작용 기록 복사 공지, 노출·미노출 항목과 주의 사항 안내", u_zoho),
        stage("updated", "공지 갱신·보안 매체 보도", "2026-12-31",
              "Zoho 공지 갱신, BleepingComputer·The Hacker News 보도 — 침해 탐지 후 차단, 영향을 받은 고객 직접 통지 예정", u_bc_zoho),
    ],
    "sources": [
        official_src("Zoho — Security incident involving some customers' information: application data and logins unaffected (공식 블로그)", u_zoho, "2026-12-30"),
        official_src("ManageEngine — ManageEngine customers are not affected by the Zoho security incident (공식 블로그)", u_zoho_me, "2026-12-31"),
        press_src("BleepingComputer — Zoho confirms data breach after hackers compromise employee accounts", u_bc_zoho, "2026-12-31"),
        press_src("The Hacker News — Zoho Confirms Hackers Stole Customer Data After Compromising Two Employee Accounts", u_thn_zoho, "2026-12-31"),
    ],
    "aliases": ["Zoho", "조호", "Zoho Corporation", "ManageEngine", "Zoho CRM"],
})

# 9) ZeroTier — Legacy Central 제로데이로 내부 시스템·DB 등 비인가 접근 (공식 상태 페이지 직접 열람)
u_zt = "https://status.zerotier.com/posts/details/PEAUZTB"
u_zt_faq = "https://docs.zerotier.com/incident-support-faq/"
u_thn_zt = "https://thehackernews.com/2026/12/zerotier-discloses-breach-linked-to.html"
NEW.append({
    "incident_id": "zerotier-2026",
    "org": "ZeroTier, Inc.",
    "org_en": "ZeroTier, Inc.",
    "region": "overseas",
    "country": "US",
    "industry": "가상 네트워킹·소프트웨어",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. ZeroTier 공식 상태 페이지(2026-12-24 공지, 12-26 갱신) 원문을 직접 열람해 확인했습니다.",
    "vector_type": "web",
    "headline": "Legacy Central 제로데이로 12-18~22 내부 시스템·DB·일부 결제 데이터 비인가 접근 — 호스팅 컨트롤러 키 접근 가능성",
    "summary": "ZeroTier는 공식 상태 페이지에서 자사 시스템에 대한 비인가 접근 사고를 공개했습니다. 회사는 2026년 12월 21일 비인가 접근을 탐지해 즉시 조사에 착수하고 환경을 다시 안전하게 하는 조치를 취했으며, 예비 조사 결과 12월 18일부터 22일 사이에 비인가 접근이 있었습니다. 접근 범위에는 내부 네트워크, 데이터베이스, 제한된 결제 데이터, 그리고 코드 저장소가 포함됐을 가능성이 있습니다. 조치로 모든 ZeroTier 자격증명과 보안 키를 교체하고 취약점을 패치했으며 새 서버를 배포하고 보안 모니터링을 강화했습니다. 초기 원인 분석은 Legacy Central 코드베이스의 이전에 알려지지 않은 제로데이 취약점을 가리키며 현재 패치됐습니다. 조사 과정에서 공격자가 ZeroTier가 호스팅하는 컨트롤러 키에 접근했을 수 있다고 판단했는데, 키에 실제 접근했는지는 확인할 수 없고 그런 정황의 증거도 없다고 밝히며 징후를 모니터링 중입니다. 이 키로 정교한 공격자가 사용자 네트워크 설정을 바꾸거나 네트워크에 무단 기기를 추가할 수 있습니다. 영향받지 않은 것으로 확인된 것은 ZeroTier 호스팅 루트 서버, 자체 호스팅 컨트롤러, ZeroTier One 소프트웨어·프로토콜, ZeroTier Quantum, ZeroTier 네트워크를 통과하는 종단간 암호화 트래픽입니다. 회사는 예방 조치로 ZeroTier 네트워크를 새로 만들어 모든 기기를 옮기고, MFA를 재설정·재등록하고, 계정의 의심스러운 기기·관리자·네트워크 설정을 모니터링할 것을 권고했습니다. 영향받은 고객 수는 공개하지 않았고 영향 가능 고객에게 직접 연락하며, 법 집행기관·당국에 신고하고 독립 포렌식 전문가의 조사를 받을 예정입니다.",
    "vector": block("Legacy Central 코드베이스의 이전에 알려지지 않은 제로데이 취약점 악용 — 2026-12-18~12-22 비인가 접근", u_zt, "2026-12-26"),
    "cause": block("Legacy Central 코드베이스의 제로데이 취약점(패치 완료). 취약점 상세는 미공개", u_zt, "2026-12-26"),
    "impact": block("내부 네트워크·데이터베이스·제한된 결제 데이터·코드 저장소(가능성). 공격자가 호스팅 컨트롤러 키에 접근했을 가능성(접근 여부 확인 불가, 증거 없음). 영향 고객 수 미공개. 루트 서버·자체 호스팅 컨트롤러·ZeroTier One·Quantum·암호화 트래픽은 미영향", u_zt, "2026-12-26"),
    "remediation": block("모든 자격증명·보안 키 교체, 취약점 패치, 새 서버 배포, 보안 모니터링 강화, 고객에 네트워크 재생성·MFA 재설정·계정 모니터링 권고, 법 집행기관·당국 신고, 독립 포렌식 전문가 조사", u_zt, "2026-12-26"),
    "occurred_date": "2026-12-18",
    "occurred_precision": "day",
    "discovered_date": "2026-12-21",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-24",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_zt,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "source_note": "ZeroTier 공식 상태 페이지 'Important information regarding December 21, 2026 data security incident'(2026-12-24 20:00 EST 공지, 12-26 22:00 EST 갱신) 원문을 직접 열람해 침해 기간·범위·원인·조치·권고를 확인했습니다. 침해 기간은 조사 결과 확인된 12-18~12-22를 occurred_date(12-18)로 적었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_zt,
    "penalties": [],
    "stages": [
        stage("occurred", "Legacy Central 제로데이로 비인가 접근", "2026-12-18",
              "12-18~12-22 내부 네트워크·DB·제한된 결제 데이터·코드 저장소(가능성) 비인가 접근", u_zt),
        stage("detected", "비인가 접근 탐지·조사 착수", "2026-12-21",
              "2026-12-21 비인가 접근 탐지, 즉시 조사 착수·환경 재보안", u_zt),
        stage("disclosed", "상태 페이지 사고 공지", "2026-12-24",
              "자격증명·키 교체, 취약점 패치, 새 서버 배포·모니터링 강화, 고객 네트워크 재생성·MFA 재설정 권고 발표", u_zt),
        stage("updated", "2차 갱신 — 제로데이 원인·컨트롤러 키 가능성", "2026-12-26",
              "Legacy Central 제로데이 취약점(패치됨) 원인 분석, 호스팅 컨트롤러 키 접근 가능성·추가 영향 없음 갱신", u_zt),
        stage("reported", "The Hacker News 보도", "2026-12-31",
              "ZeroTier 상태 페이지 공지 인용 보도", u_thn_zt),
    ],
    "sources": [
        official_src("ZeroTier Status — Important information regarding December 21, 2026 data security incident (공식 상태 페이지)", u_zt, "2026-12-26"),
        official_src("ZeroTier Docs — Incident Support FAQ", u_zt_faq, "2026-12-26"),
        press_src("The Hacker News — ZeroTier Discloses Breach Linked to Suspected Zero-Day, Urges Users to Recreate Networks", u_thn_zt, "2026-12-31"),
    ],
    "aliases": ["ZeroTier", "제로티어", "Legacy Central", "ZeroTier Central"],
})

# 10) Vail Resorts — 인셉션 갈취 그룹 침해·데이터 공개, HIBP 확인 이메일 890만 개
u_bc_vail = "https://www.bleepingcomputer.com/news/security/vail-resorts-data-breach-exposed-personal-info-of-89-million-guests/"
u_hibp_vail = "https://haveibeenpwned.com/Breach/Vail"
u_vaildaily = "https://www.vaildaily.com/news/current-and-former-vail-resorts-employees-should-be-on-high-alert-following-data-breach/"
NEW.append({
    "incident_id": "vail-resorts-2026",
    "org": "베일 리조트(Vail Resorts)",
    "org_en": "Vail Resorts",
    "region": "overseas",
    "country": "US",
    "industry": "스키 리조트 운영",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. BleepingComputer 보도(2026-12-31)와 Have I Been Pwned 유출 등재 페이지(2026-12-30 등재)를 직접 열람해 확인했습니다.",
    "vector_type": "credential",
    "headline": "인셉션 갈취 그룹의 SSO 자격증명 표적 캠페인으로 침해·데이터 공개 — HIBP 확인 이메일 890만 개",
    "summary": "스키 리조트 운영사 Vail Resorts의 시스템에서 약 890만 개의 고유 이메일 주소가 유출됐습니다. 데이터 유출 알림·조회 서비스 Have I Been Pwned(HIBP)이 공개된 데이터를 분석해 890만 개 고유 이메일 주소와 함께 이름·연락처·생년월일·설문 응답·Epic Pass 구매 내역·부분 신용카드 정보 조합을 확인했으며, 일부 고객 기록에는 추정 소득 구간이, 직원 기록에는 직책·급여율이 포함됐습니다. Vail Daily에 따르면 회사 최고정보책임자(CIO)는 직원 이메일에서 무단 당사자가 여러 기업을 겨냥한 광범위한 캠페인의 일부로 네트워크의 제한된 부분에 접근했다고 밝혔습니다. Vail Resorts의 보안 시스템이 무단 활동을 탐지해 사고를 억제하고 연방 법 집행기관에 통지했으며, 회사는 침해가 핵심 시스템이나 산·사업 운영에 영향을 주지 않았다고 밝혔습니다. 공격을 주장한 데이터 갈취 그룹 '인셉션(Inception)'은 11월 말 여러 글로벌 브랜드·기업의 SSO 자격증명을 겨냥한 대규모 해킹 캠페인을 시작했고, ReversingLabs는 맥도날드·닌텐도·레딧·앤트로픽 등을 사칭한 피싱 인프라를 확인했습니다. 인셉션은 12월 2일 유출 사이트에 Vail Resorts를 추가하고 기한 이틀 뒤인 12월 6일 데이터를 공개했습니다. 그룹은 270GB 데이터(직원 기록 12만 건, 참여 이력이 담긴 고객 이메일 32만 9천 건, 비밀번호 재설정 메일 약 1,800건 포함)를 보유했다고 주장했고, HIBP가 확인한 890만 주소 중 22%는 이전 유출에 없던 새로운 주소였습니다. 기사 시점에 Vail Resorts는 자사 웹사이트에 공지를 게시하지 않았고 BleepingComputer의 문의에 답하지 않았습니다.",
    "vector": block("SSO 자격증명을 겨냥한 인셉션(Inception) 데이터 갈취 캠페인 — 무단 당사자가 네트워크의 제한된 부분 접근(CIO 직원 이메일)", u_bc_vail, "2026-12-31"),
    "cause": block("인셉션 갈취 그룹의 SSO 자격증명 표적 캠페인. 구체적 침입 경로는 공개되지 않음", u_bc_vail, "2026-12-31"),
    "impact": block("HIBP 확인 고유 이메일 주소 890만 개, 이름·연락처·생년월일·설문 응답·Epic Pass 구매 내역·부분 신용카드 정보, 일부 고객 추정 소득 구간, 직원 직책·급여율. 인셉션은 270GB·직원 기록 12만 건·고객 이메일 32만 9천 건 보유 주장(그룹 주장)", u_hibp_vail, "2026-12-30"),
    "remediation": block("보안 시스템으로 무단 활동 탐지·억제, 연방 법 집행기관 통지. 기사 시점에 공식 공지 없음 — 회사 조치 상세는 미확인", u_bc_vail, "2026-12-31"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-31",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_bc_vail,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer 보도(2026-12-31)와 Have I Been Pwned 유출 등재 페이지(2026-12-30 등재)를 직접 열람했습니다. Vail Resorts의 공식 공지는 확인되지 않아 언론·제3자 분석 단계로 구분했습니다.",
    "source_note": "유출 규모·항목은 HIBP의 데이터 분석 결과를, CIO 발언·회사 입장은 BleepingComputer가 Vail Daily를 인용한 내용을 근거로 삼았습니다. 인셉션의 270GB 등 규모 주장은 그룹 주장임을 구분해 적었습니다. 발생·인지 시점은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_bc_vail,
    "penalties": [],
    "stages": [
        stage("extortion", "인셉션, 유출 사이트에 Vail Resorts 추가", "2026-12-02",
              "데이터 갈취 그룹 인셉션이 유출 사이트에 Vail Resorts 추가", u_bc_vail),
        stage("leaked", "인셉션, 탈취 데이터 공개", "2026-12-06",
              "기한 이틀 뒤 탈취 데이터 공개 — 그룹은 270GB 보유 주장", u_bc_vail),
        stage("added-hibp", "HIBP 유출 등재·분석 결과 공개", "2026-12-30",
              "HIBP가 데이터를 분석해 고유 이메일 주소 890만 개와 유출 항목 확인, 유출 목록에 등재", u_hibp_vail),
        stage("reported", "BleepingComputer 보도", "2026-12-31",
              "HIBP 분석·Vail Daily 인용 CIO 발언 보도 — 기사 시점 회사 공식 공지 없음", u_bc_vail),
    ],
    "sources": [
        press_src("BleepingComputer — Vail Resorts data breach exposed personal info of 8.9 million guests", u_bc_vail, "2026-12-31"),
        press_src("Have I Been Pwned — Vail Resorts Data Breach (유출 데이터 분석)", u_hibp_vail, "2026-12-30"),
        press_src("Vail Daily — Current and former Vail Resorts employees should be on high alert following data breach", u_vaildaily, "2026-12-31"),
    ],
    "aliases": ["Vail Resorts", "베일 리조트", "Inception", "Epic Pass", "HIBP"],
})


def apply_updates(by_id):
    # 1) 법무부 — 12-30 시스템 전면 재구축(320억 원) 발표 후속
    u_ds_moj = "https://www.dailysecu.com/news/articleView.html?idxno=210628"
    moj = by_id.get("moj-keta-2026")
    if moj:
        if not any(s.get("url") == u_ds_moj for s in moj.get("sources") or []):
            moj["sources"].append(press_src(
                "데일리시큐 — 출입국 시스템 해킹으로 개인정보 39만8,000건 유출 추정…법무부, 320억 원 투입해 전면 재구축", u_ds_moj, "2026-12-31"))
        extra = (" 2026년 12월 30일 법무부는 개인정보 유출 사고 재발 방지와 안전한 출입국·이민행정 서비스 환경 조성을 위해 "
                 "정보시스템 전면 개편을 추진한다고 밝혔습니다. 2027년부터 2029년까지 3년간 총 320억 원(2027년 예산 144억 원)을 "
                 "투입해 비자포털·하이코리아·사회통합정보망 등 분산된 홈페이지를 하나의 플랫폼으로 통합할 계획입니다. "
                 "기존 시스템은 개인정보 조회가 가능한 비회원 서비스를 중단하고 보안 취약점 개선과 보안관제를 강화했으며, "
                 "중단된 조회 서비스는 본인확인 절차 강화 등 보안조치 완료 후 재개할 예정입니다. 정확한 피해 규모는 "
                 "개인정보보호위원회 조사 등을 통해 확정될 예정이며 경찰 수사도 진행 중입니다.")
        if "320억" not in (moj.get("summary") or ""):
            moj["summary"] = (moj.get("summary") or "").rstrip() + extra
        moj["remediation"] = block(
            "출입국·외국인정책본부장 중심 신속대응팀 구성, 취약점 긴급 보안 조치, 시스템 안정화, 유출 대상자 개별 통지, "
            "개인정보보호위원회 신고, 경찰 수사 의뢰 / 12-30 법무부, 2027~2029년 3년 320억 원(2027년 144억 원) 투입 "
            "출입국·이민행정 정보시스템 전면 재구축 발표 — 비자포털·하이코리아·사회통합정보망 통합 플랫폼 구축, "
            "비회원 개인정보 조회 서비스 중단·본인확인 절차 강화 후 재개, 보안관제 강화", u_ds_moj, "2026-12-31")
        if not any(st.get("key") == "rebuild" for st in moj.get("stages") or []):
            moj["stages"].append(stage(
                "rebuild", "법무부, 정보시스템 전면 재구축 발표", "2026-12-30",
                "2027~2029년 3년 320억 원(2027년 144억 원) 투입, 비자포털·하이코리아·사회통합정보망 통합 플랫폼 추진, "
                "비회원 조회 서비스 중단·보안관제 강화", u_ds_moj))
            moj["stages"].sort(key=lambda s: s.get("date") or "9999")
        moj["incident_status_checked_on"] = TODAY

    # 2) 글로우픽 — 12-31 데일리시큐 후속 보도(기존 해킹 사고와 별개 자동 수집 사고 재확인)
    u_ds_glow = "https://www.dailysecu.com/news/articleView.html?idxno=210610"
    glow = by_id.get("glowpick-2026")
    if glow:
        if not any(s.get("url") == u_ds_glow for s in glow.get("sources") or []):
            glow["sources"].append(press_src(
                "데일리시큐 — 글로우픽, 117만 계정 해킹 이어 별도 개인정보 유출…최대 13만4천여 명 추가 피해 가능성", u_ds_glow, "2026-12-31"))
        glow["incident_status_checked_on"] = TODAY

    # 3) 토스 나이트폴 — 나이트폴 공식 입장(12-30)과 싱가포르 엔다우어스 피해 보도
    u_ds_toss = "https://www.dailysecu.com/news/articleView.html?idxno=210627"
    toss = by_id.get("toss-nightfall-2026")
    if toss:
        if not any(s.get("url") == u_ds_toss for s in toss.get("sources") or []):
            toss["sources"].append(press_src(
                "데일리시큐 — 토스 개인정보 유출 관련 美 보안기업 나이트폴 공식 입장 발표…싱가포르 금융 플랫폼도 피해", u_ds_toss, "2026-12-31"))
        extra = (" 2026년 12월 30일 나이트폴 공동창업자이자 최고경영자 로한 사테는 공식 홈페이지에서 12월 23일 보안 침해사고를 "
                 "탐지했다고 밝혔습니다. 조사 결과 외부 공격자가 실제 서비스 운영 인프라 일부에 비인가 접근했고 고객사 애플리케이션 "
                 "연동에 쓰이던 인증정보가 노출됐으며, 공격자가 고객사 데이터에 접근한 사실을 인정했습니다. 피해 범위는 고객사별로 "
                 "다르고 최초 침입 경로·공격 기법·전체 피해 고객사 수·유출 규모는 공개하지 않았습니다. 나이트폴은 피해 고객사와 "
                 "함께 재연동 조치를 안내하고 독립 침해사고 대응 전문기업 조사도 진행 중입니다. 싱가포르 자산관리 플랫폼 "
                 "엔다우어스(Endowus)도 12월 29일 공식 홈페이지에서 나이트폴 침해로 고객 개인정보가 유출됐다고 공개했습니다. "
                 "공격자가 12월 24일 나이트폴에 부여된 접근 권한을 악용해 내부 문서 저장소에서 파일을 탈취했고, 현지 매체 CNA가 "
                 "확인한 통지 이메일에 따르면 고객 이름·이메일·증권계좌번호·투자·예치 금액·거주자 신분·투자자금 출처·계좌 상태 등이 "
                 "유출 항목에 포함됐습니다. 엔다우어스는 비밀번호·일회용 비밀번호(OTP)는 발견되지 않았고 계정·투자자산·현금에 비인가 "
                 "접근 징후도 없었다고 밝혔으며, 나이트폴 접근 권한을 회수하고 싱가포르 금융관리국(MAS)·개인정보보호위원회(PDPC)에 "
                 "신고했습니다.")
        if "엔다우어스" not in (toss.get("summary") or ""):
            toss["summary"] = (toss.get("summary") or "").rstrip() + extra
        if not any(st.get("key") == "vendor-statement" for st in toss.get("stages") or []):
            toss["stages"].append(stage(
                "vendor-statement", "나이트폴 공식 입장 발표·엔다우어스 피해 공개", "2026-12-30",
                "나이트폴 CEO, 12-23 침해 탐지·운영 인프라 비인가 접근·고객사 연동 인증정보 노출·고객사 데이터 접근 인정. "
                "싱가포르 엔다우어스도 12-29 나이트폴 경유 고객 개인정보 유출 공개", u_ds_toss))
            toss["stages"].sort(key=lambda s: s.get("date") or "9999")
        toss["incident_status_checked_on"] = TODAY

    # 4) LG CNS — G-CSS 침해 피해 고객사로 LG AI연구원 추가 보도
    u_ds_lgai = "https://www.dailysecu.com/news/articleView.html?idxno=210634"
    lgcns = by_id.get("lg-cns-vdi-2026")
    if lgcns:
        if not any(s.get("url") == u_ds_lgai for s in lgcns.get("sources") or []):
            lgcns["sources"].append(press_src(
                "데일리시큐 — [단독] LG AI연구원도 LG CNS 해킹 피해…임직원 주민등록번호·연봉·건강정보 유출", u_ds_lgai, "2026-12-31"))
        extra = (" 2026년 12월 31일에는 LG AI연구원이 12월 29일 공지에서 LG CNS G-CSS 침해로 전·현직 임직원의 주민등록번호·연봉·"
                 "계좌번호·건강·진료정보 등이 유출됐다고 밝힌 사실이 보도됐습니다(별도 항목 lg-ai-research-2026).")
        if "LG AI연구원" not in (lgcns.get("summary") or ""):
            lgcns["summary"] = (lgcns.get("summary") or "").rstrip() + extra
        lgcns["incident_status_checked_on"] = TODAY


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
