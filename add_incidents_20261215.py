#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-15 보안사고 아카이브 확충.

incident_crawler.py 가 2026-12-15 08:16 실행에서 새로 잡은 공시·보도 중 incidents_data.json 에
없던 사건을 원문(기업·기관 공지 인용 보도, 교차 보도)을 직접 열람해 확인한 사실만 넣는다.

새로 수록한 10건
- 한미약품: 12-10 03시경 외부 공격자의 비정상 시스템 호출로 개인정보 포함 문서 유출 —
  주민등록번호·계좌번호·건강·의료정보까지 유출 가능 항목에 포함, 규모 미공개(12-15 보도)
- 법무부 K-ETA: 12-13 15:50 보안 취약점 악용 공격 — 외국인 약 1만 2천명 신청 정보 유출 추정,
  비자포털·하이코리아도 동일 유형 공격 확인(12-14 법무부 발표)
- 힐리언스 선마을: 12-11 ERP 비인가 접근 탐지 — 임직원·협력사 정보 보관 서버 감염, KISA 신고(12-14 공지)
- 라라스윗: 12-10 고객 문의 답변 메일의 고객정보 파일 링크를 다른 고객 1명에게 오발송 —
  이름·휴대전화·배송지·주문내역, 일부 배송메시지에 공동현관 비밀번호(12-11 공지)
- 본아이에프(본죽·본도시락): 12-12 23시경 랜섬웨어 공격 확인 — 서버 전면 차단, 주문·결제 장애(12-14 보도)
- 엠로클라우드: 12-08 운영 포털에 외부 악의적 회원가입 접근 — 공급사 정보·SMS 조회내역 유출 정황,
  12-10~14 서비스 전면 중단, KISA 신고(12-09 공지 후 철회, 12-14 보도)
- 딜로이트(Deloitte US): 09-21 급여 기록 무단 접근 — 이름·SSN·생년월일·계좌·법인카드·보상정보(12-11 통지서)
- 숭실대: NHN클라우드 침해 여파 — 학생·교직원 개인정보 3만 1,718건(12-14 보도)
- 티딜(인크로스): NHN클라우드 침해 여파 — 고객 식별코드·포인트 적립·사용 내역 유출(12-14 보도)
- 이더스캔(Etherscan): NemesIIS(CVE-2026-142748)·IIS2Bleed(CVE-2026-145705) 악용 일부 서버 침해(12-14 발표)

기존 항목 보강
- douzone-apo-2026: 12-14 보안뉴스 현황 — 대성건설·한국나가세·대우에스티 3곳 유출 의심 추가, 현황표 47개 기관
- nhn-cloud-2026: 12-14 현황 — 숭실대 3만 1,718건·티딜 유출 확인, 기아샵 90만·NHN페이코 약 600만 집계

규칙대로 제외한 것
- 아키라(Akira) 랜섬웨어 300여 대 서버·도메인 압수, 300만 유로 몰수 — 수사·단속 결과로 침해사고가 아님
- Mailbird 설치파일 악성코드 배포, Popup Maker 플러그인 피드 오염 — 공급망 악성코드 캠페인 분석
- 아르텍스(ARTEX) AI 탐지·NemesIIS 악용 확산, 중국 연계 Sliver 피싱 — 취약점·캠페인 분석
- MS 365 브랜드 스푸핑 결함, 모바일 앱 금융사기 기획 — 취약점·수법 분석
- '개인정보 유출 사고 10건 중 7건 이름 포함', '해킹당한 내 개인정보는 얼마짜리인가' — 집계·기획 기사
- LG CNS VM 정보 유출 의심 — 기존 lg 계열사 항목의 조사 단계로 이미 수록
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "incidents_data.json")

DS_HANMI = "https://www.dailysecu.com/news/articleView.html?idxno=210239"
DS_MOJ = "https://www.dailysecu.com/news/articleView.html?idxno=210238"
DS_HEALIENCE = "https://www.dailysecu.com/news/articleView.html?idxno=210240"
DS_LARA = "https://www.dailysecu.com/news/articleView.html?idxno=210217"
DS_BORNIIF = "https://www.dailysecu.com/news/articleView.html?idxno=210233"
BN_EMRO = "https://www.boannews.com/news/articleView.html?idxno=147994"
BC_DELOITTE = "https://www.bleepingcomputer.com/news/security/deloitte-discloses-data-breach-affecting-employee-payroll-info/"
DC_DELOITTE = "https://www.documentcloud.org/documents/28985429-deloitte-december-2026-breach-notification-letter/"
BN_NHN_STATUS = "https://www.boannews.com/news/articleView.html?idxno=147991"
THN_ETHERSCAN = "https://thehackernews.com/2026/12/etherscan-says-attackers-exploited.html"
BN_DOUZONE_STATUS = "https://www.boannews.com/news/articleView.html?idxno=147979"

TODAY = "2026-12-15"


def blk(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


def src(label, url, date, kind):
    return {"label": label, "url": url, "date": date, "kind": kind}


def stage(key, label, date, detail, url, date_label=None):
    return {"key": key, "label": label, "date": date, "date_label": date_label or date,
            "detail": detail, "source_url": url}


HANMI = {
    "incident_id": "hanmi-pharm-2026",
    "org": "한미약품 주식회사",
    "org_en": "Hanmi Pharmaceutical Co., Ltd.",
    "region": "domestic",
    "country": "KR",
    "industry": "제약",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 한미약품이 고객에게 게시·발송한 개인정보 유출 안내 내용을 인용한 데일리시큐 보도(2026-12-15 08:01)로 확인했습니다.",
    "vector_type": "system",
    "headline": "외부 공격자의 비정상 시스템 호출로 고객 개인정보 문서 유출 — 주민등록번호·계좌번호·건강·의료정보까지 유출 가능 항목",
    "summary": "한미약품은 2026년 12월 10일 오전 3시경 외부 공격자가 비정상적인 시스템 호출로 무단 접근해 개인정보가 포함된 문서가 외부로 유출된 사실을 확인했습니다. 유출 가능 항목으로 이름, 휴대전화번호, 이메일 주소, 생년월일, 성별, 주소, 계좌번호, 주민등록번호, 면허번호, 보유주식 수, 건강 및 의료정보, 소속, 직위가 공개됐습니다. 회사는 유출된 자료의 규모와 형태 때문에 개인별 유출 항목을 정확히 특정하기 어렵다며, 공개된 항목은 현재까지 확인된 전체 항목이고 개인별로는 이 가운데 일부일 수 있다고 설명했습니다. 전체 피해 인원과 유출 데이터 규모, 공격에 악용된 구체적 취약점은 공개하지 않았습니다. 회사는 사고 인지 직후 공격 IP와 비인가자의 불법 로그인을 차단하고 관계기관에 신고했으며, 시스템 보안 점검과 모니터링을 강화하고 정확한 사고 경위와 유출 범위, 추가 피해 여부를 조사하고 있습니다. 고객에게 출처가 불분명한 메일·문자의 링크와 첨부파일을 열지 말고 한미약품을 사칭한 피싱·스미싱에 주의하라고 당부했고, 개인별 유출 항목 확인이 끝나는 대로 해당 고객에게 개별 안내할 예정이라고 밝혔습니다.",
    "vector": blk("외부 공격자의 비정상적인 시스템 호출로 개인정보 포함 문서 탈취(2026-12-10 03시경) — 침투 경로·취약점 미공개", DS_HANMI, "2026-12-15"),
    "cause": blk("비정상 시스템 호출을 통한 외부 접근. 어떤 보안 허점이 쓰였는지, 주민등록번호·건강정보가 어떤 형태로 저장·관리됐는지는 공개되지 않음", DS_HANMI, "2026-12-15"),
    "impact": blk("피해 인원·규모 미공개. 유출 가능 항목 — 이름·휴대전화번호·이메일 주소·생년월일·성별·주소·계좌번호·주민등록번호·면허번호·보유주식 수·건강 및 의료정보·소속·직위(개인별로 일부만 해당 가능)", DS_HANMI, "2026-12-15"),
    "remediation": blk("공격 IP·비인가자 불법 로그인 차단, 관계기관 신고, 시스템 보안 점검·모니터링 강화, 사고 경위·유출 범위 조사, 개인별 유출 항목 확인 후 개별 안내 예정, 피싱·스미싱 주의 당부", DS_HANMI, "2026-12-15"),
    "occurred_date": "2026-12-10",
    "occurred_precision": "day",
    "discovered_date": "2026-12-10",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-15",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": DS_HANMI,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "한미약품이 공개한 유출 가능 개인정보 항목과 사고 시각을 인용한 데일리시큐 보도(2026-12-15 08:01)를 직접 열람했습니다. 회사 공지 원문 자체는 열람하지 못했습니다.",
    "source_note": "보도가 인용한 회사 안내 내용만 근거로 삼았습니다. 피해 인원·유출 규모·악용 취약점은 회사가 공개하지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": DS_HANMI,
    "penalties": [],
    "stages": [
        stage("occurred", "비정상 시스템 호출로 개인정보 문서 유출", "2026-12-10",
              "오전 3시경 외부 공격자가 비정상적인 시스템 호출로 무단 접근, 개인정보 포함 문서가 외부로 유출", DS_HANMI),
        stage("notified", "공격 IP·불법 로그인 차단·관계기관 신고·고객 안내", "2026-12-15",
              "유출 가능 항목 공개와 함께 피싱·스미싱 주의, 개인별 유출 항목 확인 후 개별 안내 예고, 분쟁조정·손해배상 청구 절차 안내", DS_HANMI),
    ],
    "sources": [
        src("데일리시큐 — 한미약품 해킹으로 개인정보 유출…주민등록번호·계좌번호·건강 및 의료정보 포함", DS_HANMI, "2026-12-15", "언론"),
    ],
    "aliases": ["한미약품", "Hanmi Pharmaceutical", "한미약품 해킹"],
}

MOJ = {
    "incident_id": "moj-keta-2026",
    "org": "법무부(전자여행허가 K-ETA·비자포털·하이코리아)",
    "org_en": "Ministry of Justice of the Republic of Korea (K-ETA)",
    "region": "domestic",
    "country": "KR",
    "industry": "정부·공공(출입국·외국인정책)",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 법무부가 2026-12-14 공식 홈페이지를 통해 밝힌 내용을 인용한 데일리시큐 보도(2026-12-15 07:57)로 확인했습니다.",
    "vector_type": "web",
    "headline": "전자여행허가(K-ETA) 홈페이지 취약점 악용 공격 — 외국인 약 1만 2천명 신청 정보 유출 추정",
    "summary": "법무부는 2026년 12월 13일 오후 3시 50분경 전자여행허가(K-ETA) 홈페이지의 보안 취약점을 악용한 공격으로 개인정보가 유출된 사실을 확인했다고 12월 14일 공식 홈페이지를 통해 밝혔습니다. 현재까지 외국인 약 1만 2천명의 전자여행허가 신청 정보가 유출된 것으로 추정되며 정확한 피해 규모와 사고 경위는 조사 중입니다. 구체적인 유출 항목과 악용된 취약점은 공개하지 않았습니다. 법무부는 12월 14일 비자포털과 하이코리아 홈페이지에서도 같은 유형의 공격을 확인했으며, 두 홈페이지의 개인정보 유출 여부는 아직 확인되지 않았습니다. 법무부는 출입국·외국인정책본부장을 중심으로 신속대응팀을 구성해 원인 분석과 시스템 안정화, 피해자 보호에 나섰고, 해당 취약점에 대한 긴급 보안 조치와 유출 대상자 개별 통지, 개인정보보호위원회 신고, 경찰 수사 의뢰를 진행할 예정입니다.",
    "vector": blk("전자여행허가 홈페이지 보안 취약점 악용(2026-12-13 15:50) — 비자포털·하이코리아도 동일 유형 공격 확인, 취약점 비공개", DS_MOJ, "2026-12-15"),
    "cause": blk("홈페이지 보안 취약점 악용. 시스템 간 공통 취약점 여부와 공격자 접근 범위는 조사 중이며 구체 취약점은 공개되지 않음", DS_MOJ, "2026-12-15"),
    "impact": blk("외국인 약 1만 2천명의 전자여행허가 신청 정보 유출 추정 — 정확한 규모·유출 항목 조사 중. 비자포털·하이코리아는 유출 여부 미확인", DS_MOJ, "2026-12-15"),
    "remediation": blk("출입국·외국인정책본부장 중심 신속대응팀 구성, 취약점 긴급 보안 조치, 시스템 안정화, 유출 대상자 개별 통지, 개인정보보호위원회 신고, 경찰 수사 의뢰 예정", DS_MOJ, "2026-12-15"),
    "occurred_date": "2026-12-13",
    "occurred_precision": "day",
    "discovered_date": "2026-12-13",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-14",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": DS_MOJ,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "법무부가 2026-12-14 공식 홈페이지를 통해 밝힌 내용을 인용한 데일리시큐 보도(2026-12-15)를 열람해 확인했습니다. 법무부 공지 원문은 직접 열람하지 못했습니다.",
    "source_note": "보도에 인용된 법무부 발표만 근거로 삼았습니다. 유출 항목·취약점·정확한 피해 규모는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": DS_MOJ,
    "penalties": [],
    "stages": [
        stage("occurred", "전자여행허가 홈페이지 취약점 악용 공격", "2026-12-13",
              "오후 3시 50분경 보안 취약점을 악용한 공격으로 개인정보 유출 확인, 외국인 약 1만 2천명 신청 정보 유출 추정", DS_MOJ),
        stage("detected", "비자포털·하이코리아 동일 유형 공격 확인", "2026-12-14",
              "두 홈페이지에서 같은 유형의 공격 확인, 개인정보 유출 여부는 미확인 — 조사 결과에 따라 피해 규모 확대 가능", DS_MOJ),
        stage("notified", "공식 홈페이지 발표·긴급 보안 조치·신고 절차", "2026-12-14",
              "신속대응팀 구성, 취약점 긴급 보안 조치, 개별 통지 예정, 개인정보보호위원회 신고·경찰 수사 의뢰 방침", DS_MOJ),
    ],
    "sources": [
        src("데일리시큐 — 법무부 출입국 관련 홈페이지 3곳 해킹 공격…외국인 약 1만2천명 개인정보 유출 추정", DS_MOJ, "2026-12-15", "언론"),
    ],
    "aliases": ["법무부", "K-ETA", "전자여행허가", "비자포털", "하이코리아", "Ministry of Justice"],
}

HEALIENCE = {
    "incident_id": "healience-2026",
    "org": "힐리언스 선마을",
    "org_en": "Healience Seonmaeul",
    "region": "domestic",
    "country": "KR",
    "industry": "웰니스 리조트·숙박",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 힐리언스가 2026-12-14 공식 홈페이지에 게시한 '개인정보 유출 가능성에 대한 안내 및 사과의 말씀'을 인용한 데일리시큐 보도(2026-12-15 08:12)로 확인했습니다.",
    "vector_type": "system",
    "headline": "ERP 시스템 비인가 접근 — 임직원·협력사 정보 보관 서버 감염, 유출 여부 조사 중",
    "summary": "강원도 홍천의 웰니스 리조트 힐리언스 선마을은 2026년 12월 11일 ERP 시스템에서 비인가 접근 정황을 탐지했고, 조사 과정에서 감염된 서버에 개인정보가 보관돼 있었던 사실을 확인했습니다. 회사는 12월 14일 공식 홈페이지에 개인정보 유출 가능성에 대한 안내와 사과문을 게시하고 침해사고 발생 사실을 공개했습니다. 조사 대상 시스템에 저장돼 있던 임직원 개인정보는 성명, 사번, 소속, 재직 상태, 입사일·퇴사일, 이메일 주소, 전화번호이며, 협력사·거래처 관계자의 성명·이메일 주소·휴대전화번호도 조사 대상 데이터베이스 서버에 보관돼 있었습니다. 회사는 이 정보가 조사 대상 시스템에 저장돼 있던 항목일 뿐 실제 유출을 의미하지는 않는다며, 공격자의 열람·외부 반출 여부와 개인별 피해 범위는 조사 중이라고 밝혔습니다. 감염된 서버를 분리하고 신규 서버를 구축해 데이터를 복구했고 한국인터넷진흥원(KISA)에 침해사고를 신고했으며, 시스템 유지보수 업체와 함께 원인과 영향 범위를 조사하고 있습니다. 최초 침투 시점과 경로, 랜섬웨어 감염 여부, 전체 피해 규모는 공개되지 않았고, 리조트 이용 고객의 예약정보 피해 여부도 이번 공지에는 언급되지 않았습니다.",
    "vector": blk("ERP 시스템 비인가 접근(2026-12-11 탐지) — 감염 서버에 임직원·협력사 정보 보관", DS_HEALIENCE, "2026-12-15"),
    "cause": blk("ERP 시스템 비인가 접근. 최초 침투 시점·경로와 랜섬웨어 감염 여부는 미공개", DS_HEALIENCE, "2026-12-15"),
    "impact": blk("임직원 성명·사번·소속·재직 상태·입사일·퇴사일·이메일·전화번호, 협력사·거래처 관계자 성명·이메일·휴대전화번호가 조사 대상 서버에 보관 — 실제 유출 여부·규모 조사 중", DS_HEALIENCE, "2026-12-15"),
    "remediation": blk("감염 서버 분리·신규 서버 구축으로 데이터 복구, KISA 침해사고 신고, 유지보수 업체와 원인·영향 범위 조사, 유출 확정 시 항목·시점·경위 별도 통지 예정, 임직원·협력사 대상 사칭 메일·문자 주의 당부", DS_HEALIENCE, "2026-12-15"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-11",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-14",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": DS_HEALIENCE,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "힐리언스가 2026-12-14 홈페이지에 게시한 안내·사과문을 인용한 데일리시큐 보도(2026-12-15)를 직접 열람했습니다. 회사 공지 원문은 열람하지 못했습니다.",
    "source_note": "보도에 인용된 회사 공지 내용만 근거로 삼았습니다. 유출 확정 전 단계로, 실제 유출 여부·규모는 회사 조사 결과가 나와야 확인됩니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": DS_HEALIENCE,
    "penalties": [],
    "stages": [
        stage("detected", "ERP 시스템 비인가 접근 정황 탐지", "2026-12-11",
              "조사 과정에서 감염된 서버에 임직원·협력사 개인정보가 보관돼 있던 사실 확인", DS_HEALIENCE),
        stage("notified", "홈페이지 안내·사과문 게시·KISA 신고", "2026-12-14",
              "침해사고 공개, 감염 서버 분리·신규 서버 구축으로 복구, KISA 신고, 유지보수 업체와 원인 조사", DS_HEALIENCE),
    ],
    "sources": [
        src("데일리시큐 — 힐리언스 선마을 ERP 시스템 해킹…임직원·협력사 개인정보 유출 가능성", DS_HEALIENCE, "2026-12-15", "언론"),
    ],
    "aliases": ["힐리언스", "힐리언스 선마을", "Healience"],
}

LARASWEET = {
    "incident_id": "larasweet-2026",
    "org": "라라스윗",
    "org_en": "Lalasweet",
    "region": "domestic",
    "country": "KR",
    "industry": "식품(D2C 온라인몰)",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 라라스윗이 2026-12-11 공식 홈페이지에 게시한 개인정보 유출 공지를 인용한 데일리시큐 보도(2026-12-14 09:34)로 확인했습니다.",
    "vector_type": "system",
    "headline": "고객 문의 답변 메일에 고객정보 파일 링크를 다른 고객 1명에게 오발송 — 공동현관 출입 비밀번호까지 노출",
    "summary": "저당 아이스크림 브랜드 라라스윗은 2026년 12월 10일 오후 5시 30분경 고객 문의에 이메일로 답변하는 과정에서 고객정보가 담긴 파일 링크를 다른 고객 1명에게 잘못 발송했고, 해당 고객의 제보로 12월 11일 오전 9시경 유출 사실을 확인했습니다. 유출 대상은 2026년 11월 10일부터 12월 10일까지 공식몰에서 구매한 주문 가운데 해당 파일에 개인정보가 포함된 상품 수령인이며, 직접 주문하지 않은 선물 수령인도 포함될 수 있습니다. 유출 항목은 수령인 이름, 휴대전화번호, 배송지 주소, 주문내역, 배송메시지이고 일부 배송메시지에는 공동현관 출입 비밀번호가 포함됐습니다. 주민등록번호, 회원 계정 로그인 비밀번호, 카드번호, 계좌번호는 포함되지 않았고 전체 피해 인원은 공개하지 않았습니다. 회사는 해당 파일 링크 접근을 차단하고 메일을 받은 고객에게 삭제를 요청했으며 한국인터넷진흥원(KISA)에 신고했습니다. 외부 해킹이 아닌 내부 개인정보 관리 미흡으로 발생한 사고로, 개인정보 파일 외부 발송 제한과 이메일 첨부파일 검수 절차 강화 등 재발 방지 조치를 진행하고 피해 고객에게 공식몰 적립금 1만 원을 지급하기로 했습니다.",
    "vector": blk("고객 문의 답변 과정의 이메일 오발송(2026-12-10 17:30) — 고객정보 파일 링크가 다른 고객 1명에게 전달", DS_LARA, "2026-12-14"),
    "cause": blk("외부 해킹이 아닌 내부 개인정보 관리 미흡 — 답변 메일에 고객정보 파일 링크를 첨부해 다른 고객에게 발송", DS_LARA, "2026-12-14"),
    "impact": blk("피해 인원 미공개. 수령인 이름·휴대전화번호·배송지 주소·주문내역·배송메시지(일부에 공동현관 출입 비밀번호 포함). 주민등록번호·계정 비밀번호·카드번호·계좌번호는 미포함", DS_LARA, "2026-12-14"),
    "remediation": blk("파일 링크 접근 차단, 메일 수신 고객에게 삭제 요청, KISA 신고, 개인정보 파일 외부 발송 제한·이메일 첨부파일 검수 절차 강화, 배송메시지에 공동현관 비밀번호를 적은 고객에게 변경 권고, 공식몰 적립금 1만 원 지급", DS_LARA, "2026-12-14"),
    "occurred_date": "2026-12-10",
    "occurred_precision": "day",
    "discovered_date": "2026-12-11",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-11",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": DS_LARA,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "라라스윗이 2026-12-11 홈페이지에 게시한 유출 공지를 인용한 데일리시큐 보도(2026-12-14)를 열람해 확인했습니다. 회사 공지 원문은 직접 열람하지 못했습니다.",
    "source_note": "보도에 인용된 회사 공지 내용만 근거로 삼았습니다. 전체 피해 인원과 공동현관 비밀번호 포함 건수, 파일 실제 열람·다운로드 여부는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": DS_LARA,
    "penalties": [],
    "stages": [
        stage("occurred", "고객정보 파일 링크 오발송", "2026-12-10",
              "오후 5시 30분경 고객 문의 답변 메일로 고객정보 파일 링크를 다른 고객 1명에게 잘못 발송", DS_LARA),
        stage("detected", "수신 고객 제보로 유출 확인", "2026-12-11",
              "오전 9시경 메일을 받은 고객의 제보로 유출 사실 확인", DS_LARA),
        stage("notified", "홈페이지 공지·KISA 신고·재발 방지 조치", "2026-12-11",
              "유출 항목·경위 공개, 파일 링크 차단·삭제 요청, KISA 신고, 발송 제한·검수 절차 강화, 적립금 1만 원 지급", DS_LARA),
    ],
    "sources": [
        src("데일리시큐 — 라라스윗 개인정보 유출…배송지 주소·공동현관 출입 비밀번호까지 노출", DS_LARA, "2026-12-14", "언론"),
    ],
    "aliases": ["라라스윗", "Lalasweet"],
}

BORNIIF = {
    "incident_id": "borniif-2026",
    "org": "본아이에프(본그룹, 본죽·본도시락)",
    "org_en": "Born International Food (Borngroup)",
    "region": "domestic",
    "country": "KR",
    "industry": "외식 프랜차이즈",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 본그룹·본아이에프의 랜섬웨어 공격 확인과 자체 주문앱 공지를 인용한 데일리시큐 보도(2026-12-14 15:07)로 확인했습니다.",
    "vector_type": "ransomware",
    "headline": "랜섬웨어 공격으로 서버 전면 차단 — 자체 주문·일부 가맹점 결제 시스템 장애",
    "summary": "본죽·본도시락 등을 운영하는 외식 프랜차이즈 기업 본아이에프(본그룹)가 2026년 12월 12일 오후 11시경 외부로부터 랜섬웨어 공격을 받은 사실을 확인하고 추가 피해 방지를 위해 관련 서버를 전면 차단했습니다. 회사는 관계기관에 신고하고 공격 경위와 피해 범위를 조사 중입니다. 본아이에프는 12월 14일 자체 주문 애플리케이션 '본오더'에 '서버 장애로 인한 주문 불가 안내' 제목의 긴급 공지를 게시했고, 자체 온라인 주문 서비스와 일부 가맹점의 주문·결제 시스템 운영에 차질이 빚어졌습니다. 개인정보 유출 여부와 피해 규모, 복구 일정은 공개되지 않았습니다.",
    "vector": blk("외부로부터의 랜섬웨어 공격(2026-12-12 23시경) — 관련 서버 전면 차단", DS_BORNIIF, "2026-12-14"),
    "cause": blk("랜섬웨어 공격. 침투 경로와 악용 취약점은 공개되지 않음", DS_BORNIIF, "2026-12-14"),
    "impact": blk("자체 온라인 주문 서비스와 일부 가맹점 주문·결제 시스템 장애. 개인정보 유출 여부·규모 미확인", DS_BORNIIF, "2026-12-14"),
    "remediation": blk("관련 서버 전면 차단, 관계기관 신고, 공격 경위·피해 범위 조사, 자체 주문앱에 주문 불가 안내 공지", DS_BORNIIF, "2026-12-14"),
    "occurred_date": "2026-12-12",
    "occurred_precision": "day",
    "discovered_date": "2026-12-12",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-14",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": DS_BORNIIF,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "회사가 확인한 랜섬웨어 공격 사실과 자체 주문앱 공지를 전한 데일리시큐 보도(2026-12-14)를 열람했습니다. 회사 공지 원문은 직접 열람하지 못했습니다.",
    "source_note": "피해 규모와 개인정보 유출 여부가 확인되지 않은 단계라 서비스 장애 사실만 기록했습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": DS_BORNIIF,
    "penalties": [],
    "stages": [
        stage("occurred", "랜섬웨어 공격 확인·서버 전면 차단", "2026-12-12",
              "오후 11시경 외부로부터 랜섬웨어 공격 확인, 추가 피해 방지 위해 관련 서버 전면 차단·관계기관 신고", DS_BORNIIF),
        stage("notified", "자체 주문앱 긴급 공지", "2026-12-14",
              "'본오더'에 서버 장애로 인한 주문 불가 안내 게시, 주문·결제 시스템 차질 지속", DS_BORNIIF),
    ],
    "sources": [
        src("데일리시큐 — '본죽·본도시락' 운영사 본아이에프, 랜섬웨어 공격 정황...주문·결제 시스템 장애", DS_BORNIIF, "2026-12-14", "언론"),
    ],
    "aliases": ["본아이에프", "본그룹", "본죽", "본도시락", "본오더"],
}

EMRO = {
    "incident_id": "emro-cloud-2026",
    "org": "엠로(엠로클라우드)",
    "org_en": "Emro (EmroCloud)",
    "region": "domestic",
    "country": "KR",
    "industry": "구매 공급망 관리 SaaS",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 엠로가 2026-12-09 엠로클라우드 도메인에 게시했다가 내린 공지문을 입수해 보도한 보안뉴스 단독 기사(2026-12-14 18:41)로 확인했습니다.",
    "vector_type": "web",
    "headline": "운영 포털에 외부 악의적 회원가입 접근 — 공급사 정보·SMS 조회내역 유출 정황, 서비스 닷새 중단",
    "summary": "공급망 관리 기업 엠로의 클라우드 기반 구매 공급망 관리 서비스 엠로클라우드가 해킹 사고로 협력사 정보가 유출된 정황이 확인됐습니다. 엠로는 2026년 12월 8일 엠로클라우드 운영 포털에 외부에서 악의적 의도로 회원가입해 접근한 이력을 확인하고 차단 조치를 했고, 12월 9일 '개인정보 유출 가능성에 대한 안내 및 사과' 제목의 공지문을 게시했다가 복구를 완료했다며 내렸습니다. 엠로클라우드는 사고 후 12월 10일 낮 12시부터 12월 14일 오전 9시까지 시스템 점검과 보안 강화를 이유로 서비스를 전면 중단했습니다. 유출 정황이 있는 항목은 공급사 정보(ID, 공급사 식별코드, 업체명, 영문명, 국가, 법인등록번호, 사업자등록번호, 대표자명)와 SMS 조회 내역(요청 ID, 발신일자, 수신일자, 공문내용, 발신번호, 국가번호, 수신번호)입니다. 엠로는 운영 포털 접근 통제와 문자 알림 서비스 보안 체계를 강화하고 회원가입을 일시 제한했으며 한국인터넷진흥원(KISA)에 신고하고 원인을 조사 중이라고 공지했습니다. 복구 공지 이후에도 접속이 원활하지 않다는 이용자 지적이 이어졌습니다.",
    "vector": blk("엠로클라우드 운영 포털에 외부 악의적 회원가입 후 접근(2026-12-08 확인) — 침투 경로는 미공개", BN_EMRO, "2026-12-14"),
    "cause": blk("운영 포털 회원가입·접근 통제 미흡으로 외부가 악의적으로 가입해 접근한 것으로 공지 — 구체 취약점은 미공개", BN_EMRO, "2026-12-14"),
    "impact": blk("공급사 정보(ID·공급사 식별코드·업체명·영문명·국가·법인등록번호·사업자등록번호·대표자명)와 SMS 조회 내역(요청 ID·발신일자·수신일자·공문내용·발신번호·국가번호·수신번호) 유출 정황 — 규모 미공개", BN_EMRO, "2026-12-14"),
    "remediation": blk("운영 포털 접근 통제 강화, 문자 알림 서비스 보안 체계 강화, 회원가입 일시 제한, KISA 신고·원인 조사, 12-10 12:00~12-14 09:00 서비스 전면 중단 후 복구 공지, 2차 피해 예방 안내", BN_EMRO, "2026-12-14"),
    "occurred_date": "2026-12-08",
    "occurred_precision": "day",
    "discovered_date": "2026-12-08",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-09",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": BN_EMRO,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "엠로가 게시했다가 내린 공지문을 입수해 전한 보안뉴스 단독 보도(2026-12-14)를 열람했습니다. 회사 공지 원문은 현재 내려가 있어 직접 확인하지 못했고, 단일 보도만 근거입니다.",
    "source_note": "유출은 '정황' 단계이고 회사가 공지를 철회해 원문을 확인할 수 없으므로 근거 수준을 공식 확인 전(언론 보도 단계)으로 두었습니다. 유출 규모는 공개되지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": BN_EMRO,
    "penalties": [],
    "stages": [
        stage("detected", "운영 포털 악의적 회원가입 접근 확인·차단", "2026-12-08",
              "외부에서 악의적 의도로 회원가입해 운영 포털에 접근한 이력 확인, 차단 조치", BN_EMRO),
        stage("notified", "유출 가능성 안내 공지 게시 후 철회", "2026-12-09",
              "'개인정보 유출 가능성에 대한 안내 및 사과' 공지 게시, 접근 통제·문자 알림 보안 강화·회원가입 일시 제한·KISA 신고 안내 후 복구 완료라며 공지 내림", BN_EMRO),
        stage("followup", "서비스 전면 중단·복구", "2026-12-10",
              "12-10 12:00부터 12-14 09:00까지 시스템 점검·보안 강화를 이유로 전면 중단, 복구 공지 후에도 접속 불안정 지적", BN_EMRO),
    ],
    "sources": [
        src("보안뉴스 — [단독] 엠로클라우드, 해킹으로 공급사 정보 유출 정황... \"닷새간 운영 중단\"", BN_EMRO, "2026-12-14", "언론"),
    ],
    "aliases": ["엠로", "엠로클라우드", "Emro", "EmroCloud"],
}

DELOITTE = {
    "incident_id": "deloitte-payroll-2026",
    "org": "딜로이트(Deloitte US, 딜로이트 글로벌 본사 계열 미국 법인)",
    "org_en": "Deloitte (United States)",
    "region": "overseas",
    "country": "US",
    "industry": "회계·컨설팅",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 딜로이트가 2026-12-11 직원에게 보낸 유출 통지서와 회사 대변인 입장을 전한 BleepingComputer 보도(2026-12-14)로 확인했습니다.",
    "vector_type": "system",
    "headline": "미국 법인 인사·급여 기록 무단 접근 — SSN·계좌·법인카드·보상정보 노출",
    "summary": "딜로이트는 2026년 9월 21일 권한 없는 제3자가 내부 인사·급여 기록에 접근한 사고를 그날 확인하고, 12월 11일 영향받은 직원에게 유출 통지서를 보냈습니다. 노출된 정보는 이름, 사회보장번호(SSN), 생년월일, 금융 계좌번호와 은행 라우팅 번호 또는 법인 신용카드 번호(유효기간·보안코드는 제외), 보상 정보입니다. 딜로이트 측은 이번 침해가 미국 법인의 내부 인사·급여 기록에만 해당하고 고객·고객 시스템에는 영향이 없었다고 밝혔으며, 사고 인지 즉시 무단 접근 차단과 외부 보안 전문가 지원 조사, 수사기관·규제기관 신고, 보안 장치 강화 조치를 진행했습니다. 현재까지 데이터가 온라인에 유포되거나 오용된 증거는 발견되지 않았고, 공격 그룹을 특정하지 못했으며 랜섬웨어·협박 조직이 공격을 주장하지도 않았습니다. 영향받은 직원 수와 공격자의 접근 경로는 공개되지 않았습니다.",
    "vector": blk("권한 없는 제3자의 내부 인사·급여 기록 접근(2026-09-21) — 접근 경로 미공개", BC_DELOITTE, "2026-12-14"),
    "cause": blk("무단 접근 경로·취약점 미공개. 회사는 외부 보안 전문가와 조사 중이라고 밝힘", BC_DELOITTE, "2026-12-14"),
    "impact": blk("미국 법인 직원의 인사·급여 기록 — 이름·SSN·생년월일·금융 계좌·은행 라우팅 번호 또는 법인카드 번호(유효기간·보안코드 제외)·보상 정보. 영향 직원 수 미공개", BC_DELOITTE, "2026-12-14"),
    "remediation": blk("무단 접근 즉시 차단·사고 격리, 외부 보안 전문가 지원 조사, 수사기관·규제기관 신고, 보안 장치 강화, 2026-12-11 직원 통지서 발송", BC_DELOITTE, "2026-12-14"),
    "occurred_date": "2026-09-21",
    "occurred_precision": "day",
    "discovered_date": "2026-09-21",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-11",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": BC_DELOITTE,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "딜로이트가 직원에게 보낸 통지서(2026-12-11)와 회사 대변인 입장을 인용한 BleepingComputer 보도(2026-12-14)를 열람했습니다. 통지서 원문은 DocumentCloud 링크로만 확인했고 본문을 직접 열람하지는 못했습니다.",
    "source_note": "회사 입장이 보도를 통해 전해진 단계로 근거 수준을 공식 확인 전(언론 보도 단계)으로 두었습니다. 영향 직원 수와 침투 경로는 공개되지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": BC_DELOITTE,
    "penalties": [],
    "stages": [
        stage("occurred", "내부 인사·급여 기록 무단 접근", "2026-09-21",
              "권한 없는 제3자가 내부 인사·급여 기록에 접근, 회사가 같은 날 사고 확인", BC_DELOITTE),
        stage("detected", "무단 접근 차단·조사·당국 신고", "2026-09-21",
              "즉시 무단 접근 차단, 외부 보안 전문가 지원 조사, 수사기관 통보·규제기관 신고", BC_DELOITTE),
        stage("notified", "영향 직원 유출 통지서 발송", "2026-12-11",
              "노출 항목과 조치 안내, 데이터 유포·오용 증거 없음 설명", BC_DELOITTE),
    ],
    "sources": [
        src("BleepingComputer — Deloitte discloses data breach affecting employee payroll info", BC_DELOITTE, "2026-12-14", "언론"),
        src("DocumentCloud — Deloitte December 2026 breach notification letter (2026-12-11 발송 통지서)", DC_DELOITTE, "2026-12-11", "공식"),
    ],
    "aliases": ["딜로이트", "Deloitte"],
}

SOONGSIL = {
    "incident_id": "soongsil-nhncloud-2026",
    "org": "숭실대학교",
    "org_en": "Soongsil University",
    "region": "domestic",
    "country": "KR",
    "industry": "대학·교육",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. NHN클라우드 침해사고 연계 피해 현황을 최신화해 보도한 보안뉴스(2026-12-14 16:40)로 확인했습니다.",
    "vector_type": "system",
    "headline": "NHN클라우드 침해 여파로 학생·교직원 개인정보 3만 1,718건 유출",
    "summary": "숭실대학교는 2021년 교내 정보 시스템을 NHN클라우드로 이전했고, 2026년 12월 7일 NHN클라우드 광주 데이터센터에서 엔비디아 GPU 취약점을 악용한 침해사고가 발생하면서 학생·교직원 개인정보 3만 1,718건이 유출됐습니다. 유출 정보는 이름, 학번, 생년월일, 휴대전화번호 등입니다. NHN클라우드 침해는 고객사인 기아샵(약 90만 명), NHN페이코(개인 회원 약 570만 명·가맹점 회원 약 36만 명), 디지털 광고 기업 인크로스의 티딜 등으로 피해가 이어졌고, 보안뉴스는 NHN클라우드 해킹 현황 목록을 계속 최신화하고 있습니다.",
    "vector": blk("NHN클라우드 광주 데이터센터 GPU 취약점 악용 침해(2026-12-07) — 2021년 이전한 교내 정보 시스템 경유", BN_NHN_STATUS, "2026-12-14"),
    "cause": blk("위탁 클라우드(NHN클라우드) 측 침해. 자체 시스템 취약점이 아닌 공급망 경유 피해", BN_NHN_STATUS, "2026-12-14"),
    "impact": blk("학생·교직원 개인정보 3만 1,718건 — 이름·학번·생년월일·휴대전화번호", BN_NHN_STATUS, "2026-12-14"),
    "remediation": blk("보도된 범위에서는 학교 차원 조치가 확인되지 않음 — NHN클라우드 침해사고 대응의 영향 범위로 관리 중", BN_NHN_STATUS, "2026-12-14"),
    "occurred_date": "2026-12-07",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-14",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": BN_NHN_STATUS,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "NHN클라우드 침해사고 연계 피해 현황을 최신화한 보안뉴스 보도(2026-12-14)를 열람해 확인했습니다. 학교 또는 NHN클라우드의 공식 공지는 직접 열람하지 못했습니다.",
    "source_note": "침해 본체는 nhn-cloud-2026 항목에 수록돼 있어, 이 항목은 위탁 고객사 피해로 따로 기록합니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": BN_NHN_STATUS,
    "penalties": [],
    "stages": [
        stage("occurred", "NHN클라우드 침해로 교내 정보 시스템 영향", "2026-12-07",
              "NHN클라우드 광주 데이터센터 GPU 취약점 악용 침해 — 2021년 이전한 교내 정보 시스템 경유", BN_NHN_STATUS),
        stage("notified", "유출 규모·항목 보도", "2026-12-14",
              "학생·교직원 개인정보 3만 1,718건 유출 확인, 유출 항목은 이름·학번·생년월일·휴대전화번호", BN_NHN_STATUS),
    ],
    "sources": [
        src("보안뉴스 — [NHN클라우드 해킹] 기아샵·티딜·NHN페이코 '해킹 도미노'... 12월14일 현황", BN_NHN_STATUS, "2026-12-14", "언론"),
    ],
    "aliases": ["숭실대", "숭실대학교", "Soongsil University"],
}

TDEAL = {
    "incident_id": "tdeal-incross-2026",
    "org": "티딜(인크로스 운영)",
    "org_en": "Tdeal (Incross)",
    "region": "domestic",
    "country": "KR",
    "industry": "디지털 광고·커머스 추천 서비스",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. NHN클라우드 침해사고 연계 피해 현황을 최신화해 보도한 보안뉴스(2026-12-14 16:40)로 확인했습니다.",
    "vector_type": "system",
    "headline": "NHN클라우드 침해 여파로 티딜 가입자 정보 유출 — 고객 식별코드·포인트 내역",
    "summary": "가입자의 소비 성향 등을 분석해 문자로 할인 상품을 추천하는 서비스 티딜에서 2026년 12월 10일 개인정보가 유출됐습니다. 디지털 광고 기업 인크로스가 NHN클라우드를 사용하면서 12월 7일 NHN클라우드 광주 데이터센터 침해사고의 영향을 받은 것입니다. 유출 정보는 고객 식별 코드, 포인트 적립·사용 내역이며 피해 규모는 파악 중입니다.",
    "vector": blk("NHN클라우드 침해(2026-12-07) — 서비스 운영사 인크로스가 NHN클라우드 사용", BN_NHN_STATUS, "2026-12-14"),
    "cause": blk("위탁 클라우드(NHN클라우드) 측 침해로 인한 공급망 경유 피해", BN_NHN_STATUS, "2026-12-14"),
    "impact": blk("고객 식별 코드·포인트 적립·사용 내역 — 피해 규모 파악 중", BN_NHN_STATUS, "2026-12-14"),
    "remediation": blk("보도된 범위에서는 운영사 조치가 확인되지 않음 — NHN클라우드 침해사고 대응의 영향 범위로 관리 중", BN_NHN_STATUS, "2026-12-14"),
    "occurred_date": "2026-12-07",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-10",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": BN_NHN_STATUS,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "NHN클라우드 침해사고 연계 피해 현황을 최신화한 보안뉴스 보도(2026-12-14)를 열람해 확인했습니다. 인크로스·티딜의 공식 공지는 직접 열람하지 못했습니다.",
    "source_note": "침해 본체는 nhn-cloud-2026 항목에 수록돼 있어, 이 항목은 위탁 고객사 피해로 따로 기록합니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": BN_NHN_STATUS,
    "penalties": [],
    "stages": [
        stage("occurred", "NHN클라우드 침해로 티딜 영향", "2026-12-07",
              "인크로스가 운영하는 티딜이 NHN클라우드를 사용 — 광주 데이터센터 침해 영향", BN_NHN_STATUS),
        stage("notified", "유출 사실·항목 보도", "2026-12-10",
              "고객 식별 코드·포인트 적립·사용 내역 유출, 피해 규모 파악 중", BN_NHN_STATUS),
    ],
    "sources": [
        src("보안뉴스 — [NHN클라우드 해킹] 기아샵·티딜·NHN페이코 '해킹 도미노'... 12월14일 현황", BN_NHN_STATUS, "2026-12-14", "언론"),
    ],
    "aliases": ["티딜", "Tdeal", "인크로스", "Incross"],
}

ETHERSCAN = {
    "incident_id": "etherscan-2026",
    "org": "이더스캔(Etherscan)",
    "org_en": "Etherscan",
    "region": "overseas",
    "country": "US",
    "industry": "블록체인 탐색기·데이터 서비스",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 이더스캔이 2026-12-14 발표한 성명을 인용한 The Hacker News 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "NemesIIS·IIS2Bleed 취약점 악용으로 일부 서버 침해 — 침해 범위·데이터 접근 여부 조사 중",
    "summary": "이더리움 블록체인 탐색기 이더스캔은 2026년 12월 14일, 최근 공개된 마이크로소프트 ASP.NET·IIS 취약점인 NemesIIS(CVE-2026-142748)와 IIS2Bleed(CVE-2026-145705)와 관련해 자사 인프라를 점검한 결과 일부 서버에서 취약점이 악용된 정황을 확인했다고 밝혔습니다. 이더스캔은 필요한 보안 패치 적용, 보안 키·자격증명 교체, 인프라 강화 등의 조치를 진행했습니다. 침해 범위와 잠재적 영향, 공격자 신원, 내부 데이터 접근 여부는 아직 조사 중입니다. 이더스캔은 이용자에게 피싱에 주의하고 개인키·시드 문구·지갑 복구 문구를 절대 공유하지 말라고 당부했습니다. NemesIIS는 CVSS 9.8의 ASP.NET 원격 코드 실행 취약점으로 공개 직후 광범위하게 악용되고 있으며, 보안업체 Huntress는 2026년 12월 11일 기준 약 3,051개 조직의 최소 3,374대 서버가 영향을 받은 것으로 집계했습니다.",
    "vector": blk("NemesIIS(CVE-2026-142748)·IIS2Bleed(CVE-2026-145705) 취약점 악용 — 일부 서버 침해 확인(2026-12-14 발표)", THN_ETHERSCAN, "2026-12-14"),
    "cause": blk("마이크로소프트 ASP.NET·IIS 취약점 악용. 침해 시작 시점과 경로는 미공개", THN_ETHERSCAN, "2026-12-14"),
    "impact": blk("일부 서버 침해 — 침해 범위·영향, 내부 데이터 접근 여부 조사 중. 이용자 데이터 유출 여부 미확인", THN_ETHERSCAN, "2026-12-14"),
    "remediation": blk("보안 패치 적용, 보안 키·자격증명 교체, 인프라 강화, 조사 진행, 이용자 피싱 주의·개인키 공유 금지 당부", THN_ETHERSCAN, "2026-12-14"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-14",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-14",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": THN_ETHERSCAN,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "이더스캔의 발표 성명을 인용한 The Hacker News 보도(2026-12-14)를 열람했습니다. 회사 성명 원문(X 게시물·상태 페이지)은 직접 열람하지 못했습니다.",
    "source_note": "회사가 침해 사실을 인정한 단계로, 범위·데이터 접근 여부는 확인되지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": THN_ETHERSCAN,
    "penalties": [],
    "stages": [
        stage("detected", "인프라 점검에서 취약점 악용 정황 확인", "2026-12-14",
              "NemesIIS·IIS2Bleed 관련 자사 인프라 점검 중 일부 서버에서 악용 정황 확인", THN_ETHERSCAN),
        stage("detected", "패치·키 교체·인프라 강화 조치", "2026-12-14",
              "보안 패치 적용, 보안 키·자격증명 교체, 인프라 강화, 침해 범위 조사 지속", THN_ETHERSCAN),
    ],
    "sources": [
        src("The Hacker News — Etherscan Says Attackers Exploited ASP.NET and IIS Flaws to Breach Some Servers", THN_ETHERSCAN, "2026-12-14", "언론"),
    ],
    "aliases": ["이더스캔", "Etherscan", "NemesIIS", "IIS2Bleed"],
}

NEW_INCIDENTS = [HANMI, MOJ, HEALIENCE, LARASWEET, BORNIIF, EMRO, DELOITTE, SOONGSIL, TDEAL, ETHERSCAN]


def enrich(incidents):
    updated = []
    by_id = {i["incident_id"]: i for i in incidents}

    dz = by_id.get("douzone-apo-2026")
    if dz is not None:
        has = any((s.get("date") or "") == "2026-12-14" for s in dz.get("stages") or [])
        if not has:
            dz.setdefault("stages", []).append(
                stage("followup", "대성건설·한국나가세·대우에스티 3곳 추가 유출 의심 — 현황표 47개 기관", "2026-12-14",
                      "대성건설은 APO 백업 서버 침해로 유출 가능성 확인·조사 중(백업데이터 암호화 관리), 한국나가세는 11-19 통보를 받아 "
                      "성명·주민등록번호·외국인등록번호·급여 내역·계좌번호 등 유출 가능 항목을 안내하고 해외 IP 차단·관계기관 조사 대응, "
                      "대우에스티는 더존비즈온 운영 시스템 경유 유출 가능성(암호화된 직원·기타소득자 정보) 확인 중. 보안뉴스 현황표는 "
                      "47개 기관으로 최신화됨", BN_DOUZONE_STATUS)
            )
            dz["incident_status"] = "대응 중"
            dz["incident_status_source_url"] = BN_DOUZONE_STATUS
            dz["incident_status_checked_on"] = TODAY
            updated.append("douzone-apo-2026: 12-14 대성건설·한국나가세·대우에스티 유출 의심 단계 추가")

    nh = by_id.get("nhn-cloud-2026")
    if nh is not None:
        has = any((s.get("date") or "") == "2026-12-14" and "숭실대" in (s.get("label") or "")
                  for s in nh.get("stages") or [])
        if not has:
            nh.setdefault("stages", []).append(
                stage("followup", "12-14 현황 — 숭실대 3만 1,718건·티딜 유출 확인, 기아샵 90만·NHN페이코 약 600만 집계", "2026-12-14",
                      "숭실대 학생·교직원 개인정보 3만 1,718건(이름·학번·생년월일·휴대전화번호), 인크로스 티딜 고객 식별코드·포인트 내역 유출, "
                      "기아샵 약 90만 명(이름·ID·차대번호·차량번호·차량계약번호·출고일시), NHN페이코 개인 회원 약 570만·가맹점 회원 약 36만 명"
                      "(CI·생년월일·성별·국적, 일부 직장·자금 출처·거래 목적은 암호화 없이 유출) — 각 피해는 개별 항목으로도 수록", BN_NHN_STATUS)
            )
            nh["incident_status"] = "대응 중"
            nh["incident_status_source_url"] = BN_NHN_STATUS
            nh["incident_status_checked_on"] = TODAY
            updated.append("nhn-cloud-2026: 12-14 숭실대·티딜 등 파급 현황 단계 추가")

    return updated


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)
    incidents = data["incidents"]
    ids = {i["incident_id"] for i in incidents}
    added = 0
    for inc in NEW_INCIDENTS:
        if inc["incident_id"] in ids:
            continue
        incidents.append(inc)
        added += 1

    updated = enrich(incidents)

    breach = sum(1 for i in incidents if i["incident_category"] == "breach")
    reg = sum(1 for i in incidents if i["incident_category"] == "regulatory")
    dom = sum(1 for i in incidents if i["region"] == "domestic")
    ovs = sum(1 for i in incidents if i["region"] == "overseas")
    total = len(incidents)
    data["meta"]["description"] = (
        "기관·기업 공지와 공시, 교차 확인한 보도로 확인된 국내외 침해사고 %d건과 규제·이전 위반 사례 %d건"
        "(합계 %d건, 국내 %d건·해외 %d건), 그리고 일일 공시 수집 결과를 함께 보는 아카이브."
        % (breach, reg, total, dom, ovs))
    data["meta"]["curated_checked_on"] = TODAY
    data["meta"]["curated_note"] = (
        "수록 %d건은 2026-12-15까지 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문·정부 공지·기업 공지·보안 블로그·"
        "거래소 공시·의회 서한)과 교차 확인한 언론 보도를 직접 열람해 확인했습니다. 원문에서 확인되지 않은 날짜·금액은 "
        "비워 두고 '미확인'으로 표시하며, 공식 확인 전인 보도 단계 사건은 근거 수준 '언론 보도 · 공식 확인 전'으로 "
        "구분합니다. 규제·이전 위반 사례 %d건은 유출·침해 없이 법령상 의무 위반으로 처분된 건으로, 침해사고 집계와 나누어 "
        "표시합니다. 2026년에 조사가 시작돼 아직 처분 전인 사건은 규제 상태 '조사' 또는 '미확인'으로 두고 처분 금액을 "
        "비웠습니다." % (total, reg))

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("추가 %d건 · 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (added, total, breach, reg, dom, ovs))
    print("기존 항목 보강:", updated)


if __name__ == "__main__":
    main()
