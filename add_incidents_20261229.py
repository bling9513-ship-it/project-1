# -*- coding: utf-8 -*-
"""2026-12-29 보안사고 아카이브 확충 — 원문 대조로 확인된 신규 사고만 추가한다.

추가 원칙
  - 원문(기사·기관·기업 공개 문서)을 직접 열람해 확인된 사실만 적는다.
  - 확인되지 않은 날짜·규모·원인은 비우고 '미확인'으로 둔다.
  - 공식 원문을 직접 열람하지 못한 건은 evidence_level='press_unconfirmed', sources는 '언론'만.
  - 일반 취약점·악성코드 경보, 협박·수사 단계, 기획·칼럼은 넣지 않는다.
"""
import json
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "incidents_data.json")
TODAY = "2026-12-29"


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

# 1) 매트릭스클라우드 — 콜센터 상담 솔루션 웹 취약점 악용, 음성콜백 녹음 파일명 목록 탈취(동원F&B 5,168건)
u_mc = "https://www.dailysecu.com/news/articleView.html?idxno=210573"
u_dw = "https://www.dailysecu.com/news/articleView.html?idxno=210564"
NEW.append({
    "incident_id": "matrixcloud-2026",
    "org": "매트릭스클라우드(MatrixCloud)",
    "org_en": "MatrixCloud",
    "region": "domestic",
    "country": "KR",
    "industry": "IT서비스·클라우드 컨택센터",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 매트릭스클라우드 공식 홈페이지 개인정보 유출 안내·사과문을 확인한 데일리시큐 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "콜센터 상담 솔루션 웹 프로그램 취약점 악용 — 음성콜백 녹음 파일명 목록(전화번호) 탈취, 동원F&B 5,168개 확인",
    "summary": "클라우드 기반 고객상담센터(컨택센터) 솔루션 전문기업 매트릭스클라우드가 해킹 공격을 받아 일부 고객사의 전화 상담 이용자 개인정보가 유출된 것으로 확인됐습니다. 매트릭스클라우드 공식 홈페이지에 따르면 2026년 12월 25일 오전 11시 36분경 외부 공격자가 서버의 웹 프로그램 취약점을 악용해 침입했으며, 이날 음성콜백 녹음 파일의 이름 목록을 탈취했습니다. 해당 파일명에는 고객 전화번호가 포함돼 있었고, 현재까지 확인된 유출 항목은 전화번호, 통화 식별번호, 통화 날짜 등 3개 항목입니다. 회사는 유출 기록에 고객 이름과 주소, 상담 내용, 실제 녹음 음성은 포함되지 않았다고 설명했습니다. 매트릭스클라우드는 12월 26일 한국인터넷진흥원(KISA)에 침해사고를 신고했으며, 27일 데이터베이스 접근 기록을 점검하는 과정에서 개인정보 유출 사실을 확인했고, 28일 해당 고객사에 유출 사실을 통보하고 KISA에 개인정보 유출 신고를 했습니다. 사고 이후 침입 경로를 차단하고 취약한 프로그램을 수정하거나 운영을 중단했으며, 내부 데이터베이스 비밀번호와 관리 시스템 인증정보를 교체하고 음성콜백 녹음 파일명에 전화번호가 포함되지 않도록 시스템 개선을 진행하고 있습니다. 현재까지 개별 피해가 공개된 고객사는 동원F&B로, 동원F&B는 12월 28일 공지에서 고객 전화번호 5,168개와 통화 식별번호·통화 날짜가 유출됐다고 밝혔습니다. 전체 피해 고객사 수와 유출 규모, 구체적인 취약점은 공개되지 않았습니다.",
    "vector": block("서버 웹 프로그램 취약점 악용 침입 — 2026-12-25 11:36경 음성콜백 녹음 파일명 목록 탈취(전화번호 포함)", u_mc, "2026-12-29"),
    "cause": block("웹 프로그램 취약점 악용 — 구체적인 취약점 유형은 미공개", u_mc, "2026-12-29"),
    "impact": block("전화번호, 통화 식별번호, 통화 날짜. 이름·주소·상담 내용·녹음 음성은 미포함(매트릭스클라우드 확인). 동원F&B 고객 전화번호 5,168개 확인. 전체 피해 고객사 수·유출 규모 미공개", u_dw, "2026-12-28"),
    "remediation": block("침입 경로 차단·취약 프로그램 수정·운영 중단, DB 비밀번호·관리 시스템 인증정보 교체, 녹음 파일명에서 전화번호 제외 개선, 12-26 KISA 침해사고 신고·12-28 유출 신고 및 고객사 통보", u_mc, "2026-12-29"),
    "occurred_date": "2026-12-25",
    "occurred_precision": "day",
    "discovered_date": "2026-12-27",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-28",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_mc,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-29 00:19, 12-28 18:13)가 매트릭스클라우드·동원F&B 공식 홈페이지 안내문을 확인해 보도했습니다. 안내문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 시각·유출 항목·조치·동원F&B 피해 건수는 보도에 인용된 두 회사 공식 안내문을 근거로 삼았습니다. 전체 피해 고객사·규모·취약점은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_mc,
    "penalties": [],
    "stages": [
        stage("occurred", "웹 프로그램 취약점 악용 침입·녹음 파일명 목록 탈취", "2026-12-25",
              "2026-12-25 11:36경 외부 공격자가 서버 웹 프로그램 취약점을 악용해 침입, 전화번호가 포함된 음성콜백 녹음 파일명 목록 탈취", u_mc, "2026-12-25 11:36"),
        stage("reported", "KISA 침해사고 신고", "2026-12-26",
              "매트릭스클라우드가 한국인터넷진흥원(KISA)에 침해사고 신고", u_mc),
        stage("confirmed", "DB 접근 기록 점검 중 유출 사실 확인", "2026-12-27",
              "데이터베이스 접근 기록 점검 과정에서 개인정보 유출 사실 확인", u_mc),
        stage("disclosed", "고객사 통보·유출 신고·공개 안내", "2026-12-28",
              "해당 고객사에 유출 사실 통보, KISA 개인정보 유출 신고, 홈페이지 개인정보 유출 안내·사과문 게시, 동원F&B 공지·보도", u_mc),
    ],
    "sources": [
        press_src("데일리시큐 — 콜센터 솔루션 기업 매트릭스클라우드 해킹…금융·공공기관 등 고객사 추가 피해 우려", u_mc, "2026-12-29"),
        press_src("데일리시큐 — 동원F&B, 고객센터 위탁업체 해킹으로 고객 전화번호 5,168개 유출", u_dw, "2026-12-28"),
    ],
    "aliases": ["매트릭스클라우드", "MatrixCloud", "동원F&B", "동원에프앤비", "동원F&B 고객센터"],
})

# 2) 이랜드몰 — 고객 문의용 챗봇 시스템 외부 비인가 접근, 개인정보 유출 가능성
u = "https://www.boannews.com/news/articleView.html?idxno=148286"
NEW.append({
    "incident_id": "eland-mall-2026",
    "org": "이랜드몰(이랜드월드)",
    "org_en": "E-Land Mall (E-Land World)",
    "region": "domestic",
    "country": "KR",
    "industry": "유통·패션",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 이랜드몰 안내를 인용한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "고객 문의용 챗봇 시스템 외부 비인가 접근 — 회원 개별 번호·ID 등 일부 개인정보 조회 가능성",
    "summary": "이랜드월드 온라인 플랫폼 이랜드몰의 고객 문의용 챗봇 시스템이 해킹 공격을 당해 개인정보가 유출됐을 가능성이 제기됐습니다. 이랜드몰에 따르면 2026년 12월 24일 오전 회원 개별 번호와 ID 등에 외부 비인가 접근으로 고객 일부 개인정보가 조회됐을 가능성이 확인됐습니다. 이랜드몰은 고객 문의용 챗봇 시스템을 차단하고 보안 조치를 진행하고 있으며, 유출 항목과 규모는 정확히 파악되지 않았습니다. 이랜드몰은 자사나 공공기관을 사칭해 개인정보·금융정보·인증번호를 요구하는 전화·문자·이메일에 응하지 말고 출처가 불분명한 링크를 클릭하지 말라고 당부했으며, 관련 문의나 피해 신고는 고객센터에서 접수하고 있습니다. 세부 사고 경위와 침해 경로는 공개되지 않았습니다.",
    "vector": block("고객 문의용 챗봇 시스템에 외부 비인가 접근(2026-12-24 오전)", u, "2026-12-28"),
    "cause": block("외부 비인가 접근 — 구체적인 취약점·침해 경로는 미공개", u, "2026-12-28"),
    "impact": block("회원 개별 번호, ID 등 일부 개인정보가 조회됐을 가능성. 유출 항목·규모는 미확인", u, "2026-12-28"),
    "remediation": block("고객 문의용 챗봇 시스템 차단·보안 조치 진행, 2차 피해 주의 당부, 고객센터 피해 신고 접수", u, "2026-12-28"),
    "occurred_date": "2026-12-24",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-28",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-28 18:56, 김기찬)가 이랜드몰 안내를 인용해 보도했습니다. 이랜드몰 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 시점·조사 대상·조치는 보도에 인용된 이랜드몰 안내를 근거로 삼았습니다. 유출 항목·규모·침해 경로는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "챗봇 시스템 외부 비인가 접근", "2026-12-24",
              "2026-12-24 오전 회원 개별 번호·ID 등에 외부 비인가 접근으로 일부 개인정보 조회 가능성", u),
        stage("disclosed", "챗봇 차단·보안 조치·보도", "2026-12-28",
              "고객 문의용 챗봇 시스템 차단·보안 조치 진행, 2차 피해 주의 당부, 보안뉴스 보도", u),
    ],
    "sources": [
        press_src("보안뉴스 — 이랜드몰 고객 문의용 챗봇 해킹... 고객 개인정보 유출 가능성", u, "2026-12-28"),
    ],
    "aliases": ["이랜드몰", "이랜드월드", "E-Land Mall", "이랜드몰 챗봇"],
})

# 3) 교보증권 — 비로그인 조회 서비스 외부 IP 반복 접속, 고객·임직원 992명 유출
u = "https://www.dailysecu.com/news/articleView.html?idxno=210565"
u2 = "https://www.boannews.com/news/articleView.html?idxno=148280"
NEW.append({
    "incident_id": "kyobo-securities-2026",
    "org": "교보증권",
    "org_en": "Kyobo Securities",
    "region": "domestic",
    "country": "KR",
    "industry": "금융·증권",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 교보증권 공지와 데일리시큐·보안뉴스 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "홈페이지 비로그인 조회 서비스 외부 IP 반복 접속 — 고객 857명·임직원 135명(총 992명) 개인정보 유출",
    "summary": "교보증권 홈페이지에서 로그인 없이 이용할 수 있는 조회 서비스를 통해 고객과 임직원 992명의 개인정보가 유출됐습니다. 교보증권에 따르면 2026년 12월 25일 오전 1시 54분경 외부 인터넷주소(IP)를 통한 반복적인 접속이 발생하면서 비로그인 조회 서비스를 통해 개인정보가 외부로 유출됐으며, 회사는 약 14시간 29분이 지난 같은 날 오후 4시 23분경 유출 사실을 인지했습니다. 유출 대상은 고객 857명과 임직원 135명 등 총 992명입니다. 고객의 경우 아이디( ID), 전화번호, 암호화된 고유식별번호, 고객명, 계좌명, 주소, 이메일 등이 유출됐고, 임직원은 성명, 부서명, 사번, 이메일 등이 유출됐습니다. 교보증권은 인지 직후 공격에 사용된 IP와 비로그인 조회 서비스를 차단하고 원격접속시스템·인터넷메일·홈페이지 등에 대한 웹 접근을 제한했으며, 12월 26일 금융위원회·금융감독원·개인정보보호위원회·한국인터넷진흥원(KISA)에 사고를 신고했습니다. 유출 고객에게 개별 통지를 완료하고 홈페이지 안내문 게시와 전담 고객피해 신고센터를 운영하고 있으며, 현재까지 2차 피해는 보고되지 않았습니다. 구체적으로 어떤 조회 기능이 악용됐고 외부 공격자가 정보에 접근한 원인은 공개되지 않았습니다.",
    "vector": block("홈페이지 비로그인 조회 서비스를 통한 외부 IP 반복 접속(2026-12-25 01:54) — 비정상 대량 조회", u, "2026-12-28"),
    "cause": block("로그인 없이 이용 가능한 홈페이지 조회 서비스 악용 — 구체적인 기능·원인은 미공개", u, "2026-12-28"),
    "impact": block("고객 857명: 아이디, 전화번호, 암호화된 고유식별번호, 고객명, 계좌명, 주소, 이메일 등. 임직원 135명: 성명, 부서명, 사번, 이메일. 총 992명", u, "2026-12-28"),
    "remediation": block("공격 IP·비로그인 조회 서비스 차단, 원격접속시스템·인터넷메일·홈페이지 웹 접근 제한, 12-26 금융위·금감원·개인정보위·KISA 신고, 개별 통지·전담 신고센터 운영, 이상거래 탐지·모니터링 강화", u, "2026-12-28"),
    "occurred_date": "2026-12-25",
    "occurred_precision": "day",
    "discovered_date": "2026-12-25",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-28",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-28 18:23)와 보안뉴스(2026-12-28 14:41)가 교보증권 공지를 확인해 보도했습니다. 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생·인지 시각, 유출 인원·항목, 신고·조치는 보도에 인용된 교보증권 공지를 근거로 삼았습니다. 악용된 조회 기능과 접근 원인은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "비로그인 조회 서비스 외부 IP 반복 접속·유출", "2026-12-25",
              "2026-12-25 01:54경 외부 IP 반복 접속으로 비로그인 조회 서비스를 통해 고객·임직원 개인정보 유출", u, "2026-12-25 01:54"),
        stage("discovered", "유출 사실 인지·차단", "2026-12-25",
              "16:23경(약 14시간 29분 후) 유출 인지, 공격 IP·비로그인 조회 서비스 차단, 웹 접근 제한", u, "2026-12-25 16:23"),
        stage("reported", "관계기관 신고", "2026-12-26",
              "금융위원회·금융감독원·개인정보보호위원회·한국인터넷진흥원(KISA)에 사고 신고", u),
        stage("disclosed", "공지·개별 통지·보도", "2026-12-28",
              "홈페이지 안내문 게시, 유출 고객 개별 통지, 전담 고객피해 신고센터 운영, 데일리시큐·보안뉴스 보도", u),
    ],
    "sources": [
        press_src("데일리시큐 — 교보증권도 해킹…비로그인 조회 서비스 통해 고객·임직원 992명 개인정보 유출", u, "2026-12-28"),
        press_src("보안뉴스 — 교보증권, 외부 IP 비정상 접근으로 고객 857명 정보 유출", u2, "2026-12-28"),
    ],
    "aliases": ["교보증권", "Kyobo Securities", "교보증권 해킹"],
})

# 4) Mistral AI — Vibe 샌드박스 외부 무단 접근, 자격증명 교체 권고
u = "https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/"
NEW.append({
    "incident_id": "mistral-vibe-2026",
    "org": "미스트랄 AI(Mistral AI)",
    "org_en": "Mistral AI",
    "region": "overseas",
    "country": "FR",
    "industry": "AI·소프트웨어",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Mistral이 BleepingComputer에 보낸 성명·고객 통지 이메일을 인용한 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "Vibe 샌드박스 일부에 외부 무단 접근 — 소스코드·업로드 파일·세션 기록 노출 가능, 자격증명 교체 권고",
    "summary": "프랑스 AI 기업 미스트랄 AI(Mistral AI)가 일부 Vibe 샌드박스에 외부 제3자의 무단 접근이 확인돼 2026년 12월 24일부터 영향 고객에게 이메일로 유출을 통지하고 임시 Vibe 환경에 보관된 비밀·자격증명을 폐기하거나 교체할 것을 권고했습니다. Mistral은 2026년 11월 3일과 4일에 생성된 제한된 수의 Vibe 샌드박스에 미확인 제3자의 무단 접근이 있었으며, 공격 당시 활성 상태였던 샌드박스만 접근될 수 있었다고 밝혔습니다. 각 샌드박스에 어떤 데이터가 있었고 실제로 무엇이 복사됐는지 정확히 확인할 수 없으며, 사용 방식에 따라 소스코드(GitHub 저장소), Vibe에 업로드한 파일, Vibe 세션의 내용과 기록이 영향을 받을 수 있다고 설명했습니다. 2026년 11월 4일 이후 Vibe에 공유한 정보는 영향받지 않았습니다. Mistral 대변인은 BleepingComputer에 이번 사고가 몇 시간 안에 통제됐고 침해된 샌드박스는 폐기했으며 도난 자격증명은 폐기했다고 밝혔습니다. 영향 고객 수와 공격 주체는 공개되지 않았습니다.",
    "vector": block("Vibe 샌드박스 일부에 외부 제3자 무단 접근(2026-11-03·04 생성 샌드박스 대상) — 몇 시간 안에 통제", u, "2026-12-28"),
    "cause": block("외부 제3자의 무단 접근 — 침해 경로·취약점은 공개되지 않음", u, "2026-12-28"),
    "impact": block("2026-11-03·04 생성 Vibe 샌드박스 일부. 소스코드(GitHub 저장소), 업로드 파일, Vibe 세션 내용·기록, 저장된 비밀·자격증명이 노출됐을 수 있음. 실제 복사 여부·영향 고객 수 미확인", u, "2026-12-28"),
    "remediation": block("사고 몇 시간 안에 통제, 도난 자격증명 폐기, 영향 샌드박스 폐기, 독립 조사·당국 협력, 12-24부터 영향 고객 개별 통지·자격증명 교체 권고", u, "2026-12-28"),
    "occurred_date": "2026-11-03",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-28",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "복구 확인",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-28 10:45, Sergiu Gatlan)가 Mistral 고객 통지 이메일과 대변인 성명을 직접 인용해 보도했습니다. 회사 통지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "대상 샌드박스 생성일·영향 범위·조치는 보도에 인용된 Mistral 통지와 대변인 성명을 근거로 삼았습니다. 영향 고객 수·침해 경로는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "조사",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "Vibe 샌드박스 무단 접근", "2026-11-03",
              "2026-11-03·04 생성 샌드박스 중 공격 당시 활성 상태였던 일부에 외부 제3자 무단 접근", u, "2026-11-03~04"),
        stage("notified", "영향 고객 개별 통지·자격증명 교체 권고", "2026-12-24",
              "2026-12-24부터 영향 고객에게 이메일 통지, 비밀·자격증명 폐기·교체 권고", u),
        stage("disclosed", "보도", "2026-12-28",
              "Mistral 대변인 성명 인용 보도, 몇 시간 안에 통제·샌드박스 폐기·독립 조사 확인", u),
    ],
    "sources": [
        press_src("BleepingComputer — Mistral AI discloses breach, asks users to rotate credentials", u, "2026-12-28"),
    ],
    "aliases": ["미스트랄", "Mistral", "Mistral AI", "Vibe 샌드박스", "Vibe sandbox"],
})

# 5) 투썸플레이스 — LG CNS 인사시스템(G-CSS) 침해로 임직원 개인정보 유출
u = "https://www.boannews.com/news/articleView.html?idxno=148284"
NEW.append({
    "incident_id": "twosome-place-2026",
    "org": "투썸플레이스",
    "org_en": "A Twosome Place",
    "region": "domestic",
    "country": "KR",
    "industry": "외식·커피",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 투썸플레이스 공지사항을 확인한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "위탁 운영 인사시스템(LG CNS G-CSS) 외부 불법 접근 — 임직원·복수 고객사 임직원 개인정보 유출",
    "summary": "커피 프랜차이즈 투썸플레이스가 인사시스템을 위탁 운영하던 LG CNS의 침해사고로 임직원 개인정보가 유출됐습니다. 투썸플레이스는 2026년 12월 27일 공지사항을 통해 인사시스템 위탁 운영사 LG CNS의 지원 서비스(G-CSS)가 외부 불법 접근으로 인해 자사를 포함한 복수 고객사 임직원 개인정보가 유출됐다고 밝혔습니다. 유출된 개인정보는 투썸플레이스 임직원 및 복수 고객사 임직원의 주민등록번호, 급·상여 지급내역, 이름, 생년월일, 가족생년월일, 국적, 성별, 주소, 휴대전화번호, 이메일주소, 사번, 직급, 근로경력, 근태기록 등입니다. 투썸플레이스는 LG CNS로부터 유출 사실을 통보받은 즉시 LG CNS에 경위·피해 범위 소명과 차단 조치를 요구했고, 한국인터넷진흥원(KISA)과 개인정보보호위원회에 신고를 마친 뒤 불법 접근 차단 및 긴급 보안 점검을 진행하고 있습니다. 앞서 LG CNS는 2026년 12월 초 클라우드 PC(VDI) 및 인프라 환경에서 시작된 것으로 의심되는 사이버 침해사고가 발생해 개인정보 유출 가능성이 제기된 바 있습니다. 피해 임직원 수는 공개되지 않았습니다.",
    "vector": block("인사시스템 위탁 운영사 LG CNS 지원 서비스(G-CSS)에 외부 불법 접근 — LG CNS VDI 침해사고의 고객사 확산", u, "2026-12-28"),
    "cause": block("위탁 인사시스템(LG CNS G-CSS) 외부 불법 접근 — 구체적인 경로·취약점은 미공개", u, "2026-12-28"),
    "impact": block("투썸플레이스 및 복수 고객사 임직원: 주민등록번호, 급·상여 지급내역, 이름, 생년월일, 가족생년월일, 국적, 성별, 주소, 휴대전화번호, 이메일주소, 사번, 직급, 근로경력, 근태기록. 피해 인원 미확인", u, "2026-12-28"),
    "remediation": block("LG CNS에 경위·피해 범위 소명 및 차단 조치 요구, KISA·개인정보보호위원회 신고, 불법 접근 차단·긴급 보안 점검 진행", u, "2026-12-28"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-27",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-28 15:52, 김기찬)가 투썸플레이스 12-27 공지사항을 인용해 보도했습니다. 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "유출 항목·조치·공지일은 보도에 인용된 투썸플레이스 공지를 근거로 삼았습니다. 발생 시점·피해 인원은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("disclosed", "공지사항 게시·관계기관 신고·보도", "2026-12-27",
              "12-27 공지사항에 LG CNS G-CSS 외부 불법 접근에 따른 임직원 개인정보 유출 안내, KISA·개인정보보호위원회 신고, 12-28 보도", u),
    ],
    "sources": [
        press_src("보안뉴스 — LG CNS 해킹, 고객사로 번졌다... 투썸플레이스 임직원 개인정보 유출", u, "2026-12-28"),
    ],
    "aliases": ["투썸플레이스", "A Twosome Place", "투썸", "LG CNS G-CSS"],
})

# 6) BGF리테일 CU — 점포 관리 앱 'CU스쿨' 서버 외부 침입, 점주·근무자 4만 8,469명 유출
u = "https://www.boannews.com/news/articleView.html?idxno=148285"
NEW.append({
    "incident_id": "bgf-cu-cuschool-2026",
    "org": "BGF리테일(CU 편의점) — CU스쿨",
    "org_en": "BGF Retail Co., Ltd. (CU CUSchool)",
    "region": "domestic",
    "country": "KR",
    "industry": "유통·편의점",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. BGF리테일 발표를 인용한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "점포 관리 앱 'CU스쿨' 서버 외부 침입 — 점주·근무자·교육관리자 4만 8,469명 개인정보 유출",
    "summary": "편의점 CU를 운영하는 BGF리테일의 점포 관리 앱 'CU스쿨' 서버에 외부 침입이 발생해 점주와 근무자 4만 8,000여 명의 개인정보가 유출됐습니다. BGF리테일에 따르면 CU스쿨 서버 침입으로 점주 3만 3,122명, 점포 근무자 1만 5,317명, 교육 관리자 30명 등 총 4만 8,469명의 개인정보가 유출됐습니다. 유출된 정보는 이름, 휴대전화번호, 회원번호, 점포명, 점포 주소 등이며 일부 근무자는 근무 시작·종료일과 급여액 등도 노출됐습니다. 대부분 마스킹(비식별화)된 데이터지만 1,690건은 마스킹 처리되지 않은 정보가 유출됐습니다. CU스쿨 운영사는 2026년 12월 22일께 유출 사실을 인지하고 외부 접속을 차단하고 관계기관에 신고했습니다. 앞서 이달 초에는 BGF리테일 고객센터에서도 개인정보 유출 사고가 발생해 5,000여 건의 전·현직 임직원 정보 및 고객 정보 유출이 확인됐습니다. BGF리테일은 보수적인 기준으로 관계기관 신고와 안내를 마쳤다며 전사 보안 정책과 체계 전반을 검토·보완하겠다고 밝혔습니다.",
    "vector": block("점포 관리 앱 CU스쿨 서버에 외부 침입(2026-12-22께 인지) — 침입 경로는 미공개", u, "2026-12-28"),
    "cause": block("CU스쿨 서버 외부 침입 — 구체적인 침입 경로·취약점은 미공개", u, "2026-12-28"),
    "impact": block("점주 33,122명·점포 근무자 15,317명·교육관리자 30명 등 총 48,469명. 이름, 휴대전화번호, 회원번호, 점포명, 점포 주소, 일부 근무자 근무 시작·종료일·급여액. 대부분 마스킹, 1,690건은 비마스킹 유출", u, "2026-12-28"),
    "remediation": block("외부 접속 차단, 관계기관 신고, 전사 보안 정책·체계 검토·보완", u, "2026-12-28"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-22",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-28",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-28 17:03, 김기찬)가 BGF리테일 발표를 인용해 보도했습니다. BGF리테일 공식 공지는 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "유출 인원·항목·인지 시점·조치는 보도에 인용된 BGF리테일 발표를 근거로 삼았습니다. 침입 경로·발생 시점은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("discovered", "유출 인지·외부 접속 차단·관계기관 신고", "2026-12-22",
              "2026-12-22께 CU스쿨 운영사가 유출 사실 인지, 외부 접속 차단, 관계기관 신고", u),
        stage("disclosed", "보도", "2026-12-28",
              "BGF리테일 발표·보안뉴스 보도", u),
    ],
    "sources": [
        press_src("보안뉴스 — CU 점주·근무자 4만8000명 개인정보 유출", u, "2026-12-28"),
    ],
    "aliases": ["CU스쿨", "BGF리테일", "CU 편의점", "CU CUSchool", "BGF리테일 CU스쿨"],
})

# 7) Blackboard — SSO 설정 문제로 LMS 서비스 중단·고객 환경 침해
u = "https://www.bleepingcomputer.com/news/security/blackboard-confirms-security-breach-behind-global-lms-outage/"
NEW.append({
    "incident_id": "blackboard-2026",
    "org": "블랙보드(Blackboard)",
    "org_en": "Blackboard",
    "region": "overseas",
    "country": "US",
    "industry": "교육·LMS",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Blackboard CEO 성명과 공지를 인용한 BleepingComputer 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "SSO 설정 문제로 LMS 일부 고객 환경 침해 — 12-26 서비스 중단, 계정 정보 교체",
    "summary": "대학·학교용 학습관리시스템(LMS) 사업자 블랙보드(Blackboard)가 일부 고객 환경에 영향을 준 보안 침해 이후 LMS 서비스를 오프라인으로 전환했다고 확인했습니다. Blackboard는 이번 무단 접근이 SSO(싱글사인온) 설정 문제에서 비롯됐다고 밝혔습니다. 회사는 공격자의 이동을 제한하고 보안을 강화하며 사고를 조사하기 위해 2026년 12월 26일 오전 2시 30분(미 동부시간) LMS 서비스를 중단했습니다. Blackboard는 제한된 수의 고객 LMS 환경에 대해 무단 접근이 있었으며 해당 기관에 직접 통지했고, 침해된 자격증명을 교체했다고 밝혔습니다. 영향을 받은 기관 수와 유출된 데이터 유형은 공개되지 않았습니다. Blackboard는 로그인 과정 보안과 의심 활동 모니터링, 시스템 접근 통제를 강화했고, 12월 27일 오후 6시 30분(미 동부시간)부터 서비스 복구를 시작해 이후 24~36시간 안에 전체 가용성을 회복할 것으로 예상했습니다. 일부 고객은 인증 설정을 변경해야 할 수 있으며, Blackboard는 피싱 주의와 다중 인증(MFA) 적용, SAML 응답·어설션 서명을 권고했습니다. 공격 주체는 아직 확인되지 않았고 랜섬웨어 조직의 주장도 없습니다.",
    "vector": block("SSO 설정 문제로 제한된 수의 고객 LMS 환경 무단 접근 — 2026-12-26 02:30 EST LMS 서비스 중단", u, "2026-12-28"),
    "cause": block("SSO(싱글사인온) 설정 문제 — 구체적인 설정 내용은 미공개", u, "2026-12-28"),
    "impact": block("제한된 수의 고객 LMS 환경. 영향 기관 수·유출 데이터 유형 미공개. 침해된 자격증명 교체", u, "2026-12-28"),
    "remediation": block("LMS 서비스 중단·공격자 접근 제한, 침해 자격증명 교체, 영향 기관 통지, 로그인 보안·모니터링·접근 통제 강화, 12-27 18:30 ET부터 단계적 복구, MFA·SAML 서명 권고", u, "2026-12-28"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-28",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "복구 확인",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-28 16:37, Bill Toulas)가 Blackboard CEO 성명·공지를 직접 인용해 보도했습니다. 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "서비스 중단·복구 시각, 원인·조치는 보도에 인용된 Blackboard 성명·공지를 근거로 삼았습니다. 영향 기관 수·데이터 유형·공격자는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("contained", "LMS 서비스 중단·조사 착수", "2026-12-26",
              "2026-12-26 02:30 EST LMS 서비스 중단, 제한된 고객 LMS 환경 무단 접근 조사·차단", u, "2026-12-26 02:30 EST"),
        stage("restoring", "서비스 복구 시작", "2026-12-27",
              "2026-12-27 18:30 ET부터 서비스 복구 시작, 24~36시간 내 전체 가용성 예상", u, "2026-12-27 18:30 ET"),
        stage("disclosed", "확인·성명·보도", "2026-12-28",
              "CEO 성명·공지, BleepingComputer 보도", u),
    ],
    "sources": [
        press_src("BleepingComputer — Blackboard confirms security breach behind global LMS outage", u, "2026-12-28"),
    ],
    "aliases": ["블랙보드", "Blackboard", "Blackboard Learn", "LMS 침해"],
})

# 8) Springer Nature — 크리스마스 이브 사이버 공격 탐지, 시스템·플랫폼 선제 중단
u = "https://www.bleepingcomputer.com/news/security/academic-publishing-giant-springer-nature-hit-by-cyberattack/"
NEW.append({
    "incident_id": "springer-nature-2026",
    "org": "슈프링어 네이처(Springer Nature)",
    "org_en": "Springer Nature",
    "region": "overseas",
    "country": "DE",
    "industry": "출판·학술",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Springer Nature LinkedIn 성명·웹사이트 공지·투자자 공시를 인용한 BleepingComputer 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "크리스마스 이브 사이버 공격 탐지 — Nature 등 다수 플랫폼 선제 중단, 고객·연구 기록 영향 없어",
    "summary": "학술 출판사 슈프링어 네이처(Springer Nature)가 2026년 12월 24일 사이버 공격 정황을 탐지하고 여러 시스템과 디지털 플랫폼을 선제적으로 중단한 뒤 조사하고 있습니다. Springer Nature는 Nature와 학술 서적·데이터베이스·오픈액세스 논문을 출간하는 출판사로, 데이터 보호를 위해 즉시 여러 시스템과 플랫폼을 선제적으로 중단했다고 밝혔습니다. 회사는 공격자가 고객 데이터에 접근하지 않았으며 연구 기록도 영향받지 않았다는 증거는 없다고 설명했습니다. 중단된 플랫폼에는 Nature, Springer Nature Link, BioMed Central, SNAPP(Springer Nature Article Processing Platform) 등이 포함되며, 사용자는 접속 시 503 Service Unavailable 오류를 보고 있습니다. 외부 전문가와 함께 조사를 진행 중이며 다음 주부터 단계적으로 접근을 복구할 예정이지만 전체 복구 시점은 공개하지 않았습니다. 공격자가 시스템에 접근했는지, 데이터가 유출됐는지는 밝히지 않았고 공격 주체나 랜섬웨어·협박 조직의 주장도 공개 시점까지 없었습니다.",
    "vector": block("2026-12-24 사이버 공격 정황 탐지 — 다수 시스템·플랫폼 선제 중단", u, "2026-12-28"),
    "cause": block("사이버 공격 — 침해 경로·취약점은 공개되지 않음", u, "2026-12-28"),
    "impact": block("Nature, Springer Nature Link, BioMed Central, SNAPP 등 플랫폼 중단·503 오류. 고객 데이터 접근·연구 기록 영향 증거 없음(회사 밝힘). 시스템 접근·데이터 유출 여부 미공개", u, "2026-12-28"),
    "remediation": block("다수 시스템·플랫폼 선제 중단, 외부 전문가와 조사, 다음 주부터 단계적 복구 예정", u, "2026-12-28"),
    "occurred_date": "2026-12-24",
    "occurred_precision": "day",
    "discovered_date": "2026-12-24",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-28",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-28 07:23, Sergiu Gatlan)가 Springer Nature LinkedIn 성명·웹사이트 공지·투자자 공시를 인용해 보도했습니다. 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "탐지일·중단 플랫폼·조치는 보도에 인용된 Springer Nature 성명·공지를 근거로 삼았습니다. 침해 경로·데이터 유출 여부는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "사이버 공격 탐지·시스템 선제 중단", "2026-12-24",
              "2026-12-24 사이버 공격 정황 탐지, 여러 시스템·플랫폼 선제 중단, 외부 전문가 조사 착수", u),
        stage("disclosed", "성명·공지·보도", "2026-12-28",
              "LinkedIn 성명·웹사이트 공지·투자자 공시, BleepingComputer 보도", u),
    ],
    "sources": [
        press_src("BleepingComputer — Academic publishing giant Springer Nature hit by cyberattack", u, "2026-12-28"),
    ],
    "aliases": ["슈프링어 네이처", "Springer Nature", "Nature", "네이처"],
})


def apply_updates(by_id):
    """기존 항목의 후속 확인 사실 보강(건수 변동 없음)."""
    # 일본 디지털청 마이나포털 — 12-28 BleepingComputer 보도로 중단 서비스·복구 목표 보강
    j = by_id.get("jp-digital-agency-2026")
    if j:
        uj = "https://www.bleepingcomputer.com/news/security/japan-suspends-some-online-services-after-my-number-portal-breach/"
        if not any(s.get("url") == uj for s in j.get("sources") or []):
            j["sources"].append(press_src(
                "BleepingComputer — Japan suspends some online services after My Number Portal breach", uj, "2026-12-28"))
        extra = (" 이 사고로 여권 온라인 신청, 연금 절차, 운전면허 서비스, 법인 등기, 세무 신청 등 여러 정부 서비스가 "
                 "중단됐으며 디지털청은 다음 달 중 복구를 목표로 한다고 밝혔습니다. 디지털청은 아직 2차 피해 증거를 "
                 "확인하지 못했다고 설명했습니다.")
        if "여권 온라인 신청" not in j.get("summary", ""):
            j["summary"] = (j.get("summary") or "").rstrip() + extra
        j["incident_status_checked_on"] = TODAY

    # LG CNS — 투썸플레이스 등 고객사 임직원 정보 유출로 확산 확인
    lg = by_id.get("lg-cns-vdi-2026")
    if lg:
        ul = "https://www.boannews.com/news/articleView.html?idxno=148284"
        if not any(s.get("url") == ul for s in lg.get("sources") or []):
            lg["sources"].append(press_src(
                "보안뉴스 — LG CNS 해킹, 고객사로 번졌다... 투썸플레이스 임직원 개인정보 유출", ul, "2026-12-28"))
        extra = (" 2026년 12월 27일에는 LG CNS가 위탁 운영하던 인사시스템 지원 서비스(G-CSS)가 외부 불법 접근을 받아 "
                 "투썸플레이스 등 복수 고객사 임직원의 주민등록번호·급여 내역 등 개인정보가 유출됐다고 투썸플레이스가 "
                 "공지했습니다. 투썸플레이스는 LG CNS에 경위·피해 범위 소명과 차단 조치를 요구하고 KISA·개인정보보호위원회에 신고했습니다.")
        if "투썸플레이스" not in lg.get("summary", ""):
            lg["summary"] = (lg.get("summary") or "").rstrip() + extra
        if not any(st.get("key") == "customer-spread" for st in lg.get("stages") or []):
            lg["stages"].append(stage("customer-spread", "고객사 임직원 정보 유출 확인(투썸플레이스)", "2026-12-27",
                                      "투썸플레이스가 LG CNS G-CSS 외부 불법 접근으로 임직원·복수 고객사 임직원 개인정보 유출 안내, KISA·개인정보보호위원회 신고", ul))
        lg["incident_status_checked_on"] = TODAY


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
