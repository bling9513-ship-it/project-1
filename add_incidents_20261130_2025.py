# -*- coding: utf-8 -*-
"""2025년 사례 3건 추가(인크루트·SK쉴더스·로지텍/Cl0p Oracle EBS)."""
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE_DIR, "incidents_data.json")
CHECKED = "2026-11-30"

INCRUIT_HK = "https://www.hankyung.com/article/2025102401597"
INCRUIT_ZD = "https://zdnet.co.kr/view/?no=20251023143507"
INCRUIT_DT = "https://www.dt.co.kr/article/12024793"
SKSH_NOTICE = "https://www.skshieldus.com/customer-support/notice/customer-notice"
SKSH_ET = "https://www.etnews.com/20251027000295"
SKSH_BOAN = "https://www.boannews.com/news/articleView.html?idxno=139820"
LOGI_BC = "https://www.bleepingcomputer.com/news/security/logitech-confirms-data-breach-after-clop-extortion-attack/"
LOGI_SW = "https://www.securityweek.com/logitech-confirms-data-breach-following-designation-as-oracle-hack-victim/"
ORACLE_GTIG = "https://cloud.google.com/blog/topics/threat-intelligence/oracle-ebusiness-suite-zero-day-exploitation"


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
        "incident_id": "incruit-2025",
        "org": "인크루트㈜",
        "org_en": "Incruit Corp.",
        "region": "domestic",
        "country": "KR",
        "industry": "취업 포털",
        "case_number": None,
        "case_number_note": "개인정보위 의결 사건으로 공개된 사건번호가 없습니다(2025-10-22 전체회의 처분, 2025-10-23 발표).",
        "vector_type": "credential",
        "headline": "직원 PC 악성코드로 DB 접속계정 탈취 — 회원 727만 명·438GB 유출, 과징금 4억 6,300만 원",
        "summary": "개인정보보호위원회는 2025년 10월 22일 전체회의에서 인크루트에 과징금 4억 6,300만 원과 시정명령을 의결했습니다. 조사 결과 신원 미상의 해커가 2025년 1월 인터넷망에 연결된 인크루트 직원 업무용 PC에 악성코드를 감염시키고 개인정보취급자의 DB 접속계정을 탈취해 내부 시스템에 침투했습니다. 해커는 1월 19일부터 2월 23일까지 약 한 달간 전체 회원 727만 5,843명의 개인정보와 이력서·자기소개서·자격증 사본 등 개인 저장파일 5만 4,475건, 모두 438GB를 유출했습니다. 유출 항목은 이름·성별·휴대전화번호·학력·경력·사진과 장애·병역·고용지원금 대상 여부 등 18개입니다. 회사는 업무시간 외 비정상 DB 접속과 대용량 트래픽을 탐지하지 못해 두 달쯤 지나 해커의 협박 메일을 받고서야 유출을 인지했습니다. 2023년 7월에도 유출로 과징금 7,060만 원을 받은 뒤 3년 이내에 같은 위반이 반복돼 엄격한 기준이 적용됐습니다.",
        "vector": block("직원 업무용 PC 악성코드 감염 → 개인정보취급자 DB 접속계정 탈취 → 내부 시스템 침투", INCRUIT_DT, "2025-10-23"),
        "cause": block("업무시간 외 비정상 DB 접속·대용량 트래픽 미탐지, 개인정보취급자 PC의 인터넷망 분리 미실시 등 안전조치 의무 위반", INCRUIT_ZD, "2025-10-23"),
        "impact": block("회원 7,275,843명 개인정보 18개 항목 + 이력서·자기소개서·자격증 사본 등 54,475건(약 438GB)", INCRUIT_DT, "2025-10-23"),
        "remediation": block("과징금 4억 6,300만 원·공표 명령, 전문 CPO 신규 지정, 정보주체 피해회복 지원을 포함한 재발방지 계획 60일 내 보고 시정명령", INCRUIT_HK, "2025-10-24"),
        **dates(occurred="2025-01-19", occurred_p="day", decision="2025-10-22", decision_p="day"),
        "incident_status": "대응 중",
        "incident_status_source_url": INCRUIT_HK,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "결정",
        "regulatory_status_source_url": INCRUIT_ZD,
        "penalties": [{
            "kind": "과징금", "currency": "KRW", "amount_min": 463000000, "amount_max": 463000000,
            "stage": "결정", "source_url": INCRUIT_ZD, "source_date": "2025-10-23",
            "note": "2023년 7월 유출 과징금 7,060만 원에 이어 3년 이내 반복 위반으로 엄격 적용.",
        }],
        "stages": [
            stage("occurred", "악성코드 감염·DB 계정 탈취", "2025-01-19", "2025-01-19",
                  "직원 업무용 PC 악성코드 감염 후 DB 접속계정 탈취, 2월 23일까지 438GB 유출", INCRUIT_DT),
            stage("discovered", "협박 메일로 유출 인지", "2025-02-23", "2025년 2월",
                  "유출 시작 약 두 달 뒤 해커 협박 메일을 받고 인지(정확한 인지일은 공개되지 않음)", INCRUIT_ZD),
            stage("decision", "개인정보위 과징금 의결", "2025-10-22", "2025-10-22",
                  "과징금 4억 6,300만 원, CPO 지정·재발방지 계획 보고 시정명령 의결", INCRUIT_HK),
        ],
        "sources": [
            src("한국경제 — 해커에 취준생 730만명 정보 털렸다…인크루트 과징금 4억6300만원", INCRUIT_HK, "2025-10-24", "언론"),
            src("ZDNet Korea — 개보위, '취준생 730만명 정보 유출' 인크루트에 과징금 4.6억원", INCRUIT_ZD, "2025-10-23", "언론"),
            src("디지털타임스 — 취업 포털 인크루트 개인정보 관리 소홀에 과징금", INCRUIT_DT, "2025-10-23", "언론"),
        ],
        "aliases": ["인크루트", "Incruit", "취업포털"],
        "incident_category": "breach",
    },
    {
        "incident_id": "sk-shieldus-2025",
        "org": "SK쉴더스(주)",
        "org_en": "SK Shieldus Co., Ltd.",
        "region": "domestic",
        "country": "KR",
        "industry": "보안 서비스",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. KISA 신고 후 과기정통부·개인정보위 조사 단계이며(2025-10-28 보도 기준), 처분 전입니다.",
        "vector_type": "system",
        "headline": "허니팟에 연결된 직원 메일 탈취 — 고객사 120곳 정보 15.1GB 유출",
        "summary": "SK쉴더스가 해커 유인용 가상 시스템인 허니팟에 내부 직원 2명의 개인 메일 계정이 자동 로그인 상태로 연결돼 있던 점을 악용당해 고객사 정보 15.1GB가 유출됐습니다. 해커 집단 '블랙 슈란탁'은 24GB를 탈취했다고 주장했지만 과기정통부가 국회에 제출한 자료에서 확인된 유출 규모는 15.1GB였습니다. 유출 자료에는 SK텔레콤과 주요 금융기관 15곳을 포함한 민간기업 120곳, 일부 공공기관의 보안관제시스템 구축 자료·솔루션 검증 자료·시범 적용 테스트 결과가 포함된 것으로 파악됐습니다. 회사는 2025년 10월 18일 KISA에 침해 사실을 신고하고 20일 고객 공지를 게시했으며, 과기정통부 현장조사와 개인정보위 조사가 진행 중입니다.",
        "vector": block("허니팟에 자동 로그인 상태로 연결된 직원 개인 메일 계정을 통해 고객사 자료 탈취", SKSH_ET, "2025-10-27"),
        "cause": block("허니팟 관리 부실 — 직원 개인 메일 계정이 허니팟에 자동 로그인으로 연동", SKSH_ET, "2025-10-27"),
        "impact": block("15.1GB — 고객사 민간기업 120곳(금융기관 15곳 포함)·일부 공공기관의 보안관제·솔루션 검증·테스트 자료", SKSH_ET, "2025-10-27"),
        "remediation": block("KISA 신고(10-18), 고객 공지·사과(10-20), 전수 조사·보안 정책 전사 조치, 과기정통부 자료 보전·현장조사 협조", SKSH_NOTICE, "2025-10-20"),
        **dates(occurred="2025-10-17", occurred_p="day", discovered="2025-10-17", discovered_p="day",
                 disclosed="2025-10-20", disclosed_p="day"),
        "incident_status": "대응 중",
        "incident_status_source_url": SKSH_NOTICE,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "조사",
        "regulatory_status_source_url": SKSH_ET,
        "penalties": [],
        "stages": [
            stage("occurred", "다크웹에 데이터 게시", "2025-10-17", "2025-10-17",
                  "블랙 슈란탁이 24GB 탈취를 주장하며 다크웹에 샘플 게시, 회사가 실제 데이터 확인", SKSH_BOAN),
            stage("discovered", "KISA 신고", "2025-10-18", "2025-10-18",
                  "오전 10시 KISA에 침해 사실 신고, 전수 조사 착수", SKSH_BOAN),
            stage("disclosed", "고객 공지·사과", "2025-10-20", "2025-10-20",
                  "대표 명의 고객 공지, 조사·보안체계 강화 약속", SKSH_NOTICE),
            stage("disclosed", "유출 규모 확인(국회 제출자료)", "2025-10-27", "2025-10-27",
                  "과기정통부 자료로 15.1GB·민간기업 120곳·금융기관 15곳 유출 확인", SKSH_ET),
        ],
        "sources": [
            src("SK쉴더스 — 고객님께 드리는 말씀", SKSH_NOTICE, "2025-10-20", "공식"),
            src("전자신문 — SK쉴더스 해킹에 120개 민간기업·공공기관 정보 유출", SKSH_ET, "2025-10-27", "언론"),
            src("보안뉴스 — 허니팟이 독 됐나? 연결된 SK쉴더스 직원 이메일 털려 KISA 신고", SKSH_BOAN, "2025-10-18", "언론"),
        ],
        "aliases": ["SK쉴더스", "SK Shieldus", "허니팟", "블랙 슈란탁"],
        "incident_category": "breach",
    },
    {
        "incident_id": "logitech-2025",
        "org": "Logitech International S.A.",
        "org_en": "Logitech International S.A.",
        "region": "overseas",
        "country": "CH",
        "industry": "컴퓨터 주변기기",
        "case_number": None,
        "case_number_note": "사건번호는 없습니다. 로지텍 SEC 8-K(2025-11-14 제출)와 SIX 스위스 거래소 공표로 확인한 건입니다.",
        "vector_type": "web",
        "headline": "제3자 소프트웨어 제로데이로 데이터 유출 — Cl0p의 Oracle EBS 갈취 캠페인 피해",
        "summary": "로지텍은 2025년 11월 14일 SEC 8-K와 SIX 스위스 거래소 공표를 통해 제3자 소프트웨어 플랫폼의 제로데이 취약점을 이용한 침해로 내부 IT 시스템의 데이터가 유출됐다고 밝혔습니다. 유출 데이터에는 임직원·소비자의 제한적 정보와 고객·공급사 관련 정보가 포함된 것으로 보이지만, 주민등록번호나 신용카드 정보 같은 민감 개인정보는 해당 시스템에 저장돼 있지 않아 유출되지 않았다고 회사는 설명했습니다. 제품·사업 운영·제조에는 영향이 없고 재무 상태에 중대한 영향도 없을 것으로 봤습니다. 보안 업계는 이 사건을 2025년 7월부터 이어진 Cl0p의 Oracle E-Business Suite 데이터 탈취·갈취 캠페인과 연결하고 있으며, Cl0p는 로지텍에서 1.8TB를 확보했다고 주장했습니다.",
        "vector": block("제3자 소프트웨어 플랫폼 제로데이 취약점을 이용해 내부 IT 시스템 데이터 복제", LOGI_BC, "2025-11-14"),
        "cause": block("제3자 소프트웨어 제로데이 취약점(패치 배포 후 적용). 보안 업계는 Oracle EBS 취약점 악용 캠페인으로 지목", LOGI_SW, "2025-11-17"),
        "impact": block("임직원·소비자 제한 정보와 고객·공급사 데이터. 주민번호·신용카드 정보는 미저장으로 유출 없음. Cl0p는 1.8TB 확보 주장", LOGI_BC, "2025-11-14"),
        "remediation": block("외부 보안업체와 조사·대응, 제로데이 패치 적용, 제품·운영 영향 없음 확인, 규제 공표", LOGI_BC, "2025-11-14"),
        **dates(disclosed="2025-11-14", disclosed_p="day"),
        "incident_status": "대응 중",
        "incident_status_source_url": LOGI_BC,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "미확인",
        "regulatory_status_source_url": LOGI_SW,
        "penalties": [],
        "stages": [
            stage("occurred", "Oracle EBS 제로데이 악용 캠페인", "2025-08-09", "2025-08-09",
                  "보안 업계가 CVE-2025-61882 등 제로데이 악용을 2025년 8월 9일부터 추적(캠페인 기준)", ORACLE_GTIG),
            stage("disclosed", "8-K·거래소 공표", "2025-11-14", "2025-11-14",
                  "데이터 유출 사실과 영향 범위 공표", LOGI_BC),
            stage("disclosed", "Cl0p 피해 지목 보도", "2025-11-17", "2025-11-17",
                  "Cl0p 유출 사이트에 로지텍이 1.8TB와 함께 게시된 사실 보도", LOGI_SW),
        ],
        "sources": [
            src("BleepingComputer — Logitech confirms data breach after Clop extortion attack", LOGI_BC, "2025-11-14", "언론"),
            src("SecurityWeek — Logitech Confirms Data Breach Following Designation as Oracle Hack Victim", LOGI_SW, "2025-11-17", "언론"),
            src("Google Cloud(Mandiant) — Oracle E-Business Suite Zero-Day Exploited in Widespread Extortion Campaign", ORACLE_GTIG, "2025-10-09", "공식"),
        ],
        "aliases": ["로지텍", "Logitech", "Cl0p", "Oracle EBS"],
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
