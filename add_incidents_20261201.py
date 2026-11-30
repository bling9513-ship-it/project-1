# -*- coding: utf-8 -*-
"""2026-12-01 보안사고 아카이브 확충: 11-27~11-30 원문 확인 사례 8건 추가.

추가 목록
  · krx-disclosure-2026      한국거래소 상장공시시스템 악성코드(138명) — 언론 보도(공식 확인 전)
  · kofia-2026               한국금융투자협회 외부 공격 시도·금감원 신고 — 언론 보도(공식 확인 전)
  · kt-skylife-2026          KT스카이라이프 업무시스템 비인가 접근(7만여 건) — 회사 공지 + 보도
  · jera-2026                일본 JERA 시스템 무단 접근(428건) — 회사 공지 1·2보
  · easydns-2026             easyDNS 내부 모니터링 시스템 침해(AWS 키·메일 해시) — 회사 공지
  · turnitin-2026            Turnitin 무단 접근(10-01~11-23) — CEO 서한
  · jagex-runescape-2026     Jagex(RuneScape) 시스템 침해 — 회사 공지 + 보도
  · bazaarvoice-dm-2026      Bazaarvoice 침해로 dm 주문 고객 정보 노출 — dm 보도자료

함께 반영
  · koreapost-internet-2026  피해 규모 73만여 명으로 확대(11-30 우정사업본부 발표) 반영
  · meta 설명·기준일 갱신
"""
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE_DIR, "incidents_data.json")
CHECKED = "2026-12-01"

# ── 근거 링크 ────────────────────────────────────────────────────────────────
KRX_YNA = "https://www.yna.co.kr/view/AKR20261130045651008"
KRX_BOAN = "https://www.boannews.com/news/articleView.html?idxno=147629"
KRX_DS = "https://www.dailysecu.com/news/articleView.html?idxno=209837"

KOFIA_DS = "https://www.dailysecu.com/news/articleView.html?idxno=209841"

SKY_NOTICE = "https://www.skylife.co.kr/center/notice?id=3345"
SKY_DS = "https://www.dailysecu.com/news/articleView.html?idxno=209852"

JERA_1 = "https://www.jera.co.jp/news/notice/20261129_2615"
JERA_2 = "https://www.jera.co.jp/news/notice/20261130_2616"
JERA_DS = "https://www.dailysecu.com/news/articleView.html?idxno=209840"

EASYDNS_BLOG = "https://easydns.com/blog/2026/11/27/easydns-data-breach/"
EASYDNS_BC = "https://www.bleepingcomputer.com/news/security/easydns-data-breach-exposes-customer-personal-info-aws-keys/"

TURNITIN_LETTER = ("https://helpcenter.turnitin.com/hc/en-us/articles/"
                   "50603173309197-Letter-from-Turnitin-CEO-Chris-Caren-to-customers-on-30-November-2026")
TURNITIN_BC = ("https://www.bleepingcomputer.com/news/security/"
               "turnitin-confirms-student-data-exposed-in-education-platform-breach/")

JAGEX_NEWS = "https://secure.runescape.com/m=news/november-28-downtime"
JAGEX_BC = ("https://www.bleepingcomputer.com/news/security/"
            "runescape-devs-warn-players-to-change-their-passwords-after-breach/")

DM_PR = ("https://newsroom.dm.de/pressreleases/"
         "cyberangriff-auf-grossen-internationalen-dienstleister-dm-informiert-kundinnen-und-kunden-3484428")
DM_BC = ("https://www.bleepingcomputer.com/news/security/"
         "german-drugstore-dm-discloses-bazaarvoice-customer-data-breach/")

POST_DS = "https://www.dailysecu.com/news/articleView.html?idxno=209858"
POST_GO = ("https://www.koreapost.go.kr/user/extra/kpost/99/1205/bbs/pressRelease/"
           "pressReleaseView/jsp/ExtraUser.do?bbsDataIdx=100102754")


def block(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


def stage(key, label, date, date_label, detail, url):
    return {"key": key, "label": label, "date": date, "date_label": date_label,
            "detail": detail, "source_url": url}


def src(label, url, date, kind):
    return {"label": label, "url": url, "date": date, "kind": kind}


def dates(occurred=None, occurred_p="unknown", discovered=None, discovered_p="unknown",
          disclosed=None, disclosed_p="unknown", decision=None, decision_p="unknown"):
    return {
        "occurred_date": occurred, "occurred_precision": occurred_p,
        "discovered_date": discovered, "discovered_precision": discovered_p,
        "disclosed_date": disclosed, "disclosed_precision": disclosed_p,
        "decision_date": decision, "decision_precision": decision_p,
    }


NEW = [
    {
        "incident_id": "krx-disclosure-2026",
        "org": "한국거래소(KRX)",
        "org_en": "Korea Exchange",
        "region": "domestic",
        "country": "KR",
        "industry": "증권·거래소(자본시장 인프라)",
        "case_number": None,
        "case_number_note": "사건번호는 공개되지 않았습니다. 거래소가 2026-11-30 홈페이지 공지로 밝힌 내용을 연합뉴스·보안뉴스·데일리시큐가 보도한 건입니다.",
        "vector_type": "system",
        "headline": "상장공시시스템에 악성코드 삽입 — 공시담당자 138명 이름·회사 전화번호 유출",
        "summary": "한국거래소는 2026년 11월 30일 홈페이지 공지를 통해 지난 11월 27일께 상장공시시스템(KIND)에 악성코드가 삽입돼 거래소가 등록·보유하던 개인정보 일부가 외부로 유출된 사실을 확인했다고 밝혔습니다. 유출 항목은 이름과 회사 전화번호 두 가지이며 정보주체 기준 138명입니다. 거래소는 고유식별정보·민감정보와 일반 투자자 개인정보는 이번 유출에 포함되지 않았다고 설명했습니다. 보도에 따르면 자료나 파일이 빠져나간 정황은 확인되지 않았고, 등록된 사용자의 이름과 회사 전화번호를 조회한 흔적이 발견된 수준입니다. 거래소는 이상을 인지한 직후 공격에 이용된 접근 경로를 차단하고 관련 로그를 보전했으며, 시스템 취약점을 점검·보완하고 침입탐지·방지 시스템을 통한 24시간 모니터링을 강화했습니다. 유출이 확인된 138명에게는 이메일 등으로 개별 통보를 진행하고 있습니다. 악성코드의 종류와 최초 침투 경로, 탐지까지 걸린 시간은 공개되지 않았고, 공시자료 유출·변조나 증권 거래시스템 침해의 근거도 아직 확인되지 않았습니다. 금융보안원·증권사·저축은행 등 금융권 침해사고가 잇따르는 가운데 자본시장 핵심 인프라에서 발생한 사고입니다.",
        "vector": block("상장공시시스템(KIND)에 악성코드가 삽입돼 등록된 공시담당자 정보가 유출(최초 침투 경로·악성코드 종류는 미공개)", KRX_DS, "2026-11-30"),
        "cause": block("침투 경로와 악용된 취약점은 공개되지 않음. 거래소는 취약점 점검·보완과 로그 보전을 진행", KRX_BOAN, "2026-11-30"),
        "impact": block("공시담당자 이름·회사 전화번호 2개 항목, 정보주체 기준 138명. 고유식별정보·민감정보·일반 투자자 정보는 미포함", KRX_YNA, "2026-11-30"),
        "remediation": block("접근 경로 차단·로그 보전·시스템 취약점 점검, IDS/IPS 24시간 모니터링 강화, 피해자 138명 개별 통보, 재발방지 대책 마련 예고", KRX_BOAN, "2026-11-30"),
        **dates(occurred="2026-11-27", occurred_p="day", disclosed="2026-11-30", disclosed_p="day"),
        "incident_status": "대응 중",
        "incident_status_source_url": KRX_DS,
        "incident_status_checked_on": CHECKED,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "거래소가 자사 홈페이지 공지로 밝힌 내용을 연합뉴스·보안뉴스·데일리시큐가 보도한 건입니다. 공지 원문 URL을 직접 확인하지 못해 언론 보도 근거로만 수록했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": KRX_YNA,
        "penalties": [],
        "stages": [
            stage("occurred", "상장공시시스템 악성코드 삽입", "2026-11-27", "2026-11-27께",
                  "상장공시시스템에 악성코드가 삽입돼 개인정보 일부 유출(보도 기준 '지난 27일께')", KRX_BOAN),
            stage("disclosed", "거래소 홈페이지 공지·개별 통보", "2026-11-30", "2026-11-30",
                  "이름·회사 전화번호 138명 유출 공지, 접근 경로 차단·취약점 점검·개별 통보 진행", KRX_YNA),
        ],
        "sources": [
            src("연합뉴스 — 거래소 상장공시시스템에 악성코드…138명 개인정보 유출", KRX_YNA, "2026-11-30", "언론"),
            src("보안뉴스 — 한국거래소, 상장공시시스템 뚫려 138명 개인정보 유출", KRX_BOAN, "2026-11-30", "언론"),
            src("데일리시큐 — 한국거래소 해킹…상장공시시스템에 악성코드 삽입, 138명 개인정보 유출", KRX_DS, "2026-11-30", "언론"),
        ],
    },
    {
        "incident_id": "kofia-2026",
        "org": "한국금융투자협회",
        "org_en": "Korea Financial Investment Association",
        "region": "domestic",
        "country": "KR",
        "industry": "금융 협회(자본시장 인프라)",
        "case_number": None,
        "case_number_note": "사건번호는 없습니다. 2026-11-30 데일리시큐 단독 보도로 확인된 공격 시도 건입니다.",
        "vector_type": "system",
        "headline": "외부 해킹 공격 시도 확인·금감원 신고 — 시스템 침해·개인정보 유출 여부는 미확인",
        "summary": "한국금융투자협회가 2026년 11월 27일부터 주말 사이에 외부 해킹 공격 시도를 확인하고 금융감독원에 신고했다고 11월 30일 보도됐습니다. 협회는 시스템 전반에 대한 보안점검을 진행하고 있으며, 실제 시스템 침해와 개인정보 유출 여부는 아직 확인되지 않았다고 밝혔습니다. 공격에 인공지능(AI) 기술이 활용됐을 가능성이 제기됐지만 기술적 근거는 공개되지 않았고, 공격 대상 시스템과 최초 침투 시도 경로, 악용된 취약점, 비인가 접근 성공 여부도 확인되지 않았습니다. 협회는 채권정보센터, 자본시장통계시스템(FREESIS), 한국장외주식시장(K-OTC), 펀드 통계시스템, 전자공시서비스(DIS) 등 금융투자회사·투자자 대상 정보시스템을 운영하고 있어 어느 시스템이 표적이 됐는지가 조사 핵심으로 꼽힙니다. 공격 시기가 한국거래소 상장공시시스템 침해(11월 27일)와 겹치지만 두 사건의 연관성은 확인되지 않았습니다.",
        "vector": block("협회 정보시스템에 대한 외부 해킹 공격 시도(대상 시스템·침투 경로 미확인)", KOFIA_DS, "2026-11-30"),
        "cause": block("공격 기법·악용 취약점·비인가 접근 성공 여부 모두 미확인", KOFIA_DS, "2026-11-30"),
        "impact": block("시스템 침해와 개인정보 유출 여부 미확인 — 보안점검·조사 진행 중", KOFIA_DS, "2026-11-30"),
        "remediation": block("금융감독원 신고, 시스템 전반 보안점검 진행", KOFIA_DS, "2026-11-30"),
        **dates(occurred="2026-11-27", occurred_p="day", disclosed="2026-11-30", disclosed_p="day"),
        "incident_status": "대응 중",
        "incident_status_source_url": KOFIA_DS,
        "incident_status_checked_on": CHECKED,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "데일리시큐 단독 보도 한 건으로 확인된 공격 '시도' 사건입니다. 실제 침해나 정보 유출은 확인되지 않았으므로 사고 확정 전 보도 단계로 구분합니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": KOFIA_DS,
        "penalties": [],
        "stages": [
            stage("occurred", "외부 해킹 공격 시도", "2026-11-27", "2026-11-27~주말",
                  "11월 27일부터 주말 사이 외부 해킹 공격 시도 확인", KOFIA_DS),
            stage("disclosed", "금감원 신고·보도", "2026-11-30", "2026-11-30",
                  "금융감독원 신고 후 시스템 전반 보안점검 착수, 침해·유출 여부는 미확인", KOFIA_DS),
        ],
        "sources": [
            src("데일리시큐 — 한국거래소 이어 금융투자협회도 해킹 공격…금감원 신고, 피해 여부 조사", KOFIA_DS, "2026-11-30", "언론"),
        ],
    },
    {
        "incident_id": "kt-skylife-2026",
        "org": "KT스카이라이프(주)",
        "org_en": "KT Skylife Co., Ltd.",
        "region": "domestic",
        "country": "KR",
        "industry": "위성방송·통신",
        "case_number": None,
        "case_number_note": "사건번호는 공개되지 않았습니다. 회사 공지(2026-11-30)와 데일리시큐 보도로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "업무시스템 비인가 접근 — 고객관리번호·휴대전화번호 7만여 건 유출",
        "summary": "KT스카이라이프는 2026년 11월 30일 홈페이지 공지에서 2026년 11월 27일 업무시스템에 대한 외부의 비인가 접근이 발생해 일부 고객의 개인정보가 유출된 사실을 확인했다고 밝혔습니다. 유출 항목은 고객관리번호와 휴대전화번호이며, 일부 고객은 이름 끝 글자와 시·군·구·동 이하 상세주소가 마스킹된 상태로 포함됐습니다. 보도에 따르면 유출 규모는 고객관리번호·휴대전화번호 약 7만 건이고, 성명·주소는 약 50건입니다. 회사는 유출 정황을 인지한 직후 비인가 접속을 차단하고 보호조치를 강화했으며 집중 모니터링을 시행하고 있습니다. 개인정보보호위원회 등 관계기관에 신고했고, 홈페이지에 개인정보 유출 내역 조회 서비스를 열어 고객이 직접 확인할 수 있게 했습니다. 최초 침투 경로와 실제 피해 인원(중복 제외), 공격자의 접근 기간은 아직 공개되지 않았습니다.",
        "vector": block("업무시스템에 대한 외부 비인가 접근(침투 경로는 미공개)", SKY_NOTICE, "2026-11-30"),
        "cause": block("최초 침투 경로·악용 취약점 미공개 — 외부 노출 시스템 취약점, 탈취 계정, 협력사 경유 가능성 조사 중", SKY_DS, "2026-11-30"),
        "impact": block("고객관리번호·휴대전화번호 약 7만 건, 일부(약 50건) 고객의 마스킹된 성명·주소", SKY_DS, "2026-11-30"),
        "remediation": block("비인가 접속 차단·보호조치 강화·집중 모니터링, 개인정보위 등 신고, 유출 내역 조회 서비스·전담 고객센터 운영", SKY_NOTICE, "2026-11-30"),
        **dates(occurred="2026-11-27", occurred_p="day", disclosed="2026-11-30", disclosed_p="day"),
        "incident_status": "대응 중",
        "incident_status_source_url": SKY_NOTICE,
        "incident_status_checked_on": CHECKED,
        "evidence_level": "official",
        "source_note": "회사 공지 원문과 데일리시큐 보도를 대조했습니다. 공지에는 유출 건수가 없어 규모는 보도 기준으로 적었습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": SKY_NOTICE,
        "penalties": [],
        "stages": [
            stage("occurred", "업무시스템 비인가 접근", "2026-11-27", "2026-11-27",
                  "업무시스템에 외부 비인가 접근, 고객 개인정보 유출", SKY_NOTICE),
            stage("disclosed", "공지·개인정보위 신고·조회 서비스 개설", "2026-11-30", "2026-11-30",
                  "홈페이지 사과·안내 공지, 개인정보위 등 신고, 유출 내역 조회 페이지 개설", SKY_DS),
        ],
        "sources": [
            src("KT스카이라이프 공지 — 고객 개인정보 유출에 대한 사과 및 안내", SKY_NOTICE, "2026-11-30", "공식"),
            src("데일리시큐 — KT스카이라이프 해킹…고객 휴대전화번호·관리번호 7만여 건 유출", SKY_DS, "2026-11-30", "언론"),
        ],
    },
    {
        "incident_id": "jera-2026",
        "org": "주식회사 JERA",
        "org_en": "JERA Co., Inc.",
        "region": "overseas",
        "country": "JP",
        "industry": "발전·에너지",
        "case_number": None,
        "case_number_note": "사건번호는 없습니다. JERA가 2026-11-29·11-30 게시한 '당사 시스템への不正アクセスによる情報の流出' 1·2보로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "시스템 무단 접근으로 보유정보 428건 유출 — 발전·전력 공급 영향은 없어",
        "summary": "일본 발전회사 JERA는 2026년 11월 29일 '자사 시스템에 대한 부정 접근에 의한 정보 유출(제1보)'를 게시하고, 11월 28일 오후 11시경 자사가 이용하는 시스템에 대한 부정 접근으로 보유 정보 일부(모두 428건)가 외부로 유출된 것을 확인했다고 밝혔습니다. 이 사안으로 인한 시스템 장애나 발전설비 운전, 전력 공급에 대한 영향은 없다고 설명했습니다. 11월 30일 제2보에서는 전력의 안정 공급과 발전소 운전에 중대한 영향을 미치는 정보의 유출은 확인되지 않았고, 메일 주소와 거래처 관련 정보가 일부 포함됐을 가능성을 확인 중이며, 신용카드 등 개인 금전거래 정보의 유출은 확인되지 않았다고 밝혔습니다. 유출 정보의 구체적 내용과 영향 범위, 최초 침입 시점, 피해 인원은 아직 공개되지 않았습니다.",
        "vector": block("자사가 이용하는 시스템에 대한 부정 접근으로 보유정보 428건 유출", JERA_1, "2026-11-29"),
        "cause": block("최초 침입 시점과 수법은 미공개 — 조사 진행 중", JERA_1, "2026-11-29"),
        "impact": block("보유정보 428건. 메일 주소·거래처 정보 일부 포함 가능성, 금융거래 정보 유출은 미확인. 발전·전력 공급 영향 없음", JERA_2, "2026-11-30"),
        "remediation": block("부정 접근 확인 직후 피해 확대 방지 조치, 추가 조사 결과 공지 예고", JERA_1, "2026-11-29"),
        **dates(occurred="2026-11-28", occurred_p="day", discovered="2026-11-28", discovered_p="day",
                 disclosed="2026-11-29", disclosed_p="day"),
        "incident_status": "대응 중",
        "incident_status_source_url": JERA_2,
        "incident_status_checked_on": CHECKED,
        "evidence_level": "official",
        "source_note": "JERA 공식 사이트의 제1보(2026-11-29)·제2보(2026-11-30) 원문과 데일리시큐 보도를 대조했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": JERA_1,
        "penalties": [],
        "stages": [
            stage("occurred", "시스템 부정 접근으로 정보 유출 확인", "2026-11-28", "2026-11-28 23:00경",
                  "11월 28일 오후 11시경 부정 접근에 따른 정보 유출(428건) 확인", JERA_1),
            stage("disclosed", "제1보 게시", "2026-11-29", "2026-11-29",
                  "정보 유출 428건·전력 공급 영향 없음 공지, 피해 확대 방지 조치", JERA_1),
            stage("disclosed", "제2보 게시", "2026-11-30", "2026-11-30",
                  "메일 주소·거래처 정보 포함 가능성 확인 중, 금융거래 정보 유출은 미확인", JERA_2),
        ],
        "sources": [
            src("JERA — 당사 시스템への不正アクセスによる情報の流出（第一報）", JERA_1, "2026-11-29", "공식"),
            src("JERA — 당사 시스템への不正アクセスによる情報の流出（第二報）", JERA_2, "2026-11-30", "공식"),
            src("데일리시큐 — 일본 발전사 제라, 시스템 무단 접근으로 정보 428건 유출", JERA_DS, "2026-11-30", "언론"),
        ],
    },
    {
        "incident_id": "easydns-2026",
        "org": "easyDNS Technologies Inc.",
        "org_en": "easyDNS Technologies Inc.",
        "region": "overseas",
        "country": "CA",
        "industry": "도메인 등록·DNS·메일 호스팅",
        "case_number": None,
        "case_number_note": "사건번호는 없습니다. easyDNS가 2026-11-27 게시한 침해 공지와 BleepingComputer 보도로 확인한 건입니다.",
        "vector_type": "web",
        "headline": "내부 모니터링 시스템 침해로 고객 정보·AWS 키 유출 — 약 10만 명에 통지",
        "summary": "캐나다 도메인 등록·DNS 사업자 easyDNS는 2026년 11월 27일 공지에서 같은 주 초 공격자가 자사 AWS 계정에 무단 로그인해 일부 고객의 개인정보와 AWS 키를 탈취했다고 밝혔습니다. 대표에 따르면 11월 25일 오전 내부 모니터링 시스템을 통해 침입해 여러 서버에서 명령을 실행할 수 있는 관리 기능을 악용했고, 같은 날 고객 데이터베이스 테이블을 복사하고 AWS API 키를 읽었습니다. 11월 26일 아침 고객들이 AWS 키가 무단 사용된다고 신고해 인지했으며, 오후 5시(ET)경 포렌식으로 침입 지점을 확인해 차단하고 공격을 역분석한 결과 침해 범위가 AWS 키를 넘어선 것을 확인했습니다. 회사는 11월 26일 약 550개 고객(BYOK 키 약 600개)과 자사 AWS 계정의 서브계정 키 150개를, 11월 27일에는 활성 사용자 약 10만 명에게 통지했습니다. 노출 정보는 고객별로 이름·이메일·주소·전화·팩스 번호, 제한적 청구 정보(신용카드 끝 4자리·유효기간·우편번호 등), easyMail 우편함 28,941개(도메인 14,780개)의 비밀번호 해시, 비활성 계정의 발신 SMTP 비밀번호 6,413건이 담긴 레거시 파일입니다. easyMail 비밀번호 해시는 SHA256이지만 솔트가 없어 크래킹에 취약했습니다. 신용카드 번호, easyDNS 계정 비밀번호, REST API 키는 탈취되지 않았다고 밝혔습니다. 회사는 전 고객에게 다음 로그인 시 비밀번호 재설정을 강제하고 AWS 키 교체를 권고했으며, 11월 30일부터 easyMail 해시를 SHA512-CRYPT·고유 솔트·5만 라운드로 전환했습니다.",
        "vector": block("내부 모니터링 시스템 침해로 서버 관리 기능 악용 → 고객 DB 테이블 복사·AWS API 키 열람(2026-11-25)", EASYDNS_BC, "2026-11-30"),
        "cause": block("내부 모니터링 시스템이 서버 명령 실행 권한을 제공한 점, easyMail 비밀번호 해시가 솔트 없는 SHA256이었던 점", EASYDNS_BLOG, "2026-11-27"),
        "impact": block("활성 사용자 약 10만 명 통지. 이름·이메일·주소·연락처·제한적 청구정보, easyMail 우편함 28,941개 비밀번호 해시, 비활성 계정 SMTP 비밀번호 6,413건, 고객 BYOK 키 약 600개·서브계정 키 150개", EASYDNS_BC, "2026-11-30"),
        "remediation": block("침입 경로 차단·모니터링 시스템 오프라인, 전 고객 비밀번호 재설정 강제, AWS 키 교체 권고, easyMail 해시 SHA512-CRYPT(고유 솔트·5만 라운드) 전환", EASYDNS_BLOG, "2026-11-27"),
        **dates(occurred="2026-11-25", occurred_p="day", discovered="2026-11-26", discovered_p="day",
                 disclosed="2026-11-27", disclosed_p="day"),
        "incident_status": "대응 중",
        "incident_status_source_url": EASYDNS_BLOG,
        "incident_status_checked_on": CHECKED,
        "evidence_level": "official",
        "source_note": "easyDNS 공지 원문과 BleepingComputer 보도를 대조했습니다. 공지 게시일은 2026-11-27입니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": EASYDNS_BLOG,
        "penalties": [],
        "stages": [
            stage("occurred", "내부 모니터링 시스템 침해·DB 복사", "2026-11-25", "2026-11-25 오전",
                  "내부 모니터링 시스템 경유 침입, 고객 DB 테이블 복사·AWS API 키 열람", EASYDNS_BC),
            stage("discovered", "고객 신고로 인지·당일 차단", "2026-11-26", "2026-11-26",
                  "고객의 AWS 키 무단 사용 신고로 인지, 오후 5시(ET)경 침입 지점 확인·차단", EASYDNS_BC),
            stage("disclosed", "침해 공지·고객 통지", "2026-11-27", "2026-11-27",
                  "활성 사용자 약 10만 명 통지, 비밀번호 재설정·AWS 키 교체 권고", EASYDNS_BLOG),
        ],
        "sources": [
            src("easyDNS — easyDNS data breach (공지)", EASYDNS_BLOG, "2026-11-27", "공식"),
            src("BleepingComputer — easyDNS data breach exposes customer personal info, AWS keys", EASYDNS_BC, "2026-11-30", "언론"),
        ],
    },
    {
        "incident_id": "turnitin-2026",
        "org": "Turnitin, LLC",
        "org_en": "Turnitin, LLC",
        "region": "overseas",
        "country": "US",
        "industry": "교육 기술(표절 검사)",
        "case_number": None,
        "case_number_note": "사건번호는 없습니다. Turnitin CEO가 2026-11-23·11-30 고객에게 보낸 서한으로 확인한 건입니다.",
        "vector_type": "web",
        "headline": "10월 1일~11월 23일 무단 접근 — 이용자 이름·이메일 일부 노출, 제출 과제물은 미확인",
        "summary": "교육 기술 기업 Turnitin은 2026년 11월 23일 고객에게 자사 고객 대면 시스템에서 무단 활동을 확인해 사고 대응 계획을 가동하고 외부 보안 전문가와 조사에 착수했으며 수사기관·규제기관에 신고했다고 알렸습니다. 11월 30일 CEO 서한에서는 2026년 10월 1일부터 11월 23일까지 Similarity, SimCheck, iThenticate, Turnitin Feedback Studio 등 무결성 제품을 지원하는 일부 시스템에 무단 접근이 있었고, 조사 결과 특정 애플리케이션 기능의 취약점이 악용된 것을 확인해 공격 경로를 식별하고 차단 조치를 검증했다고 밝혔습니다. 노출 가능 정보는 해당 기관 이용자 일부의 이름과 이메일 주소 등 계정 정보로 제한되며, 논문 등 학생 제출물에 접근한 정황은 없다고 했습니다. ExamSoft, Gradescope, LiftUpp, ProctorExam은 영향받지 않았고, 고객 대면 시스템은 정부 발급 신분증 정보나 기관 재무 정보를 수집하지 않는다고 설명했습니다. 회사는 Kroll을 조사에 투입했고 12월 14일까지 기관별 통지서를, 2027년 1월 8일까지 개별 통보 위임 여부 결정 기한을 안내했습니다. 전체 영향 이용자 수는 공개되지 않았습니다.",
        "vector": block("무결성 제품 지원 시스템의 애플리케이션 기능 취약점 악용(2026-10-01~11-23)", TURNITIN_LETTER, "2026-11-30"),
        "cause": block("특정 애플리케이션 기능의 취약점 악용 — 공격 경로 식별·차단 조치 검증 완료", TURNITIN_LETTER, "2026-11-30"),
        "impact": block("이용자 일부의 이름·이메일 주소 등 계정 정보 노출 가능. 제출물(논문 등) 접근 정황 없음. 전체 규모 미공개", TURNITIN_LETTER, "2026-11-30"),
        "remediation": block("사고 대응 계획 가동·외부 전문가(Kroll) 조사, 취약점 조치·차단 검증, 수사·규제기관 신고, 12-14 기관별 통지·2027-01-08 개별 통보 위임 기한 안내", TURNITIN_LETTER, "2026-11-30"),
        **dates(occurred="2026-10-01", occurred_p="day", disclosed="2026-11-23", disclosed_p="day"),
        "incident_status": "복구 확인",
        "incident_status_source_url": TURNITIN_LETTER,
        "incident_status_checked_on": CHECKED,
        "evidence_level": "official",
        "source_note": "Turnitin 고객센터에 게시된 CEO 서한(11-23자·11-30자)과 BleepingComputer 보도를 대조했습니다.",
        "regulatory_status": "조사",
        "regulatory_status_source_url": TURNITIN_LETTER,
        "penalties": [],
        "stages": [
            stage("occurred", "무단 접근 시작", "2026-10-01", "2026-10-01",
                  "무결성 제품 지원 시스템에 대한 무단 접근 시작(11월 23일까지 지속)", TURNITIN_LETTER),
            stage("disclosed", "고객 공지·조사 착수", "2026-11-23", "2026-11-23",
                  "무단 활동 확인, 사고 대응 계획 가동·외부 전문가 조사·수사기관 신고", TURNITIN_LETTER),
            stage("disclosed", "CEO 서한으로 범위·조치 공지", "2026-11-30", "2026-11-30",
                  "노출 정보는 이름·이메일 일부, 제출물 미접근, 취약점 조치·차단 검증, 12-14 기관 통지 예고", TURNITIN_LETTER),
        ],
        "sources": [
            src("Turnitin — Letter from CEO Chris Caren to customers (2026-11-30)", TURNITIN_LETTER, "2026-11-30", "공식"),
            src("BleepingComputer — Turnitin confirms student data exposed in education platform breach", TURNITIN_BC, "2026-11-30", "언론"),
        ],
    },
    {
        "incident_id": "jagex-runescape-2026",
        "org": "Jagex Ltd",
        "org_en": "Jagex Ltd",
        "region": "overseas",
        "country": "GB",
        "industry": "게임",
        "case_number": None,
        "case_number_note": "사건번호는 없습니다. Jagex가 2026-11-28 게임 공지로 알린 내용과 BleepingComputer 보도로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "Jagex 시스템 침해 — 이메일·인증 토큰·해시 비밀번호 노출, 결제정보는 확인 안 돼",
        "summary": "RuneScape와 Old School RuneScape를 운영하는 영국 게임 개발사 Jagex는 2026년 11월 28일 주말 공지에서 일부 시스템에 대한 무단 접근을 탐지했고 공격자가 이메일 주소, 인증기 토큰 정보, 해시된 비밀번호에 접근했을 수 있다고 이용자에게 알렸습니다. 회사는 예방 조치로 로그인 서버를 즉시 오프라인으로 전환하고 모든 인증 토큰을 재설정했으며, 다음 로그인 시 연결된 Jagex 계정 이메일로 인증 코드를 받도록 했습니다. 이어 진행된 조사에서 게임 정보, 결제 정보, 그 밖의 민감 정보가 노출됐다는 증거는 발견되지 않았다고 밝혔습니다. 로그인 서버와 게임 접속은 복구됐고, 회사는 비밀번호 변경과 다중인증(MFA) 재설정, 노출된 이메일을 노린 피싱 주의를 당부했습니다. 유출 규모와 최초 침해 시점은 공개되지 않았습니다.",
        "vector": block("일부 시스템에 대한 무단 접근 탐지 — 로그인 서버 오프라인·인증 토큰 전면 재설정", JAGEX_NEWS, "2026-11-28"),
        "cause": block("침투 경로·악용 취약점은 공개되지 않음", JAGEX_BC, "2026-11-30"),
        "impact": block("이메일 주소·인증기 토큰 정보·해시된 비밀번호 접근 가능성. 게임 정보·결제 정보 노출 증거 없음. 규모 미공개", JAGEX_BC, "2026-11-30"),
        "remediation": block("로그인 서버 오프라인·인증 토큰 전면 재설정, 비밀번호 변경·MFA 재설정 권고, 피싱 주의 안내, 추가 조사·보상(Make Good) 예고", JAGEX_NEWS, "2026-11-28"),
        **dates(disclosed="2026-11-28", disclosed_p="day"),
        "incident_status": "복구 확인",
        "incident_status_source_url": JAGEX_NEWS,
        "incident_status_checked_on": CHECKED,
        "evidence_level": "official",
        "source_note": "Jagex 게임 공지(2026-11-28)와 BleepingComputer 보도를 대조했습니다. 발생·인지 시점은 공개되지 않아 비웠습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": JAGEX_NEWS,
        "penalties": [],
        "stages": [
            stage("disclosed", "무단 접근 공지·로그인 서버 차단", "2026-11-28", "2026-11-28",
                  "무단 접근 탐지 공지, 로그인 서버 오프라인·인증 토큰 재설정", JAGEX_NEWS),
            stage("recovered", "로그인 서버 복구·조사 결과 안내", "2026-11-30", "2026-11-30",
                  "게임 접속 복구, 게임·결제 정보 노출 증거 없음, 비밀번호 변경·MFA 재설정 권고", JAGEX_BC),
        ],
        "sources": [
            src("RuneScape — November 28 downtime (Jagex 공지)", JAGEX_NEWS, "2026-11-28", "공식"),
            src("BleepingComputer — RuneScape dev discloses breach, warns players to change passwords", JAGEX_BC, "2026-11-30", "언론"),
        ],
    },
    {
        "incident_id": "bazaarvoice-dm-2026",
        "org": "dm-drogerie markt GmbH + Co. KG (공급사 Bazaarvoice)",
        "org_en": "dm-drogerie markt (vendor: Bazaarvoice, Inc.)",
        "region": "overseas",
        "country": "DE",
        "industry": "유통(드러그스토어)",
        "case_number": None,
        "case_number_note": "사건번호는 없습니다. dm 보도자료(2026-11-29)와 BleepingComputer 보도로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "리뷰 서비스 Bazaarvoice 침해로 주문 고객 이름·이메일·주문정보 노출",
        "summary": "독일 드러그스토어 dm-drogerie markt는 2026년 11월 29일 보도자료에서 상품 리뷰 서비스 공급사 Bazaarvoice가 사이버 공격을 받아, 2026년 10월 15일부터 22일까지 무단 접근으로 저장된 데이터가 탈취됐고 독일에서 온라인 주문한 자사 고객 정보도 포함됐다고 밝혔습니다. Bazaarvoice는 11월 27일에서 28일로 넘어가는 밤에 이 사실을 dm에 통보했습니다. 노출 항목은 이름, 이메일 주소, 주문번호, 주문금액이며 비밀번호와 결제정보는 포함되지 않았고 어떤 상품을 샀는지도 데이터로는 알 수 없다고 설명했습니다. dm 자체 시스템은 공격받지 않았고, 영향은 독일을 넘어 다른 국가 법인 고객에게도 미칩니다. 독일에서는 이름만, 오스트리아와 체코에서는 성까지 노출됐습니다. dm은 감독당국에 통보하고 모든 국가에서 영향 고객에게 개별 이메일을 보내고 있으며, Bazaarvoice에 완전한 원인 규명을 요구하고 형사 고발도 검토하고 있습니다. 데이터 오용 징후는 아직 없습니다. 같은 침해로 뉴질랜드 전자제품 유통사 Noel Leeming도 영향 사실을 공지했고, Bazaarvoice는 아직 자체 공지를 내지 않아 전체 영향 규모는 알려지지 않았습니다.",
        "vector": block("리뷰 서비스 공급사 Bazaarvoice 시스템에 2026-10-15~10-22 무단 접근(공급망 경유 침해)", DM_PR, "2026-11-29"),
        "cause": block("Bazaarvoice 측 침투 경로는 공개되지 않음 — 공급사가 접근 차단 후 전문가와 조사 중", DM_PR, "2026-11-29"),
        "impact": block("dm 온라인 주문 고객의 이름·이메일·주문번호·주문금액. 비밀번호·결제정보 미포함. 독일은 이름만, 오스트리아·체코는 성 포함", DM_PR, "2026-11-29"),
        "remediation": block("공급사 접근 차단, 감독당국 통보, 영향 고객 개별 이메일 통지, Bazaarvoice에 원인 규명 요구·형사 고발 검토", DM_PR, "2026-11-29"),
        **dates(occurred="2026-10-15", occurred_p="day", discovered="2026-11-28", discovered_p="day",
                 disclosed="2026-11-29", disclosed_p="day"),
        "incident_status": "대응 중",
        "incident_status_source_url": DM_PR,
        "incident_status_checked_on": CHECKED,
        "evidence_level": "official",
        "source_note": "dm 보도자료 원문과 BleepingComputer 보도를 대조했습니다. 침해는 공급사 Bazaarvoice에서 발생했고 dm은 영향받은 고객사입니다.",
        "regulatory_status": "조사",
        "regulatory_status_source_url": DM_PR,
        "penalties": [],
        "stages": [
            stage("occurred", "Bazaarvoice 시스템 무단 접근", "2026-10-15", "2026-10-15~10-22",
                  "리뷰 서비스 공급사 Bazaarvoice 시스템에 무단 접근, 주문 관련 데이터 탈취", DM_PR),
            stage("discovered", "공급사가 dm에 통보", "2026-11-28", "2026-11-28 밤",
                  "Bazaarvoice가 11월 27일에서 28일로 넘어가는 밤 dm에 침해 사실 통보", DM_PR),
            stage("disclosed", "보도자료·고객 통지", "2026-11-29", "2026-11-29",
                  "dm 보도자료 공개, 감독당국 통보·영향 고객 개별 이메일 통지", DM_PR),
        ],
        "sources": [
            src("dm-drogerie markt — Cyberangriff auf großen internationalen Dienstleister: dm informiert Kundinnen und Kunden", DM_PR, "2026-11-29", "공식"),
            src("BleepingComputer — German drugstore dm discloses Bazaarvoice customer data breach", DM_BC, "2026-11-30", "언론"),
        ],
    },
]


def update_koreapost(data):
    """인터넷우체국: 11-30 우정사업본부 발표로 피해 규모가 73만여 명으로 확대된 사실 반영."""
    for inc in data["incidents"]:
        if inc["incident_id"] != "koreapost-internet-2026":
            continue
        inc["headline"] = "인터넷우체국 배달장소 변경서비스 해킹 — 8일간 약 73만 명 정보 유출"
        inc["summary"] = (
            inc["summary"].rstrip()
            + " 이후 우정사업본부는 2026년 11월 30일 공격 기간(11월 17일~24일) 전체에 대한 조사 결과 "
              "약 73만 명의 개인정보가 유출된 것으로 파악됐다고 밝혔습니다. 처음 발표한 11만3,855명(하루치 분석)의 약 6.4배로, "
              "새로운 공격이 아니라 기존 사고의 피해 범위가 추가로 확인된 것입니다. 유출 정보는 등기우편물 발송인·수취인의 이름·주소·전화번호이며 "
              "금융정보는 포함되지 않았습니다."
        )
        inc["impact"] = block(
            "등기우편물 발송인·수취인 이름·주소·전화번호 — 2026-11-30 우정사업본부 발표 기준 약 73만 명(최초 발표 11만3,855명의 약 6.4배)",
            POST_DS, "2026-11-30")
        inc["stages"].append(stage(
            "disclosed", "피해 규모 73만여 명으로 확대 발표", "2026-11-30", "2026-11-30",
            "8일간 피해 내역 전체 조사 결과 약 73만 명 유출 확인(최초 11만3,855명의 6.4배)", POST_DS))
        inc["stages"].sort(key=lambda s: s.get("date") or "")
        if not any(s.get("url") == POST_DS for s in inc.get("sources") or []):
            inc.setdefault("sources", []).append(
                src("데일리시큐 — 인터넷우체국 해킹, 개인정보 유출 73만여 명으로 확대", POST_DS, "2026-11-30", "언론"))
        inc["incident_status"] = "대응 중"
        inc["incident_status_source_url"] = POST_DS
        inc["incident_status_checked_on"] = CHECKED


def update_meta(data):
    meta = data["meta"]
    incidents = data["incidents"]
    total = len(incidents)
    breach = sum(1 for i in incidents if i.get("incident_category", "breach") == "breach")
    reg = sum(1 for i in incidents if i.get("incident_category") == "regulatory")
    dom = sum(1 for i in incidents if i.get("region") == "domestic")
    ovs = sum(1 for i in incidents if i.get("region") == "overseas")
    meta["description"] = (
        "기관·기업 공지와 공시, 교차 확인한 보도로 확인된 국내외 침해사고 %d건과 규제·이전 위반 사례 %d건"
        "(합계 %d건, 국내 %d건·해외 %d건), 그리고 일일 공시 수집 결과를 함께 보는 아카이브."
        % (breach, reg, total, dom, ovs)
    )
    note = meta["curated_note"]
    note = note.replace("수록 217건은 2026-11-30까지", "수록 %d건은 2026-12-01까지" % total)
    meta["curated_note"] = note
    meta["curated_checked_on"] = "2026-12-01"


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)
    existing = {i["incident_id"] for i in data["incidents"]}
    added = []
    for inc in NEW:
        if inc["incident_id"] in existing:
            print("  (이미 있음) %s" % inc["incident_id"])
            continue
        data["incidents"].append(inc)
        added.append(inc["incident_id"])
    update_koreapost(data)
    update_meta(data)
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("추가 %d건: %s" % (len(added), ", ".join(added)))
    print("합계 %d건" % len(data["incidents"]))


if __name__ == "__main__":
    main()
