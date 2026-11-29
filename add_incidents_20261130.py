# -*- coding: utf-8 -*-
"""2026-11-30 일일 수집에서 새로 포착한 보안사고·규제 사례 15건을 incidents_data.json에 추가한다.

수록 원칙
  - 2026-11-30에 원문(기업·기관 공지, 규제기관 결정 요약, 언론 보도)을 직접 열람해
    확인한 사실만 담는다. 기사 문장을 옮기지 않고 확인된 사실만 자체 문장으로 정리한다.
  - 기업·기관 공지나 규제기관 문서가 있으면 '공식' 근거로, 없으면 교차 확인한 언론 보도를
    '언론' 근거로 단다. 원문에 없는 날짜·규모는 비우고 '미확인'으로 둔다.
  - 아직 처분 전인 사건은 regulatory_status '미확인', penalties 는 빈 목록으로 둔다.

이 스크립트는 한 번만 실행한다(이미 있는 incident_id는 건너뛴다).
"""
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE_DIR, "incidents_data.json")
CHECKED = "2026-11-30"

# ── 근거 링크 ────────────────────────────────────────────────────────────────
SUNCHANG = "https://www.dailysecu.com/news/articleView.html?idxno=209831"
KLA = "https://www.dailysecu.com/news/articleView.html?idxno=209827"
NAONOW = "https://www.dailysecu.com/news/articleView.html?idxno=209829"
SAMPRO = "https://www.dailysecu.com/news/articleView.html?idxno=209826"
SUHYUP = "https://www.boannews.com/news/articleView.html?idxno=147600"
NB_JAPAN = "https://company.newbalance.jp/press/2026/p-74134"
NB_BC = "https://www.bleepingcomputer.com/news/security/new-balance-japan-suffers-breach-exposing-37-million-customer-records/"
KARTE_1120 = "https://plaid.co.jp/news/20261120/"
KARTE_1113 = "https://plaid.co.jp/news/20261113/"
SAP_BC = "https://www.bleepingcomputer.com/news/security/sap-confirms-security-incident-after-suspicious-github-activity/"
BSX_BC = "https://www.bleepingcomputer.com/news/security/new-boston-scientific-data-breach-exposes-personal-medical-info/"
META_IT = "https://www.edpb.europa.eu/news/italian-dpa-fines-meta-eur-805-million-for-unlawful-access-to-facebook-users-photo-galleries_en"
MTCH_IE = "https://www.edpb.europa.eu/news/irish-data-protection-commission-fines-mtch-eur-11-million-following-inquiry-into-tinder-users_en"
SOCIAL_GARDEN = "https://www.edpb.europa.eu/news/the-norwegian-data-protection-authority-fines-social-garden-as-for-publishing-personal-data_en"
RADIOLOGY = "https://www.edpb.europa.eu/news/italian-dpa-fines-radiology-centre-and-it-provider-a-combined-eur-28-000-for-exposing-patient_en"
TECHPARTNER = "https://www.edpb.europa.eu/news/italian-dpa-fines-a-company-eur-25-500-over-employee-access-rights-and-corporate-email_en"
BIZ_SCHOOL = "https://www.edpb.europa.eu/news/italian-dpa-fines-business-school-eur-8-000-for-unlawful-telemarketing-and-failure-to-handle_en"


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
    # ── 국내 침해사고(언론 보도 단계) ─────────────────────────────────────────
    {
        "incident_id": "sunchang-library-2026",
        "org": "전북 순창군립도서관",
        "org_en": "Sunchang County Library",
        "region": "domestic",
        "country": "KR",
        "industry": "공공·도서관",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다(데일리시큐 보도 2026-11-29 기준).",
        "vector_type": "web",
        "headline": "도서관리시스템 해킹으로 이용자 7,000여 건 개인정보 유출 — 홈페이지 변조",
        "summary": "전북 순창군립도서관의 도서관리시스템이 해킹당해 이용자 개인정보 7,000여 건이 유출된 것으로 2026년 11월 28일 보도됐습니다. 보도에 따르면 사고는 11월 25일 발생했고, 성명·생년월일·연락처·이메일·주소 등이 유출됐습니다. 공격자는 홈페이지 변조 화면에 'Hacked by KRRK' 문구와 텔레그램 채널 'No KR No FUN' 주소를 게시했지만, 변조 화면만으로 공격자 신원이나 최근 국내 대학·교육기관을 겨냥한 공격과 같은 조직인지는 확정되지 않았습니다. 순창군은 공격자 접속 경로를 차단하고 유출된 개인정보의 회수·삭제 조치를 병행하고 있다고 밝혔으나, 어떤 경로로 회수·삭제했고 공격자가 보유한 데이터 삭제 여부를 어떻게 검증했는지는 공개하지 않았습니다.",
        "vector": block("홈페이지·도서관리시스템 침해 후 화면 변조로 해킹 사실 게시(보도 기준)", SUNCHANG, "2026-11-29"),
        "cause": block("침입 경로·취약점·공격자 신원은 확인되지 않음(미확인)", SUNCHANG, "2026-11-29"),
        "impact": block("이용자 7,000여 건 — 성명·생년월일·연락처·이메일·주소 유출(보도 기준)", SUNCHANG, "2026-11-29"),
        "remediation": block("공격자 접속 경로 차단, 유출 정보 회수·삭제 조치 진행. 회수·삭제 검증 방식은 미공개", SUNCHANG, "2026-11-29"),
        **dates(occurred="2026-11-25", occurred_p="day", disclosed="2026-11-28", disclosed_p="day"),
        "incident_status": "대응 중",
        "incident_status_source_url": SUNCHANG,
        "incident_status_checked_on": CHECKED,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "순창군·도서관의 공식 공지 원문을 확인하지 못해 언론 보도(데일리시큐 2026-11-29)만 근거로 둔 건입니다. 유출 규모와 항목은 보도 기준이며, 공식 확인 전입니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": SUNCHANG,
        "penalties": [],
        "stages": [
            stage("occurred", "도서관리시스템 해킹 발생", "2026-11-25", "2026-11-25",
                  "도서관리시스템 침해, 홈페이지 변조 화면에 해킹 문구·텔레그램 채널 게시", SUNCHANG),
            stage("disclosed", "언론 보도", "2026-11-28", "2026-11-28",
                  "이용자 7,000여 건 유출 보도, 순창군 회수·삭제 조치 입장", SUNCHANG),
        ],
        "sources": [src("데일리시큐 — 순창군립도서관 해킹, 개인정보 7,000여 건 유출", SUNCHANG, "2026-11-29", "언론")],
        "aliases": ["순창군립도서관", "순창군 도서관", "Sunchang library"],
        "incident_category": "breach",
    },
    {
        "incident_id": "kla-library-assoc-2026",
        "org": "사단법인 한국도서관협회",
        "org_en": "Korean Library Association",
        "region": "domestic",
        "country": "KR",
        "industry": "협회·도서관",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없고 협회 공식 공지 원문도 확보되지 않았습니다(데일리시큐 보도 2026-11-29 기준).",
        "vector_type": "web",
        "headline": "협회 홈페이지 불법 접근으로 회원 3,283건 정보 유출 추정 — CI 포함",
        "summary": "한국도서관협회 홈페이지에서 외부 불법 접근으로 회원 개인정보가 유출된 정황이 2026년 11월 28일 공개된 침해사고 기록으로 확인됐다고 보도됐습니다. 협회는 11월 25일 외부 공격자의 불법 접근 사실을 인지하고 27일 회원에게 유출 관련 안내를 했으며, 홈페이지 가입자 1만여 명 가운데 3,283건의 개인정보가 유출된 것으로 추정됩니다. 유출 추정 항목에는 성명·생년월일·성별·아이디·본인확인 연계정보(CI)·휴대전화번호·이메일·자택주소와 직장·경력·사서자격증 보유 여부 등 선택정보, 회원 승인 상태 같은 회원관리 정보가 포함됐습니다. 비밀번호 자체의 유출 여부와 최초 침입 시점·공격 수법·외부 반출 규모는 확인되지 않았습니다. 협회는 비밀번호 찾기 기능을 일시 중단하고 관련 기능을 보완했습니다.",
        "vector": block("홈페이지 불법 접근으로 회원관리 정보 조회·유출 추정(보도 기준)", KLA, "2026-11-29"),
        "cause": block("최초 침입 시점·공격 수법·인증 취약점 여부는 확인되지 않음(미확인)", KLA, "2026-11-29"),
        "impact": block("가입자 1만여 명 중 3,283건 유출 추정 — CI·연락처·주소·직장·경력·자격증 보유 여부 등 포함", KLA, "2026-11-29"),
        "remediation": block("11월 27일 회원 개별 통지, 비밀번호 찾기 기능 일시 중단·보완", KLA, "2026-11-29"),
        **dates(discovered="2026-11-25", discovered_p="day", disclosed="2026-11-27", disclosed_p="day"),
        "incident_status": "대응 중",
        "incident_status_source_url": KLA,
        "incident_status_checked_on": CHECKED,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "협회 공식 공지 원문을 확보하지 못해 언론 보도(데일리시큐 2026-11-29)와 공개된 침해사고 기록 내용만 근거로 둔 건입니다. 유출 규모 3,283건은 '추정' 값입니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": KLA,
        "penalties": [],
        "stages": [
            stage("discovered", "불법 접근 인지", "2026-11-25", "2026-11-25",
                  "외부 공격자의 홈페이지 불법 접근 사실 인지", KLA),
            stage("disclosed", "회원 유출 안내", "2026-11-27", "2026-11-27",
                  "이메일·문자로 회원 개별 통지, 비밀번호 찾기 기능 중단", KLA),
        ],
        "sources": [src("데일리시큐 — 한국도서관협회 홈페이지 해킹 정황, 3,283건 유출 추정", KLA, "2026-11-29", "언론")],
        "aliases": ["한국도서관협회", "KLA", "Korean Library Association"],
        "incident_category": "breach",
    },
    {
        "incident_id": "naonow-2026",
        "org": "유한회사 나오나우",
        "org_en": "Nao Now",
        "region": "domestic",
        "country": "KR",
        "industry": "교육·에듀테크",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다(데일리시큐 보도 2026-11-29 기준).",
        "vector_type": "system",
        "headline": "화상영어 운영시스템 무단 접근 — 수업 예약·잔여 수강권 변조",
        "summary": "어린이 화상영어 서비스 나오나우가 운영시스템 무단 접근으로 수업 예약이 취소되고 잔여 수업 횟수와 할인쿠폰 기록이 변경되는 피해를 입었다고 2026년 11월 29일 보도됐습니다. 회사는 11월 28일 공식 홈페이지를 통해 11월 19일부터 27일까지 외부인이 운영시스템에 무단 접근해 수업 관련 데이터를 변경·취소한 사실을 확인했다고 밝혔습니다. 11월 19일 일부 예약의 비정상 취소를 처음 발견했고 24일 무단 접근과의 연관성을 확인했으며 26일 추가 피해를 발견했습니다. 수업 예약 내역·일정, 학생 영문 성명·성별·연령대, 학부모 이메일·전화번호의 유출 가능성을 조사 중이며 현재까지 유출 확인 사실은 없다고 밝혔습니다. 회사는 클라우드 사업자에 증거보전을 요청하고 비정상 접근 경로 차단, 권한·계정 점검, 관계기관 신고, 수강권·쿠폰 기록 복구를 진행하고 있습니다.",
        "vector": block("외부인의 교육서비스 운영시스템 무단 접근, 예약·수강권 데이터 변조(보도 기준)", NAONOW, "2026-11-29"),
        "cause": block("최초 침입 경로·공격 수법·접근권한 범위는 공개되지 않음(미확인)", NAONOW, "2026-11-29"),
        "impact": block("수업 예약 취소·잔여 수업 횟수·할인쿠폰 기록 변경. 학생·학부모 개인정보 유출 가능성 조사 중(피해 인원 미공개)", NAONOW, "2026-11-29"),
        "remediation": block("클라우드 사업자 증거보전 요청, 비정상 접근 경로 차단, 권한·계정 보안 점검, 관계기관 신고, 수강권·쿠폰 복구 진행", NAONOW, "2026-11-29"),
        **dates(occurred="2026-11-19", occurred_p="day", discovered="2026-11-19", discovered_p="day", disclosed="2026-11-28", disclosed_p="day"),
        "incident_status": "대응 중",
        "incident_status_source_url": NAONOW,
        "incident_status_checked_on": CHECKED,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사가 공식 홈페이지에 2026-11-28 공지했다는 사실은 보도로 확인했으나 공지 원문 URL을 확보하지 못해 언론 보도(데일리시큐 2026-11-29)를 근거로 둔 건입니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": NAONOW,
        "penalties": [],
        "stages": [
            stage("discovered", "예약 비정상 취소 발견", "2026-11-19", "2026-11-19",
                  "일부 수업 예약이 비정상적으로 취소된 사실 처음 발견", NAONOW),
            stage("occurred", "무단 접근 연관성 확인", "2026-11-24", "2026-11-24",
                  "외부 무단 접근과 예약 취소의 연관성 확인", NAONOW),
            stage("disclosed", "공식 홈페이지 공지", "2026-11-28", "2026-11-28",
                  "운영시스템 무단 접근·데이터 변조 확인 공지, 피해 복구·조사 진행", NAONOW),
        ],
        "sources": [src("데일리시큐 — 어린이 화상영어 나오나우 해킹, 수업 예약·잔여 횟수 변경", NAONOW, "2026-11-29", "언론")],
        "aliases": ["나오나우", "Nao Now", "나오나우 화상영어"],
        "incident_category": "breach",
    },
    {
        "incident_id": "samprotv-ebroadcasting-2026",
        "org": "이브로드캐스팅(삼프로TV 운영사)",
        "org_en": "eBroadcasting Inc. (삼프로TV)",
        "region": "domestic",
        "country": "KR",
        "industry": "미디어·콘텐츠",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다(데일리시큐 보도 2026-11-29 기준).",
        "vector_type": "web",
        "headline": "삼프로TV 앱 회원정보 무단 조회 — 8월 유출 석 달 만에 재발",
        "summary": "경제 채널 삼프로TV 운영사 이브로드캐스팅에서 2026년 8월에 이어 석 달 만에 다시 회원 개인정보가 유출됐다고 2026년 11월 29일 보도됐습니다. 외부 공격자가 애플리케이션 등 시스템을 통해 회원정보를 무단 조회한 시점은 11월 10일경이고, 회사가 이를 확인한 것은 약 보름 뒤인 11월 25일이었습니다. 회사는 27일 회원 공지에서 이름·이메일·휴대전화번호·프로필 등이 유출됐다고 밝혔으며 실제 유출 항목은 회원마다 다릅니다. 카드·계좌번호, 개인식별번호, 민감정보는 이번 유출 대상에서 제외됐고 유튜브 구독자 정보도 회사 시스템과 분리돼 영향을 받지 않았다고 밝혔습니다. 8월 사고에서는 약 46만 건이 유출되고 일부 계좌·카드정보까지 포함됐으나, 이번 사고의 피해 회원 수와 무단 조회 건수는 공개되지 않았습니다. 회사는 토큰 서명 키 교체, 웹 방화벽 차단, 공격 IP 차단, 공격에 쓰인 계정 탈퇴 처리, 미인증 회원가입 차단을 했고 개인정보위·KISA 신고와 외부 보안업체 정밀 진단을 진행 중입니다.",
        "vector": block("앱 등 시스템을 통한 외부인의 회원정보 무단 조회(보도 기준)", SAMPRO, "2026-11-29"),
        "cause": block("조회 경로와 확인 계기는 미공개. 8월 사고와 같은 취약점 재악용 여부도 미확인", SAMPRO, "2026-11-29"),
        "impact": block("이름·이메일·휴대전화번호·프로필 등(회원별 상이). 카드·계좌·개인식별번호·민감정보 제외. 피해 규모 미공개", SAMPRO, "2026-11-29"),
        "remediation": block("토큰 서명 키 교체, 웹 방화벽 비정상 접근 제한·공격 IP 차단, 공격 계정 탈퇴 처리, 미인증 가입 차단, 개인정보위·KISA 신고, 외부 정밀 진단", SAMPRO, "2026-11-29"),
        **dates(occurred="2026-11", occurred_p="month", discovered="2026-11-25", discovered_p="day", disclosed="2026-11-27", disclosed_p="day"),
        "incident_status": "대응 중",
        "incident_status_source_url": SAMPRO,
        "incident_status_checked_on": CHECKED,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사가 2026-11-27 회원에게 보낸 공지 내용을 언론 보도(데일리시큐 2026-11-29)로 확인한 건으로, 공지 원문 URL은 확보하지 못했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": SAMPRO,
        "penalties": [],
        "stages": [
            stage("occurred", "회원정보 무단 조회", "2026-11", "2026년 11월",
                  "11월 10일경 외부 공격자가 앱 등 시스템으로 회원정보 무단 조회", SAMPRO),
            stage("discovered", "무단 접근 확인", "2026-11-25", "2026-11-25",
                  "무단 조회 발생 약 보름 뒤 확인", SAMPRO),
            stage("disclosed", "회원 공지·신고", "2026-11-27", "2026-11-27",
                  "유출 항목 회원 공지, 개인정보위·KISA 신고, 보안 조치 시행", SAMPRO),
        ],
        "sources": [src("데일리시큐 — 삼프로TV 운영사, 석 달 만에 또 개인정보 유출", SAMPRO, "2026-11-29", "언론")],
        "aliases": ["삼프로TV", "이브로드캐스팅", "3PRO TV"],
        "incident_category": "breach",
    },
    {
        "incident_id": "suhyup-bank-2026",
        "org": "Sh수협은행",
        "org_en": "Suhyup Bank",
        "region": "domestic",
        "country": "KR",
        "industry": "금융·은행",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다(보안뉴스 보도 2026-11-27 기준).",
        "vector_type": "web",
        "headline": "등록금 수납 관리시스템 해킹으로 고객 54명 정보 유출",
        "summary": "Sh수협은행에서 해킹으로 고객 54명의 개인정보가 유출됐다고 2026년 11월 27일 밝혔습니다. 은행 관계자는 전날인 26일 해킹 공격으로 고객 54명의 정보가 유출된 사실을 확인했습니다. 유출된 정보에는 대출 정보, 신용정보, 주소 등이 포함된 것으로 확인됐습니다. 은행은 피해 고객에 유출통지문을 발송하고 피해신고센터를 마련했으며, 침해사고 경위와 원인을 분석하고 금융당국에 보고를 마쳤습니다. 유출이 발생한 시스템은 외부 별도 등록금 수납 관리시스템으로 은행의 인터넷뱅킹 등 금융거래 시스템과는 무관하다고 설명했습니다.",
        "vector": block("외부 별도 등록금 수납 관리시스템 해킹(보도 기준)", SUHYUP, "2026-11-27"),
        "cause": block("침해 경로·취약점은 분석 중으로 공개되지 않음(미확인)", SUHYUP, "2026-11-27"),
        "impact": block("고객 54명의 대출 정보·신용정보·주소 등 유출", SUHYUP, "2026-11-27"),
        "remediation": block("유출통지문 발송, 피해신고센터 운영, 침해 경위·원인 분석, 금융당국 보고", SUHYUP, "2026-11-27"),
        **dates(occurred="2026-11-26", occurred_p="day", disclosed="2026-11-27", disclosed_p="day"),
        "incident_status": "대응 중",
        "incident_status_source_url": SUHYUP,
        "incident_status_checked_on": CHECKED,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "은행 공지 원문을 확인하지 못해 언론 보도(보안뉴스 2026-11-27)와 은행 관계자 설명만 근거로 둔 건입니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": SUHYUP,
        "penalties": [],
        "stages": [
            stage("occurred", "등록금 수납 관리시스템 해킹", "2026-11-26", "2026-11-26",
                  "해킹 공격으로 고객 54명 개인정보 유출 확인", SUHYUP),
            stage("disclosed", "유출 통지·당국 보고", "2026-11-27", "2026-11-27",
                  "피해 고객 유출통지문 발송, 피해신고센터 마련, 금융당국 보고", SUHYUP),
        ],
        "sources": [src("보안뉴스 — Sh수협은행 고객 개인정보 54건 유출", SUHYUP, "2026-11-27", "언론")],
        "aliases": ["수협은행", "Sh수협은행", "Suhyup Bank"],
        "incident_category": "breach",
    },
    # ── 해외 침해사고 ────────────────────────────────────────────────────────
    {
        "incident_id": "plaid-karte-2026",
        "org": "주식회사 플레이드(PLAID) — CX 플랫폼 KARTE",
        "org_en": "PLAID, Inc.",
        "region": "overseas",
        "country": "JP",
        "industry": "마케팅·CX SaaS",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다(플레이드 공지 2026-11-20 기준).",
        "vector_type": "web",
        "headline": "KARTE 불법 접근으로 570개사 연동 데이터·754개사 인증정보 유출 가능성",
        "summary": "일본 CX 플랫폼 KARTE 운영사 플레이드는 2026년 11월 13일 새벽 제3자의 불법 접근을 탐지하고 전 서비스를 중단했습니다. 회사는 데이터 취득용 공개 경로의 일부 내부 처리에 있던 취약점이 악용됐고, 탈취한 인증정보로 관리 화면에도 불법 접근했다고 11월 20일 조사 결과를 공개했습니다. 유출 또는 유출 우려 대상은 KARTE에 연동된 데이터 570개사, 이용자 분석 데이터 487개사, 캐시 데이터 최대 409개사, 외부 서비스 연동 인증정보 754개사이며, 플레이드 자체 정보로는 KARTE 계정 이메일 79,249건과 영업·지원 과정에서 받은 연락처 45,816건이 확인됐습니다. 계약이 끝난 기업의 데이터도 삭제되지 않고 남아 유출 대상에 포함된 사실을 인정했습니다. 서비스는 2027년 1월 중순 단계적 재개를 목표로 하고 있습니다.",
        "vector": block("데이터 취득용 공개 경로의 내부 처리 취약점 악용, 탈취 인증정보로 관리 화면 접근", KARTE_1120, "2026-11-20"),
        "cause": block("공개 경로 내부 처리의 취약점 악용. 취약점 이름·공격자는 미공개, 계약 종료 후 데이터 미삭제 관리 부실", KARTE_1120, "2026-11-20"),
        "impact": block("연동 데이터 570개사·분석 데이터 487개사·캐시 데이터 최대 409개사·연동 인증정보 754개사, 계정 이메일 79,249건·연락처 45,816건(중복 포함)", KARTE_1120, "2026-11-20"),
        "remediation": block("전 서비스 중단, 탈취 인증정보 무효화·공격원 차단, 제3자 포렌식, 시스템 구조 재구축, 2027년 1월 중순 단계 재개 목표", KARTE_1120, "2026-11-20"),
        **dates(occurred="2026-11-13", occurred_p="day", discovered="2026-11-13", discovered_p="day", disclosed="2026-11-13", disclosed_p="day"),
        "incident_status": "대응 중",
        "incident_status_source_url": KARTE_1120,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "미확인",
        "regulatory_status_source_url": KARTE_1120,
        "penalties": [],
        "stages": [
            stage("occurred", "불법 접근 탐지·전 서비스 중단", "2026-11-13", "2026-11-13",
                  "8시 59분 불법 접근 탐지, 인증정보 무효화·서버 중단, 15시 23분경 격리 완료", KARTE_1113),
            stage("disclosed", "조사 결과·재개 계획 공개", "2026-11-20", "2026-11-20",
                  "영향 범위 4개 분류와 건수 공개, 계약 종료 기업 데이터 잔존 인정, 2027년 1월 재개 목표", KARTE_1120),
        ],
        "sources": [
            src("플레이드 — 「KARTE」への不正アクセスに関する当社調査結果と、サービス再開の見通し等のお知らせ", KARTE_1120, "2026-11-20", "공식"),
            src("플레이드 — 当社サービスへの不正アクセスに関するご報告", KARTE_1113, "2026-11-13", "공식"),
        ],
        "aliases": ["KARTE", "플레이드", "PLAID", "カルテ"],
        "incident_category": "breach",
    },
    {
        "incident_id": "new-balance-japan-2026",
        "org": "주식회사 뉴발란스 재팬",
        "org_en": "New Balance Japan, Inc.",
        "region": "overseas",
        "country": "JP",
        "industry": "패션·유통",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다(뉴발란스 재팬 공지 2026-11-26 기준).",
        "vector_type": "system",
        "headline": "KARTE 침해로 온라인스토어 회원 최대 374만 건 정보 노출",
        "summary": "뉴발란스 재팬은 2026년 11월 26일, 위탁 서비스인 플레이드의 KARTE가 제3자 불법 접근을 받아 자사가 연동한 고객 정보 일부가 영향을 받았다고 공지했습니다. 영향 정보는 공식 온라인스토어 회원의 고객번호·성별·생년월일·최종 구매 상품명으로 최대 약 374만 건, 이메일 주소 약 12만 건(복원할 수 없는 해시 문자열)입니다. 이름·전화번호·신용카드 정보·로그인 비밀번호는 포함되지 않았다고 밝혔습니다. 회사는 영향 가능 고객에게 순차 이메일로 알리고, 위탁사·관계사와 정보관리 체계와 보안 대책을 강화하겠다고 했습니다.",
        "vector": block("위탁 서비스 KARTE의 불법 접근으로 연동 데이터 영향", NB_JAPAN, "2026-11-26"),
        "cause": block("위탁사 플레이드의 KARTE 불법 접근. 자사 시스템 직접 침해는 확인되지 않음", NB_JAPAN, "2026-11-26"),
        "impact": block("온라인스토어 회원 고객번호·성별·생년월일·최종 구매 상품명 최대 약 374만 건, 이메일 약 12만 건(해시)", NB_JAPAN, "2026-11-26"),
        "remediation": block("영향 가능 고객 순차 이메일 통지, 위탁사·관계사와 정보관리·보안 강화", NB_JAPAN, "2026-11-26"),
        **dates(disclosed="2026-11-26", disclosed_p="day"),
        "incident_status": "대응 중",
        "incident_status_source_url": NB_JAPAN,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "미확인",
        "regulatory_status_source_url": NB_JAPAN,
        "penalties": [],
        "stages": [
            stage("disclosed", "피해 사실 공지", "2026-11-26", "2026-11-26",
                  "KARTE 침해로 연동 고객정보 영향 확인, 대상·항목 공지와 개별 통지 예고", NB_JAPAN),
        ],
        "sources": [
            src("뉴발란스 재팬 — 外部サービスにおける不正アクセスによる個人情報漏えいに関するお詫びとお知らせ", NB_JAPAN, "2026-11-26", "공식"),
            src("BleepingComputer — New Balance Japan suffers breach exposing 3.7 million customer records", NB_BC, "2026-11-29", "언론"),
        ],
        "aliases": ["뉴발란스 재팬", "New Balance Japan", "ニューバランス"],
        "incident_category": "breach",
    },
    {
        "incident_id": "sap-github-2026",
        "org": "SAP SE",
        "org_en": "SAP SE",
        "region": "overseas",
        "country": "DE",
        "industry": "기업용 소프트웨어",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다(보도 기준, SAP는 추가 정보를 공개하지 않음).",
        "vector_type": "credential",
        "headline": "GitHub 환경 의심 활동으로 소스코드 복제·수정 정황 — 고객 데이터 침해 증거 없음",
        "summary": "SAP가 자사 IT 환경에서 의심스러운 활동을 탐지해 고객 보호를 위한 긴급 조치를 했다고 2026년 11월 27일 언론에 확인했습니다. 독일 슈피겔은 SAP 내부 메모를 근거로 회사가 'Project Granite'라는 코드명으로 추적하는 사이버 공격을 받았고, 공격자가 SAP 직원의 인증 토큰을 탈취해 GitHub의 소스코드를 복제·수정했다고 보도했습니다. 매체는 공격에 AI 도구가 활용됐을 가능성도 전했습니다. SAP는 조사 결과 고객 업무 데이터에 대한 무단 접근 증거는 발견되지 않았다고 밝혔지만, 의심 활동이 관찰된 환경과 고객이 조치를 취해야 하는지에 대해서는 답하지 않았습니다.",
        "vector": block("직원 인증 토큰 탈취 후 GitHub 소스코드 복제·수정(보도 기준)", SAP_BC, "2026-11-27"),
        "cause": block("인증 토큰 탈취 경위와 침입 경로는 공개되지 않음(미확인)", SAP_BC, "2026-11-27"),
        "impact": block("소스코드 복제·수정 정황. SAP는 고객 업무 데이터 무단 접근 증거 없음이라고 밝힘", SAP_BC, "2026-11-27"),
        "remediation": block("고객·서비스 보호를 위한 긴급 조치 시행, 조사 진행. 상세 조치·고객 안내는 미공개", SAP_BC, "2026-11-27"),
        **dates(disclosed="2026-11-27", disclosed_p="day"),
        "incident_status": "대응 중",
        "incident_status_source_url": SAP_BC,
        "incident_status_checked_on": CHECKED,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "SAP가 사고 발생 자체는 언론에 확인했지만 공식 공지·피해 범위는 공개하지 않았고, 침해 세부는 슈피겔 보도를 인용한 BleepingComputer 보도(2026-11-27)에 근거한 건입니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": SAP_BC,
        "penalties": [],
        "stages": [
            stage("disclosed", "사고 확인 보도", "2026-11-27", "2026-11-27",
                  "SAP, 의심 활동 탐지·긴급 조치 확인. 슈피겔은 GitHub 침해·소스코드 복제·수정 보도", SAP_BC),
        ],
        "sources": [src("BleepingComputer — SAP confirms security incident after suspicious GitHub activity", SAP_BC, "2026-11-27", "언론")],
        "aliases": ["SAP", "Project Granite"],
        "incident_category": "breach",
    },
    {
        "incident_id": "boston-scientific-vishing-2026",
        "org": "Boston Scientific Corporation",
        "org_en": "Boston Scientific Corporation",
        "region": "overseas",
        "country": "US",
        "industry": "의료기기",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다(보도·통지문 사본 기준).",
        "vector_type": "credential",
        "headline": "보이스피싱으로 클라우드 접근 — 11만7,789명 개인·의료정보 노출",
        "summary": "보스턴 사이언티픽이 2026년 11월 27일 보도된 유출 통지에서, 보이스피싱(사회공학) 공격으로 회사 클라우드 인프라에 접근해 개인정보와 의료정보가 노출됐다고 밝혔습니다. 보도에 따르면 클라우드 애플리케이션과 클라우드에 보관된 데이터가 5월 7일부터 노출됐고 회사는 5월 12일 무단 접근을 인지했습니다. 텍사스 주 법무장관 유출 포털 기준 피해자는 117,789명으로, 이름·주소·사회보장번호(SSN)·정부 발급 신분증번호·의료정보·건강보험 정보·생년월일이 포함됐습니다. 환자 진료기록과 원격 모니터링·연결 의료기기·임상 워크플로 애플리케이션 데이터는 노출되지 않았고 제조·주문·유통·서비스에도 차질이 없었다고 밝혔습니다. 회사는 2026년 8월 네트워크 침해와는 무관하다고 확인했습니다.",
        "vector": block("보이스피싱(사회공학)으로 클라우드 인프라 접근(보도·통지문 기준)", BSX_BC, "2026-11-27"),
        "cause": block("보이스피싱으로 계정·접근 권한 확보. 세부 경로는 통지문에 공개되지 않음", BSX_BC, "2026-11-27"),
        "impact": block("117,789명의 이름·주소·SSN·신분증번호·의료정보·건강보험·생년월일(텍사스 AG 포털 기준)", BSX_BC, "2026-11-27"),
        "remediation": block("사고 격리, 외부 보안업체 조사, 수사기관 통지, 대상자 통지. 신용모니터링은 미제공, 신용동결 권고", BSX_BC, "2026-11-27"),
        **dates(occurred="2026-05", occurred_p="month", discovered="2026-05-12", discovered_p="day", disclosed="2026-11-27", disclosed_p="day"),
        "incident_status": "복구 확인",
        "incident_status_source_url": BSX_BC,
        "incident_status_checked_on": CHECKED,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "기업 공지 원문 대신 주 법무장관 유출 포털과 통지문 사본, BleepingComputer 보도(2026-11-27)로 확인한 건입니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BSX_BC,
        "penalties": [],
        "stages": [
            stage("occurred", "클라우드 데이터 노출 시작", "2026-05", "2026년 5월",
                  "보도 기준 5월 7일부터 클라우드 애플리케이션·데이터 노출", BSX_BC),
            stage("discovered", "무단 접근 인지", "2026-05-12", "2026-05-12",
                  "클라우드 무단 접근 인지, 조사 착수", BSX_BC),
            stage("disclosed", "대상자 유출 통지", "2026-11-27", "2026-11-27",
                  "미국 여러 주 대상자에 개인·의료정보 노출 통지, 수사기관 통지", BSX_BC),
        ],
        "sources": [src("BleepingComputer — New Boston Scientific data breach exposes personal, medical info", BSX_BC, "2026-11-27", "언론")],
        "aliases": ["보스턴 사이언티픽", "Boston Scientific", "BSCI"],
        "incident_category": "breach",
    },
    # ── 규제·위반 사례(공식 결정) ─────────────────────────────────────────────
    {
        "incident_id": "meta-gallery-italy-2026",
        "org": "Meta Platforms Ireland Limited",
        "org_en": "Meta Platforms Ireland Limited",
        "region": "overseas",
        "country": "IE",
        "industry": "온라인 플랫폼",
        "case_number": None,
        "case_number_note": "이탈리아 개인정보보호청 결정의 공개 사건번호가 확인되지 않습니다(EDPB 결정 요약 2026-11-18 기준).",
        "vector_type": "regulatory",
        "headline": "이탈리아 개인정보보호청, 페이스북 갤러리 접근 관련 8억 500만 유로 과징금",
        "summary": "이탈리아 개인정보보호청은 2026년 11월 13일 Meta Platforms Ireland에 8억 500만 유로 과징금과 시정명령을 부과했습니다. 2025년 7월 볼차노 소비자보호센터의 민원에서 시작된 조사는 페이스북의 '갤러리에서 추천 받기' 기능이 안드로이드 기기 사진·영상에 접근하는 방식을 살폈습니다. 청은 사진·영상 접근 권한을 여러 기능에 하나의 시스템 권한으로 요청하고, 갤러리 추천 기능이 켜진다는 점을 명확히 고지하지 않았으며, 기능이 기본 활성화돼 있었다고 봤습니다. 이는 이탈리아 개인정보보호법 제122조의 구체적·정보에 기반한 동의 요건 위반입니다. 청은 이탈리아 내 약 2,000만 안드로이드 이용자가 영향을 받을 수 있다고 보았고, 과징금은 그룹 전 세계 매출의 약 0.47% 수준입니다. Meta는 60일 안에 별도 동의 절차를 도입하고 기능을 기본 비활성화해야 합니다.",
        "vector": block("사진·영상 접근 권한을 여러 기능에 묶어 요청하고 갤러리 추천 기능 고지 없이 기본 활성화", META_IT, "2026-11-18"),
        "cause": block("구체적·정보에 기반한 동의 미확보(이탈리아 개인정보보호법 제122조 위반)", META_IT, "2026-11-18"),
        "impact": block("이탈리아 내 약 2,000만 안드로이드 이용자 잠재 영향. 실제 유출은 확인되지 않은 규제 사례", META_IT, "2026-11-18"),
        "remediation": block("8억 500만 유로 과징금, 60일 내 별도 동의 절차·명확한 고지·기본 비활성화 명령, 30일 내 초기 조치·90일 내 이행 상세 보고", META_IT, "2026-11-18"),
        **dates(disclosed="2026-11-18", disclosed_p="day", decision="2026-11-13", decision_p="day"),
        "incident_status": "미확인",
        "incident_status_source_url": META_IT,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "결정",
        "regulatory_status_source_url": META_IT,
        "penalties": [{
            "kind": "과징금", "currency": "EUR", "amount_min": 805000000, "amount_max": 805000000,
            "stage": "결정", "source_url": META_IT, "source_date": "2026-11-13",
            "note": "그룹 전 세계 매출의 약 0.47% 수준. 이탈리아 청의 최종 결정(2026-11-13).",
        }],
        "stages": [
            stage("decision", "과징금 부과 결정", "2026-11-13", "2026-11-13",
                  "이탈리아 개인정보보호청, 8억 500만 유로 과징금·시정명령", META_IT),
            stage("disclosed", "EDPB 결정 요약 공개", "2026-11-18", "2026-11-18",
                  "EDPB 뉴스로 결정 요약 공개", META_IT),
        ],
        "sources": [src("EDPB — Italian DPA fines Meta EUR 805 million for unlawful access to Facebook users' photo galleries", META_IT, "2026-11-18", "공식")],
        "aliases": ["메타", "Meta", "페이스북 갤러리", "Facebook photo gallery"],
        "incident_category": "regulatory",
    },
    {
        "incident_id": "mtch-tinder-2026",
        "org": "MTCH Technology Services Limited(틴더)",
        "org_en": "MTCH Technology Services Limited",
        "region": "overseas",
        "country": "IE",
        "industry": "온라인 플랫폼·데이팅",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 확인되지 않습니다(EDPB 결정 요약 2026-11-17 기준).",
        "vector_type": "regulatory",
        "headline": "아일랜드 DPC, 틴더 '내 데이터 다운로드' 도구의 열람권 위반으로 1,100만 유로 과징금",
        "summary": "아일랜드 데이터보호위원회(DPC)는 2026년 11월 13일 틴더를 운영하는 MTCH Technology Services에 대해 1,100만 유로 과징금과 3개월 내 시정 명령을 결정했습니다. DPC는 2020년 1월 자발적 조사에 착수해, 이용자가 '내 데이터 다운로드' 도구로 요청할 때 개인정보 사본 전체를 제공하지 못한 점을 GDPR 제15조 제3항 위반으로 판단했습니다. 도구는 데이터 사본을 받는 수단으로 소개됐지만 일부 정보 범주는 고지 없이 빠지거나 요약 형태로만 제공됐고, 제공된 데이터도 열람권 요건을 충족하지 못했습니다.",
        "vector": block("'내 데이터 다운로드' 도구가 일부 정보 범주를 고지 없이 누락·요약 제공", MTCH_IE, "2026-11-17"),
        "cause": block("GDPR 제15조 제3항(개인정보 사본 제공) 위반", MTCH_IE, "2026-11-17"),
        "impact": block("틴더 이용자 전원의 열람권 행사에 영향. 유출 사고는 아닌 규제 사례", MTCH_IE, "2026-11-17"),
        "remediation": block("1,100만 유로 과징금, 3개월 내 처리 적법화 명령", MTCH_IE, "2026-11-17"),
        **dates(disclosed="2026-11-17", disclosed_p="day", decision="2026-11-13", decision_p="day"),
        "incident_status": "미확인",
        "incident_status_source_url": MTCH_IE,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "결정",
        "regulatory_status_source_url": MTCH_IE,
        "penalties": [{
            "kind": "과징금", "currency": "EUR", "amount_min": 11000000, "amount_max": 11000000,
            "stage": "결정", "source_url": MTCH_IE, "source_date": "2026-11-13",
            "note": "총 1,100만 유로. DPC 최종 결정(2026-11-13).",
        }],
        "stages": [
            stage("decision", "과징금 부과 결정", "2026-11-13", "2026-11-13",
                  "DPC, GDPR 제15조 제3항 위반으로 1,100만 유로 과징금·시정명령", MTCH_IE),
            stage("disclosed", "EDPB 결정 요약 공개", "2026-11-17", "2026-11-17",
                  "EDPB 뉴스로 결정 요약 공개", MTCH_IE),
        ],
        "sources": [src("EDPB — Irish DPC fines MTCH EUR 11 million following Inquiry into Tinder users' personal data requests", MTCH_IE, "2026-11-17", "공식")],
        "aliases": ["틴더", "Tinder", "MTCH", "Match Group"],
        "incident_category": "regulatory",
    },
    {
        "incident_id": "social-garden-2026",
        "org": "Social Garden AS",
        "org_en": "Social Garden AS",
        "region": "overseas",
        "country": "NO",
        "industry": "온라인 플랫폼·데이팅",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 확인되지 않습니다(EDPB 결정 요약 2026-11-19 기준).",
        "vector_type": "regulatory",
        "headline": "노르웨이 개인정보보호청, 데이팅 회원 프로필 무단 공개로 1만 3,000유로 과징금",
        "summary": "노르웨이 데이터보호청은 2026년 11월 13일 데이팅 사이트 여러 곳을 운영하는 Social Garden AS에 1만 3,000유로 과징금을 부과했습니다. 2024년 skeiv.no 이용자의 민원에서 조사가 시작됐고, 민원인은 회원 사진과 프로필 정보가 방문자 누구나 볼 수 있게 공개돼 있다는 점을 발견했습니다. 청은 회사가 회원 사진과 이름·나이·거주지 등 프로필 정보를 적법한 처리 근거 없이 홈페이지에 공개했고 동의 방식도 GDPR 요건을 충족하지 못했다고 판단했습니다. 데이팅 서비스를 이용한다는 사실 자체가 특별 범주 개인정보에 해당한다고 봤으며, 위반은 4개 사이트 약 1만 7,000명 회원에게 영향을 미쳤고 2018년 GDPR 시행 이후 수년간 이어졌습니다.",
        "vector": block("회원 사진·프로필 정보를 적법 근거 없이 홈페이지에 공개", SOCIAL_GARDEN, "2026-11-19"),
        "cause": block("GDPR 제6조 제1항·제9조 제2항 위반 — 적법 근거·특별 범주 정보 동의 미확보", SOCIAL_GARDEN, "2026-11-19"),
        "impact": block("4개 데이팅 사이트 약 1만 7,000명 회원의 사진·이름·나이·거주지 공개", SOCIAL_GARDEN, "2026-11-19"),
        "remediation": block("1만 3,000유로 과징금 부과", SOCIAL_GARDEN, "2026-11-19"),
        **dates(disclosed="2026-11-19", disclosed_p="day", decision="2026-11-13", decision_p="day"),
        "incident_status": "미확인",
        "incident_status_source_url": SOCIAL_GARDEN,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "결정",
        "regulatory_status_source_url": SOCIAL_GARDEN,
        "penalties": [{
            "kind": "과징금", "currency": "EUR", "amount_min": 13000, "amount_max": 13000,
            "stage": "결정", "source_url": SOCIAL_GARDEN, "source_date": "2026-11-13",
            "note": "노르웨이 청 결정(2026-11-13), OSS 절차(스웨덴·덴마크 참여).",
        }],
        "stages": [
            stage("decision", "과징금 부과 결정", "2026-11-13", "2026-11-13",
                  "노르웨이 데이터보호청, 1만 3,000유로 과징금", SOCIAL_GARDEN),
            stage("disclosed", "EDPB 결정 요약 공개", "2026-11-19", "2026-11-19",
                  "EDPB 뉴스로 결정 요약 공개", SOCIAL_GARDEN),
        ],
        "sources": [src("EDPB — The Norwegian Data Protection Authority fines Social Garden AS", SOCIAL_GARDEN, "2026-11-19", "공식")],
        "aliases": ["Social Garden", "skeiv.no", "kristendate"],
        "incident_category": "regulatory",
    },
    {
        "incident_id": "techpartner-italy-2026",
        "org": "Techpartner S.r.l.",
        "org_en": "Techpartner S.r.l.",
        "region": "overseas",
        "country": "IT",
        "industry": "IT 서비스",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 확인되지 않습니다(EDPB 결정 요약 2026-11-18 기준).",
        "vector_type": "regulatory",
        "headline": "이탈리아 청, 퇴사자 이메일 계정 열람·열람권 응답 지연으로 2만 5,500유로 과징금",
        "summary": "이탈리아 개인정보보호청은 2026년 10월 20일 Techpartner S.r.l.에 합계 2만 5,500유로 과징금을 부과했습니다. 전 직원의 열람 요구에 회사가 GDPR이 정한 기한 안에 응답하지 않고 청이 조사에 착수한 뒤 약 9개월 만에 답한 점, 내부 규정이 퇴사자 이메일 계정을 3~6개월간 활성 상태로 두고 수신 메시지를 열람할 수 있게 한 점이 문제가 됐습니다. 청은 열람 요구 지연에 9,500유로, 기업 이메일 계정 관련 불법 처리에 1만 6,000유로를 각각 부과하고 60일 내 내부 IT 정책을 정비하라고 명령했습니다.",
        "vector": block("퇴사자 업무 이메일 계정 3~6개월 유지·수신 메시지 열람 허용", TECHPARTNER, "2026-11-18"),
        "cause": block("GDPR 제5조(1)(a)(c)(e)·제12조(3)·제15조 위반 — 열람권 응답 지연, 보관 제한 위반", TECHPARTNER, "2026-11-18"),
        "impact": block("전 직원 1명의 열람권 행사 지연과 퇴사자 이메일 계정 관리 부적정. 유출 사고는 아닌 규제 사례", TECHPARTNER, "2026-11-18"),
        "remediation": block("합계 2만 5,500유로 과징금, 60일 내 내부 IT 정책 정비 명령", TECHPARTNER, "2026-11-18"),
        **dates(disclosed="2026-11-18", disclosed_p="day", decision="2026-10-20", decision_p="day"),
        "incident_status": "미확인",
        "incident_status_source_url": TECHPARTNER,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "결정",
        "regulatory_status_source_url": TECHPARTNER,
        "penalties": [{
            "kind": "과징금", "currency": "EUR", "amount_min": 25500, "amount_max": 25500,
            "stage": "결정", "source_url": TECHPARTNER, "source_date": "2026-10-20",
            "note": "열람 요구 지연 9,500유로 + 기업 이메일 계정 불법 처리 1만 6,000유로.",
        }],
        "stages": [
            stage("decision", "과징금 부과 결정", "2026-10-20", "2026-10-20",
                  "이탈리아 청, 합계 2만 5,500유로 과징금·IT 정책 정비 명령", TECHPARTNER),
            stage("disclosed", "EDPB 결정 요약 공개", "2026-11-18", "2026-11-18",
                  "EDPB 뉴스로 결정 요약 공개", TECHPARTNER),
        ],
        "sources": [src("EDPB — Italian DPA fines a company EUR 25 500 over employee access rights and corporate email accounts", TECHPARTNER, "2026-11-18", "공식")],
        "aliases": ["Techpartner", "테크파트너"],
        "incident_category": "regulatory",
    },
    {
        "incident_id": "business-school-italy-2026",
        "org": "Business School S.r.l.",
        "org_en": "Business School S.r.l.",
        "region": "overseas",
        "country": "IT",
        "industry": "교육",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 확인되지 않습니다(EDPB 결정 요약 2026-11-18 기준).",
        "vector_type": "regulatory",
        "headline": "이탈리아 청, 거부목록 등록 번호에 홍보 전화·권리 요구 방치로 8,000유로 과징금",
        "summary": "이탈리아 개인정보보호청은 2026년 9월 23일 Business School S.r.l.에 8,000유로 과징금을 부과했습니다. 이탈리아 공공거부목록에 등록된 번호로 홍보 전화를 한 점, 개인의 권리 행사 요구에 7개월 넘게 제대로 응답하지 않은 점, 청의 정보 요청에 충분히 협조하지 않은 점이 확인됐습니다. 회사는 상담원의 수동 오입력 때문이라고 해명했지만 적법 처리를 보장할 책임은 남는다고 청은 봤습니다. 청은 30일 내 시정조치 이행과 결과 통보를 명령하고 결정문을 홈페이지에 공개하도록 했습니다.",
        "vector": block("거부목록 등록 번호에 홍보 전화, 권리 요구 7개월 방치", BIZ_SCHOOL, "2026-11-18"),
        "cause": block("GDPR 제5조(1)(a)·제12조(3)(4)·제15·17·21·31조 및 이탈리아 개인정보보호법 제130·157조 위반", BIZ_SCHOOL, "2026-11-18"),
        "impact": block("민원인 1명의 권리 침해. 유출 사고는 아닌 규제 사례", BIZ_SCHOOL, "2026-11-18"),
        "remediation": block("8,000유로 과징금, 30일 내 시정조치 이행·통보, 결정문 홈페이지 공개 명령", BIZ_SCHOOL, "2026-11-18"),
        **dates(disclosed="2026-11-18", disclosed_p="day", decision="2026-09-23", decision_p="day"),
        "incident_status": "미확인",
        "incident_status_source_url": BIZ_SCHOOL,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "결정",
        "regulatory_status_source_url": BIZ_SCHOOL,
        "penalties": [{
            "kind": "과징금", "currency": "EUR", "amount_min": 8000, "amount_max": 8000,
            "stage": "결정", "source_url": BIZ_SCHOOL, "source_date": "2026-09-23",
            "note": "이탈리아 청 결정(2026-09-23).",
        }],
        "stages": [
            stage("decision", "과징금 부과 결정", "2026-09-23", "2026-09-23",
                  "이탈리아 청, 8,000유로 과징금·시정조치 명령", BIZ_SCHOOL),
            stage("disclosed", "EDPB 결정 요약 공개", "2026-11-18", "2026-11-18",
                  "EDPB 뉴스로 결정 요약 공개", BIZ_SCHOOL),
        ],
        "sources": [src("EDPB — Italian DPA fines Business School EUR 8 000 for unlawful telemarketing and failure to handle data subject request", BIZ_SCHOOL, "2026-11-18", "공식")],
        "aliases": ["Business School", "비즈니스스쿨"],
        "incident_category": "regulatory",
    },
    {
        "incident_id": "radiology-bruna-italy-2026",
        "org": "Centro Radiologico Madonna della Bruna S.r.l.·MedStore Saronno S.r.l.",
        "org_en": "Centro Radiologico Madonna della Bruna S.r.l. and MedStore Saronno S.r.l.",
        "region": "overseas",
        "country": "IT",
        "industry": "의료",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 확인되지 않습니다(EDPB 결정 요약 2026-11-18 기준).",
        "vector_type": "web",
        "headline": "URL 숫자만 바꿔 다른 환자 영상판독문 열람 — 이탈리아 청 2만 8,000유로 과징금",
        "summary": "이탈리아 개인정보보호청은 2026년 10월 7일 영상의학센터 Centro Radiologico Madonna della Bruna와 IT 수탁사 MedStore Saronno에 합계 2만 8,000유로 과징금을 부과했습니다. 민원인이 온라인 판독 플랫폼 주소 끝 숫자만 바꾸면 인증 없이 다른 환자의 판독문을 볼 수 있다는 점을 신고했습니다. 청은 일반 브라우저로 누구나 다른 환자 판독문에 접근할 수 있었고, 2020년 자료까지 자동 삭제 기능 고장으로 남아 있었으며, 센터가 수탁사 보안 관리·감독을 소홀히 하고 수탁사는 설치 가능한 보안 패치를 제때 적용하지 않았다고 판단했습니다. 청은 센터에 1만 6,000유로, MedStore에 1만 2,000유로를 부과했고, 취약점 신고 후 패치가 설치돼 MedStore에는 추가 시정조치를 명하지 않았습니다.",
        "vector": block("판독문 플랫폼의 URL 숫자(식별자) 변조로 인증 없이 타 환자 판독문 열람", RADIOLOGY, "2026-11-18"),
        "cause": block("접근통제 미비, 자동 삭제 기능 고장, 수탁사 패치 지연·수탁 관리 소홀", RADIOLOGY, "2026-11-18"),
        "impact": block("식별정보·건강정보가 담긴 환자 판독문이 인증 없이 열람 가능. 2020년 자료까지 잔존", RADIOLOGY, "2026-11-18"),
        "remediation": block("센터 1만 6,000유로·MedStore 1만 2,000유로 과징금, 신고 후 보안 패치 설치", RADIOLOGY, "2026-11-18"),
        **dates(disclosed="2026-11-18", disclosed_p="day", decision="2026-10-07", decision_p="day"),
        "incident_status": "복구 확인",
        "incident_status_source_url": RADIOLOGY,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "결정",
        "regulatory_status_source_url": RADIOLOGY,
        "penalties": [{
            "kind": "과징금", "currency": "EUR", "amount_min": 28000, "amount_max": 28000,
            "stage": "결정", "source_url": RADIOLOGY, "source_date": "2026-10-07",
            "note": "센터 1만 6,000유로 + 수탁사 MedStore 1만 2,000유로 합계.",
        }],
        "stages": [
            stage("decision", "과징금 부과 결정", "2026-10-07", "2026-10-07",
                  "이탈리아 청, 센터·수탁사에 합계 2만 8,000유로 과징금", RADIOLOGY),
            stage("disclosed", "EDPB 결정 요약 공개", "2026-11-18", "2026-11-18",
                  "EDPB 뉴스로 결정 요약 공개", RADIOLOGY),
        ],
        "sources": [src("EDPB — Italian DPA fines radiology centre and IT provider a combined EUR 28 000 for exposing patient health data", RADIOLOGY, "2026-11-18", "공식")],
        "aliases": ["Madonna della Bruna", "MedStore Saronno", "영상의학센터"],
        "incident_category": "breach",
    },
]


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)
    incidents = data["incidents"]
    existing = {i["incident_id"] for i in incidents}
    added = []
    for item in NEW:
        if item["incident_id"] in existing:
            continue
        incidents.append(item)
        added.append(item["incident_id"])

    breach = sum(1 for i in incidents if i.get("incident_category") == "breach")
    regulatory = sum(1 for i in incidents if i.get("incident_category") == "regulatory")
    domestic = sum(1 for i in incidents if i.get("region") == "domestic")
    overseas = sum(1 for i in incidents if i.get("region") == "overseas")
    meta = data["meta"]
    meta["description"] = ("기관·기업 공지와 공시, 교차 확인한 보도로 확인된 국내외 침해사고 %d건과 규제·이전 위반 사례 %d건"
                           "(합계 %d건, 국내 %d건·해외 %d건), 그리고 일일 공시 수집 결과를 함께 보는 아카이브."
                           % (breach, regulatory, len(incidents), domestic, overseas))
    meta["curated_checked_on"] = CHECKED
    meta["curated_note"] = ("수록 %d건은 2026-11-30까지 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문·기업 공지)과 "
                            "교차 확인한 언론 보도를 직접 열람해 확인했습니다. "
                            "원문에서 확인되지 않은 날짜·금액은 비워 두고 '미확인'으로 표시하며, 공식 확인 전인 보도 단계 사건은 "
                            "근거 수준 '언론 보도 · 공식 확인 전'으로 구분합니다. "
                            "규제·이전 위반 사례 %d건은 유출·침해 없이 법령상 의무 위반으로 처분된 건으로, 침해사고 집계와 나누어 표시합니다. "
                            "2026년에 조사가 시작돼 아직 처분 전인 사건은 규제 상태 '조사' 또는 '미확인'으로 두고 처분 금액을 비웠습니다."
                            % (len(incidents), regulatory))
    with open(PATH, "w", encoding="utf-8") as f:
        f.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("added %d: %s" % (len(added), ", ".join(added)))
    print("total %d (breach %d / regulatory %d, domestic %d / overseas %d)"
          % (len(incidents), breach, regulatory, domestic, overseas))


if __name__ == "__main__":
    main()
