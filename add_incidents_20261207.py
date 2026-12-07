#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-07 보안사고 아카이브 확충.

incident_crawler.py 가 2026-12-07 에 새로 잡은 공식 공시·보도 중 incidents_data.json 에 없던
사건을 원문(데일리시큐·BleepingComputer·ASX 공시)을 직접 열람해 확인한 사실만 넣는다.

- NHN클라우드: 회사 공지(nhncloud.com/kr/support/notice/10363)는 확인했으나 본문을 열람하지 못해
  회사 공지를 인용한 연합뉴스·데일리시큐 보도로 확인 → 언론 보도 단계
- B-EN-G: 데일리시큐 보도(2026-12-06)만 확인 → 언론 보도 단계
- 에프앤가이드: 회사 고객지원 공지를 인용한 데일리시큐 보도만 확인 → 언론 보도 단계
- 공소청: 기관 언론 공지를 인용한 데일리시큐 보도만 확인 → 언론 보도 단계
- Principal Financial Group: 회사 성명을 인용한 BleepingComputer 보도 → 언론 보도 단계
- Monash IVF: ASX 공시(2026-12-04) 원문 직접 열람 → 공식 근거
- Liberty Mutual: 회사 성명·공격자 주장을 담은 BleepingComputer 보도 → 언론 보도 단계

평강제일교회(210006)·프리텔레콤·이나인페이·트로스트·나노기술연구협의회·그레이트북스·중앙청과·
절세로봇·효성에프엠에스·골프존카운티·울워스는 이미 수록된 사건의 후속·교차 보도라 새 항목을 만들지 않았다.
취약점 경보(Veeam·OpenEMR·Zimbra·코파일럿 리리크), AI 해킹 정책·예산·몸값 동향 기사는 규칙대로 제외했다.
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "incidents_data.json")

NHN_YNA = "https://www.yna.co.kr/view/AKR20261207016800017"
NHN_DS = "https://www.dailysecu.com/news/articleView.html?idxno=210011"
NHN_NOTICE = "https://www.nhncloud.com/kr/support/notice/10363"
BENG_DS = "https://www.dailysecu.com/news/articleView.html?idxno=210005"
FN_DS = "https://www.dailysecu.com/news/articleView.html?idxno=210008"
GSC_DS = "https://www.dailysecu.com/news/articleView.html?idxno=210009"
PRINCIPAL_BC = ("https://www.bleepingcomputer.com/news/security/"
                "principal-financial-group-cyberattack-forces-systems-offline/")
MONASH_ASX = "https://announcements.asx.com.au/asxpdf/20261204/pdf/077g9l9j6v30cd.pdf"
MONASH_BC = ("https://www.bleepingcomputer.com/news/security/"
             "monash-ivf-data-breach-exposes-fertility-patient-data/")
LIBERTY_BC = ("https://www.bleepingcomputer.com/news/security/"
              "liberty-mutual-investigates-data-breach-after-hackers-email-customers/")


def block(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


NEW = [
    {
        "incident_id": "nhn-cloud-2026",
        "org": "NHN클라우드",
        "org_en": "NHN Cloud Corp.",
        "region": "domestic",
        "country": "KR",
        "industry": "클라우드·데이터센터(AI 인프라)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 공지(2026-12-06)를 인용한 연합뉴스·데일리시큐 보도로 확인한 건입니다.",
        "vector_type": "web",
        "headline": "엔비디아 GPU 드라이버 취약점 악용 — 광주 리전 클라우드 침해, 고객 인스턴스 외부 통신 흔적",
        "summary": "NHN클라우드가 2026년 12월 6일 공지를 통해 자사 클라우드 서비스에서 외부인의 비인가 접근과 악성코드 설치에 따른 보안 침해사고가 발생했다고 밝혔습니다. 최초 침입 시도는 11월 29일 오전 5시 25분경으로, 공격자는 일부 엔비디아 GPU 드라이버의 취약점을 악용해 광주 리전의 컨테이너 환경을 침해했습니다. 침해된 하이퍼바이저에 속한 일부 고객 인스턴스(가상서버)에서는 외부 서버와 통신한 흔적이 확인됐습니다. 회사는 현재까지 개인정보 유출은 확인되지 않았다고 설명했으며, 정확한 사고 발생 시점과 전체 피해 고객사 수, 데이터 외부 반출 여부, 악용된 취약점의 CVE 번호는 공개하지 않았습니다. 같은 달 5일에는 평촌(KR2) 리전 공공기관용 클라우드에 디도스 공격이 들어와 관리 콘솔·API 접속이 일시 중단됐으며, 회사는 두 사건의 연관성은 확인되지 않았다고 밝혔습니다. NHN클라우드는 광주 국가 AI데이터센터를 구축·운영하는 사업자입니다.",
        "vector": block("엔비디아 GPU 드라이버 취약점을 악용한 컨테이너 침해 — 최초 침입 시도 2026-11-29 05:25", NHN_YNA, "2026-12-07"),
        "cause": block("일부 엔비디아 GPU 드라이버 취약점 악용. 악용된 취약점의 CVE 번호와 침입 세부 경로는 회사가 공개하지 않음", NHN_YNA, "2026-12-07"),
        "impact": block("광주 리전 클라우드 인프라 침해·악성코드 설치, 침해 하이퍼바이저의 일부 고객 인스턴스에서 외부 통신 흔적 확인. 개인정보 유출은 현재까지 미확인. 피해 고객사 수·데이터 반출 여부 미공개", NHN_YNA, "2026-12-07"),
        "remediation": block("공격에 쓰인 외부 서버 IP(84.32.70.155·66.165.226.43) 차단, 침해된 운영 관리 도구 API 중지, 공격 경유 노드 전원 차단·격리, 유출로 판단되는 권한 삭제, 한국인터넷진흥원(KISA) 침해사고 신고, 피해 고객사 개별 통지·대응 가이드 제공, 해당 IP와 통신 이력 확인 요청", NHN_YNA, "2026-12-07"),
        "occurred_date": "2026-11-29",
        "occurred_precision": "day",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-12-06",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": NHN_YNA,
        "incident_status_checked_on": "2026-12-07",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 공지 페이지(nhncloud.com/kr/support/notice/10363)의 존재는 확인했으나 본문을 열람하지 못해, 회사 공지를 직접 인용한 연합뉴스·데일리시큐 보도로 확인한 언론 보도 단계로 구분했습니다.",
        "source_note": "연합뉴스(2026-12-07 08:05)·데일리시큐(2026-12-07 07:45 갱신) 보도를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": NHN_YNA,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "최초 침입 시도", "date": "2026-11-29", "date_label": "2026-11-29 05:25경",
             "detail": "공격자가 엔비디아 GPU 드라이버 취약점으로 광주 리전 컨테이너에 접근(정확한 사고 발생 시점은 조사 중)",
             "source_url": NHN_YNA},
            {"key": "response", "label": "평촌 리전 디도스", "date": "2026-12-05", "date_label": "2026-12-05 02:27경",
             "detail": "평촌(KR2) 공공기관용 클라우드에 디도스 트래픽 유입, 관리 콘솔·API 접속 일시 중단(광주 침해와 연관성 미확인)",
             "source_url": NHN_DS},
            {"key": "disclosed", "label": "공지·기관 신고", "date": "2026-12-06", "date_label": "2026-12-06",
             "detail": "회사가 침해사고 사실을 공지하고 KISA 신고, 피해 고객사 개별 통지 진행",
             "source_url": NHN_YNA},
        ],
        "sources": [
            {"label": "연합뉴스 — NHN클라우드 광주 데이터센터 해킹…\"개인정보 유출은 미확인\"",
             "url": NHN_YNA, "date": "2026-12-07", "kind": "언론"},
            {"label": "데일리시큐 — NHN클라우드 보안 비상…광주 리전 해킹·평촌 공공기관용 클라우드 디도스 공격",
             "url": NHN_DS, "date": "2026-12-07", "kind": "언론"},
        ],
        "aliases": ["NHN클라우드", "NHN Cloud", "광주 리전", "국가 AI데이터센터"],
    },
    {
        "incident_id": "ben-g-2026",
        "org": "비즈니스엔지니어링(B-EN-G)",
        "org_en": "Business Engineering Corporation (B-EN-G)",
        "region": "overseas",
        "country": "JP",
        "industry": "기업용 소프트웨어·클라우드(SaaS)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 발표(2026-12-03)를 인용한 데일리시큐 보도로 확인한 건입니다.",
        "vector_type": "ransomware",
        "headline": "랜섬웨어로 고객 환경 암호화 — 회계·판매관리 클라우드 등 고객 4곳 서비스 중단",
        "summary": "일본 기업용 소프트웨어 기업 비즈니스엔지니어링(B-EN-G)이 랜섬웨어 공격으로 고객사 4곳에 일부 서비스를 제공하지 못했다고 2026년 12월 3일 발표했습니다. 회사가 고객용 환경의 암호화 피해를 확인한 날은 11월 30일이며, 서비스가 멈춘 고객은 회계·판매관리 클라우드를 쓰는 기업 3곳과 공급망 관리 시스템의 서버 수용 서비스를 쓰는 기업 1곳입니다. 회사는 외부인이 해당 환경에 무단 접근해 데이터를 암호화했다고 밝혔습니다. 공지 당시 나머지 서비스는 정상 운영 중이었고, 외부 전문기관과 침입 원인과 영향 범위를 조사하고 있었습니다. 데이터 반출 여부와 고객별 복구 시점은 1차 공지에서 확정되지 않았습니다.",
        "vector": block("외부인의 무단 접근 후 고객용 환경 데이터 암호화(랜섬웨어) — 2026-11-30 확인", BENG_DS, "2026-12-06"),
        "cause": block("외부인 무단 접근으로 인한 데이터 암호화. 침입 경로와 침해 취약점은 회사가 1차 공지에서 밝히지 않음", BENG_DS, "2026-12-06"),
        "impact": block("고객 4곳의 일부 서비스 중단 — 회계·판매관리 클라우드 3곳, 공급망 관리 시스템 서버 수용 서비스 1곳. 데이터 반출 여부·피해 데이터 범위는 미확정", BENG_DS, "2026-12-06"),
        "remediation": block("외부 전문기관과 원인·영향 범위 조사, 나머지 서비스는 정상 운영 유지. 고객별 복구 시점 미정", BENG_DS, "2026-12-06"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-11-30",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-03",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BENG_DS,
        "incident_status_checked_on": "2026-12-07",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 발표를 요약한 데일리시큐 해외 보도만 열람해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-06 13:54)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BENG_DS,
        "penalties": [],
        "stages": [
            {"key": "discovered", "label": "고객 환경 암호화 확인", "date": "2026-11-30", "date_label": "2026-11-30",
             "detail": "회사가 고객용 환경의 랜섬웨어 암호화 피해를 확인", "source_url": BENG_DS},
            {"key": "disclosed", "label": "고객 공지", "date": "2026-12-03", "date_label": "2026-12-03",
             "detail": "고객 4곳 일부 서비스 중단 사실을 발표하고 외부 전문기관과 조사 착수", "source_url": BENG_DS},
        ],
        "sources": [
            {"label": "데일리시큐 — 회계 클라우드와 공급망 관리 서비스 동시 중단…일본 B-EN-G 고객 4곳 랜섬웨어 피해",
             "url": BENG_DS, "date": "2026-12-06", "kind": "언론"},
        ],
        "aliases": ["B-EN-G", "비즈니스엔지니어링", "Business Engineering"],
    },
    {
        "incident_id": "fnguide-2026",
        "org": "에프앤가이드",
        "org_en": "FnGuide Inc.",
        "region": "domestic",
        "country": "KR",
        "industry": "금융정보·투자분석 데이터",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 고객지원 공지(2026-11-30)와 고객 문자 안내를 인용한 데일리시큐 보도로 확인한 건입니다.",
        "vector_type": "web",
        "headline": "웹서비스 비정상 접근으로 회원 휴대전화번호 유출 — 금융정보 서비스 4종 영향",
        "summary": "금융정보 제공업체 에프앤가이드가 2026년 11월 30일 고객지원 페이지를 통해 11월 29일 일부 웹서비스에서 외부의 비정상적인 접근을 확인했고 이 과정에서 일부 회원의 개인정보가 유출된 것으로 판단했다고 밝혔습니다. 사고 관련 서비스는 와이즈리포트, 리타민, 퀀티와이즈, 에프앤스페이스 4종입니다. 회사는 이후 고객에게 보낸 문자메시지로 서비스 이용·문의 과정에서 수집한 휴대전화번호가 유출됐고 그 밖의 개인정보는 유출되지 않은 것으로 확인했다고 안내했습니다. 전체 피해 인원과 침입 경로, 악용된 취약점은 공개하지 않았습니다. 회사는 사고 인지 직후 긴급 보안 조치와 취약점 패치를 마쳤고 관련 서비스는 정상 운영 중이라고 밝혔습니다.",
        "vector": block("일부 웹서비스에 대한 외부의 비정상적 접근 — 2026-11-29 확인", FN_DS, "2026-12-06"),
        "cause": block("웹서비스 비정상 접근. 침입 경로와 악용된 취약점은 회사가 공개하지 않음(확인된 취약점은 패치 완료)", FN_DS, "2026-12-06"),
        "impact": block("와이즈리포트·리타민·퀀티와이즈·에프앤스페이스 4종 서비스 회원의 휴대전화번호 유출. 그 밖의 개인정보는 미유출이라고 회사 설명. 피해 인원 미공개", FN_DS, "2026-12-06"),
        "remediation": block("긴급 보안 조치·취약점 패치 완료, 서비스 정상 운영, 외부 보안 전문기관·관계기관과 사고 경위 조사, 고객 비밀번호 변경 권고, 사칭 이메일·문자·전화 주의 안내, 조사 결과 확인 시 고객별 통지 예정", FN_DS, "2026-12-06"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-11-29",
        "discovered_precision": "day",
        "disclosed_date": "2026-11-30",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "복구 확인",
        "incident_status_source_url": FN_DS,
        "incident_status_checked_on": "2026-12-07",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 고객지원 공지와 고객 문자 안내를 인용한 데일리시큐 보도만 열람해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-06 15:27 갱신)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": FN_DS,
        "penalties": [],
        "stages": [
            {"key": "discovered", "label": "비정상 접근 확인", "date": "2026-11-29", "date_label": "2026-11-29",
             "detail": "일부 웹서비스에서 외부의 비정상적인 접근과 회원 개인정보 유출 정황 확인", "source_url": FN_DS},
            {"key": "disclosed", "label": "고객지원 공지", "date": "2026-11-30", "date_label": "2026-11-30",
             "detail": "고객지원 페이지에 사고 사실과 관련 서비스 4종 공지", "source_url": FN_DS},
            {"key": "recovered", "label": "취약점 패치·서비스 정상화", "date": "2026-12-06", "date_label": "2026-12-06 보도 기준",
             "detail": "긴급 보안 조치와 취약점 패치 완료, 관련 서비스 정상 운영", "source_url": FN_DS},
        ],
        "sources": [
            {"label": "데일리시큐 — 에프앤가이드 개인정보 유출 사고…금융정보 서비스 4종 영향, 피해 규모 조사 중",
             "url": FN_DS, "date": "2026-12-06", "kind": "언론"},
        ],
        "aliases": ["에프앤가이드", "FnGuide", "와이즈리포트", "퀀티와이즈"],
    },
    {
        "incident_id": "gongsochung-2026",
        "org": "공소청",
        "org_en": "Gongsochung",
        "region": "domestic",
        "country": "KR",
        "industry": "법집행·사법기관",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 기관 언론 공지(2026-12-06)를 인용한 데일리시큐 보도로 확인한 건입니다.",
        "vector_type": "web",
        "headline": "직원 전용 복지시설 예약 사이트 '복지징검다리' 해킹 — 전·현직 직원 1만 3,927명 개인정보 유출",
        "summary": "공소청이 2026년 12월 6일 언론 공지를 통해 지난 4일 직원 전용 인터넷 사이트인 '복지징검다리'에 대한 외부의 비정상적인 접근으로 개인정보가 유출된 사실을 확인했다고 밝혔습니다. 복지징검다리는 직원들이 연수시설·예식장 등 복지시설을 예약하는 사이트입니다. 확인된 유출 정보는 이름·소속·직급·전·현직 여부이고 피해 인원은 1만 3,927명입니다. 기관은 비정상 접근을 확인한 직후 외부 접속을 차단하고 관계기관에 신고했으며, 해당 사이트가 형사사법정보시스템(KICS) 등 내부 업무시스템과 분리돼 있어 사건 처리에는 영향이 없다고 설명했습니다. 최초 해킹 발생 시점과 악용된 취약점, 공격자 신원, 유출 데이터 유포 여부는 공개되지 않았습니다.",
        "vector": block("직원 전용 복지시설 예약 사이트에 대한 외부의 비정상적 접근 — 2026-12-04 확인", GSC_DS, "2026-12-06"),
        "cause": block("사이트에 대한 외부 비정상 접근. 최초 발생 시점과 악용된 취약점은 공개되지 않음", GSC_DS, "2026-12-06"),
        "impact": block("전·현직 직원 1만 3,927명의 이름·소속·직급·전현직 여부 유출. 형사사법정보시스템과 분리돼 사건 처리 영향은 없다고 기관 설명", GSC_DS, "2026-12-06"),
        "remediation": block("해당 사이트 외부 접속 차단, 개인정보보호법 등 관련 규정에 따른 관계기관 신고, 홈페이지 공지·개별 통지, 공격 경로 규명·시스템 개선·수사 의뢰 검토, 직원 사칭 보이스피싱 주의 안내", GSC_DS, "2026-12-06"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-12-04",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-06",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": GSC_DS,
        "incident_status_checked_on": "2026-12-07",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "기관 언론 공지를 인용한 데일리시큐 보도만 열람해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-06 16:04)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": GSC_DS,
        "penalties": [],
        "stages": [
            {"key": "discovered", "label": "비정상 접근 확인·차단", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "복지징검다리에 대한 외부 비정상 접근 확인, 외부 접속 차단·관계기관 신고", "source_url": GSC_DS},
            {"key": "disclosed", "label": "언론 공지", "date": "2026-12-06", "date_label": "2026-12-06",
             "detail": "유출 항목과 피해 인원(1만 3,927명) 공개, 직원 개별 통지 예정", "source_url": GSC_DS},
        ],
        "sources": [
            {"label": "데일리시큐 — 공소청 직원 전용 사이트 해킹…전·현직 직원 1만3927명 개인정보 유출",
             "url": GSC_DS, "date": "2026-12-06", "kind": "언론"},
        ],
        "aliases": ["공소청", "복지징검다리"],
    },
    {
        "incident_id": "principal-financial-2026",
        "org": "프린시펄 파이낸셜 그룹(Principal Financial Group)",
        "org_en": "Principal Financial Group, Inc.",
        "region": "overseas",
        "country": "US",
        "industry": "보험·퇴직연금·자산운용",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 성명을 인용한 BleepingComputer 보도로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "기술 환경에서 의심 활동 탐지 — 전 시스템 오프라인 조치로 웹·앱·콜센터 접속 장애",
        "summary": "미국 보험·퇴직연금·자산운용 기업 프린시펄 파이낸셜 그룹이 2026년 12월 2일 늦게 기술 환경에서 의심스러운 활동을 탐지하고, 예방 조치로 모든 시스템을 오프라인으로 전환했다고 BleepingComputer에 확인했습니다. 이 조치로 회사 웹사이트와 고객 포털, 모바일 앱, 콜센터가 며칠간 정상 작동하지 않아 고객이 온라인 계좌에 접속하지 못했습니다. 회사는 의심 활동을 차단했고 조사 결과 현재까지 고객 데이터·계좌에 대한 영향은 발견되지 않았다고 밝혔으며, 시스템을 순차적으로 복구하고 있다고 설명했습니다. 공격 유형과 침해 경로, 데이터 탈취 여부는 공개하지 않았습니다.",
        "vector": block("기술 환경 내 의심 활동 탐지 — 2026-12-02 늦은 시각. 침해 경로·공격 유형 미공개", PRINCIPAL_BC, "2026-12-06"),
        "cause": block("회사가 공개하지 않음. 의심 활동 탐지 후 예방적 전 시스템 오프라인 조치", PRINCIPAL_BC, "2026-12-06"),
        "impact": block("웹사이트·고객 포털·모바일 앱·콜센터 접속 장애(며칠간). 회사는 현재까지 고객 데이터·계좌 영향은 발견되지 않았다고 발표. 고객 수·데이터 탈취 여부 미공개", PRINCIPAL_BC, "2026-12-06"),
        "remediation": block("의심 활동 차단, 전 시스템 예방적 오프라인 전환 후 순차 복구, 지속 모니터링, 홈페이지에 보안 사고 공지 게시·고객 사과", PRINCIPAL_BC, "2026-12-06"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-12-02",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-06",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": PRINCIPAL_BC,
        "incident_status_checked_on": "2026-12-07",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사가 BleepingComputer에 보낸 성명을 인용한 보도만 열람해 언론 보도 단계로 구분했습니다.",
        "source_note": "BleepingComputer 보도(2026-12-06 13:36)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": PRINCIPAL_BC,
        "penalties": [],
        "stages": [
            {"key": "discovered", "label": "의심 활동 탐지·시스템 오프라인", "date": "2026-12-02", "date_label": "2026-12-02 늦은 시각",
             "detail": "기술 환경에서 의심 활동을 탐지하고 예방 조치로 전 시스템 오프라인 전환", "source_url": PRINCIPAL_BC},
            {"key": "disclosed", "label": "보안 사고 공지·복구 진행", "date": "2026-12-06", "date_label": "2026-12-06",
             "detail": "홈페이지 안내를 보안 사고 공지로 갱신하고 시스템 순차 복구 중이라고 발표", "source_url": PRINCIPAL_BC},
        ],
        "sources": [
            {"label": "BleepingComputer — Principal Financial Group hit by cyberattack, takes systems offline",
             "url": PRINCIPAL_BC, "date": "2026-12-06", "kind": "언론"},
        ],
        "aliases": ["Principal Financial Group", "프린시펄", "Principal"],
    },
    {
        "incident_id": "monash-ivf-2026",
        "org": "모나시 IVF 그룹(Monash IVF Group)",
        "org_en": "Monash IVF Group Limited (ASX:MVF)",
        "region": "overseas",
        "country": "AU",
        "industry": "의료·생식의학(난임·IVF)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 호주증권거래소(ASX) 공시(2026-12-04) 원문으로 확인한 건입니다.",
        "vector_type": "web",
        "headline": "웹사이트 취약점과 사회공학 수법으로 침입 — 환자 건강·치료 정보 유출",
        "summary": "호주 난임·생식의학 기업 모나시 IVF 그룹이 2026년 12월 4일 호주증권거래소(ASX)에 '중대한 무단 데이터 접근' 공시를 냈습니다. 회사는 12월 1~2일 사이 자사 IT 환경에 중대한 무단 접근이 있었음을 확인했고, 침입 경로는 사회공학 수법 1건과 별개의 웹사이트 취약점 이용 1건이었다고 밝혔습니다. 예비 분석 결과 일부 환자의 건강·치료 정보가 열람·복사됐으며, 여기에는 이름·연락처·생년월일·정부 발급 신분식별번호(메디케어 번호 포함)·은행 계좌 등 금융 정보가 포함될 수 있습니다. 영향을 받은 인원과 범위는 조사 중이며 아직 확정되지 않았습니다. 회사는 저장 중인 배아·난자·정자는 영향받지 않았고 진료와 시설 운영은 정상이라고 밝혔습니다.",
        "vector": block("사회공학 수법과 웹사이트 취약점을 통한 IT 환경 무단 접근 — 2026-12-01~02 확인", MONASH_ASX, "2026-12-04"),
        "cause": block("성공한 사회공학 시도 1건과 별개의 웹사이트 취약점 이용 1건. 구체적 취약점은 공개하지 않음", MONASH_ASX, "2026-12-04"),
        "impact": block("일부 환자의 건강·치료 정보 열람·복사. 이름·연락처·생년월일·정부 발급 신분식별번호(메디케어 번호 포함)·은행 계좌 등 금융 정보 포함 가능. 피해 인원·범위 조사 중. 저장 배아·난자·정자는 미영향", MONASH_ASX, "2026-12-04"),
        "remediation": block("외부 사이버·포렌식 전문가 투입 조사, 웹사이트 취약점 차단을 위한 추가 보안 조치, 고객 지원 전화선 운영, 호주정보위원회(OAIC)·호주사이버보안센터(ACSC) 신고, 관련 규제기관 협의, 피해 확인 시 개별 통지, 사칭 연락 주의 안내", MONASH_ASX, "2026-12-04"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-12",
        "discovered_precision": "month",
        "disclosed_date": "2026-12-04",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": MONASH_ASX,
        "incident_status_checked_on": "2026-12-07",
        "evidence_level": "official",
        "evidence_note": "호주증권거래소 공시 원문(PDF)을 직접 열람해 공식 근거로 분류했습니다.",
        "source_note": "ASX 공시(2026-12-04)와 BleepingComputer 보도(2026-12-06)를 열람했습니다.",
        "regulatory_status": "조사",
        "regulatory_status_source_url": MONASH_ASX,
        "penalties": [],
        "stages": [
            {"key": "discovered", "label": "무단 접근 확인", "date": "2026-12", "date_label": "2026-12-01~02",
             "detail": "IT 환경에 대한 중대한 무단 데이터 접근 확인, 외부 포렌식 전문가 투입", "source_url": MONASH_ASX},
            {"key": "disclosed", "label": "ASX 공시·규제기관 신고", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "ASX에 중대한 무단 데이터 접근 공시, OAIC·ACSC 신고 및 고객 지원선 개설", "source_url": MONASH_ASX},
        ],
        "sources": [
            {"label": "ASX 공시 — Monash IVF Group, Material unauthorised data access (2026-12-04)",
             "url": MONASH_ASX, "date": "2026-12-04", "kind": "공식"},
            {"label": "BleepingComputer — Monash IVF data breach exposes fertility, patient data",
             "url": MONASH_BC, "date": "2026-12-06", "kind": "언론"},
        ],
        "aliases": ["Monash IVF", "모나시 IVF", "MVF"],
    },
    {
        "incident_id": "liberty-mutual-2026",
        "org": "리버티 뮤추얼(Liberty Mutual)",
        "org_en": "Liberty Mutual Insurance",
        "region": "overseas",
        "country": "US",
        "industry": "보험(손해보험)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 성명과 협박범 주장을 담은 BleepingComputer 보도로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "주택보험 사진 제출용 외부 업체 침해 — 데이터 협박 조직 레드와이어 고객 정보 유포 주장",
        "summary": "미국 손해보험사 리버티 뮤추얼이 모바일 앱의 주택보험 청구 사진 제출에 쓰는 제3자 업체에서 발생한 침해 사고를 조사하고 있다고 2026년 12월 6일 BleepingComputer에 확인했습니다. 데이터 협박 조직 '레드와이어(Redwire)'는 12월 4일 고객들에게 이메일을 보내 보험 기록(이름·주소·주택 정보·상태·청구 정보)과 주택 스캔 과정에서 촬영한 내부·외부·지붕 사진을 빼냈다고 주장하며, 보험 프로젝트 기록 16만 5,014건과 주택 사진 25만 7,063장, 47GB를 다크웹에 공개했다고 밝혔습니다. 회사는 해당 업체에서 사진을 제출한 고객으로 범위가 한정되며 다른 경로로 보낸 사진은 영향받지 않는다고 설명했고, 시스템 운영에는 영향이 없으며 앱의 해당 업체 접근을 중단했다고 밝혔습니다. 회사는 피해 고객 수와 유출 규모를 확인하지 않았습니다.",
        "vector": block("모바일 앱 주택보험 청구 사진 제출용 제3자 업체 침해 — 2026-12-04 협박 이메일 발송", LIBERTY_BC, "2026-12-06"),
        "cause": block("제3자 업체 침해 경로는 공개되지 않음. 리버티 뮤추얼 자체 시스템 운영 영향은 없다고 회사 설명", LIBERTY_BC, "2026-12-06"),
        "impact": block("협박 조직 주장: 보험 프로젝트 기록 16만 5,014건·주택 사진 25만 7,063장(47GB) 유출·공개. 회사 확인: 앱으로 사진을 제출한 고객에 한정, 피해 고객 수·유출 규모 미확인. 주장 수치는 회사가 확인하지 않음", LIBERTY_BC, "2026-12-06"),
        "remediation": block("모바일 청구 앱에서 해당 제3자 업체 접근 중단, 사고 조사 진행, 시스템 운영 영향 없음 확인", LIBERTY_BC, "2026-12-06"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-12-06",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": LIBERTY_BC,
        "incident_status_checked_on": "2026-12-07",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사가 BleepingComputer에 보낸 성명을 인용한 보도만 열람했고 유출 규모는 협박 조직 주장이라 언론 보도 단계로 구분했습니다.",
        "source_note": "BleepingComputer 보도(2026-12-06 16:01)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": LIBERTY_BC,
        "penalties": [],
        "stages": [
            {"key": "extortion", "label": "협박 이메일·다크웹 게시 주장", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "레드와이어가 고객에게 유출 주장 이메일 발송, 다크웹에 47GB 게시했다고 주장", "source_url": LIBERTY_BC},
            {"key": "disclosed", "label": "회사 확인·조사", "date": "2026-12-06", "date_label": "2026-12-06",
             "detail": "제3자 업체 침해 사실과 앱 내 접근 중단을 확인, 피해 규모는 미확인", "source_url": LIBERTY_BC},
        ],
        "sources": [
            {"label": "BleepingComputer — Liberty Mutual investigates data breach after hackers email customers",
             "url": LIBERTY_BC, "date": "2026-12-06", "kind": "언론"},
        ],
        "aliases": ["Liberty Mutual", "리버티 뮤추얼", "Redwire"],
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

    breach = sum(1 for i in incidents if i["incident_category"] == "breach")
    reg = sum(1 for i in incidents if i["incident_category"] == "regulatory")
    dom = sum(1 for i in incidents if i["region"] == "domestic")
    ovs = sum(1 for i in incidents if i["region"] == "overseas")
    total = len(incidents)
    data["meta"]["description"] = (
        "기관·기업 공지와 공시, 교차 확인한 보도로 확인된 국내외 침해사고 %d건과 규제·이전 위반 사례 %d건"
        "(합계 %d건, 국내 %d건·해외 %d건), 그리고 일일 공시 수집 결과를 함께 보는 아카이브."
        % (breach, reg, total, dom, ovs))
    data["meta"]["curated_checked_on"] = "2026-12-07"
    data["meta"]["curated_note"] = (
        "수록 %d건은 2026-12-07까지 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문·기업 공지·거래소 공시)과 교차 확인한 "
        "언론 보도를 직접 열람해 확인했습니다. 원문에서 확인되지 않은 날짜·금액은 비워 두고 '미확인'으로 표시하며, "
        "공식 확인 전인 보도 단계 사건은 근거 수준 '언론 보도 · 공식 확인 전'으로 구분합니다. 규제·이전 위반 사례 %d건은 "
        "유출·침해 없이 법령상 의무 위반으로 처분된 건으로, 침해사고 집계와 나누어 표시합니다. 2026년에 조사가 시작돼 "
        "아직 처분 전인 사건은 규제 상태 '조사' 또는 '미확인'으로 두고 처분 금액을 비웠습니다." % (total, reg))

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("추가 %d건 · 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (added, total, breach, reg, dom, ovs))


if __name__ == "__main__":
    main()
