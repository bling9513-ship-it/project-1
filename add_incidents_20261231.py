# -*- coding: utf-8 -*-
"""2026-12-31 보안사고 아카이브 확충 — 원문 대조로 확인된 신규 사고·후속 확인만 반영한다.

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
TODAY = "2026-12-31"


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

# 1) Apache Software Foundation — 공개 Syncope 데모 인스턴스 경유 내부 시스템·백업 침해 (공식 공지 직접 열람)
u_asf = "https://infra.apache.org/blog/security-notice-2026.html"
u_bc = "https://www.bleepingcomputer.com/news/security/apache-software-foundation-discloses-breach-resets-credentials/"
u_thn = "https://thehackernews.com/2026/12/apache-software-foundation-breached-via.html"
NEW.append({
    "incident_id": "apache-asf-2026",
    "org": "아파치 소프트웨어 재단(ASF)",
    "org_en": "The Apache Software Foundation",
    "region": "overseas",
    "country": "US",
    "industry": "오픈소스 소프트웨어 재단",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. ASF가 2026-12-21 게시한 보안 공지 원문을 직접 열람해 확인했습니다.",
    "vector_type": "web",
    "headline": "공개 Syncope 데모 인스턴스 경유로 내부 시스템·백업 침해 — 노출 자격증명 교체",
    "summary": "아파치 소프트웨어 재단(ASF)은 2026년 12월 8일 내부 인프라 일부에 대한 비인가 접근을 확인했다고 12월 21일 보안 공지에서 밝혔습니다. 조사 결과 접근 경로는 누구나 접속할 수 있었던 Apache Syncope 데모 인스턴스였고, 이 데모는 테스트용 관리자 자격증명을 제공하고 있었습니다. Syncope에 기본 포함된 구성요소로 관리자가 서버에서 명령을 실행할 수 있었던 문제(취약점 CVE-2026-149407)가 침해에 이용됐으며, 취약점은 Syncope 4.1.5와 4.2.0에서 수정됐습니다. ASF는 이 접근으로 일부 내부 시스템과 백업, 그곳에 저장된 자격증명에 접근됐다고 밝혔습니다. 노출 가능성이 있는 자격증명은 교체했고 데모 인스턴스는 오프라인으로 전환했으며 침입에 이용된 접근 경로를 닫았습니다. ASF는 어떤 프로젝트의 소스코드나 릴리스도 영향받지 않은 것으로 보고 있으며, 조치가 필요한 프로젝트와 당사자에게 통지했습니다. 공지에는 자료가 실제로 복사됐는지, 노출된 자격증명이 다른 곳에 쓰였는지, 누가 접근했는지는 나와 있지 않습니다. The Hacker News는 CISA-ADP가 이 취약점에 CVSS 7.2를 매겼고 Syncope 3.0.x·4.0.x·4.1.x 세 브랜치가 영향받았다고 전했습니다.",
    "vector": block("공개 Apache Syncope 데모 인스턴스(테스트용 관리자 자격증명 제공) → 기본 포함 ConnId CMD 커넥터로 서버 명령 실행(CVE-2026-149407)", u_asf, "2026-12-21"),
    "cause": block("공개 Syncope 데모의 관리자 자격증명과 기본 포함 커넥터 취약점(CVE-2026-149407) — 4.1.5·4.2.0에서 수정", u_asf, "2026-12-21"),
    "impact": block("일부 내부 시스템·백업과 저장된 자격증명 접근. ASF 프로젝트 소스코드·릴리스 유출 증거는 없다고 발표. 복사된 자료 유무·규모는 공지에 미기재", u_asf, "2026-12-21"),
    "remediation": block("노출 가능 자격증명 교체, Syncope 데모 인스턴스 오프라인 전환·침입 경로 차단, Syncope 4.1.5·4.2.0 업그레이드와 CMD 커넥터 JAR 제거·재시작 권고, 관련 프로젝트·당사자 통지", u_asf, "2026-12-21"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-08",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-21",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_asf,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "source_note": "ASF가 infra.apache.org에 게시한 보안 공지(2026-12-21) 원문을 직접 열람해 침해 경로·영향·조치를 확인했습니다. CVE-2026-149407의 CVSS와 영향 버전·수정 권고는 BleepingComputer(2026-12-30)와 The Hacker News(2026-12-30) 보도를 참조했습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_asf,
    "penalties": [],
    "stages": [
        stage("detected", "ASF, 내부 인프라 무단 접근 식별", "2026-12-08",
              "12월 8일 내부 인프라 일부에 대한 비인가 접근 확인 — 공개 Syncope 데모 인스턴스 경유로 추적", u_asf),
        stage("disclosed", "보안 공지 게시", "2026-12-21",
              "자격증명 교체·데모 오프라인·침입 경로 차단 조치와 함께 보안 공지 게시, CVE-2026-149407 수정 버전(Syncope 4.1.5·4.2.0) 안내", u_asf),
        stage("reported", "보안 매체 보도", "2026-12-30",
              "BleepingComputer·The Hacker News가 공지와 Syncope 보안 권고를 인용해 보도 — CVSS 7.2(CISA-ADP), 영향 브랜치 3개", u_thn),
    ],
    "sources": [
        official_src("Apache Software Foundation — Security Notice (infra.apache.org, 2026-12-21)", u_asf, "2026-12-21"),
        press_src("BleepingComputer — Apache Software Foundation discloses breach, resets credentials", u_bc, "2026-12-30"),
        press_src("The Hacker News — Apache Software Foundation Breached via Public Syncope Demo, Exposing Backups and Credentials", u_thn, "2026-12-30"),
    ],
    "aliases": ["Apache", "아파치", "ASF", "Apache Software Foundation", "Syncope", "CVE-2026-149407"],
})

# 2) Xchanging Italy — 금융권 규제보고 아웃소싱 문서교환 서버 침입, 고객·전 고객 정보 파일 복사
u_saxo = "https://www.home.saxo/it-it/legal/privacy-policy/notices"
u_lb = "https://www.lbcapitalsgr.it/wp-content/uploads/Comunicazone_incidente_informatico_fornitore_esterno.pdf"
u_ds = "https://www.dailysecu.com/news/articleView.html?idxno=210621"
NEW.append({
    "incident_id": "xchanging-italy-2026",
    "org": "엑스체인징 이탈리아(Xchanging Italy S.p.A.)",
    "org_en": "Xchanging Italy S.p.A. (DXC Technology)",
    "region": "overseas",
    "country": "IT",
    "industry": "IT 서비스·금융 규제보고 아웃소싱",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Saxo SIM 공지(2026-12-21)와 L&B Capital SGR 고객 통지서(2026-11-10) 원문을 직접 열람해 확인했습니다.",
    "vector_type": "credential",
    "headline": "금융권 규제보고 아웃소싱 문서교환 서버 침입 — 고객·전 고객 신분증 정보 파일 복사, 금융사 약 30곳 영향 추정",
    "summary": "이탈리아 금융회사의 규제보고 업무를 지원하는 IT 서비스 업체 엑스체인징 이탈리아(Xchanging Italy, DXC 테크놀로지 소유)의 문서교환 환경에 외부인이 침입해 개인정보가 담긴 파일이 무단 복사됐습니다. Saxo SIM은 12월 21일 공지에서 자사 고객·전 고객 일부가 영향을 받았다고 밝혔습니다. 침해는 2026년 9월 30일부터 10월 2일 사이에 발생했고, 복사된 파일에는 이름, 세금 코드(납세자 식별번호)와 생년월일, 거주지 주소, 신분증 종류와 번호가 개인별로 다르게 포함됐을 수 있습니다. Saxo SIM은 12월 21일 기준 복사된 자료가 공개되거나 사기에 이용된 증거를 찾지 못했고, 자사 시스템 무단 접근이나 계좌·로그인 정보 직접 영향은 없었다고 밝혔으며 이탈리아 개인정보보호청(Garante)에 신고했습니다. 자산운용사 L&B Capital SGR은 11월 10일 고객 통지서에서 외부인이 문서교환 서버 접근 자격증명을 강제해 침입했다며, 엑스체인징이 10월 2일 접근을 탐지·차단하고 10월 9일 통보, 10월 14일 개인정보 포함을 확인했다고 전했습니다. 데일리시큐는 로이터를 인용해 이 사건의 영향이 금융사 약 30곳에 이를 것으로 추정된다고 보도했으나 당국은 확인하지 않았고, 자산운용사 유리존(Eurizon)도 펀드 보유 관련 개인정보 일부가 재위탁 업체에서 탈취됐다고 고객에게 통지했습니다. 영향 인원과 침입자 신원은 공개되지 않았습니다.",
    "vector": block("외부인이 문서교환 환경 접근 자격증명을 강제해 침입 — 2026-09-30~10-02 개인정보 포함 파일 무단 복사", u_lb, "2026-11-10"),
    "cause": block("문서교환 서버 접근 자격증명 강제 사용 — 취약점·침입 경로 상세는 미공개", u_lb, "2026-11-10"),
    "impact": block("고객·전 고객의 이름, 납세자 식별번호(세금 코드), 생년월일, 거주지 주소, 신분증 종류·번호(개인별 상이), 유리존은 펀드 보유 관련 정보. 영향 인원 미공개 — 로이터는 금융사 약 30곳 영향 추정 보도(당국 확인 없음)", u_ds, "2026-12-31"),
    "remediation": block("엑스체인징 접근 탐지·차단(10-02)·기술·포렌식 조사, Saxo SIM 보호·모니터링 강화 및 이탈리아 개인정보보호청 신고, L&B Capital SGR 자격증명 교체·Garante와 이탈리아은행(Banca d'Italia) 신고, 고객 통지·피싱 주의 안내", u_saxo, "2026-12-21"),
    "occurred_date": "2026-09-30",
    "occurred_precision": "day",
    "discovered_date": "2026-10-02",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-21",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_saxo,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "source_note": "Saxo SIM 공지(2026-12-21)와 L&B Capital SGR 고객 통지서(2026-11-10) 원문을 직접 열람해 침해 기간·유출 가능 항목·조치를 확인했습니다. 금융사 약 30곳 영향 추정과 유리존 통지는 데일리시큐(2026-12-31)가 로이터를 인용한 보도 기준이며 당국 확인은 없습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_saxo,
    "penalties": [],
    "stages": [
        stage("occurred", "문서교환 환경 비인가 접근·파일 복사", "2026-09-30",
              "2026년 9월 30일~10월 2일 외부인이 문서교환 서버 접근 자격증명을 강제해 침입, 개인정보 포함 파일 무단 복사", u_lb),
        stage("detected", "엑스체인징 접근 탐지·차단", "2026-10-02",
              "10월 2일 접근 탐지·차단, 10월 9일 L&B Capital SGR에 통보, 10월 14일 개인정보 포함 확인", u_lb),
        stage("disclosed", "L&B Capital SGR 고객 통지", "2026-11-10",
              "고객 통지서에서 자격증명 교체·Garante와 이탈리아은행 신고·엑스체인징에 이의 제기 사실 안내", u_lb),
        stage("disclosed", "Saxo SIM 공개 공지", "2026-12-21",
              "연락이 닿지 않는 전 고객을 위해 공개 공지 게시, Garante 신고, 12월 21일 기준 유출 자료 공개·악용 증거 없음", u_saxo),
        stage("reported", "국내 보도 — 금융사 약 30곳 영향 추정", "2026-12-31",
              "데일리시큐가 로이터를 인용해 금융사 약 30곳 영향 추정, 유리존 펀드 보유 정보 탈취 통지 보도(당국 확인 없음)", u_ds),
    ],
    "sources": [
        official_src("Saxo SIM — Avvisi: Violazione dei dati personali che interessa alcuni clienti ed ex clienti di Saxo SIM", u_saxo, "2026-12-21"),
        official_src("L&B Capital SGR — Comunicazione agli interessati art. 34 GDPR (fornitore Xchanging Italy)", u_lb, "2026-11-10"),
        press_src("데일리시큐 — 이탈리아 금융권 IT 위탁사 해킹…금융사 약 30곳 영향 추정, 전 고객 신분증 정보도 노출 우려", u_ds, "2026-12-31"),
    ],
    "aliases": ["Xchanging", "엑스체인징", "엑스체인징 이탈리아", "Saxo SIM", "삭소 SIM", "DXC", "이탈리아 금융권 해킹", "유리존"],
})

# 3) 다우오피스 이메일 서비스 고객사 5곳 — 랜섬웨어 메타인크립터 메일 백업 유출 주장 (보도 단계)
u_bn = "https://www.boannews.com/news/articleView.html?idxno=148367"
NEW.append({
    "incident_id": "daouoffice-mail-2026",
    "org": "다우오피스 이메일 서비스 이용 고객사 5곳(한싹·KCC정보통신·아이커머·두원정공·신우ENG)",
    "org_en": "Five DauOffice email service customers",
    "region": "domestic",
    "country": "KR",
    "industry": "IT·제조 등(이메일 호스팅 경유)",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 보안뉴스 단독 보도(2026-12-30)로 확인한 단계이며 기업·다우오피스의 공식 확인 전입니다.",
    "vector_type": "ransomware",
    "headline": "랜섬웨어 메타인크립터, 국내 5개사 메일 백업 유출 주장 — 모두 다우오피스 이메일 서비스 경유",
    "summary": "랜섬웨어 그룹 메타인크립터(MetaEncryptor)가 2026년 12월 14일 한싹, KCC정보통신, 아이커머, 두원정공, 신우ENG 등 국내 5곳 기업의 내부 데이터를 탈취했다고 주장했고, 기업들이 협상에 응하지 않자 최근 탈취했다는 데이터를 공개했습니다. 보안뉴스가 공개된 자료를 확인한 결과 각 기업 구성원 1인의 메일 백업 파일로 추정되는 압축파일이었습니다. 보안뉴스가 이메일 인프라 분석 도구로 확인한 결과 5곳 기업의 이메일 주소가 모두 다우오피스로 연결됐고 동일한 IP주소로 연결돼, 자체 메일 서버 대신 다우오피스 이메일 서비스를 이용하는 구조일 가능성이 높다고 전했습니다. 피해 기업 중 한 곳의 관계자는 업무용 이메일을 다우오피스 이메일 서비스에 외주를 맡겨 사용하고 있으며, 공개된 파일에 명시된 이메일 주소도 재직 중인 임직원 한 명 것이라고 밝혔습니다. 앞서 랜섬웨어 공격 주장 당시 일부 기업은 자체 전수 점검에서 침해 정황이 없다고 확인해 허위 주장 가능성도 제기됐으나, 외주 메일 시스템을 통한 임직원 메일 침해라면 기업 내부 시스템 운영에는 지장이 없었을 것으로 보입니다. 다우오피스는 10월 말~11월 초 그룹웨어 해킹으로 빗썸, 한양증권 등 금융사 피해가 확산되고 PC 메신저 자동 업데이트로 악성 파일이 배포된 사고가 있었으나, 이번 다우오피스 메일 서비스 이용 고객사 침해와의 연관성은 확인되지 않았습니다. 유출된 메일 데이터에 개인정보가 포함됐는지와 전체 유출 규모는 아직 확인되지 않았습니다.",
    "vector": block("랜섬웨어 그룹 메타인크립터가 12월 14일 탈취 주장 후 협상 결렬 시 자료 공개 — 각 기업 직원 1인의 메일 백업 압축파일로 추정", u_bn, "2026-12-30"),
    "cause": block("외주 이메일 서비스(다우오피스) 경유 침해 가능성 — 다우오피스 그룹웨어 해킹·PC 메신저 악성 업데이트 사고와 연관성은 미확인", u_bn, "2026-12-30"),
    "impact": block("한싹·KCC정보통신·아이커머·두원정공·신우ENG 등 5곳 기업 직원 1인의 메일 백업 파일로 추정. 개인정보 포함 여부·유출 규모 미공개", u_bn, "2026-12-30"),
    "remediation": block("피해 기업 일부는 내부 전수 점검과 유출 범위·경위 파악 중 — 공식 대응 발표는 미확인", u_bn, "2026-12-30"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-30",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "미확인",
    "incident_status_source_url": u_bn,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스 단독 보도(2026-12-30 16:30)만 확인했습니다. 랜섬웨어 그룹의 탈취 주장과 다우오피스 이메일 서비스 경유 정황은 보도 기준이며 기업·다우오피스의 공식 확인을 받지 못했습니다.",
    "source_note": "보안뉴스 보도를 직접 열람했습니다. 기업별 유출 규모·개인정보 포함 여부·다우오피스 침해와의 연관성은 확인되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_bn,
    "penalties": [],
    "stages": [
        stage("claimed", "메타인크립터, 5개사 데이터 탈취 주장", "2026-12-14",
              "랜섬웨어 그룹 메타인크립터가 한싹·KCC정보통신·아이커머·두원정공·신우ENG 내부 데이터를 탈취했다고 주장", u_bn),
        stage("leaked", "탈취 주장 자료 공개", None,
              "협상 무응답 후 각 기업 직원 1인의 메일 백업 압축파일로 추정되는 자료 공개", u_bn,
              "2026년 12월 말(정확한 날짜 미공개)"),
        stage("reported", "보안뉴스 단독 보도 — 다우오피스 이메일 경유 확인", "2026-12-30",
              "5개사 이메일이 모두 다우오피스로 연결, 한 피해 기업은 외주 메일 서비스 이용 확인", u_bn),
    ],
    "sources": [
        press_src("보안뉴스 — [단독] 국내 기업 5곳 랜섬웨어 주장, 다우오피스 고객사 직원 메일 데이터였다", u_bn, "2026-12-30"),
    ],
    "aliases": ["다우오피스", "DaouOffice", "메타인크립터", "MetaEncryptor", "한싹", "KCC정보통신", "아이커머", "두원정공", "신우ENG"],
})


def apply_updates(by_id):
    """기존 항목의 후속 확인 사실 보강(건수 변동 없음)."""

    # 1) 티빙 — 방송미디어통신위원회 과태료 1,125만 원·시정명령 (2026-12-30 의결)
    tv = by_id.get("tving-2026")
    if tv:
        ut = "https://www.dailysecu.com/news/articleView.html?idxno=210616"
        if not any(s.get("url") == ut for s in tv.get("sources") or []):
            tv["sources"].append(press_src(
                "데일리시큐 — 연계정보 1,323만 건 유출 티빙…방미통위, 과태료 1,125만 원 부과", ut, "2026-12-31"))
        extra = (" 2026년 12월 30일 방송미디어통신위원회(방미통위)는 티빙 연계정보 유출 사고에 대한 특별점검 결과 "
                 "과태료 1,125만 원 부과와 시정명령을 의결했습니다. 유출된 연계정보는 총 1,323만 5,452건이며 "
                 "중복을 제외한 실제 피해자 수와는 구분됩니다. 방미통위는 6월부터 8월까지 특별점검에서 티빙이 "
                 "정보통신망법 제23조의6 제2항의 연계정보 안전조치 의무(내부규정 수립, 취급자 제한·정기교육·점검, "
                 "침해사고 접수·대응절차 수립)를 1년 이상 이행하지 않은 사실을 확인했습니다. 방미통위는 안전조치 "
                 "의무를 1년 이상 이행하지 않았고 실제 대규모 유출까지 발생한 점을 고려해 과태료를 50% 가중했으며, "
                 "아직 이행하지 않은 연계정보 취급자 최소화 조치에 대해서는 시정명령을 내렸습니다. 이 처분은 "
                 "정보통신망법상 제재로 개인정보보호법 위반에 따른 행정처분과는 별개입니다.")
        if "방미통위" not in tv.get("summary", ""):
            tv["summary"] = (tv.get("summary") or "").rstrip() + extra
            tv["headline"] = "DB 비인가 접근으로 회원 정보·연계정보 유출 — 방미통위 과태료 1,125만 원·시정명령"
        tv["impact"] = block(
            "아이디·이름·생년월일·성별·CI·DI·휴대전화번호·이메일·환불 계좌번호·비밀번호 등 유출(일부 암호화). "
            "방미통위 특별점검 결과 연계정보 1,323만 5,452건 유출(중복 제외 실제 피해자 수와는 구분)",
            ut, "2026-12-30")
        tv["decision_date"] = "2026-12-30"
        tv["decision_precision"] = "day"
        tv["regulatory_status"] = "결정"
        tv["regulatory_status_source_url"] = ut
        tv["incident_status_checked_on"] = TODAY
        pen_url = ut
        if not any(p.get("source_url") == pen_url for p in tv.get("penalties") or []):
            tv["penalties"].append({
                "kind": "과징금",
                "currency": "KRW",
                "amount_min": 11250000,
                "amount_max": 11250000,
                "stage": "결정",
                "source_url": ut,
                "source_date": "2026-12-30",
                "note": "방송미디어통신위원회 과태료 1,125만 원(정보통신망법 제23조의6 제2항 연계정보 안전조치 의무 위반). 과징금 없음. 1년 이상 미이행·대규모 유출을 고려해 50% 가중, 연계정보 취급자 최소화 등 시정명령 병과.",
            })
        if not any(st.get("key") == "decision" and st.get("date") == "2026-12-30" for st in tv.get("stages") or []):
            tv["stages"].append(stage(
                "decision", "방미통위 과태료·시정명령 의결", "2026-12-30",
                "방송미디어통신위원회가 과태료 1,125만 원 부과와 시정명령을 의결 — 연계정보 1,323만 5,452건 유출, 안전조치 의무 1년 이상 미이행으로 50% 가중", ut))

    # 2) 노란우산 — 후속 정밀검사에서 고유식별정보·건강 상담내역 등 추가 유출 확인 (2026-12-30 공지)
    yu = by_id.get("yellow-umbrella-2026")
    if yu:
        uy = "https://www.dailysecu.com/news/articleView.html?idxno=210622"
        if not any(s.get("url") == uy for s in yu.get("sources") or []):
            yu["sources"].append(press_src(
                "데일리시큐 — 노란우산 해킹 피해 확대…주민등록번호·여권번호·건강 상담정보까지 유출", uy, "2026-12-31"))
        extra = (" 2026년 12월 30일 중소기업중앙회는 노란우산 홈페이지를 통해 11월 10일 침해사고에 대한 후속 정밀검사 "
                 "과정에서 유출 대상과 항목이 추가로 확인됐다고 밝혔습니다. 추가로 확인된 항목은 주민등록번호, "
                 "운전면허번호, 여권번호, 외국인등록번호, 신분증 발급일자, 여권 만료일자, 폐업일자, 연평균 매출금액, "
                 "긴급연락처 등이며, 법률·세무회계·노무·건강 관련 경영자문 및 상담내역, 경영지원단 자문위원의 학력·경력·자격 "
                 "사항, 공제상담사 명함 정보도 유출된 것으로 확인됐습니다. 주민등록번호·여권번호 등은 고유식별정보, "
                 "건강 관련 정보는 민감정보에 해당합니다. 중소기업중앙회는 기존 공지에서 주민등록번호 뒷자리가 암호화돼 "
                 "유출되지 않았다고 설명했으나 이번 추가 공지에는 주민등록번호가 유출 항목에 포함됐습니다. 주민등록번호 "
                 "전체 유출 여부와 암호화 적정성, 추가 피해 인원·유출 건수·기존 36만여 건과의 중복 여부는 공개되지 않았습니다. "
                 "중소기업중앙회는 공격 IP 차단과 접근통제 강화 등 보안조치를 시행하고 개인정보보호위원회와 "
                 "한국인터넷진흥원(KISA) 조사에 협조하고 있습니다.")
        if "고유식별정보" not in yu.get("summary", ""):
            yu["summary"] = (yu.get("summary") or "").rstrip() + extra
        yu["impact"] = block(
            "36만 2,000여 건(최초 신고 20만 5,000명) — 고객명·주민번호 앞 6자리·휴대전화·주소·이메일·사업장 정보·"
            "공제 납부정보·이체 계좌번호. 가입자 192만 명의 18.9%. 12-30 후속 정밀검사에서 주민등록번호·운전면허번호·"
            "여권번호·외국인등록번호·신분증 발급일자·여권 만료일자·폐업일자·연평균 매출금액·긴급연락처, 법률·세무회계·"
            "노무·건강 경영자문·상담내역, 자문위원 학력·경력·자격, 공제상담사 명함 정보가 추가로 확인됨(추가 규모·중복 여부 미공개)",
            uy, "2026-12-30")
        if not any(st.get("key") == "expanded" for st in yu.get("stages") or []):
            yu["stages"].append(stage(
                "expanded", "후속 정밀검사 추가 유출 확인 공지", "2026-12-30",
                "주민등록번호·여권번호 등 고유식별정보와 건강 상담내역 등 추가 유출 확인, 추가 인원·건수 미공개, PIPC·KISA 조사 협조", uy))
        yu["incident_status_checked_on"] = TODAY

    # 3) 믹스패널 — 공격 시작·탐지·패치 시점과 국내 피해 고객사 확인 (2026-12-30 데일리시큐)
    mx = by_id.get("mixpanel-2026")
    if mx:
        um = "https://www.dailysecu.com/news/articleView.html?idxno=210609"
        if not any(s.get("url") == um for s in mx.get("sources") or []):
            mx["sources"].append(press_src(
                "데일리시큐 — 글로벌 데이터 분석 플랫폼 '믹스패널' 해킹…국내 웹·앱 서비스 개인정보 공급망 보안 비상", um, "2026-12-30"))
        extra = (" 2026년 12월 30일 데일리시큐는 믹스패널이 공개한 공식 보안사고 자료를 인용해, 공격자가 11월 26일 "
                 "미디어 파일 업로드 기능을 통해 믹스패널 웹 애플리케이션에 쓰인 외부 오픈소스 소프트웨어의 취약점을 "
                 "악용했고, 믹스패널은 나흘 뒤인 11월 30일 의심스러운 활동을 탐지해 악성 IP를 차단하고 12월 1일 "
                 "침해 원인을 파악해 취약점을 수정했으며 12월 4일부터 피해가 확인된 고객사에 이메일 통지를 시작했다고 "
                 "전했습니다. 국내에서는 에어프레미아가 12월 10일 공지에서 12월 9일 믹스패널로부터 데이터 반출 통보를 "
                 "받아 고객번호·회원등급·생년월일·이메일·이름·성별·국적·전화번호와 접속·행동정보가 유출 가능성이 있다고 "
                 "밝혔고, 라이키는 이용자 60명(회원 식별번호·닉네임·성별·국가·성인 인증 여부 등), 탈잉은 회원 101명"
                 "(이름·이메일·휴대전화번호·생년월일·성별·회사명·회원번호 등)의 개인정보가 유출됐다고 공지했습니다. "
                 "전체 피해 고객사 수와 유출 규모, 악용된 취약점의 CVE 번호는 공개되지 않았습니다.")
        if "에어프레미아" not in mx.get("summary", ""):
            mx["summary"] = (mx.get("summary") or "").rstrip() + extra
        mx["occurred_date"] = "2026-11-26"
        mx["occurred_precision"] = "day"
        mx["discovered_date"] = "2026-11-30"
        mx["discovered_precision"] = "day"
        mx["impact"] = block(
            "일부 고객 계정 영향. 회사는 전체 고객 수·유출 항목 미공개. 국내에서는 에어프레미아(고객번호·회원등급·"
            "생년월일·이메일·이름·성별·국적·전화번호와 접속·행동정보 가능성), 라이키 이용자 60명, 탈잉 회원 101명 유출 확인",
            um, "2026-12-30")
        # 기존 occurred 단계의 날짜·설명을 공식 자료 인용 보도 기준으로 보강
        for st in mx.get("stages") or []:
            if st.get("key") == "occurred":
                st["date"] = "2026-11-26"
                st["date_label"] = "2026-11-26"
                st["detail"] = "미디어 파일 업로드 기능을 통해 웹 애플리케이션의 외부 오픈소스 소프트웨어 취약점 악용(믹스패널 공식 보안사고 자료)"
                st["source_url"] = um
        if not any(st.get("key") == "detected" for st in mx.get("stages") or []):
            mx["stages"].append(stage(
                "detected", "의심스러운 활동 탐지·악성 IP 차단", "2026-11-30",
                "공격 시작 나흘 뒤 의심스러운 활동 탐지, 악성 IP 차단", um))
        if not any(st.get("key") == "patched" for st in mx.get("stages") or []):
            mx["stages"].append(stage(
                "patched", "원인 파악·취약점 수정", "2026-12-01",
                "침해 원인 파악·취약점 수정, 외부 침해사고 대응·디지털 포렌식 전문가 투입", um))
        if not any(st.get("key") == "korea-victims" for st in mx.get("stages") or []):
            mx["stages"].append(stage(
                "korea-victims", "국내 고객사 피해 공지", "2026-12-10",
                "에어프레미아·탈잉 등 국내 고객사가 믹스패널 침해로 인한 개인정보 유출 공지(라이키 이용자 60명, 탈잉 101명)", um))
        mx["stages"].sort(key=lambda s: s.get("date") or "9999")
        mx["incident_status_checked_on"] = TODAY

    # 4) 코인베이스 — 공식 블로그로 금액·타임라인·공격 기법 확인, official로 전환
    cb = by_id.get("coinbase-deposit-2026")
    if cb:
        uc = "https://www.coinbase.com/blog/update-on-our-december-25-2026-incident"
        if not any(s.get("url") == uc for s in cb.get("sources") or []):
            cb["sources"].insert(0, official_src(
                "Coinbase — Update on our December 25 2026 incident (공식 블로그)", uc, "2026-12-29"))
        cb["evidence_level"] = "official"
        cb.pop("evidence_note", None)
        cb["headline"] = "Solana 입금 처리 버그 악용해 법인 자금 약 8,750만 달러 탈취 — 고객 자금·시스템 침해는 없어"
        cb["summary"] = (
            "코인베이스는 2026년 12월 29일 공식 블로그에서 12월 25일(UTC) 발생한 Solana 입금 처리 버그 악용 사고의 "
            "상세 내용을 공개했습니다. 12월 25일 07:45~08:19 UTC 사이 공격자가 Coinbase의 Solana 거래 처리 로직 "
            "결함을 악용해 실제로 받지 않은 입금이 적립되게 만들었고, 가짜 입금은 공격자가 통제하는 계정에 적립돼 "
            "인출됐습니다. 공격자는 54개 계정으로 298건의 가짜 입금을 시도했으며, 첫 가짜 입금이 적립된 07:53 UTC에 "
            "자체 잔액 모니터링이 차이를 탐지했고 08:05 UTC 인시던트가 개시돼 08:16 UTC Solana 동기화가 중지됐으며 "
            "09:09 UTC에 수정이 배포됐습니다. 회사는 34분 안에 가짜 입금 적립을 중단했고 42건(1,620만 달러)의 적립을 "
            "막았으며 인출 전 약 1,100만 달러를 되돌렸습니다. Solana 처리를 재개한 뒤에도 수정 조치가 추가 가짜 입금 "
            "162건을 거부했습니다. 손실은 코인베이스 법인 자금 약 8,750만 달러로 추정되며 2026년 9월 30일 기준 현금성 "
            "자산 86억 달러의 약 1%입니다. 회사는 고객 자금 피해는 없고 고객 자산은 1:1로 보유되며 코인베이스 시스템에 "
            "대한 비인가 접근도 없었다고 밝혔습니다. 공격 원리는 Solana 토큰 계정의 소유권을 거래 도중 바꿀 수 있는 점을 "
            "이용한 것으로, 공격자는 잔액 0인 토큰 계정을 닫아 Coinbase 입금 주소를 소유자로 지정한 뒤 한 트랜잭션 안에서 "
            "계정을 닫고 같은 주소를 자기 지갑 소유로 다시 열어 토큰을 보내는 방식으로 계정을 유지했습니다. 코인베이스 "
            "소프트웨어는 계정 주소로만 잔액을 대조해 트랜잭션 중 소유권 변경 가능성을 검증하지 않은 것이 원인이었습니다. "
            "회사는 추가 확인 로직과 불일치 발생 시 Solana 처리를 자동으로 일시 중지하는 안전장치를 추가했고, Solana "
            "재단·Crypto-ISAC·다른 거래소에 결함을 공유하고 수사기관과 자금 추적·회수를 진행 중입니다. 회사는 이 기법의 "
            "가장 이른 테스트가 2025년 5월 28일 라이브 Solana 네트워크에서 이뤄졌다고 밝혔습니다.")
        cb["vector"] = block(
            "Solana 입금 처리 버그 악용 — 잔액 0인 토큰 계정을 닫았다가 같은 주소를 공격자 소유로 다시 열어 가짜 입금 적립",
            uc, "2026-12-29")
        cb["cause"] = block(
            "Solana 토큰 계정 잔액을 주소로만 대조해 트랜잭션 내 계정 소유권 변경을 검증하지 않은 입금 처리 로직 결함(수정 배포됨)",
            uc, "2026-12-29")
        cb["impact"] = block(
            "코인베이스 법인 자금 약 8,750만 달러(2026-09-30 기준 현금성 자산 86억 달러의 약 1%). 54개 계정에 가짜 입금 298건 시도, "
            "42건(1,620만 달러) 적립 차단·약 1,100만 달러 역전, 재개 후 162건 거부. 고객 자금·계정과 코인베이스 시스템 비인가 접근은 없다고 발표",
            uc, "2026-12-29")
        cb["remediation"] = block(
            "버그 수정, 관련 계정 차단, 소유권 확인 로직 보강·불일치 시 Solana 처리 자동 일시 중지 안전장치 추가, "
            "Solana Foundation·Crypto-ISAC·거래소에 결함 공유, 수사기관과 자금 추적·회수 진행",
            uc, "2026-12-29")
        cb["incident_status"] = "대응 중"
        cb["incident_status_source_url"] = uc
        cb["incident_status_checked_on"] = TODAY
        cb["source_note"] = (
            "코인베이스 공식 블로그(2026-12-29) 원문을 직접 열람해 금액·타임라인·공격 기법·조치를 확인했습니다. "
            "2026-12-25 최초 보도(The Hacker News)의 최고보안책임자 X 게시글 인용 내용을 공식 자료로 보완했습니다.")
        cb["stages"] = [
            stage("occurred", "가짜 입금 적립·인출", "2026-12-25",
                  "07:45~08:19 UTC 가짜 입금 298건 적립 시도(54개 계정), 공격자 계정에서 인출", uc, "2026-12-25 07:45~08:19 UTC"),
            stage("detected", "자체 잔액 모니터링 탐지·Solana 동기화 중지", "2026-12-25",
                  "07:53 UTC 차이 탐지(첫 가짜 입금 8분 후), 08:05 UTC 인시던트 개시, 08:16 UTC Solana 동기화 중지", uc, "2026-12-25 07:53 UTC"),
            stage("contained", "수정 배포·Solana 처리 재개", "2026-12-25",
                  "09:09 UTC 수정 배포, 가짜 입금 적립 중단(42건·1,620만 달러 차단, 약 1,100만 달러 역전), Solana 처리 재개 후 추가 162건 거부", uc, "2026-12-25 09:09 UTC"),
            stage("disclosed", "최초 공개 — CSO 게시글·보도", "2026-12-25",
                  "최고보안책임자 X 게시글, The Hacker News 보도", "https://thehackernews.com/2026/12/hackers-exploit-coinbase-deposit.html"),
            stage("disclosed", "공식 블로그 상세 공개", "2026-12-29",
                  "금액(약 8,750만 달러)·타임라인·공격 기법·조치 상세 공개, Solana 재단·Crypto-ISAC·거래소 공유", uc),
        ]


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
