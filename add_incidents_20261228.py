# -*- coding: utf-8 -*-
"""2026-12-28 보안사고 아카이브 확충 — 원문 대조로 확인된 신규 사고만 추가한다.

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
TODAY = "2026-12-28"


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

# 1) 한국수산회 — 수산식품 수출지원 플랫폼 외부 침입 정황, 28일간 유출 가능성
u = "https://www.dailysecu.com/news/articleView.html?idxno=210537"
NEW.append({
    "incident_id": "ksf-export-platform-2026",
    "org": "한국수산회",
    "org_en": "Korea Seafood Association",
    "region": "domestic",
    "country": "KR",
    "industry": "수산·수출지원",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 한국수산회 공지사항을 인용한 데일리시큐·내외경제TV 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "수산식품 수출지원 플랫폼 외부 침입 정황 — 28일간 이름·전화번호·이메일 유출 가능성",
    "summary": "국내 수산식품 기업의 해외시장 진출과 수출을 지원하는 한국수산회의 수산식품 수출지원 플랫폼에서 외부 침입 정황이 확인됐습니다. 한국수산회는 2026년 12월 23일 서버 점검 과정에서 외부 침입 정황을 발견했으며, 12월 25일 플랫폼 공식 공지사항을 통해 개인정보 유출 가능성을 안내했습니다. 유출 의심 기간은 2026년 11월 26일부터 12월 23일까지 총 28일입니다. 유출 가능성이 있는 항목은 이용자 이름, 휴대전화번호, 이메일 주소 등 3개 항목이며, 현재까지 개인정보가 실제 외부로 반출됐는지는 확인되지 않았습니다. 한국수산회는 침해 정황을 발견한 직후 외부 접근 경로를 차단하고 긴급 보안 조치를 시행했으며, 한국인터넷진흥원(KISA)에 침해사고를 신고하고 정확한 사고 경위와 유출 범위를 조사하고 있습니다. 전체 피해 대상 인원과 침입 경로, 구체적인 보안 취약점은 공개되지 않았습니다.",
    "vector": block("서버 점검 중 외부 침입 정황 발견(2026-12-23) — 침입 경로·취약점은 미공개", u, "2026-12-28"),
    "cause": block("외부 침입 정황 — 구체적인 침입 경로와 보안 취약점은 공개되지 않음", u, "2026-12-28"),
    "impact": block("유출 가능 항목: 이용자 이름, 휴대전화번호, 이메일 주소 3개. 유출 의심 기간 2026-11-26~12-23(28일). 실제 반출 여부와 피해 인원은 미확인", u, "2026-12-28"),
    "remediation": block("외부 접근 경로 차단·긴급 보안 조치, KISA 침해사고 신고, 사고 경위·유출 범위 조사, 유출 확인 시 추가 안내 예정", u, "2026-12-28"),
    "occurred_date": "2026-11-26",
    "occurred_precision": "day",
    "discovered_date": "2026-12-23",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-25",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-28 06:21) 보도를 직접 열람했습니다. 한국수산회 공지사항 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발견일·유출 의심 기간·항목·조치는 보도에 인용된 한국수산회 공지사항과 내외경제TV 보도를 근거로 삼았습니다. 피해 인원·침입 경로는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "유출 의심 기간 시작", "2026-11-26",
              "유출 의심 기간 2026-11-26~2026-12-23(28일)", u),
        stage("discovered", "서버 점검 중 외부 침입 정황 발견·KISA 신고", "2026-12-23",
              "서버 점검 과정에서 외부 침입 정황 발견, 외부 접근 경로 차단·긴급 보안 조치, KISA 신고", u),
        stage("disclosed", "공식 공지사항에 유출 가능성 안내·보도", "2026-12-25",
              "12월 25일 플랫폼 공식 공지사항에 유출 가능성 안내, 12월 28일 보도", u),
    ],
    "sources": [
        press_src("데일리시큐 — 한국수산회 수산식품 수출지원 플랫폼 침해…28일간 개인정보 유출 가능성", u, "2026-12-28"),
    ],
    "aliases": ["한국수산회", "수산식품 수출지원 플랫폼", "Korea Seafood Association"],
})

# 2) 더프롭 — 소품 렌탈 관리 시스템 무단 접근, 고객·근무자 정보 유출
u = "https://www.dailysecu.com/news/articleView.html?idxno=210536"
NEW.append({
    "incident_id": "theprop-2026",
    "org": "더프롭",
    "org_en": "The Prop",
    "region": "domestic",
    "country": "KR",
    "industry": "미디어·소품 렌탈",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 더프롭 공식 홈페이지 개인정보 유출 안내문을 확인한 데일리시큐 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "렌탈 관리 시스템 보안 설정 미흡으로 외부 비인가 접근 — 고객·근무자 정보 유출",
    "summary": "영화·드라마·광고 등에 쓰이는 촬영 소품 렌탈기업 더프롭에서 고객정보와 근무자 정보가 유출됐습니다. 더프롭 공식 홈페이지 개인정보 유출 안내문을 확인한 데일리시큐에 따르면, 회사는 렌탈 관리 시스템의 일부 보안 설정 미흡으로 발생한 외부 비인가 접근 과정에서 고객정보가 외부로 전송됐다고 밝혔습니다. 사고는 2026년 12월 21일 오후 11시 53분부터 58분까지 약 5분간 발생했고, 회사는 사흘 뒤인 12월 24일 오후 9시 50분경 유출 사실을 인지했습니다. 유출된 고객정보는 담당자 이름, 업체 및 작품명, 전화번호, 대여 품목, 대여 기간, 금액, 관련 메모 등이며 메모에 주소가 포함된 고객은 주소 정보도 유출됐습니다. 또한 회사에서 근무한 사람의 이름, 출근기록, 근무표, 재고조사 기록도 유출 범위에 포함됐습니다. 회사는 주민등록번호·계좌번호·신용카드 정보는 유출 항목에 포함되지 않았다고 설명했습니다. 더프롭은 인지 후 약 37분 만인 12월 24일 오후 10시 27분 외부 접근을 차단하고 인증 체계를 강화했으며 관계기관 신고를 마쳤습니다. 피해 고객에게 문자메시지로 개별 통지했으며, 12월 27일부터 2027년 1월 31일까지 홈페이지에 유출 사실을 공지할 예정입니다. 전체 피해 규모는 확인되지 않았습니다.",
    "vector": block("렌탈 관리 시스템 일부 보안 설정 미흡으로 외부 비인가 접근, 고객정보 외부 전송(2026-12-21 23:53~23:58 약 5분)", u, "2026-12-28"),
    "cause": block("렌탈 관리 시스템의 일부 보안 설정 미흡 — 구체적인 취약점은 미공개", u, "2026-12-28"),
    "impact": block("고객정보(담당자 이름, 업체·작품명, 전화번호, 대여 품목·기간·금액·메모, 메모에 주소가 있으면 주소)와 근무자 정보(이름, 출근기록, 근무표, 재고조사 기록). 주민등록번호·계좌번호·신용카드 정보는 미포함. 피해 규모 미확인", u, "2026-12-28"),
    "remediation": block("2026-12-24 22:27 외부 접근 차단·인증 체계 강화, 관계기관 신고, 피해 고객 문자 통지, 12-27~2027-01-31 홈페이지 공지", u, "2026-12-28"),
    "occurred_date": "2026-12-21",
    "occurred_precision": "day",
    "discovered_date": "2026-12-24",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-27",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-28 06:19)가 더프롭 공식 홈페이지 개인정보 유출 안내문을 확인해 보도했습니다. 안내문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 시각·인지 시각·유출 항목·조치는 보도에 인용된 더프롭 공식 안내문을 근거로 삼았습니다. 피해 규모는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "외부 비인가 접근·고객정보 외부 전송", "2026-12-21",
              "23:53~23:58 약 5분간 외부 비인가 접근으로 고객정보 외부 전송", u, "2026-12-21 23:53"),
        stage("discovered", "유출 사실 인지·차단·신고", "2026-12-24",
              "21:50경 유출 인지, 22:27 외부 접근 차단·인증 체계 강화, 관계기관 신고, 피해 고객 문자 통지", u),
        stage("disclosed", "홈페이지 유출 사실 공지", "2026-12-27",
              "12-27~2027-01-31 홈페이지 유출 사실 공지, 12-28 보도", u),
    ],
    "sources": [
        press_src("데일리시큐 — 영화·드라마 소품 렌탈업체 더프롭 해킹…고객정보에 근무자 출근기록·근무표까지 유출", u, "2026-12-28"),
    ],
    "aliases": ["더프롭", "The Prop", "더프롭 해킹", "소품 렌탈"],
})

# 3) 위라이드(서울전차) — 홈페이지 서버 비인가 파일 설치 흔적, 회원정보 유출 가능성
u = "https://www.dailysecu.com/news/articleView.html?idxno=210535"
NEW.append({
    "incident_id": "wheride-2026",
    "org": "위라이드(서울전차)",
    "org_en": "WeRide (Seoul Tram)",
    "region": "domestic",
    "country": "KR",
    "industry": "관광·운송",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 서울전차 공식 홈페이지 공지를 확인한 데일리시큐 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "서울전차 홈페이지 서버 침해 — 6월부터 비인가 파일 설치 흔적, 회원 비밀번호·예약정보 유출 가능성",
    "summary": "서울 도심 관광 서비스 서울전차(Seoul Tram)를 운영하는 위라이드의 홈페이지 서버에서 침해사고가 발생해 이용자 개인정보가 유출됐을 가능성이 제기됐습니다. 데일리시큐가 서울전차 공식 홈페이지를 확인한 결과, 위라이드는 2026년 12월 4일 홈페이지 서버 점검 과정에서 허가받지 않은 파일이 설치된 사실을 확인했으며 해당 파일의 가장 이른 설치 흔적은 같은 해 6월 무렵인 것으로 파악됐습니다. 일부 파일은 서버에서 실제로 실행된 흔적도 발견됐으나 회원정보 데이터를 외부로 내려받은 기록은 현재까지 확인되지 않았습니다. 유출 가능성이 있는 항목은 이름, 이메일 주소, 전화번호, 암호화된 비밀번호 등이며, 주문·예약·문의 서비스를 이용한 일부 고객은 주소, 예약정보, 환불내역, 문의 내용, 접속·알림 관련 기술정보도 영향 범위에 포함될 수 있습니다. 위라이드는 의심 파일 격리·공격 경로 차단·증거 보존을 하고 서버와 결제·이메일 연동 비밀번호 및 인증키를 교체한 뒤 새 서버로 이전할 계획이라고 밝혔습니다. 사고 발견 당일인 12월 4일 한국인터넷진흥원(KISA)에 신고했고, 12월 7일부터 한국어·영어·중국어 간체·번체로 유출 가능성을 안내했으며, 12월 9일 추가 공지에서 예정된 예약 취소 고객에게 취소 수수료 없이 전액 환불하겠다고 안내했습니다. 정확한 침입 경로와 피해 규모는 조사 중입니다.",
    "vector": block("홈페이지 서버에서 허가받지 않은 파일 설치 확인(2026-12-04 점검, 가장 이른 설치 흔적은 2026년 6월 무렵) — 일부 실행 흔적", u, "2026-12-28"),
    "cause": block("홈페이지 서버 비인가 파일 설치 — 침입 경로·파일 종류는 미공개", u, "2026-12-28"),
    "impact": block("유출 가능 항목: 이름, 이메일 주소, 전화번호, 암호화된 비밀번호. 일부 고객은 주소·예약정보·환불내역·문의 내용·접속·알림 관련 기술정보. 실제 외부 반출 여부·피해 규모 미확인", u, "2026-12-28"),
    "remediation": block("의심 파일 격리·공격 경로 차단·증거 보존, 서버·결제·이메일 연동 비밀번호·인증키 교체 및 새 서버 이전 계획, 12-04 KISA 신고, 12-07 다국어 안내, 12-09 예약 취소 전액 환불 안내", u, "2026-12-28"),
    "occurred_date": "2026-06",
    "occurred_precision": "month",
    "discovered_date": "2026-12-04",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-07",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-28 06:17)가 서울전차 공식 홈페이지 공지를 확인해 보도했습니다. 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발견일·가장 이른 설치 흔적(2026년 6월 무렵)·유출 가능 항목·조치는 보도에 인용된 서울전차 공지를 근거로 삼았습니다. 정확한 침입 경로와 피해 규모는 조사 중으로 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "홈페이지 서버 비인가 파일 설치·일부 실행 추정", "2026-06",
              "허가받지 않은 파일의 가장 이른 설치 흔적이 2026년 6월 무렵, 일부 파일 실행 흔적 발견", u, "2026년 6월 무렵"),
        stage("discovered", "서버 점검 중 침해 확인·KISA 신고·차단", "2026-12-04",
              "홈페이지 서버 점검 중 허가받지 않은 파일 설치 확인, 의심 파일 격리·공격 경로 차단·증거 보존, KISA 신고", u),
        stage("disclosed", "다국어 유출 가능성 안내", "2026-12-07",
              "한국어·영어·중국어 간체·번체로 개인정보 유출 가능성 안내", u),
        stage("responding", "예약 취소 전액 환불·서버 이전 계획 안내", "2026-12-09",
              "추가 공지: 예정된 예약 취소 고객에게 취소 수수료 없이 전액 환불, 비밀번호·인증키 교체 및 새 서버 이전 계획", u),
    ],
    "sources": [
        press_src("데일리시큐 — 서울전차 운영사 위라이드, 홈페이지 침해사고…6개월 전부터 비인가 파일 설치 흔적", u, "2026-12-28"),
    ],
    "aliases": ["위라이드", "서울전차", "Seoul Tram", "WeRide"],
})

# 4) 블루칩스(기프트코인) — 1년 넘게 세 차례 부정 접속, 회원 거래내역·매장 비밀키 유출
u = "https://www.dailysecu.com/news/articleView.html?idxno=210534"
NEW.append({
    "incident_id": "bluechips-giftcoin-2026",
    "org": "블루칩스(기프트코인)",
    "org_en": "Bluechips (GiftCoin)",
    "region": "domestic",
    "country": "KR",
    "industry": "결제·핀테크",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 블루칩스 공식 개인정보 유출 안내문을 확인한 데일리시큐 보도로 확인했습니다.",
    "vector_type": "credential",
    "headline": "기프트코인 시스템 3차례 부정 접속 — 회원 거래내역·매장 포인트 정보·암호화된 비밀키 유출",
    "summary": "카페·음식점의 선결제 및 기프트카드 관리 플랫폼 기프트코인을 운영하는 블루칩스에서 외부인의 반복적인 시스템 무단 접근으로 회원과 매장 정보가 유출됐습니다. 블루칩스 공식 개인정보 유출 안내문을 확인한 데일리시큐에 따르면, 회사는 2026년 12월 26일 공지를 통해 2025년 9월부터 2026년 12월까지 세 차례에 걸쳐 외부인의 부정 접속이 발생했다고 밝혔습니다. 2025년 9월 30일에는 관리자 계정을 포함한 5개 계정에서 부정 로그인이 발생했고 한 계정에서 100GCO 포인트가 다른 전화번호로 이전된 사실도 확인됐으나 서버 기록이 남아 있지 않아 당시 유출 범위는 파악되지 않았습니다. 2026년 11월 8일에는 외부인이 과거 관리자 계정을 이용해 회원 약 1,435명의 정보가 포함된 거래내역 파일을 내려받은 것으로 파악됐습니다. 2026년 12월 23일 오전 11시 26분부터 오후 2시 54분까지는 회원 검색 및 매장 조회 기능을 악용해 관련 정보를 탈취했으며, 최대 약 930명분의 회원정보가 유출된 것으로 추정됩니다. 유출됐거나 유출 가능성이 있는 회원정보는 별명, 이메일, 휴대전화번호, 거래금액, 거래내역, 계정 식별값 등이고, 매장 관련 정보에는 매장명, 주소, 위치정보, 매장 설정정보, 포인트 발행 및 잔액정보, 계정 공개키와 암호화된 비밀키 등이 포함됐습니다. 회사는 주민등록번호와 신용카드 번호는 수집·저장하지 않는다고 밝혔습니다. 블루칩스는 공격에 사용된 접속 주소와 계정을 차단하고 일반 회원의 회원 검색 기능을 제거했으며 관리자 로그인에 2단계 인증을 적용하고 한국인터넷진흥원(KISA)과 개인정보보호위원회에 신고했습니다.",
    "vector": block("관리자 계정 부정 로그인·과거 관리자 계정 악용·회원 검색·매장 조회 기능 악용(2025-09-30, 2026-11-08, 2026-12-23 11:26~14:54)", u, "2026-12-28"),
    "cause": block("외부인의 계정 부정 접속과 회원 검색·매장 조회 기능 악용 — 취약점 세부 내용은 미공개", u, "2026-12-28"),
    "impact": block("회원 약 1,435명 거래내역 파일(2026-11-08), 최대 약 930명분 회원정보 추정(2026-12-23). 항목: 별명·이메일·휴대전화번호·거래금액·거래내역·계정 식별값, 매장명·주소·위치정보·설정정보·포인트 발행·잔액정보·공개키·암호화된 비밀키. 2025-09-30 유출 범위 미상", u, "2026-12-28"),
    "remediation": block("접속 주소·계정 차단, 일반 회원 검색 기능 제거, 관리자 로그인 2단계 인증 적용, KISA·개인정보보호위원회 신고", u, "2026-12-28"),
    "occurred_date": "2025-09-30",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-26",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-28 06:15)가 블루칩스 공식 개인정보 유출 안내문을 확인해 보도했습니다. 안내문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "세 차례 부정 접속 일시·규모·유출 항목·조치는 보도에 인용된 블루칩스 공지를 근거로 삼았습니다. 전체 피해 규모와 탐지·인지 시점은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "1차 부정 로그인·포인트 이전", "2025-09-30",
              "관리자 계정 포함 5개 계정 부정 로그인, 한 계정에서 100GCO 포인트가 다른 전화번호로 이전, 서버 기록 없어 유출 범위 미상", u),
        stage("occurred", "2차 과거 관리자 계정 악용·거래내역 파일 다운로드", "2026-11-08",
              "과거 관리자 계정을 이용해 회원 약 1,435명 정보가 포함된 거래내역 파일 다운로드", u),
        stage("occurred", "3차 회원 검색·매장 조회 기능 악용", "2026-12-23",
              "11:26~14:54 회원 검색·매장 조회 기능 악용, 최대 약 930명분 회원정보 유출 추정", u, "2026-12-23 11:26"),
        stage("disclosed", "공식 유출 안내문 게시·보도", "2026-12-26",
              "12월 26일 개인정보 유출 안내문 게시, 차단·2단계 인증·KISA·개인정보보호위원회 신고, 12월 28일 보도", u),
    ],
    "sources": [
        press_src("데일리시큐 — 블루칩스 기프트코인, 1년 넘게 세 차례 침해…회원 거래내역·매장 비밀키 유출", u, "2026-12-28"),
    ],
    "aliases": ["블루칩스", "기프트코인", "GiftCoin", "Bluechips"],
})

# 5) 티피카(TYPICA) — 이전 위탁업체 애자일웨어 침해로 고객정보 2,101건 유출
u = "https://www.dailysecu.com/news/articleView.html?idxno=210539"
NEW.append({
    "incident_id": "typica-2026",
    "org": "티피카(TYPICA)",
    "org_en": "TYPICA",
    "region": "overseas",
    "country": "JP",
    "industry": "식품·커머스",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 티피카 공식 한국어 홈페이지 유출 안내문을 확인한 데일리시큐 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "이전 위탁업체 애자일웨어 테스트 서버 취약점 악용 — 티피카 고객정보 2,101건 유출",
    "summary": "글로벌 커피 생두 직거래 플랫폼 티피카(TYPICA)가 이전 시스템 운영 위탁업체인 일본 IT기업 애자일웨어(Agileware)의 침해사고로 고객정보 2,101건이 유출된 사실을 확인했습니다. 티피카 공식 한국어 홈페이지 안내문을 확인한 데일리시큐에 따르면, 애자일웨어는 2026년 11월 14일 외부 해킹 공격을 받아 보관 중이던 데이터 일부가 외부로 반출됐습니다. 티피카는 12월 3일 위탁업체로부터 침해사고를 통보받고 12월 10일 유출 가능 데이터 범위를 전달받았으며, 12월 21일 외부로 반출된 데이터에 티피카 고객정보가 포함된 사실을 확인해 12월 22일 유출 안내문과 사과문을 게시했습니다. 유출 대상은 2021년 3월부터 2023년 9월까지 기존 플랫폼을 이용한 일부 고객이며, 유출 항목은 매장명, 성명, 이메일 주소, 전화번호, 청구서 수신인명, 매장 주소, 부가가치세 식별번호(VAT), 경제운영자 등록·식별번호(EORI) 등 8개 항목입니다. 신용카드 정보와 비밀번호는 포함되지 않은 것으로 확인됐습니다. 애자일웨어 조사 결과 공격자는 외부에 공개된 테스트 서버의 보안 취약점을 악용해 내부 서버 인증정보를 탈취한 뒤 데이터 저장 영역에 접근했으며, 11월 27일 전체 반출 데이터가 약 148.9MB에 달한다고 밝혔습니다. 티피카는 2026년 7월 애자일웨어와의 계약을 종료하며 기존 고객 데이터 삭제를 요청했지만 일부 데이터가 삭제되지 않은 채 남아 있었습니다. 티피카는 피해 고객에게 이메일로 개별 통지하고 일본 개인정보보호위원회 등 각국 감독기관에 보고했으며, 위탁계약 종료 시 데이터 삭제 여부 확인 등 위탁업체 관리체계를 재정비하겠다고 밝혔습니다.",
    "vector": block("이전 위탁업체 애자일웨어의 외부 공개 테스트 서버 보안 취약점 악용 → 내부 서버 인증정보 탈취·데이터 저장 영역 접근(2026-11-14)", u, "2026-12-28"),
    "cause": block("테스트 서버의 보안 취약점 악용으로 내부 인증정보 탈취. 계약 종료 후에도 위탁업체에 고객 데이터가 삭제되지 않고 남아 있었음", u, "2026-12-28"),
    "impact": block("2021-03~2023-09 기존 플랫폼 이용 고객 2,101건: 매장명, 성명, 이메일, 전화번호, 청구서 수신인명, 매장 주소, VAT 번호, EORI. 신용카드 정보·비밀번호 미포함", u, "2026-12-28"),
    "remediation": block("12-22 유출 안내문·사과문 게시, 피해 고객 이메일 개별 통지, 일본 개인정보보호위원회 등 감독기관 보고, 위탁계약 종료 시 데이터 삭제 확인·이전 위탁업체 잔여 데이터 점검 등 위탁업체 관리체계 재정비", u, "2026-12-28"),
    "occurred_date": "2026-11-14",
    "occurred_precision": "day",
    "discovered_date": "2026-12-03",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-22",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-28 06:33)가 티피카 공식 한국어 홈페이지 안내문과 애자일웨어 조사 결과를 인용해 보도했습니다. 안내문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생일·통보·확인 일정·유출 항목·규모·조치는 보도에 인용된 티피카 안내문과 애자일웨어 조사를 근거로 삼았습니다. 국내 고객 피해 포함 여부는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "위탁업체 애자일웨어 해킹·데이터 반출", "2026-11-14",
              "테스트 서버 취약점 악용 → 내부 인증정보 탈취·데이터 저장 영역 접근, 반출 데이터 약 148.9MB(11-27 공개)", u),
        stage("notified", "위탁업체로부터 침해사고 통보", "2026-12-03",
              "애자일웨어로부터 침해사고 발생 통보", u),
        stage("responding", "유출 가능 데이터 범위 전달·고객정보 포함 확인", "2026-12-21",
              "12-10 유출 가능 데이터 범위 전달, 12-21 외부 반출 데이터에 티피카 고객정보 포함 확인", u),
        stage("disclosed", "한국어 홈페이지 유출 안내문·사과문 게시", "2026-12-22",
              "12월 22일 유출 안내문·사과문 게시, 12월 28일 보도", u),
    ],
    "sources": [
        press_src("데일리시큐 — 글로벌 커피 거래 플랫폼 티피카, 고객정보 2,101건 유출…계약 종료된 위탁업체에 개인정보 남아 있었다", u, "2026-12-28"),
    ],
    "aliases": ["티피카", "TYPICA", "애자일웨어", "Agileware"],
})

# 6) 웹젠 글로벌 뮤 온라인 — 외부 비인가 접근, 계정 아이디·이메일 유출 확인
u = "https://www.dailysecu.com/news/articleView.html?idxno=210538"
NEW.append({
    "incident_id": "webzen-mu-online-2026",
    "org": "웹젠(뮤 온라인 글로벌)",
    "org_en": "Webzen (MU Online)",
    "region": "domestic",
    "country": "KR",
    "industry": "게임",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 글로벌 뮤 온라인 공식 홈페이지 유출 안내문을 확인한 데일리시큐 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "글로벌 뮤 온라인 외부 비인가 접근 — 계정 아이디·이메일 주소 유출 확인",
    "summary": "국내 게임기업 웹젠(WEBZEN)이 글로벌 온라인 게임 '뮤 온라인(MU Online)'에서 외부 해킹 공격으로 이용자 개인정보가 유출된 사실을 확인했습니다. 데일리시큐가 글로벌 뮤 온라인 공식 홈페이지를 확인한 결과, 웹젠은 2026년 12월 초 외부인의 비인가 접근으로 보안 침해사고가 발생해 긴급 보안조치와 조사를 진행했으며 12월 25일 일부 이용자의 개인정보가 유출된 사실을 확인해 유출 안내문을 게시했습니다. 현재까지 확인된 유출 항목은 계정 아이디와 이메일 주소 등 2개 항목입니다. 비밀번호, 인증 토큰, 결제정보에 대해서는 현재까지 외부 접근이나 유출을 뒷받침하는 증거가 발견되지 않았다고 회사는 설명했습니다. 앞서 웹젠은 12월 23일 글로벌 뮤 온라인 홈페이지를 통해 외부 침입 정황을 공개하고 이용자들에게 비밀번호 변경을 권고했으나, 이틀 뒤 개인정보 유출을 공식화했습니다. 정확한 침입 경로와 악용된 보안 취약점, 전체 피해 이용자 수, 국가별 피해 현황은 공개되지 않았습니다. 앞서 웹젠은 12월 17일 모바일 게임 '뮤 모나크' 운영관리 서버에서도 비정상 접근 정황을 확인해 데이터 무단 반출 사실을 밝혔으나, 두 사고가 동일한 공격 조직이나 취약점에 의한 것인지, 다른 게임 서비스까지 영향을 받았는지는 확인되지 않았습니다. 웹젠은 비밀번호 변경과 다른 사이트에서 같은 비밀번호를 쓰고 있다면 함께 변경할 것을 권고하고 추가 침해·피해 범위를 파악하기 위한 보안점검을 진행 중입니다.",
    "vector": block("2026년 12월 초 외부인의 비인가 접근 — 침입 경로·취약점은 미공개", u, "2026-12-28"),
    "cause": block("외부 비인가 접근 — 정확한 침입 경로·악용 취약점은 공개되지 않음. 뮤 모나크 사고와의 연관성도 미확인", u, "2026-12-28"),
    "impact": block("일부 이용자의 계정 아이디, 이메일 주소. 비밀번호·인증 토큰·결제정보는 유출 증거 없음. 전체 피해 이용자 수·국가별 현황 미공개", u, "2026-12-28"),
    "remediation": block("긴급 보안조치·조사, 12-23 침입 정황 공개·비밀번호 변경 권고, 12-25 유출 안내문 게시, 시스템 전반 보안점검, 동일 비밀번호 사용 사이트 변경 권고", u, "2026-12-28"),
    "occurred_date": "2026-12",
    "occurred_precision": "month",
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
    "evidence_note": "데일리시큐(2026-12-28 06:29, 단독)가 글로벌 뮤 온라인 공식 홈페이지 유출 안내문 게시 내용을 확인해 보도했습니다. 안내문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 시점(12월 초)·공지 일시·유출 항목·조치는 보도에 인용된 웹젠 공지를 근거로 삼았습니다. 피해 규모·침입 경로는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "외부 비인가 접근", "2026-12",
              "2026년 12월 초 외부인의 비인가 접근으로 보안 침해사고 발생", u, "2026년 12월 초"),
        stage("notified", "침입 정황 공개·비밀번호 변경 권고", "2026-12-23",
              "글로벌 뮤 온라인 홈페이지에 외부 침입 정황 공개, 이용자 비밀번호 변경 권고", u),
        stage("disclosed", "개인정보 유출 확인·안내문 게시", "2026-12-25",
              "일부 이용자 계정 아이디·이메일 유출 사실 확인, 유출 안내문 게시, 12-28 보도", u),
    ],
    "sources": [
        press_src("데일리시큐 — [단독] 게임사 웹젠, '뮤 모나크' 이어 글로벌 '뮤 온라인'도 해킹…계정 아이디·이메일 유출 확인", u, "2026-12-28"),
    ],
    "aliases": ["웹젠", "뮤 온라인", "MU Online", "Webzen", "뮤 온라인 해킹"],
})

# 7) 피델리티인터내셔널 — 이메일 발송 플랫폼 무단 접근, 고객 이름·생년월일·우편번호 유출
u = "https://www.boannews.com/news/articleView.html?idxno=148218"
NEW.append({
    "incident_id": "fidelity-international-2026",
    "org": "피델리티인터내셔널",
    "org_en": "Fidelity International",
    "region": "overseas",
    "country": "UK",
    "industry": "금융·자산운용",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 피델리티인터내셔널 영국 홈페이지 고객 안내문을 인용한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "이메일 발송 플랫폼 무단 접근 — 일부 개인투자 고객 이름·이메일·생년월일·우편번호 유출",
    "summary": "자산운용사 피델리티인터내셔널(Fidelity International)이 고객에게 이메일을 보낼 때 쓰는 플랫폼을 통해 일부 개인투자(Personal Investing) 고객의 개인정보가 유출됐다고 밝혔습니다. 피델리티는 영국 홈페이지에 고객 안내문을 올리고 권한 없는 제3자가 이 이메일 플랫폼을 거쳐 고객 정보를 손에 넣었다고 알렸습니다. 유출된 정보는 이름, 이메일 주소, 생년월일, 우편번호입니다. 피델리티는 무단 접근 사실을 파악하고 곧바로 차단했으며 이후 조사를 진행했다고 밝혔습니다. 회사는 침입이 일어난 이메일 플랫폼이 고객 투자를 관리하는 시스템과 분리돼 있어 고객의 돈과 투자 자산에는 영향이 없다고 강조했으며, 비밀번호를 바꾸는 등 고객이 따로 조치할 필요는 없다고 밝혔습니다. 피델리티는 피해 고객에게 직접 연락해 상황과 예방 수칙을 알리고 있으며 추가 피해 고객이 확인되면 그 고객에게도 연락하겠다고 밝혔습니다. 또한 피델리티를 사칭해 비밀번호나 보안 코드를 묻거나 급히 돈을 옮기라고 재촉하는 이메일·전화·메시지에 주의하라고 당부하고, 전화·이메일·메시지로 온라인 로그인 정보를 묻지 않는다고 강조했습니다. 사고 발생 시점과 피해 고객 규모, 침입 경로는 공개되지 않았습니다.",
    "vector": block("이메일 발송 플랫폼에 대한 권한 없는 제3자 접근 — 침입 경로·시점은 미공개", u, "2026-12-27"),
    "cause": block("이메일 발송 플랫폼 무단 접근 — 구체적인 침입 경로·취약점은 공개되지 않음", u, "2026-12-27"),
    "impact": block("일부 개인투자 고객의 이름, 이메일 주소, 생년월일, 우편번호. 투자 자산·투자 관리 시스템은 분리되어 영향 없음. 피해 규모 미공개", u, "2026-12-27"),
    "remediation": block("무단 접근 즉시 차단·조사, 피해 고객 직접 연락·예방 수칙 안내, 사칭 연락 주의 당부", u, "2026-12-27"),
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
    "evidence_note": "보안뉴스(2026-12-27 13:35)가 피델리티 영국 홈페이지 고객 안내문을 인용해 보도했습니다. 안내문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "유출 항목·조치·투자 자산 무영향은 보도에 인용된 피델리티 안내문을 근거로 삼았습니다. 사고 시점·규모·침입 경로는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("disclosed", "영국 홈페이지 고객 안내문 게시·보도", "2026-12-27",
              "권한 없는 제3자가 이메일 발송 플랫폼을 거쳐 일부 고객 정보 취득, 즉시 차단·조사, 피해 고객 직접 연락, 보안뉴스 보도", u),
    ],
    "sources": [
        press_src("보안뉴스 — 이메일 발송 창구가 뚫렸다... 피델리티인터내셔널 고객 정보 유출", u, "2026-12-27"),
    ],
    "aliases": ["피델리티", "피델리티인터내셔널", "Fidelity International", "Fidelity"],
})

# 8) 오리온 — 협력사 소통 포털 해킹으로 개인정보 2,440건 유출
u = "https://www.boannews.com/news/articleView.html?idxno=148252"
NEW.append({
    "incident_id": "orion-2026",
    "org": "오리온",
    "org_en": "Orion",
    "region": "domestic",
    "country": "KR",
    "industry": "식품",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 오리온 발표를 전한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "상생협력포털시스템·내부 시스템 일부 외부 공격 — 협력사·임직원 개인정보 2,440건 유출",
    "summary": "오리온의 협력사 소통 시스템과 내부 시스템 일부가 외부 공격을 받아 개인정보 2,440건이 유출됐습니다. 오리온에 따르면 2026년 12월 23일부터 24일까지 협력사와의 소통에 활용하는 '상생협력포털시스템'과 내부 시스템 일부에서 외부 공격이 발생해 개인정보가 유출됐습니다. 유출된 개인정보는 상생협력포털에 제출된 일부 첨부파일과 게시글에 포함된 것으로 파악됐으며, 구체적으로 협력사 기본정보 등록, 입찰 등록, 신규 거래 제안 과정에서 기재한 성명, 생년월일, 휴대전화 번호, 이메일 주소, 주소, 주민등록번호 등이 포함됐습니다. 내부 임직원의 연락처 65건도 유출 정보에 포함됐습니다. 오리온은 외부 침입 사실을 확인한 직후 관련 서버를 일시 격리하고 도용된 클라우드 접근 권한을 회수하는 등 긴급 대응에 나섰으며, 협력사와 유출 대상자에게 사과와 함께 유출 사실 및 2차 피해 예방을 위한 대처 방안을 개별 통지했습니다. 현재 오리온은 관계기관에 침해사고를 신고하고 접속 기록과 관련 자료를 조사해 구체적인 침입 경로와 사고 원인을 확인하고 있습니다.",
    "vector": block("2026-12-23~24 상생협력포털시스템과 내부 시스템 일부에 외부 공격 — 침입 경로 조사 중", u, "2026-12-27"),
    "cause": block("외부 공격 — 구체적인 침입 경로·원인은 조사 중", u, "2026-12-27"),
    "impact": block("개인정보 2,440건: 협력사 기본정보·입찰·신규 거래 제안 과정의 성명, 생년월일, 휴대전화 번호, 이메일, 주소, 주민등록번호 등, 내부 임직원 연락처 65건", u, "2026-12-27"),
    "remediation": block("관련 서버 일시 격리, 도용된 클라우드 접근 권한 회수, 협력사·유출 대상자 개별 통지, 관계기관 침해사고 신고, 접속 기록·관련 자료 조사", u, "2026-12-27"),
    "occurred_date": "2026-12-23",
    "occurred_precision": "day",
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
    "evidence_note": "보안뉴스(2026-12-27 10:28)가 오리온 발표를 보도했습니다. 회사 공지·발표문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 기간·유출 규모·항목·조치는 보도를 근거로 삼았습니다. 침입 경로와 인지 시점은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "상생협력포털시스템·내부 시스템 외부 공격", "2026-12-23",
              "12월 23일부터 24일까지 외부 공격, 개인정보 2,440건 유출", u),
        stage("responding", "서버 격리·클라우드 권한 회수·개별 통지·신고", "2026-12-24",
              "관련 서버 일시 격리, 도용된 클라우드 접근 권한 회수, 협력사·대상자 개별 통지, 관계기관 신고", u),
        stage("disclosed", "보도", "2026-12-27",
              "오리온 발표 보도(보안뉴스 12-27 10:28)", u),
    ],
    "sources": [
        press_src("보안뉴스 — 오리온, 협력사 소통 포털 해킹으로 개인정보 2440건 유출", u, "2026-12-27"),
    ],
    "aliases": ["오리온", "Orion", "상생협력포털", "오리온 해킹"],
})

# 9) 삼성전자 DS 부문 협력사 — 소스코드 저장소 침해로 인증서 탈취, 임직원 연락처 1,625건 유출
u = "https://www.boannews.com/news/articleView.html?idxno=148255"
NEW.append({
    "incident_id": "samsung-ds-vendor-2026",
    "org": "삼성전자(DS 부문 외부 협력사 경유)",
    "org_en": "Samsung Electronics (Device Solutions)",
    "region": "domestic",
    "country": "KR",
    "industry": "전자·반도체",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 개인정보보호위원회 등 당국 조사 착수를 전한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "credential",
    "headline": "DS 부문 협력사 소스코드 저장소 침해 → 탈취 인증서로 클라우드 문서 공유 플랫폼 접근, 임직원 연락처 1,625건 유출",
    "summary": "삼성전자 반도체(DS) 부문의 외부 협력사가 해킹을 당하면서 삼성전자 임직원들의 개인정보가 유출되는 사고가 발생했습니다. 개인정보보호위원회 등에 따르면 당국은 삼성전자 개인정보 유출 사고에 대한 조사에 착수했습니다. 이번 사고로 외부에 노출된 정보는 삼성전자 임직원 등의 휴대전화 번호 975개와 회사 전화번호 642개 등 총 1,625건입니다. 사고의 출발점은 삼성전자 DS 부문의 외부 협력사였으며, 공격자는 협력사가 운영하는 소스코드 저장소를 침해해 삼성전자 업무 시스템 접속에 필요한 인증서를 확보한 것으로 파악됐습니다. 이후 탈취한 인증정보를 이용해 삼성전자의 업무용 클라우드 문서 공유 플랫폼에 접근하고 내부에 보관된 정보를 내려받았습니다. 삼성전자는 사고 이후 관련 인증서를 교체하고 외부 접속을 제한하는 등 후속 조치에 나섰습니다. 사고 발생 시점과 추가 피해 범위는 공개되지 않았습니다.",
    "vector": block("DS 부문 외부 협력사 소스코드 저장소 침해로 삼성전자 업무 시스템 인증서 확보 → 업무용 클라우드 문서 공유 플랫폼 접근", u, "2026-12-27"),
    "cause": block("외부 협력사 소스코드 저장소 침해·인증서 탈취(공급망 경유) — 구체적인 침투 경로는 미공개", u, "2026-12-27"),
    "impact": block("삼성전자 임직원 등 휴대전화 번호 975개·회사 전화번호 642개 등 총 1,625건", u, "2026-12-27"),
    "remediation": block("관련 인증서 교체, 외부 접속 제한, 개인정보보호위원회 등 당국 조사 착수", u, "2026-12-27"),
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
    "evidence_note": "보안뉴스(2026-12-27 18:49)가 개인정보보호위원회 등 당국 발표를 인용해 보도했습니다. 당국·회사 발표 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "유출 규모·경로·조치는 보도를 근거로 삼았습니다. 사고 시점은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "조사",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "협력사 저장소 침해·인증서 탈취 후 사내 클라우드 접근", None,
              "DS 부문 협력사 소스코드 저장소 침해 → 업무 시스템 인증서 확보 → 업무용 클라우드 문서 공유 플랫폼 접근·정보 다운로드(발생 시점 미공개)", u, "미확인"),
        stage("disclosed", "당국 조사 착수·보도", "2026-12-27",
              "인증서 교체·외부 접속 제한, 개인정보보호위원회 조사 착수, 보안뉴스 보도", u),
    ],
    "sources": [
        press_src("보안뉴스 — 삼성전자, 협력사 해킹에 개인정보 1600여건 유출... 개인정보위 조사 착수", u, "2026-12-27"),
    ],
    "aliases": ["삼성전자", "삼성전자 DS", "Samsung Electronics", "삼성전자 해킹"],
})

# 10) 토스 — 미국 보안업체 나이트폴 해킹으로 접근 키 탈취, 임직원·제휴사 직원 4,507명 정보 유출
u = "https://www.boannews.com/news/articleView.html?idxno=148253"
NEW.append({
    "incident_id": "toss-nightfall-2026",
    "org": "토스(비바리퍼블리카) — 미국 나이트폴 해킹 경유",
    "org_en": "Toss (Viva Republica) / Nightfall AI",
    "region": "domestic",
    "country": "KR",
    "industry": "금융·핀테크",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 토스 공식 홈페이지 안내를 인용한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "credential",
    "headline": "미국 DLP 업체 나이트폴 해킹으로 토스 접근 키 탈취 — 임직원·제휴사 직원 4,507명 정보 유출",
    "summary": "토스가 이용하는 미국 데이터 유출 방지(DLP) 전문 업체 나이트폴이 해킹 공격을 당하면서 토스와 제휴사 임직원 4,507명의 개인정보가 유출됐습니다. 토스는 2026년 12월 27일 공식 홈페이지를 통해 자사 계열사 및 제휴사 임직원들의 개인정보가 유출됐다고 밝혔습니다. 유출 항목은 토스 계열사 임직원의 이름, 성별, 회사명, 회사 및 개인 이메일 주소, 휴대전화번호, 프로필 사진, 내부 번호 등이며, 제휴업체의 경우 이름, 회사명, 회사 및 개인 이메일 주소, 휴대전화번호, 계정 ID 등이 유출된 것으로 파악됐습니다. 나이트폴은 고객사의 업무용 프로그램에 접속할 수 있는 키를 받고 있는데, 12월 24일 나이트폴이 해킹되며 토스가 나이트폴에 부여한 접근 키가 탈취됐고 해커가 이를 이용해 토스 사내 업무 도구에 접근해 임직원 개인정보를 조회하거나 다운로드한 것으로 알려졌습니다. 토스는 12월 24일 오후 5시경 나이트폴 공지를 통해 사고를 인지하고 즉시 보안 솔루션 연동을 해지하고 유출된 접근 키를 폐기했으며, 해커로 의심되는 IP 주소도 차단한 후 개인정보보호위원회와 한국인터넷진흥원(KISA)에 신고했습니다. 토스 내부 시스템이 침해된 정황은 확인되지 않았으며 개인정보 유출·피해 범위도 파악 중입니다.",
    "vector": block("미국 보안업체 나이트폴 해킹으로 토스가 부여한 접근 키 탈취 → 해커가 토스 사내 업무 도구에 접근(2026-12-24)", u, "2026-12-27"),
    "cause": block("공급망(보안업체 나이트폴) 해킹으로 접근 키 탈취 — 나이트폴의 침해 경로는 미공개", u, "2026-12-27"),
    "impact": block("토스 계열사·제휴사 임직원 4,507명: 이름, 성별, 회사명, 회사·개인 이메일, 휴대전화번호, 프로필 사진, 내부 번호(계열사) / 이름, 회사명, 회사·개인 이메일, 휴대전화번호, 계정 ID(제휴업체). 토스 내부 시스템 침해 정황은 미확인", u, "2026-12-27"),
    "remediation": block("나이트폴 연동 보안 솔루션 해지, 유출 접근 키 폐기, 의심 IP 차단, 개인정보보호위원회·KISA 신고, 피해 범위 파악 중", u, "2026-12-27"),
    "occurred_date": "2026-12-24",
    "occurred_precision": "day",
    "discovered_date": "2026-12-24",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-27",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-27 15:04)가 토스 공식 홈페이지 안내를 인용해 보도했습니다. 토스 안내 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "인지 시각·유출 규모·항목·조치는 보도에 인용된 토스 안내를 근거로 삼았습니다. 나이트폴의 침해 경로와 토스 내부 영향은 확인되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "나이트폴 해킹·토스 접근 키 탈취·사내 업무 도구 접근", "2026-12-24",
              "미국 DLP 업체 나이트폴 해킹, 토스가 부여한 접근 키 탈취, 해커가 토스 사내 업무 도구에 접근해 임직원 정보 조회·다운로드", u),
        stage("discovered", "나이트폴 공지로 인지·연동 해지·신고", "2026-12-24",
              "오후 5시경 인지, 보안 솔루션 연동 해지·접근 키 폐기·의심 IP 차단, 개인정보보호위원회·KISA 신고", u, "2026-12-24 17:00"),
        stage("disclosed", "토스 공식 홈페이지 안내·보도", "2026-12-27",
              "12월 27일 토스 공식 홈페이지 안내, 보안뉴스 보도", u),
    ],
    "sources": [
        press_src("보안뉴스 — 美 보안업체 해킹에 토스 불똥... 임직원·제휴사 직원 개인정보 유출", u, "2026-12-27"),
    ],
    "aliases": ["토스", "Toss", "나이트폴", "Nightfall", "토스 해킹"],
})

# 11) 보다폰 영국 — 시스템 무단 접근, 2만 5,000명 미만 고객 은행 계좌·부분 카드 정보 노출 가능
u = "https://www.bleepingcomputer.com/news/security/vodafone-data-breach-exposes-banking-details-of-some-uk-customers/"
NEW.append({
    "incident_id": "vodafone-uk-2026",
    "org": "보다폰 영국(Vodafone UK)",
    "org_en": "Vodafone UK",
    "region": "overseas",
    "country": "UK",
    "industry": "이동통신",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 보다폰 성명을 확인한 BleepingComputer 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "보다폰 영국 시스템 무단 접근 — 2만 5,000명 미만 고객 은행 계좌·부분 결제 카드 정보 노출 가능",
    "summary": "영국 통신사업자 보다폰(Vodafone)이 2만 5,000명 미만의 영국 고객에게 영향을 준 데이터 유출을 확인했습니다. 보다폰은 BleepingComputer에 2026년 12월 22일 시스템에 대한 무단 접근을 탐지하고 즉시 영향 시스템을 오프라인으로 전환했다고 밝혔습니다. 조사 결과 권한 없는 제3자가 일부 고객의 제한된 정보에 접근한 것으로 확인됐습니다. 레딧에 공유된 유출 통지에 따르면 접근된 것으로 보이는 정보는 이메일 주소와 개인 연락처, 부분 결제 카드 정보, 은행 계좌번호와 정렬 코드(sort code), 최근 단말기 구매 내역을 포함한 보다폰 계좌 정보입니다. 보다폰은 영향 고객이 2만 5,000명 미만이며 정보는 고객마다 다르다고 밝혔습니다. 유출 통지에는 PIN, 온라인 뱅킹 로그인 정보, 비밀번호는 포함되지 않았다고 적혀 있습니다. 보다폰은 사고 이후 추가 의심 활동이 탐지되지 않았고 통신 서비스에는 영향이 없었다며 영국 정보위원회(ICO) 등 규제기관에 신고했다고 밝혔습니다. 공격자가 시스템에 접근한 방법과 고객 데이터가 유출됐는지는 공개되지 않았습니다.",
    "vector": block("보다폰 시스템에 대한 무단 접근(2026-12-22 탐지) — 영향 시스템 즉시 오프라인", u, "2026-12-27"),
    "cause": block("시스템 무단 접근 — 접근 경로·취약점은 공개되지 않음", u, "2026-12-27"),
    "impact": block("영국 고객 2만 5,000명 미만: 이메일·개인 연락처, 부분 결제 카드 정보, 은행 계좌번호·정렬 코드, 보다폰 계좌 정보(최근 단말기 구매 내역 포함). PIN·온라인 뱅킹 로그인·비밀번호는 미포함", u, "2026-12-27"),
    "remediation": block("영향 시스템 즉시 오프라인, 조사·영향 고객 직접 통지, ICO 등 규제기관 신고, 고객 사기 예방 안내", u, "2026-12-27"),
    "occurred_date": "2026-12-22",
    "occurred_precision": "day",
    "discovered_date": "2026-12-22",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-27",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-27 11:40, Lawrence Abrams)가 보다폰 성명을 직접 인용해 보도했습니다. 유출 통지 전문(레딧 공유)은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "탐지일·영향 규모·항목·조치는 보도에 인용된 보다폰 성명과 유출 통지를 근거로 삼았습니다. 침해 경로·데이터 유출 여부는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "시스템 무단 접근 탐지·영향 시스템 오프라인", "2026-12-22",
              "2026-12-22 시스템 무단 접근 탐지, 영향 시스템 즉시 오프라인", u),
        stage("disclosed", "보다폰 확인·고객 통지·ICO 신고·보도", "2026-12-27",
              "영향 고객 직접 통지, ICO 등 규제기관 신고, BleepingComputer 보도", u),
    ],
    "sources": [
        press_src("BleepingComputer — Vodafone data breach exposes banking details of some UK customers", u, "2026-12-27"),
    ],
    "aliases": ["보다폰", "Vodafone", "Vodafone UK", "보다폰 영국"],
})

# 12) 로저스 커뮤니케이션즈 — 내부 시스템 무단 접근, 인터넷·TV 고객 정보 노출
u = "https://www.bleepingcomputer.com/news/security/rogers-warns-of-data-breach-impacting-internet-and-tv-customers/"
NEW.append({
    "incident_id": "rogers-2026",
    "org": "로저스 커뮤니케이션즈(Rogers Communications)",
    "org_en": "Rogers Communications",
    "region": "overseas",
    "country": "CA",
    "industry": "통신",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 로저스 성명을 확인한 BleepingComputer 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "내부 고객지원 시스템에 외부 무단 접근 — 인터넷·TV 고객 이름·주소·계좌번호 노출",
    "summary": "캐나다 통신 대기업 로저스 커뮤니케이션즈(Rogers Communications)가 고객 정보가 담긴 내부 시스템에 공격자가 접근한 데이터 유출을 고객에게 경고했습니다. 로저스는 BleepingComputer에 2026년 12월 20일 사이버 사고를 탐지하고 즉시 영향 플랫폼의 보안을 확보했다고 밝혔습니다. 침해된 시스템은 임직원이 온타리오주, 뉴브런즈윅주, 뉴펀들랜드주 거주·기업 인터넷 및 TV 고객을 지원하는 데 쓰는 시스템입니다. 노출된 고객 정보는 이름, 주소, 이메일 주소, 전화번호, 로저스 계좌번호입니다. 회사는 신용카드 번호 등 금융 정보와 생년월일, 비밀번호는 이번 사고로 노출되지 않았다고 확인했습니다. 로저스는 플랫폼 보안을 즉시 확보하고 제3자의 무단 접근에 대한 조사를 시작했으며, 잠재적 영향 고객에게 통지하고 수사기관에 신고했습니다. 영향 고객 수, 공격자의 접근 방법, 고객 데이터 도난 여부는 공개되지 않았습니다. 로저스는 유출 통지에서 피싱과 회사 사칭 사기에 주의하고 강력하고 고유한 비밀번호를 사용하며 온라인 계정의 보안 질문을 정기적으로 갱신하라고 권고했습니다.",
    "vector": block("고객지원용 내부 시스템에 외부 무단 접근(2026-12-20 탐지) — 플랫폼 즉시 보안 조치", u, "2026-12-27"),
    "cause": block("내부 시스템 무단 접근 — 접근 경로·취약점은 공개되지 않음", u, "2026-12-27"),
    "impact": block("온타리오·뉴브런즈윅·뉴펀들랜드주 인터넷·TV 고객의 이름, 주소, 이메일, 전화번호, 로저스 계좌번호. 신용카드 등 금융 정보·생년월일·비밀번호는 미노출. 영향 고객 수 미공개", u, "2026-12-27"),
    "remediation": block("영향 플랫폼 즉시 보안 확보, 제3자 무단 접근 조사, 잠재 영향 고객 통지, 수사기관 신고, 피싱·사칭 주의 권고", u, "2026-12-27"),
    "occurred_date": "2026-12-20",
    "occurred_precision": "day",
    "discovered_date": "2026-12-20",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-27",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-27 10:37, Lawrence Abrams)가 로저스 성명을 직접 인용해 보도했습니다. 유출 통지(X 공유) 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "탐지일·노출 항목·조치는 보도에 인용된 로저스 성명을 근거로 삼았습니다. 침해 경로·영향 규모·데이터 도난 여부는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "내부 시스템 무단 접근 탐지·플랫폼 보안 조치", "2026-12-20",
              "2026-12-20 사이버 사고 탐지, 영향 플랫폼 즉시 보안 확보", u),
        stage("disclosed", "고객 경고·수사기관 신고·보도", "2026-12-27",
              "잠재 영향 고객 통지, 수사기관 신고, 피싱 주의 권고, BleepingComputer 보도", u),
    ],
    "sources": [
        press_src("BleepingComputer — Rogers warns of data breach impacting internet and TV customers", u, "2026-12-27"),
    ],
    "aliases": ["로저스", "Rogers", "Rogers Communications", "로저스 커뮤니케이션즈"],
})


def apply_updates(by_id):
    """기존 항목의 후속 확인 사실 보강(건수 변동 없음)."""
    # 연세대 — 12-27 유출 사실 확인·유출 항목·공격 시간대 보강
    y = by_id.get("yonsei-dec-2026")
    if y:
        u2 = "https://www.boannews.com/news/articleView.html?idxno=148254"
        if not any(s.get("url") == u2 for s in y.get("sources") or []):
            y["sources"].append(press_src(
                "보안뉴스 — 연세대, 해킹 정황 있더니 결국 개인정보 유출... 2달 새 또 유출사고", u2, "2026-12-27"))
        extra = (" 12월 27일 연세대 정보통신처는 교내 구성원들에게 문자메시지로 외부 비인가자가 대표 홈페이지와 "
                 "연세포털 사이트에 불법 접근해 일부 구성원 개인정보가 유출된 사실을 확인했다고 밝혔습니다. "
                 "현재까지 확인된 유출 항목은 주민등록번호, 아이디(학번·직번), 성명(국문·영문), 생년월일, 연락처, "
                 "이메일, 주소, 기본학적정보, 기본재직정보, 병역정보, 계좌번호 등입니다. 사고는 12월 24일 오전 10시 51분부터 "
                 "오후 1시 6분까지 약 2시간 15분에 걸쳐 발생했으며, 학교는 사고 인지 직후 서버 격리와 공격자 IP 차단 등 "
                 "보안 조치를 완료하고 관계기관에 신고했습니다.")
        if "12월 27일 연세대 정보통신처" not in y.get("summary", ""):
            y["summary"] = (y.get("summary") or "").rstrip() + extra
        y["impact"] = block("주민등록번호, 아이디(학번·직번), 성명(국문·영문), 생년월일, 연락처, 이메일, 주소, 기본학적정보, 기본재직정보, 병역정보, 계좌번호 등(12-27 학교 확인). 피해 인원·규모는 미공개", u2, "2026-12-27")
        if not any(st.get("key") == "confirmed" for st in y.get("stages") or []):
            y["stages"].append(stage("confirmed", "개인정보 유출 사실 확인·문자 안내", "2026-12-27",
                                     "정보통신처가 교내 구성원에게 문자로 유출 사실·유출 항목 안내, 서버 격리·공격자 IP 차단 등 조치 완료, 관계기관 신고", u2))
        y["incident_status_checked_on"] = TODAY

    # 부산교통공사 — 12-27 보안뉴스 후속 보도 출처 보강
    b = by_id.get("busan-transport-2026")
    if b:
        ub = "https://www.boannews.com/news/articleView.html?idxno=148251"
        if not any(s.get("url") == ub for s in b.get("sources") or []):
            b["sources"].append(press_src(
                "보안뉴스 — 부산도시철도 앱 개인정보 유출 의심... 이름·전화번호 등 노출 가능성", ub, "2026-12-27"))
        b["incident_status_checked_on"] = TODAY

    # 웹젠 뮤 모나크 — 12-28 보도로 데이터 무단 반출 확인·IP 유출 추가
    w = by_id.get("webzen-mu-monarch-2026")
    if w:
        uw = "https://www.dailysecu.com/news/articleView.html?idxno=210538"
        if not any(s.get("url") == uw for s in w.get("sources") or []):
            w["sources"].append(press_src(
                "데일리시큐 — [단독] 게임사 웹젠, '뮤 모나크' 이어 글로벌 '뮤 온라인'도 해킹…계정 아이디·이메일 유출 확인", uw, "2026-12-28"))
        extra = (" 12월 28일 후속 보도에서 웹젠은 뮤 모나크 운영관리 서버 비정상 접근(12월 17일) 조사 결과 공격자가 "
                 "보안 취약점을 악용해 관리 서버에 접근하고 데이터를 무단 반출한 사실을 확인했으며, 유출 정보에 내부 계정번호, "
                 "캐릭터 정보, 누적 충전금액, 유료 상품 구매내역, 게임 접속기록 등이 포함되고 일부 이용자의 IP 주소도 추가 유출된 "
                 "것으로 파악됐습니다. 같은 날 글로벌 뮤 온라인에서도 계정 아이디·이메일 유출이 확인됐으나 두 사고의 동일 조직·"
                 "취약점 연관성은 아직 확인되지 않았습니다.")
        if "12월 28일 후속 보도" not in w.get("summary", ""):
            w["summary"] = (w.get("summary") or "").rstrip() + extra
        w["impact"] = block("내부 계정번호, 캐릭터 정보, 누적 충전금액, 유료 상품 구매내역, 게임 접속기록, 일부 이용자 IP 주소(12-28 후속 보도로 무단 반출 확인). 전체 피해 규모 미공개", uw, "2026-12-28")
        w["incident_status_checked_on"] = TODAY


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
