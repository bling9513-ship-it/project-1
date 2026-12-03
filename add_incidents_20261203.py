#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-03 보안사고 아카이브 확충.

오늘 incident_crawler.py 가 새로 잡은 보도 중 incidents_data.json 에 없던 사건을
원문(데일리시큐·보안뉴스·BleepingComputer)을 직접 열람해 확인한 사실만 넣는다.
굿닥은 유출 규모가 5만3,552명 → 9만3,332명으로 정정된 원문(보안뉴스 2026-12-02)을 확인해 갱신한다.
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "incidents_data.json")

NC = "https://www.dailysecu.com/news/articleView.html?idxno=209915"
TORDER = "https://www.dailysecu.com/news/articleView.html?idxno=209916"
TORDER_BN = "https://www.boannews.com/news/articleView.html?idxno=147722"
SERVEONE = "https://www.dailysecu.com/news/articleView.html?idxno=209913"
OPSNOW = "https://www.dailysecu.com/news/articleView.html?idxno=209911"
UFOUN = "https://www.dailysecu.com/news/articleView.html?idxno=209905"
MANGO = "https://www.dailysecu.com/news/articleView.html?idxno=209914"
OSAIC = "https://www.bleepingcomputer.com/news/security/osaic-wealth-data-breach-impacts-personal-info-of-33-million-people/"
FOXCONN = "https://www.bleepingcomputer.com/news/security/foxconn-confirms-security-breach-after-hackers-demand-15-million/"
GOODOC_BN = "https://www.boannews.com/news/articleView.html?idxno=147703"


def block(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


NEW = [
    {
        "incident_id": "nc-dinos-2026",
        "org": "엔씨다이노스(NC 다이노스)",
        "org_en": "NC Dinos (NCSoft)",
        "region": "domestic",
        "country": "KR",
        "industry": "스포츠 구단(프로야구)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 구단 홈페이지 공지 내용을 인용한 데일리시큐 보도(2026-12-03)로 확인한 건입니다.",
        "vector_type": "credential",
        "headline": "구단 홈페이지 접속 키 유출로 회원 개인정보 유출 — CI·DI 포함",
        "summary": "프로야구 NC 다이노스 구단 홈페이지가 해킹당해 회원 개인정보가 유출됐습니다. 엔씨다이노스는 2026년 12월 2일 공식 홈페이지를 통해 11월 29일 개인정보 유출 사고가 발생했고 12월 1일 유출 사실을 확인했다고 밝혔습니다. 외부 공격자는 구단 홈페이지 서비스의 유출된 접속 키를 이용해 시스템에 비인가 접근한 것으로 파악됐으며, 접속 키가 외부로 유출된 경위와 구체적 침해 과정은 조사 중입니다. 유출 항목은 아이디·이름·비밀번호(일방향 암호화 값)·성별·생년월일·휴대전화번호·이메일·주소·연계정보(CI)·중복가입확인정보(DI)이며, 만 14세 미만 아동 회원의 법정대리인 CI·DI도 포함됐습니다. 회원별로 실제 유출 항목은 다르고, 전체 유출 인원과 미성년자·법정대리인 피해 규모는 공개하지 않았습니다.",
        "vector": block("유출된 홈페이지 접속 키를 이용한 비인가 시스템 접근 (키 유출 경로는 조사 중)", NC, "2026-12-03"),
        "cause": block("접속 키가 외부로 유출된 경위와 키에 부여된 개인정보 접근 권한 범위는 조사 중", NC, "2026-12-03"),
        "impact": block("아이디·이름·일방향 암호화 비밀번호·성별·생년월일·휴대전화번호·이메일·주소·CI·DI(항목별 상이), 만 14세 미만 아동 법정대리인 CI·DI — 전체 인원 미공개", NC, "2026-12-03"),
        "remediation": block("유출 접속 키·불법 접근 IP 차단, 보완 조치, 개인정보보호위원회·KISA 신고 및 추가 피해 조사, 비밀번호 변경 권고", NC, "2026-12-03"),
        "occurred_date": "2026-11-29",
        "occurred_precision": "day",
        "discovered_date": "2026-12-01",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-02",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": NC,
        "incident_status_checked_on": "2026-12-03",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "구단 홈페이지 공지 내용을 인용한 보도로 확인했으나 구단 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-03 07:21, 07:23 업데이트)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": NC,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "개인정보 유출 사고 발생", "date": "2026-11-29", "date_label": "2026-11-29",
             "detail": "유출된 접속 키로 홈페이지 시스템 비인가 접근, 회원 개인정보 유출", "source_url": NC},
            {"key": "discovered", "label": "유출 사실 확인", "date": "2026-12-01", "date_label": "2026-12-01",
             "detail": "유출 사실 확인 후 접속 키·불법 접근 IP 차단, 관계기관 신고", "source_url": NC},
            {"key": "disclosed", "label": "홈페이지 공지", "date": "2026-12-02", "date_label": "2026-12-02",
             "detail": "공식 홈페이지에 사고 경위·유출 항목·2차 피해 주의 안내 게시", "source_url": NC},
        ],
        "sources": [
            {"label": "데일리시큐 — 프로야구 NC 다이노스 홈페이지 해킹…접속 키 유출로 회원 개인정보 대거 노출", "url": NC, "date": "2026-12-03", "kind": "언론"},
        ],
        "aliases": ["NC 다이노스", "엔씨다이노스", "NC Dinos"],
    },
    {
        "incident_id": "torder-2026",
        "org": "㈜티오더(t'order)",
        "org_en": "t'order Co., Ltd.",
        "region": "domestic",
        "country": "KR",
        "industry": "푸드테크(테이블오더)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 개인정보 유출 사고 공지를 인용한 데일리시큐·보안뉴스 보도(2026-12-03)로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "테이블오더 시스템 불법 접근 — 가맹점 계정·계좌번호와 고객 방문 기록 유출",
        "summary": "테이블오더 서비스 기업 티오더가 외부 해킹 공격을 받아 가맹점주와 매장 이용 고객의 개인정보 및 계약정보가 유출됐습니다. 티오더는 2026년 12월 2일 개인정보 유출 사고 공지를 통해 11월 29일 신원 미상의 외부 공격자가 일부 시스템에 불법 접근해 정보를 조회·반출한 사실을 확인했고, 사고 당일 인지해 침입 경로를 차단했다고 밝혔습니다. 가맹 매장에서는 매장명·대표자명·사업자등록번호·매장 계정 아이디와 비밀번호·계약 상태·계약 기간·약정 개월 수·계약금액·월 납부금액이, 일부 매장은 이메일·매장 주소·계좌번호·매니저 이름과 연락처·휴대전화번호가 유출됐습니다. 매장 태블릿에서 이벤트 참여나 호출 서비스 이용 시 입력한 휴대전화번호·매장명·테이블 번호·이용 일시도 유출돼 특정 고객의 방문 장소와 이용 시간을 확인할 수 있는 정보가 외부로 반출됐습니다. 주민등록번호 등 고유식별정보 유출은 확인되지 않았고, 전체 피해 가맹점·고객 수와 비밀번호 암호화 여부는 공개하지 않았습니다.",
        "vector": block("외부 공격자의 일부 시스템 불법 접근·정보 조회·반출 (침투 경로 미공개)", TORDER, "2026-12-03"),
        "cause": block("최초 침투 경로와 침해 시스템의 개인정보 접근 권한, 비밀번호 보호 방식은 조사 중", TORDER, "2026-12-03"),
        "impact": block("가맹점 매장명·대표자명·사업자등록번호·계정 아이디/비밀번호·계약정보·계약금액, 일부 매장 이메일·주소·계좌번호·매니저 연락처·휴대전화번호, 고객 휴대전화번호·매장명·테이블 번호·이용 일시 — 전체 규모 미공개", TORDER, "2026-12-03"),
        "remediation": block("침입 경로 차단, 관리자 계정 비밀번호·인증정보 교체, 침해 시스템 운영 종료, 비정상 접근 탐지·차단 강화, KISA·개인정보보호위원회 신고 및 조사 협조", TORDER, "2026-12-03"),
        "occurred_date": "2026-11-29",
        "occurred_precision": "day",
        "discovered_date": "2026-11-29",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-02",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": TORDER,
        "incident_status_checked_on": "2026-12-03",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 개인정보 유출 사고 공지를 인용한 보도로 확인했으나 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-03 07:33)와 보안뉴스 보도(2026-12-03)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": TORDER,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "시스템 불법 접근", "date": "2026-11-29", "date_label": "2026-11-29",
             "detail": "외부 공격자가 일부 시스템에 불법 접근해 정보 조회·반출, 당일 인지 후 차단", "source_url": TORDER},
            {"key": "disclosed", "label": "개인정보 유출 사고 공지", "date": "2026-12-02", "date_label": "2026-12-02",
             "detail": "유출 항목·조치 내역 안내, 가맹점 계정 비밀번호 변경 권고", "source_url": TORDER},
        ],
        "sources": [
            {"label": "데일리시큐 — 티오더 해킹, 가맹점 비밀번호·계좌번호 털리고 고객 방문 기록까지 유출", "url": TORDER, "date": "2026-12-03", "kind": "언론"},
            {"label": "보안뉴스 — 테이블오더 1위 티오더 해킹... 점주 계정·고객 번호 유출", "url": TORDER_BN, "date": "2026-12-03", "kind": "언론"},
        ],
        "aliases": ["티오더", "t'order", "torder"],
    },
    {
        "incident_id": "serveone-2026",
        "org": "서브원(SERVEONE)",
        "org_en": "Serveone Co., Ltd.",
        "region": "domestic",
        "country": "KR",
        "industry": "기업 소모성자재(MRO) 유통",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 홈페이지 개인정보 유출 사고 안내문을 인용한 데일리시큐 단독 보도(2026-12-03)로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "경영지원 시스템 비인가 접근 — 임직원·고객사·협력사 개인정보와 통합인증 정보 유출",
        "summary": "기업 소모성자재(MRO) 구매·유통 전문기업 서브원이 외부 해킹 공격을 받아 자사 직원은 물론 일부 고객사와 협력사 임직원의 개인정보까지 유출됐습니다. 서브원이 2026년 11월 14일 공식 홈페이지에 게시한 개인정보 유출 사고 안내문에 따르면 외부 공격자는 11월 10일경 회사 경영지원 시스템에 비인가 접근했고, 회사는 11월 12일 개인정보 유출 사실을 인지했습니다. 유출된 정보는 성명·아이디·이메일·생년월일·사무실 주소와 전화번호·암호화된 통합인증(SSO) 계정 정보·사번·소속·직급·휴대전화번호 등이며 정보주체별로 항목에 차이가 있습니다. 여러 업무시스템에 하나의 계정으로 접속하는 통합인증 관련 정보까지 유출됐으나 실제 계정 탈취에 악용됐는지는 확인되지 않았습니다. 주민등록번호·신용카드정보·결제정보·여권번호는 유출되지 않았다고 회사는 밝혔습니다. 전체 피해 인원과 피해 고객사·협력사 수, 구체적 침투 경로는 공개되지 않았습니다.",
        "vector": block("경영지원 시스템에 대한 외부 공격자 비인가 접근 (침투 경로 미공개)", SERVEONE, "2026-12-03"),
        "cause": block("구체적 침투 경로와 유출된 통합인증 정보의 유형은 공개되지 않음", SERVEONE, "2026-12-03"),
        "impact": block("성명·아이디·이메일·생년월일·사무실 주소·전화번호·암호화 SSO 계정 정보·사번·소속·직급·휴대전화번호(항목별 상이), 임직원 및 일부 고객사·협력사 임직원 — 전체 인원 미공개", SERVEONE, "2026-12-03"),
        "remediation": block("공격 IP 차단, 탈취된 접근 권한 취소, 침해 시스템 서비스 중단, 서버 접근 통제·권한 관리 강화, 위협 탐지 도구 설치, 관계기관 신고", SERVEONE, "2026-12-03"),
        "occurred_date": "2026-11-10",
        "occurred_precision": "day",
        "discovered_date": "2026-11-12",
        "discovered_precision": "day",
        "disclosed_date": "2026-11-14",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": SERVEONE,
        "incident_status_checked_on": "2026-12-03",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 홈페이지 안내문을 인용한 단독 보도로 확인했으나 안내문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 단독 보도(2026-12-03 06:54)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": SERVEONE,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "경영지원 시스템 비인가 접근", "date": "2026-11-10", "date_label": "2026-11-10경",
             "detail": "외부 공격자가 경영지원 시스템에 비인가 접근", "source_url": SERVEONE},
            {"key": "discovered", "label": "유출 사실 인지", "date": "2026-11-12", "date_label": "2026-11-12",
             "detail": "개인정보 유출 사실 인지 후 공격 IP 차단·접근 권한 취소", "source_url": SERVEONE},
            {"key": "disclosed", "label": "홈페이지 안내문 게시", "date": "2026-11-14", "date_label": "2026-11-14",
             "detail": "홈페이지에 개인정보 유출 사고 안내문 게시", "source_url": SERVEONE},
        ],
        "sources": [
            {"label": "데일리시큐 — [단독] 기업 MRO 전문기업 서브원 해킹…임직원은 물론 고객사·협력사 개인정보까지 유출", "url": SERVEONE, "date": "2026-12-03", "kind": "언론"},
        ],
        "aliases": ["서브원", "SERVEONE"],
    },
    {
        "incident_id": "opsnow-2026",
        "org": "옵스나우(OpsNow)",
        "org_en": "OpsNow Co., Ltd.",
        "region": "domestic",
        "country": "KR",
        "industry": "클라우드 관리서비스(MSP)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 홈페이지 개인정보 유출 안내·사과문을 인용한 데일리시큐 보도(2026-12-02)로 확인한 건입니다.",
        "vector_type": "credential",
        "headline": "관리자 권한 가장한 시스템 접근 — 고객 개인정보와 AWS·Azure·GCP 연동 정보 유출",
        "summary": "클라우드 관리 전문기업 옵스나우가 외부 해킹 공격을 받아 고객 개인정보와 클라우드 연동에 필요한 정보가 유출됐습니다. 옵스나우는 공식 홈페이지에 게시한 개인정보 유출 안내 및 사과문에서 2026년 11월 25일 외부 공격자가 관리자 권한을 가장해 자사 시스템에 접근했고, 이 과정에서 일부 고객 개인정보와 클라우드 연동 관련 정보가 유출됐다고 밝혔습니다. 회사는 사고 당일 이상 정황을 인지하고 조사해 유출 사실을 확인했습니다. 유출된 개인정보는 이름·이메일 주소·회사명 3개 항목이며, 이와 별도로 옵스나우에 등록된 AWS·애저·GCP 클라우드 연동에 필요한 일부 정보도 유출됐습니다. 다만 클라우드 연동 정보의 구체적 종류는 공개되지 않아 API 키나 접근 토큰 등 실제 인증정보가 포함됐는지는 확인되지 않았습니다. 전체 피해 고객·기업 수와 암호화 여부, 공격자의 접근 기간, 고객사 클라우드 환경 추가 침해 여부도 공개되지 않았습니다.",
        "vector": block("관리자 권한을 가장한 시스템 접근 (권한 획득 경로는 조사 중)", OPSNOW, "2026-12-02"),
        "cause": block("관리자 권한을 어떻게 가장했는지, 유출된 클라우드 연동 정보의 종류와 접근 권한은 미공개", OPSNOW, "2026-12-02"),
        "impact": block("고객 이름·이메일 주소·회사명, AWS·애저·GCP 클라우드 연동에 필요한 일부 정보(구체 종류 미공개) — 전체 규모 미공개", OPSNOW, "2026-12-02"),
        "remediation": block("공격 IP 차단, 침해된 관리자 계정·권한 정리, 2026-11-26 KISA 신고, 피해 구제 전담 창구·지원 절차 마련", OPSNOW, "2026-12-02"),
        "occurred_date": "2026-11-25",
        "occurred_precision": "day",
        "discovered_date": "2026-11-25",
        "discovered_precision": "day",
        "disclosed_date": None,
        "disclosed_precision": "unknown",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": OPSNOW,
        "incident_status_checked_on": "2026-12-03",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 홈페이지 안내·사과문을 인용한 보도로 확인했으나 공지 원문과 게시일은 확인하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-02 16:57)를 열람했습니다. 회사 공지 게시일은 보도에 나오지 않아 공개일을 비웠습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": OPSNOW,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "관리자 권한 가장한 접근", "date": "2026-11-25", "date_label": "2026-11-25",
             "detail": "외부 공격자가 관리자 권한을 가장해 시스템 접근, 당일 인지 후 조사", "source_url": OPSNOW},
            {"key": "reported", "label": "KISA 신고", "date": "2026-11-26", "date_label": "2026-11-26",
             "detail": "사고 다음 날 한국인터넷진흥원에 신고, 공격 IP 차단·권한 정리", "source_url": OPSNOW},
        ],
        "sources": [
            {"label": "데일리시큐 — 클라우드 관리기업 옵스나우 해킹…고객정보와 AWS·Azure·GCP 연동 정보 유출", "url": OPSNOW, "date": "2026-12-02", "kind": "언론"},
        ],
        "aliases": ["옵스나우", "OpsNow"],
    },
    {
        "incident_id": "minbyoungchul-ufone-2026",
        "org": "민병철유폰",
        "org_en": "Min Byoung Chul U-Phone",
        "region": "domestic",
        "country": "KR",
        "industry": "어학·교육 서비스",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 홈페이지 개인정보 유출 사고 안내를 인용한 데일리시큐 보도(2026-12-02)로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "수강 회원·무료수업 신청자 개인정보와 결제·환불 내역 유출",
        "summary": "전화·화상 영어교육 서비스 민병철유폰이 외부 해킹 공격으로 수강 회원과 무료수업 신청자의 개인정보가 유출된 사실을 확인했습니다. 민병철유폰이 2026년 11월 30일 홈페이지에 게시한 개인정보 유출 사고 안내에 따르면 11월 20일 새벽 외부의 비정상적인 접근으로 수강 회원 정보가 유출됐고, 회사는 사고 8일 만인 11월 28일 유출 사실을 확인했습니다. 무료체험 신청자 정보 유출은 하루 앞선 11월 27일 확인했습니다. 수강 회원 정보는 이름·유폰 아이디·회원번호·소속 회사명·수강 상품명·수업 기간·휴원 기간·결제 금액·환불 금액·쿠폰 번호·쿠폰명·마일리지 사용액 등이며, 2020년 10월부터 2023년 1월까지 비회원으로 무료수업을 신청한 이용자의 이름·레벨·점수·강사 코멘트·수업 일시·녹음 파일 이름도 유출됐습니다. 실제 수업 녹음 파일까지 유출됐는지는 확인되지 않았습니다. 전체 피해 인원과 구체적 침투 경로, 악용된 취약점, 공격자의 접근 범위는 공개되지 않았습니다.",
        "vector": block("외부의 비정상적인 시스템 접근 (침투 경로 미공개)", UFOUN, "2026-12-02"),
        "cause": block("구체적 침투 경로와 악용된 보안 취약점은 공개되지 않음", UFOUN, "2026-12-02"),
        "impact": block("수강 회원 이름·아이디·회원번호·소속 회사명·수강 상품명·수업·휴원 기간·결제·환불 금액·쿠폰·마일리지, 2020-10~2023-01 비회원 무료수업 신청자 이름·레벨·점수·강사 코멘트·수업 일시·녹음 파일명 — 전체 인원 미공개", UFOUN, "2026-12-02"),
        "remediation": block("비정상 접근 차단, 유출 범위·원인 파악 및 조치, 관계기관 신고, 정보주체 이메일·문자 개별 통지, 11-30~12-30 홈페이지 게시", UFOUN, "2026-12-02"),
        "occurred_date": "2026-11-20",
        "occurred_precision": "day",
        "discovered_date": "2026-11-27",
        "discovered_precision": "day",
        "disclosed_date": "2026-11-30",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": UFOUN,
        "incident_status_checked_on": "2026-12-03",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 홈페이지 사고 안내를 인용한 보도로 확인했으나 안내문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-02 14:09)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": UFOUN,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "외부 비정상 접근", "date": "2026-11-20", "date_label": "2026-11-20 새벽",
             "detail": "외부의 비정상적인 접근으로 수강 회원 정보 유출", "source_url": UFOUN},
            {"key": "discovered", "label": "유출 사실 확인", "date": "2026-11-27", "date_label": "2026-11-27~28",
             "detail": "11-27 무료체험 신청자, 11-28 수강 회원 정보 유출 확인", "source_url": UFOUN},
            {"key": "disclosed", "label": "홈페이지 안내·개별 통지", "date": "2026-11-30", "date_label": "2026-11-30",
             "detail": "홈페이지 사고 안내 게시(12-30까지), 이메일·문자 개별 통지", "source_url": UFOUN},
        ],
        "sources": [
            {"label": "데일리시큐 — 민병철유폰 해킹…수강 회원 개인정보·결제 내역·강사 평가정보까지 유출", "url": UFOUN, "date": "2026-12-02", "kind": "언론"},
        ],
        "aliases": ["민병철유폰", "민병철 유폰", "U-Phone"],
    },
    {
        "incident_id": "mangopay-2026",
        "org": "엠피솔루션스(망고페이)",
        "org_en": "MPSolutions (MangoPay)",
        "region": "domestic",
        "country": "KR",
        "industry": "간편결제·결제대행",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 운영사 공지를 인용한 데일리시큐 보도(2026-12-03)로 확인한 건입니다.",
        "vector_type": "web",
        "headline": "두 차례 침해 — 서버 무단 접속에 이어 비밀번호 찾기 결함으로 관리자 계정 탈취",
        "summary": "결제 서비스 망고페이 운영사 엠피솔루션스가 두 차례 해킹 공격으로 개인정보 유출 사고를 겪고 관리자 기능을 별도 시스템으로 분리했습니다. 망고페이는 2026년 11월 16일부터 17일까지 외부 공격자의 서버 무단 접속으로 가맹점 3곳의 결제 고객 개인정보가 유출됐고, 11월 27일에는 공격자가 비밀번호 찾기 기능의 결함을 악용해 관리자 계정을 탈취하고 가맹점 결제·청구 정보와 회원·대표자 정보 일부를 열람한 사실을 확인했습니다. 엠피솔루션스는 12월 1일 공식 공지를 통해 침해 경로 차단과 서버 보안 결함 수정 등 1차 보안 강화 조치를 완료했다고 밝혔습니다. 회사는 카드번호 전체와 유효기간·비밀번호, 주민등록번호, 계좌번호는 유출되지 않았다고 설명했으나 전체 개인정보 유출 규모는 공개하지 않았습니다.",
        "vector": block("서버 무단 접속(1차), 비밀번호 찾기 기능 결함을 악용한 관리자 계정 탈취(2차)", MANGO, "2026-12-03"),
        "cause": block("비밀번호 찾기 과정의 인증 결함, 서버 보안 결함 — 구체적 원인은 조사 중", MANGO, "2026-12-03"),
        "impact": block("1차 가맹점 3곳 결제 고객 개인정보, 2차 가맹점 결제·청구 정보와 회원·대표자 정보 일부 열람 — 전체 규모 미공개, 카드·주민·계좌번호 미유출", MANGO, "2026-12-03"),
        "remediation": block("침해 경로 차단·서버 보안 결함 수정, 관리자 기능 별도 시스템 분리, 로그인 시도 제한·계정 잠금 강화, 비밀번호 찾기 본인확인 보완, 개인정보 표시 최소화, 실시간 비정상 접속·계정 변동 감시, 가맹점 관리 시스템 전면 개편 착수", MANGO, "2026-12-03"),
        "occurred_date": "2026-11-16",
        "occurred_precision": "day",
        "discovered_date": "2026-11-27",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-01",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": MANGO,
        "incident_status_checked_on": "2026-12-03",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "운영사 공지를 인용한 보도로 확인했으나 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-03 07:08)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": MANGO,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "1차 서버 무단 접속", "date": "2026-11-16", "date_label": "2026-11-16~17",
             "detail": "외부 공격자 서버 무단 접속, 가맹점 3곳 결제 고객 개인정보 유출", "source_url": MANGO},
            {"key": "occurred", "label": "2차 관리자 계정 탈취", "date": "2026-11-27", "date_label": "2026-11-27",
             "detail": "비밀번호 찾기 기능 결함 악용해 관리자 계정 탈취, 결제·청구 정보 열람", "source_url": MANGO},
            {"key": "disclosed", "label": "1차 보안 강화 완료 공지", "date": "2026-12-01", "date_label": "2026-12-01",
             "detail": "침해 경로 차단·서버 결함 수정 완료, 관리자 기능 분리, 서비스 정상화 안내", "source_url": MANGO},
        ],
        "sources": [
            {"label": "데일리시큐 — 망고페이, 잇단 해킹에 관리자 시스템 분리…가맹점 관리 시스템 전면 개편", "url": MANGO, "date": "2026-12-03", "kind": "언론"},
        ],
        "aliases": ["망고페이", "MangoPay", "엠피솔루션스"],
    },
    {
        "incident_id": "osaic-wealth-2026",
        "org": "Osaic Wealth, Inc.",
        "org_en": "Osaic Wealth, Inc.",
        "region": "overseas",
        "country": "US",
        "industry": "금융(증권·투자자문)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 텍사스 법무장관 데이터 유출 포털 신고 건수와 회사 통지서를 인용한 BleepingComputer 보도(2026-12-02)로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "시스템 무단 접근으로 333만6,120명 개인정보 노출 — 주민번호·계좌번호 포함",
        "summary": "미국 증권·투자자문사 Osaic Wealth가 시스템 무단 접근으로 고객 민감 정보가 노출됐다고 통지했습니다. 회사는 2026년 11월 1일부터 9일 사이 무단 접근이 있었고 외부 전문가의 도움으로 11월 11일 이를 확인했으며, 나흘 뒤 노출 가능성이 있는 정보 항목을 확정했다고 밝혔습니다. 노출 가능 항목은 성명·미국 사회보장번호(SSN)·계좌번호·전화번호·이메일 주소 등이고, 텍사스 법무장관 포털에는 신용·체크카드 번호 등 금융 정보도 포함된 것으로 기재됐습니다. 텍사스 법무장관 데이터 유출 포털 기준 피해자는 333만6,120명입니다. 회사는 2026년 10월 기준 4백만 고객과 1만 명의 금융 전문가를 상대하며 8,100억 달러 이상의 자산을 운용합니다. 침해 경로와 위협 행위자 관련 여부는 공개되지 않았습니다.",
        "vector": block("시스템에 대한 무단 접근 (2026-11-01~09) — 침해 경로 미공개", OSAIC, "2026-12-02"),
        "cause": block("침해가 어떻게 발생했는지, 위협 행위자를 확인·접촉했는지는 공개되지 않음", OSAIC, "2026-12-02"),
        "impact": block("333만6,120명(텍사스 법무장관 포털) — 성명·SSN·계좌번호·전화번호·이메일 등 노출 가능, 카드번호 등 금융정보 포함", OSAIC, "2026-12-02"),
        "remediation": block("관련 시스템 교정으로 추가 무단 접근 차단, 12개월 무료 신용 모니터링(3개 신용평가사)과 Cyberscout 사기 지원 제공(90일 내 등록)", OSAIC, "2026-12-02"),
        "occurred_date": "2026-11-01",
        "occurred_precision": "day",
        "discovered_date": "2026-11-11",
        "discovered_precision": "day",
        "disclosed_date": None,
        "disclosed_precision": "unknown",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": OSAIC,
        "incident_status_checked_on": "2026-12-03",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 고객 통지서와 텍사스 법무장관 포털을 인용한 보도로 확인했으나 두 원문을 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "BleepingComputer 보도(2026-12-02 17:32)를 열람했습니다. 통지 발송일은 보도에 나오지 않아 공개일을 비웠습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": OSAIC,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "시스템 무단 접근", "date": "2026-11-01", "date_label": "2026-11-01~09",
             "detail": "외부 제3자가 Osaic 시스템에 무단 접근", "source_url": OSAIC},
            {"key": "discovered", "label": "무단 접근 확인", "date": "2026-11-11", "date_label": "2026-11-11",
             "detail": "외부 전문가 도움으로 무단 접근 확인, 4일 뒤 노출 정보 항목 확정", "source_url": OSAIC},
        ],
        "sources": [
            {"label": "BleepingComputer — Osaic Wealth data breach impacts personal info of 3.3 million people", "url": OSAIC, "date": "2026-12-02", "kind": "언론"},
        ],
        "aliases": ["Osaic Wealth", "Osaic"],
    },
    {
        "incident_id": "foxconn-whitearmor-2026",
        "org": "폭스콘(혼하이정밀공업)",
        "org_en": "Foxconn (Hon Hai Precision Industry)",
        "region": "overseas",
        "country": "TW",
        "industry": "전자제품 위탁생산(EMS)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 성명과 다크웹 유출 사이트 게시 내용을 인용한 BleepingComputer 보도(2026-12-02)로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "서버 침해 확인 — 위협 행위자 WhiteArmor 55GB 유출 주장·1,500만 달러 요구",
        "summary": "세계 최대 전자제품 위탁생산 기업 폭스콘(혼하이정밀공업)이 서버 침해를 확인했습니다. WhiteArmor로 알려진 위협 행위자는 2026년 11월 29일 다크웹 유출 사이트에 폭스콘에서 55GB, 3만120개 파일을 탈취했다고 주장하며 비트코인 1,500만 달러를 요구하고 12월 19일 자료 공개를 예고했습니다. 주장된 자료에는 중국 주민번호·전화번호·자택 주소가 담긴 채용·임직원 기록과 공급사 정보, 공장 출입 기록, 입찰 자료가 포함됩니다. 폭스콘은 BleepingComputer에 서버가 침해됐음을 확인하고 사이버보안팀이 시스템을 확보하고 관련 취약점을 패치했다고 밝혔습니다. 호스트 시스템 악성 암호화는 발견되지 않았고 IT 서비스와 회사 운영은 정상이며 재무·사업에 중대한 영향은 없다고 설명했습니다. 다만 유출됐다고 주장된 자료의 종류와 규모는 확인하지 않았습니다.",
        "vector": block("서버 침해 (침입 경로 미공개), 암호화는 미탐지", FOXCONN, "2026-12-02"),
        "cause": block("침해 경로와 위협 행위자 접촉 여부는 공개되지 않음 — 관련 취약점은 패치 완료", FOXCONN, "2026-12-02"),
        "impact": block("WhiteArmor 주장 55GB·3만120개 파일(채용·임직원 기록의 중국 주민번호·전화번호·주소, 공급사 정보, 공장 출입 기록, 입찰 자료) — 회사는 자료 종류·규모를 확인하지 않음", FOXCONN, "2026-12-02"),
        "remediation": block("표준 사고 대응 절차에 따라 침해 서버 확보·관련 취약점 패치, 점검·보호 조치 강화", FOXCONN, "2026-12-02"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-11-29",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": FOXCONN,
        "incident_status_checked_on": "2026-12-03",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 성명과 다크웹 게시 내용을 인용한 보도로 확인했으나 회사 성명 원문과 유출 사이트는 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "BleepingComputer 보도(2026-12-02 14:28)를 열람했습니다. 몸값 요구액은 처분·합의금이 아니므로 처분 집계에 넣지 않았습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": FOXCONN,
        "penalties": [],
        "stages": [
            {"key": "disclosed", "label": "다크웹 유출 주장·몸값 요구", "date": "2026-11-29", "date_label": "2026-11-29",
             "detail": "WhiteArmor가 55GB·3만120개 파일 탈취 주장, 1,500만 달러 요구·12-19 공개 예고", "source_url": FOXCONN},
            {"key": "confirmed", "label": "회사 침해 확인·조치", "date": "2026-12-02", "date_label": "2026-12-02",
             "detail": "서버 침해 확인, 침해 서버 확보·취약점 패치, 운영 정상", "source_url": FOXCONN},
        ],
        "sources": [
            {"label": "BleepingComputer — Foxconn confirms security breach after hackers demand $15 million", "url": FOXCONN, "date": "2026-12-02", "kind": "언론"},
        ],
        "aliases": ["폭스콘", "Foxconn", "혼하이", "Hon Hai", "WhiteArmor"],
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

    # 굿닥: 보안뉴스(2026-12-02)가 회사 공지를 인용해 총 9만3,332명으로 보도 → 원문 확인 후 갱신
    for inc in incidents:
        if inc["incident_id"] == "goodoc-2026":
            inc["impact"] = block(
                "이용자 9만3,332명 — 성명·휴대전화번호·주소·성별·생년월일·병원 예약(접수) 내역·법정대리인 이름·휴대전화번호",
                GOODOC_BN, "2026-12-02")
            inc["cause"] = block(
                "예약관리 서비스 시스템의 API 인증 취약점을 악용한 비인가 접근 — 비정상 접근 경로 차단, 웹 방화벽 설정 등 보안 조치 완료",
                GOODOC_BN, "2026-12-02")
            inc["disclosed_date"] = "2026-11-30"
            inc["disclosed_precision"] = "day"
            inc["incident_status"] = "대응 중"
            inc["incident_status_checked_on"] = "2026-12-03"
            srcs = inc.get("sources") or []
            if not any(s.get("url") == GOODOC_BN for s in srcs):
                srcs.append({"label": "보안뉴스 — 병원 예약관리 플랫폼 ‘굿닥’ 9만3332명 개인정보 유출",
                             "url": GOODOC_BN, "date": "2026-12-02", "kind": "언론"})
            inc["sources"] = srcs
            stages = inc.get("stages") or []
            if not any(s.get("date") == "2026-11-30" for s in stages):
                stages.append({"key": "disclosed", "label": "공지사항 게시·유출 규모 정정", "date": "2026-11-30",
                               "date_label": "2026-11-30",
                               "detail": "공지사항에 유출 규모 9만3,332명과 유출 항목 게시", "source_url": GOODOC_BN})
            inc["stages"] = stages

    # 집계·설명 갱신
    breach = sum(1 for i in incidents if i["incident_category"] == "breach")
    reg = sum(1 for i in incidents if i["incident_category"] == "regulatory")
    dom = sum(1 for i in incidents if i["region"] == "domestic")
    ovs = sum(1 for i in incidents if i["region"] == "overseas")
    total = len(incidents)
    data["meta"]["description"] = (
        "기관·기업 공지와 공시, 교차 확인한 보도로 확인된 국내외 침해사고 %d건과 규제·이전 위반 사례 %d건"
        "(합계 %d건, 국내 %d건·해외 %d건), 그리고 일일 공시 수집 결과를 함께 보는 아카이브."
        % (breach, reg, total, dom, ovs))
    data["meta"]["curated_checked_on"] = "2026-12-03"
    data["meta"]["curated_note"] = (
        "수록 %d건은 2026-12-03까지 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문·기업 공지)과 교차 확인한 "
        "언론 보도를 직접 열람해 확인했습니다. 원문에서 확인되지 않은 날짜·금액은 비워 두고 '미확인'으로 표시하며, "
        "공식 확인 전인 보도 단계 사건은 근거 수준 '언론 보도 · 공식 확인 전'으로 구분합니다. 규제·이전 위반 사례 %d건은 "
        "유출·침해 없이 법령상 의무 위반으로 처분된 건으로, 침해사고 집계와 나누어 표시합니다. 2026년에 조사가 시작돼 "
        "아직 처분 전인 사건은 규제 상태 '조사' 또는 '미확인'으로 두고 처분 금액을 비웠습니다." % (total, reg))

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("추가 %d건 · 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (added, total, breach, reg, dom, ovs))


if __name__ == "__main__":
    main()
