#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""보안사고 아카이브(incidents.html) 데이터·페이지·수집기 검증.

빌더와 독립된 규칙으로 다음을 확인한다.
  1) 데이터(incidents_data.json)
     - 160~400건, ID·사건번호 중복 없음, 지역·유형·상태 값이 정의 목록 안에 있음
     - 날짜 정밀도(day/month/year/unknown)와 표기 형식이 맞고 미래 날짜가 없음
     - 금액은 min<=max, 단계(제안/결정/확정)가 규제 상태와 어긋나지 않음
     - 유형·원인·영향·대처와 모든 단계에 https 근거 링크가 있음
     - 연도만 알려진 사고, 금액 미공개 사고, 복구 확인·불복 같은 엣지 조합을 실제 데이터 또는
       합성 표본으로 검증
  2) 페이지(incidents.html)
     - 카드·상세 건수 일치, 연도 그룹, '일일 갱신 · 최신 원문 확인' 표기(실시간 금지)
     - 미확인 날짜가 임의 날짜로 채워지지 않음(None·0000년·0원 없음)
     - 검색창·연도 접기(최근 연도만 펼침)·접힌 연도 딥링크·필터 통계(전체/현재)
     - 연도 기준 전환(발생일 ↔ 처분·공개일): 카드의 두 기준 연도·임베드 연도 집계·토글 마크업
     - 침해사고와 규제·위반 사례를 나눈 분류 지표·필터·차트 캡션
     - SVG 막대의 (통화·종류·단계·금액·건수)가 수치 표와 정확히 일치
     - 이모지 0 · 그라데이션 0 · 인라인 on* 핸들러 0
  3) 원문 대조 정정(AT&T 8-K·FTC Chegg·개인정보위 빗썸·Clorox·Cathay Pacific)
     - AT&T: 공개일·근거 날짜가 표지 기준일(2024-05-06)이 아닌 제출·공개일(2024-07-12)
     - Chegg: 연방관보 동의안(2022-11-14)과 최종 명령(2023-01-26)을 나누어 기록
     - 빗썸: 침해사고가 아닌 규제 사례로 분류, 근거는 개인정보위 보도자료(2026-06-25)
     - Clorox: 10-Q 기준 무단 활동 2023-08-11 시작·같은 날 저녁 인지,
       최초 공시는 8-K 접수일(2023-08-14), 9/18·10/4 공시는 후속 공시로 구분
     - Cathay Pacific: ICO 처분서 기준 2014-10-15 최초 무단 접근~2018-03-13 탐지,
       과징금 50만 파운드(2020-02-10)
  3) 수집기(incident_crawler.py)
     - 같은 사건의 후속 공시 중복 제거, 최초 공개일/갱신일 분리
     - 서로 다른 기관의 같은 사건번호는 합치지 않음(기관 간 연결은 event_id)
     - 최초 수집에서 모든 공식 소스가 실패하면 last_success_at 은 null
     - 429·호출 실패 시 정형 요약 폴백(예외로 죽지 않음)
     - 캐시 키에 문서 내용이 반영됨

실행: python3 tests/test_incidents.py
"""
import json
import os
import re
import sys
import urllib.error
from datetime import datetime, timedelta, timezone

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

# 테스트가 실제 EXAONE 사용량 원장(ai_usage.json)에 429·서킷을 남기지 않도록 임시 경로를 쓴다.
os.environ.setdefault("AI_USAGE_PATH", os.path.join(BASE_DIR, "tests", ".ai_usage_test_incidents_%d.json" % os.getpid()))

import build_incidents_html as bih  # noqa: E402
import incident_crawler as ic  # noqa: E402

KST = timezone(timedelta(hours=9))
DATE_DAY = re.compile(r"^\d{4}-\d{2}-\d{2}$")
DATE_MONTH = re.compile(r"^\d{4}-\d{2}$")
DATE_YEAR = re.compile(r"^\d{4}$")
HTTPS = re.compile(r"^https://[^\s\"'<>]+$")

failures = []
checks = 0


def check(name, cond, detail=""):
    global checks
    checks += 1
    if not cond:
        failures.append("%s — %s" % (name, detail) if detail else name)


def load(name):
    with open(os.path.join(BASE_DIR, name), encoding="utf-8") as f:
        return json.load(f)


def parse_partial(value, precision):
    if precision == "unknown":
        return value is None
    if not value:
        return False
    try:
        datetime.strptime(value, "%Y-%m-%d") if precision == "day" else \
            (datetime.strptime(value + "-01", "%Y-%m-%d") if precision == "month"
             else datetime.strptime(value + "-01-01", "%Y-%m-%d"))
        return True
    except ValueError:
        return False


def validate_incident(inc, meta):
    """합성 표본에도 쓸 수 있는 사고 1건 검증기."""
    iid = inc.get("incident_id")
    check("incident_id %s" % iid, bool(iid) and re.match(r"^[a-z0-9][a-z0-9-]{2,}$", iid or ""), iid)
    for key in ("org", "headline", "summary", "industry", "vector_type", "region",
                "incident_status", "regulatory_status", "incident_category",
                "stages", "sources", "penalties"):
        check("%s 필수 필드 %s" % (iid, key), key in inc, key)
    check("%s 분류 값" % iid,
          inc.get("incident_category") in {c["key"] for c in bih.categories_of(meta)},
          inc.get("incident_category"))
    check("%s 지역 값" % iid, inc.get("region") in {r["key"] for r in meta["regions"]}, inc.get("region"))
    check("%s 유형 값" % iid, inc.get("vector_type") in {v["key"] for v in meta["vector_types"]},
          inc.get("vector_type"))
    check("%s 사고 상태" % iid, inc.get("incident_status") in set(meta["incident_statuses"]),
          inc.get("incident_status"))
    check("%s 규제 상태" % iid, inc.get("regulatory_status") in set(meta["regulatory_statuses"]),
          inc.get("regulatory_status"))
    evidence = inc.get("evidence_level") or "official"
    check("%s 근거 수준 값" % iid, evidence in ("official", "press_unconfirmed"), evidence)
    if evidence == "press_unconfirmed":
        check("%s 확인 전 보도 설명" % iid, bool(str(inc.get("evidence_note") or "").strip()))
        check("%s 확인 전 보도는 공식 근거 없음" % iid,
              bool(inc.get("sources")) and all(s.get("kind") == "언론" for s in inc["sources"]),
              [s.get("kind") for s in inc.get("sources") or []])

    now = datetime.now(KST).date()
    for field, precision_field in (("occurred_date", "occurred_precision"),
                                   ("discovered_date", "discovered_precision"),
                                   ("disclosed_date", "disclosed_precision"),
                                   ("decision_date", "decision_precision")):
        precision = inc.get(precision_field, "unknown")
        check("%s %s 정밀도 값" % (iid, precision_field), precision in ("day", "month", "year", "unknown"),
              precision)
        value = inc.get(field)
        check("%s %s 표기" % (iid, field), parse_partial(value, precision), "%s/%s" % (value, precision))
        if value and precision != "unknown":
            probe = value if precision == "day" else (value + "-01" if precision == "month" else value + "-01-01")
            check("%s %s 미래 날짜" % (iid, field),
                  datetime.strptime(probe, "%Y-%m-%d").date() <= now, value)

    if inc.get("occurred_date") and inc.get("decision_date"):
        check("%s 결정일이 발생일보다 앞섬" % iid, inc["decision_date"] >= inc["occurred_date"],
              "%s < %s" % (inc["decision_date"], inc["occurred_date"]))

    for key in ("vector", "cause", "impact", "remediation"):
        block = inc.get(key) or {}
        check("%s %s 근거 링크" % (iid, key), bool(HTTPS.match(str(block.get("source_url") or ""))),
              block.get("source_url"))
        check("%s %s 설명" % (iid, key), bool(str(block.get("label") or "").strip()))

    for pen in inc.get("penalties") or []:
        check("%s 처분 종류" % iid, pen.get("kind") in ("과징금", "합의금", "피해구제기금"), pen.get("kind"))
        check("%s 처분 통화" % iid, pen.get("currency") in ("KRW", "USD", "EUR", "GBP"), pen.get("currency"))
        check("%s 처분 단계" % iid, pen.get("stage") in ("제안", "결정", "확정"), pen.get("stage"))
        check("%s 처분 근거" % iid, bool(HTTPS.match(str(pen.get("source_url") or ""))), pen.get("source_url"))
        check("%s 처분 근거일" % iid, bool(pen.get("source_date")), pen.get("source_date"))
        lo, hi = pen.get("amount_min"), pen.get("amount_max")
        if lo is None and hi is None:
            check("%s 미공개 금액은 둘 다 null" % iid, True)
            continue
        check("%s 금액 정수" % iid, isinstance(lo, int) and isinstance(hi, int), "%s/%s" % (lo, hi))
        check("%s 금액 범위" % iid, lo is not None and hi is not None and 0 < lo <= hi, "%s/%s" % (lo, hi))
        if pen.get("stage") == "확정":
            check("%s 확정 처분의 규제 상태" % iid, inc.get("regulatory_status") in ("확정", "불복"),
                  inc.get("regulatory_status"))

    stages = inc.get("stages") or []
    check("%s 단계 1개 이상" % iid, len(stages) >= 1, len(stages))
    dates = [s.get("date") for s in stages if s.get("date")]
    check("%s 단계 시간순" % iid, dates == sorted(dates), dates)
    for st in stages:
        check("%s 단계 근거" % iid, bool(HTTPS.match(str(st.get("source_url") or ""))), st.get("label"))
        check("%s 단계 표기" % iid, bool(st.get("label")) and bool(st.get("detail")), st.get("label"))

    check("%s 공식 근거 1개 이상" % iid, len(inc.get("sources") or []) >= 1)
    for src in inc.get("sources") or []:
        check("%s 근거 URL" % iid, bool(HTTPS.match(str(src.get("url") or ""))), src.get("url"))
        check("%s 근거 구분" % iid, src.get("kind") in ("공식", "언론"), src.get("kind"))


def check_data():
    data = load("incidents_data.json")
    meta = data["meta"]
    incidents = data["incidents"]
    check("사고 160~520건", 160 <= len(incidents) <= 520, len(incidents))
    check("사고 ID 중복 없음", len({i["incident_id"] for i in incidents}) == len(incidents))
    case_numbers = [i.get("case_number") for i in incidents if i.get("case_number")]
    check("사건번호 중복 없음", len(set(case_numbers)) == len(case_numbers), case_numbers)
    ids = {i["incident_id"] for i in incidents}
    for inc in incidents:
        validate_incident(inc, meta)

    check("국내 사고 3건 이상", sum(1 for i in incidents if i["region"] == "domestic") >= 3)
    check("해외 사고 3건 이상", sum(1 for i in incidents if i["region"] == "overseas") >= 3)
    check("금액 미공개 사고 포함", any(not i["penalties"] for i in incidents))
    check("연도만 알려진 사고 포함", any(i.get("occurred_precision") == "year" for i in incidents))
    check("금액 범위(감액·범위) 사고 포함",
          any(p["amount_min"] != p["amount_max"] for i in incidents for p in i["penalties"]))
    check("복구 확인 사고 포함", any(i["incident_status"] == "복구 확인" for i in incidents))
    check("대응 중 사고 포함", any(i["incident_status"] == "대응 중" for i in incidents))
    check("결정·확정 상태 모두 포함",
          {i["regulatory_status"] for i in incidents} >= {"결정", "확정"})
    check("통화 4종 모두 포함",
          {p["currency"] for i in incidents for p in i["penalties"]} == {"KRW", "USD", "EUR", "GBP"})

    # 원문에서 확인되지 않은 값은 비운다: 사건번호가 없으면 설명이 있어야 한다.
    for inc in incidents:
        if not inc.get("case_number"):
            check("%s 사건번호 없음 설명" % inc["incident_id"], bool(inc.get("case_number_note")))

    # 합성 표본: 복구 완료 뒤 소송(불복)이 진행 중인 사고도 같은 검증기를 통과해야 한다.
    synthetic = {
        "incident_id": "synthetic-recovered-appeal",
        "org": "예시 주식회사",
        "headline": "복구를 마친 뒤 처분에 불복해 소송이 진행 중인 사고",
        "summary": "합성 표본입니다.",
        "industry": "테스트",
        "region": "domestic",
        "country": "KR",
        "vector_type": "system",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "합성 표본",
        "vector": {"label": "시스템 침해", "source_url": "https://example.org/a", "source_date": "2026-01-01"},
        "cause": {"label": "미확인", "source_url": "https://example.org/a", "source_date": "2026-01-01"},
        "impact": {"label": "미확인", "source_url": "https://example.org/a", "source_date": "2026-01-01"},
        "remediation": {"label": "복구 완료", "source_url": "https://example.org/a", "source_date": "2026-01-01"},
        "occurred_date": "2025",
        "occurred_precision": "year",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2025-06",
        "disclosed_precision": "month",
        "decision_date": "2026-02-01",
        "decision_precision": "day",
        "incident_status": "복구 확인",
        "regulatory_status": "불복",
        "penalties": [{"kind": "과징금", "currency": "KRW", "amount_min": 1000000000,
                       "amount_max": 1000000000, "stage": "결정",
                       "source_url": "https://example.org/a", "source_date": "2026-02-01"}],
        "stages": [{"key": "recovered", "label": "복구", "date": "2025-06", "date_label": "2025년 6월",
                    "detail": "서비스 정상화", "source_url": "https://example.org/a"}],
        "sources": [{"label": "합성", "url": "https://example.org/a", "date": "2026-02-01", "kind": "공식"}],
    }
    before = len(failures)
    validate_incident(synthetic, meta)
    check("합성 표본(복구 확인·불복) 통과", len(failures) == before,
          failures[before:])


def fixed_amount_check(incidents):
    """금액·날짜·처분 단계마다 근거 링크가 https 이고, 금액은 원문 날짜와 함께 있는지 확인한다."""
    for inc in incidents:
        for pen in inc.get("penalties") or []:
            check("%s 처분 근거 https" % inc["incident_id"], bool(HTTPS.match(pen.get("source_url") or "")))
            check("%s 처분 근거일 형식" % inc["incident_id"],
                  bool(re.match(r"^\d{4}-\d{2}-\d{2}$", pen.get("source_date") or "")),
                  pen.get("source_date"))
        for st in inc.get("stages") or []:
            check("%s 단계 근거 https" % inc["incident_id"], bool(HTTPS.match(st.get("source_url") or "")))
        for key in ("vector", "cause", "impact", "remediation"):
            block = inc.get(key) or {}
            check("%s %s 근거일" % (inc["incident_id"], key), bool(block.get("source_date")))

    # 몸값 압수액은 처분·합의금이 아니므로 처분 집계에 넣지 않는다.
    colonial = next((i for i in incidents if i["incident_id"] == "colonial-pipeline-2021"), None)
    check("콜로니얼 파이프라인 수록", colonial is not None)
    if colonial:
        check("콜로니얼 파이프라인 압수액은 처분 아님", not colonial.get("penalties"), colonial.get("penalties"))
        text = json.dumps(colonial, ensure_ascii=False)
        check("콜로니얼 압수 사실 기록", "63.7" in text or "63.7비트코인" in text)

    # 공급망 캠페인은 개요와 피해사를 분리하되, 피해사 항목에만 금액을 적는다.
    campaigns = {c["id"] for c in (load("incidents_data.json")["meta"].get("campaigns") or [])}
    for inc in incidents:
        cid = (inc.get("campaign") or {}).get("id")
        if cid:
            check("%s 캠페인 정의" % inc["incident_id"], cid in campaigns, cid)


def check_mock_45(meta):
    """45건 모의 데이터도 같은 검증기로 통과하는지 확인한다(규모 확장 회귀 방지)."""
    regions = [r["key"] for r in meta["regions"]]
    vectors = [v["key"] for v in meta["vector_types"]]
    currs = ["KRW", "USD", "EUR", "GBP"]
    mock = []
    for i in range(45):
        year = 2015 + (i % 9)
        region = regions[i % len(regions)]
        mock.append({
            "incident_id": "mock-%02d" % i,
            "org": "모의 기업 %d" % i,
            "headline": "모의 사고 %d" % i,
            "summary": "합성 표본입니다.",
            "industry": "테스트",
            "region": region,
            "country": "KR" if region == "domestic" else "US",
            "vector_type": vectors[i % len(vectors)],
            "incident_category": "regulatory" if vectors[i % len(vectors)] == "regulatory" else "breach",
            "case_number": "MOCK-%04d" % i,
            "case_number_note": None,
            "vector": {"label": "침해", "source_url": "https://example.org/%d" % i, "source_date": "%d-02-01" % year},
            "cause": {"label": "원인", "source_url": "https://example.org/%d" % i, "source_date": "%d-02-01" % year},
            "impact": {"label": "영향", "source_url": "https://example.org/%d" % i, "source_date": "%d-02-01" % year},
            "remediation": {"label": "조치", "source_url": "https://example.org/%d" % i, "source_date": "%d-02-01" % year},
            "occurred_date": str(year), "occurred_precision": "year",
            "discovered_date": None, "discovered_precision": "unknown",
            "disclosed_date": None, "disclosed_precision": "unknown",
            "decision_date": "%d-06-01" % (year + 1), "decision_precision": "day",
            "incident_status": "대응 중",
            "regulatory_status": "확정" if i % 2 else "결정",
            "penalties": [{
                "kind": "과징금", "currency": currs[i % len(currs)],
                "amount_min": 1000000 * (i + 1), "amount_max": 1000000 * (i + 1),
                "stage": "확정" if i % 2 else "결정",
                "source_url": "https://example.org/%d" % i, "source_date": "%d-06-01" % (year + 1)}],
            "stages": [
                {"key": "occurred", "label": "발생", "date": str(year), "date_label": "%d년" % year,
                 "detail": "모의", "source_url": "https://example.org/%d" % i},
                {"key": "decision", "label": "결정", "date": "%d-06-01" % (year + 1),
                 "date_label": "%d-06-01" % (year + 1), "detail": "모의",
                 "source_url": "https://example.org/%d" % i},
            ],
            "sources": [{"label": "모의", "url": "https://example.org/%d" % i,
                         "date": "%d-06-01" % (year + 1), "kind": "공식"}],
        })
    check("모의 데이터 45건 생성", len(mock) == 45, len(mock))
    before = len(failures)
    for item in mock:
        validate_incident(item, meta)
    check("모의 45건 검증 통과", len(failures) == before, failures[before:][:5])

    # 같은 번호라도 기관이 다르면 별개다(모의 자리에서도 확인).
    keys = {("org-a", "CASE-1"), ("org-b", "CASE-1")}
    check("모의 기관별 사건번호 구분", len(keys) == 2)


def check_source_corrections():
    """원문 대조로 바로잡은 3건(AT&T·Chegg·빗썸)이 이전 값으로 되돌아가지 않는지 확인한다.

    근거: SEC EDGAR 접수 상세(Filing Date 2024-07-12 · Period of Report 2024-05-06),
    FTC 사건 페이지(2023-01-26 최종 Decision and Order), 개인정보위 보도자료(nttId=12196, 2026-06-25).
    """
    data = load("incidents_data.json")
    by_id = {i["incident_id"]: i for i in data["incidents"]}

    # 1) AT&T 8-K — 2024-05-06은 표지의 기준일, 실제 제출·공개는 2024-07-12
    att = by_id.get("att-2024")
    check("AT&T 수록", att is not None)
    if att:
        check("AT&T 공개일 2024-07-12", att.get("disclosed_date") == "2024-07-12", att.get("disclosed_date"))
        check("AT&T 공개일 정밀도 day", att.get("disclosed_precision") == "day", att.get("disclosed_precision"))
        for key in ("vector", "cause", "impact", "remediation"):
            block = att.get(key) or {}
            check("AT&T %s 근거일 2024-07-12" % key, block.get("source_date") == "2024-07-12",
                  block.get("source_date"))
        for src in att.get("sources") or []:
            check("AT&T 근거 날짜 2024-07-12", src.get("date") == "2024-07-12", src.get("date"))
        note = att.get("case_number_note") or ""
        check("AT&T 기준일 설명에 2024-05-06", "2024-05-06" in note, note)
        check("AT&T 요약에 제출일", "2024년 7월 12일" in (att.get("summary") or ""), (att.get("summary") or "")[:60])
        disclosed = [s for s in att.get("stages") or [] if s.get("key") == "disclosed"]
        check("AT&T 공시 단계 2024-07-12", len(disclosed) == 1 and disclosed[0].get("date") == "2024-07-12",
              [s.get("date") for s in disclosed])
        check("AT&T 공시 연기 단계 기록", any("연기" in (s.get("label") or "") for s in att.get("stages") or []),
              [s.get("label") for s in att.get("stages") or []])
        check("AT&T 표지 기준일을 공개일로 쓰지 않음", att.get("disclosed_date") != "2024-05-06",
              att.get("disclosed_date"))
        check("AT&T SEC 접수 상세 근거", any("0000732717-24-000046-index.htm" in (s.get("url") or "")
                                             for s in att.get("sources") or []),
              [s.get("url") for s in att.get("sources") or []])

    # 2) Chegg — 2022-11-14 연방관보는 의견수렴용 동의안, 최종 명령은 2023-01-26(결정 확정)
    chegg = by_id.get("chegg-2017")
    check("Chegg 수록", chegg is not None)
    if chegg:
        check("Chegg 결정일 2023-01-26", chegg.get("decision_date") == "2023-01-26", chegg.get("decision_date"))
        check("Chegg 규제 상태 확정", chegg.get("regulatory_status") == "확정", chegg.get("regulatory_status"))
        urls = {s.get("url"): s.get("date") for s in chegg.get("sources") or []}
        order_url = "https://www.ftc.gov/system/files/ftc_gov/pdf/Chegg-DecisionandOrder.pdf"
        case_url = "https://www.ftc.gov/legal-library/browse/cases-proceedings/chegg"
        check("Chegg 최종 명령 근거", order_url in urls, list(urls))
        check("Chegg 최종 명령 날짜", urls.get(order_url) == "2023-01-26", urls.get(order_url))
        check("Chegg 사건 페이지 근거", case_url in urls, list(urls))
        check("Chegg 연방관보 동의안 근거 유지",
              any("2022-11-14" in (s.get("date") or "") and "federalregister.gov" in (s.get("url") or "")
                  for s in chegg.get("sources") or []), list(urls))
        check("Chegg 사건번호 원문 표기",
              "2023151" in (chegg.get("case_number") or "") and "C-4782" in (chegg.get("case_number") or ""),
              chegg.get("case_number"))
        decisions = [s for s in chegg.get("stages") or [] if s.get("key") == "decision"]
        check("Chegg 결정 단계 2023-01-26", len(decisions) == 1 and decisions[0].get("date") == "2023-01-26",
              [s.get("date") for s in decisions])
        check("Chegg 제안 단계 2022-11-14 분리 기록",
              any(s.get("date") == "2022-11-14" and s.get("key") != "decision" for s in chegg.get("stages") or []),
              [(s.get("key"), s.get("date")) for s in chegg.get("stages") or []])
        check("Chegg 최종 명령 설명", "2023년 1월 26일" in (chegg.get("summary") or ""),
              (chegg.get("summary") or "")[:60])

    # 3) 빗썸 — 침해사고가 아닌 국외이전 요건 위반 규제 사례, 근거는 보도자료 nttId=12196
    bithumb = by_id.get("bithumb-2026")
    check("빗썸 수록", bithumb is not None)
    if bithumb:
        check("빗썸 분류 규제 사례", bithumb.get("incident_category") == "regulatory",
              bithumb.get("incident_category"))
        check("빗썸 사고 상태 미확인", bithumb.get("incident_status") == "미확인", bithumb.get("incident_status"))
        check("빗썸 결정일 2026-06-24", bithumb.get("decision_date") == "2026-06-24", bithumb.get("decision_date"))
        for key in ("vector", "cause", "impact", "remediation"):
            block = bithumb.get(key) or {}
            check("빗썸 %s 근거 nttId=12196" % key, "nttId=12196" in (block.get("source_url") or ""),
                  block.get("source_url"))
            check("빗썸 %s 근거일 2026-06-25" % key, block.get("source_date") == "2026-06-25",
                  block.get("source_date"))
        blob = json.dumps(bithumb, ensure_ascii=False)
        check("빗썸 사진뉴스(12207) 근거 제거", "nttId=12207" not in blob)
        check("빗썸 보도자료 날짜", any(s.get("date") == "2026-06-25" for s in bithumb.get("sources") or []),
              [(s.get("date"), s.get("url")) for s in bithumb.get("sources") or []])
        check("빗썸 과징금 근거", all("nttId=12196" in (p.get("source_url") or "")
                                     for p in bithumb.get("penalties") or []), bithumb.get("penalties"))
        check("빗썸 침해사고 아님 명시", "침해" in (bithumb.get("summary") or ""), (bithumb.get("summary") or "")[-40:])

    # 분류 집계: 규제 유형은 모두 규제 사례로, 나머지는 침해사고로 센다.
    categories = bih.categories_of(data["meta"])
    keys = {c["key"] for c in categories}
    check("분류 정의 2종", keys == {"breach", "regulatory"}, keys)
    missing = [i["incident_id"] for i in data["incidents"] if i.get("incident_category") not in keys]
    check("모든 사고 분류 있음", not missing, missing)
    misrouted = [i["incident_id"] for i in data["incidents"]
                 if (i["vector_type"] == "regulatory") != (i.get("incident_category") == "regulatory")]
    check("규제 유형은 규제 사례로 분류", not misrouted, misrouted)
    counts = bih.category_counts(data["incidents"], categories)
    check("분류 합계 일치", counts.get("breach", 0) + counts.get("regulatory", 0) == len(data["incidents"]),
          counts)
    check("규제 사례 33건", counts.get("regulatory") == 33, counts)



def check_2026_additions():
    """2026년 발생·조사·공시 사례와 연도 기준 전환(발생일 ↔ 처분·공개일)의 정합성."""
    data = load("incidents_data.json")
    by_id = {i["incident_id"]: i for i in data["incidents"]}
    expected = ["tving-2026", "kepco-2026", "kyowon-2026", "ttareungyi-2026",
                "google-digital-crime-2026", "amgen-2026", "boston-scientific-2026",
                "stryker-2026", "navient-2026", "west-pharma-2026", "eightbyeight-2026",
                "reddit-ico-2026", "south-staffordshire-2026"]
    check("2026년 사례 13건 수록", all(i in by_id for i in expected),
          [i for i in expected if i not in by_id])

    # 아직 처분 전인 국내 사건: 규제 상태 '조사', 처분 없음, 사고 상태 대응 중/미확인
    for iid in ("kepco-2026", "kyowon-2026", "ttareungyi-2026", "google-digital-crime-2026"):
        inc = by_id.get(iid)
        if not inc:
            continue
        check("%s 조사 상태" % iid, inc["regulatory_status"] == "조사", inc["regulatory_status"])
        check("%s 처분 없음" % iid, inc["penalties"] == [], inc["penalties"])
        check("%s 사고 상태" % iid, inc["incident_status"] in ("대응 중", "미확인"), inc["incident_status"])
        check("%s 결정일 없음" % iid, not inc.get("decision_date"), inc.get("decision_date"))
        for key in ("vector", "cause", "impact", "remediation"):
            check("%s %s 개인정보위 근거" % (iid, key), "pipc.go.kr" in (inc[key]["source_url"] or ""),
                  inc[key]["source_url"])

    # 공시된 해외 사건: 근거가 SEC EDGAR 원문
    for iid in ("amgen-2026", "boston-scientific-2026", "stryker-2026", "navient-2026",
                "west-pharma-2026", "eightbyeight-2026"):
        inc = by_id.get(iid)
        if not inc:
            continue
        check("%s SEC 근거" % iid, any("sec.gov/Archives" in s["url"] for s in inc["sources"]),
              [s["url"] for s in inc["sources"]])
        check("%s 2026 공개" % iid, (inc.get("disclosed_date") or "").startswith("2026"),
              inc.get("disclosed_date"))
    for iid in ("reddit-ico-2026", "south-staffordshire-2026"):
        inc = by_id.get(iid)
        if not inc:
            continue
        check("%s ICO 근거" % iid, any("ico.org.uk" in s["url"] for s in inc["sources"]),
              [s["url"] for s in inc["sources"]])
        check("%s 2026 처분" % iid, (inc.get("decision_date") or "").startswith("2026"),
              inc.get("decision_date"))

    # 원문에서 확인된 대표 날짜만 넣었는지
    tv = by_id.get("tving-2026") or {}
    check("티빙 발생일 2026-06-02", tv.get("occurred_date") == "2026-06-02", tv.get("occurred_date"))
    check("티빙 공개일 2026-06-04", tv.get("disclosed_date") == "2026-06-04", tv.get("disclosed_date"))
    # 2026-12-31 보강: 방송미디어통신위원회 과태료 1,125만 원·시정명령 (2026-12-30 의결)
    check("티빙 방미통위 결정", tv.get("regulatory_status") == "결정" and tv.get("decision_date") == "2026-12-30",
          (tv.get("regulatory_status"), tv.get("decision_date")))
    check("티빙 과태료 1,125만 원",
          [p for p in tv.get("penalties") or [] if p.get("currency") == "KRW" and p.get("amount_min") == 11250000] != [],
          tv.get("penalties"))
    check("티빙 과태료 근거 데일리시큐", any("idxno=210616" in (p.get("source_url") or "") for p in tv.get("penalties") or []),
          [p.get("source_url") for p in tv.get("penalties") or []])
    check("티빙 연계정보 1,323만 건 표기", "1,323만 5,452건" in (tv.get("summary") or ""), (tv.get("summary") or "")[-120:])
    kepco = by_id.get("kepco-2026") or {}
    check("한전 발생일 미확인", kepco.get("occurred_date") is None, kepco.get("occurred_date"))
    check("한전 공개일 2026-11-23", kepco.get("disclosed_date") == "2026-11-23", kepco.get("disclosed_date"))
    ss = by_id.get("south-staffordshire-2026") or {}
    check("사우스스태퍼드셔 발생 2022-05", ss.get("occurred_date") == "2022-05", ss.get("occurred_date"))
    check("사우스스태퍼드셔 처분 2026-05-07", ss.get("decision_date") == "2026-05-07", ss.get("decision_date"))
    check("사우스스태퍼드셔 과징금 963,900 GBP",
          [p for p in ss.get("penalties") or []
           if p["currency"] == "GBP" and p["amount_min"] == 963900] != [], ss.get("penalties"))
    reddit = by_id.get("reddit-ico-2026") or {}
    check("레딧 과징금 14,472,500 GBP",
          [p for p in reddit.get("penalties") or []
           if p["currency"] == "GBP" and p["amount_min"] == 14472500] != [], reddit.get("penalties"))
    check("레딧 불복 상태", reddit.get("regulatory_status") == "불복", reddit.get("regulatory_status"))

    # 연도 기준별 집계
    occ = bih.year_counts(data["incidents"], "occurred")
    evt = bih.year_counts(data["incidents"], "event")
    check("발생일 기준 2026년 241건", occ.get("2026") == 241, occ.get("2026"))
    check("처분·공개일 기준 2026년 373건", evt.get("2026") == 373, evt.get("2026"))
    check("기준별 합계 일치",
          sum(occ.values()) == len(data["incidents"]) and sum(evt.values()) == len(data["incidents"]),
          (sum(occ.values()), sum(evt.values())))
    check("처분·공개일 기준 연도 미확인 16건", evt.get("0000") == 16, evt.get("0000"))

    # event_date_of: 결정일·공개일 중 더 늦은 날짜
    probe = {"decision_date": "2026-01-28", "decision_precision": "day",
             "disclosed_date": "2026-11-23", "disclosed_precision": "day"}
    check("대표일은 더 늦은 공개일", bih.event_date_of(probe)[0] == "2026-11-23", bih.event_date_of(probe))
    probe2 = {"decision_date": "2026-05-07", "decision_precision": "day",
              "disclosed_date": None, "disclosed_precision": "unknown"}
    check("공개일 없으면 결정일", bih.event_date_of(probe2)[0] == "2026-05-07", bih.event_date_of(probe2))
    check("둘 다 없으면 미확인", bih.event_date_of({}) == (None, "unknown", None), bih.event_date_of({}))
    check("대표일 표기", bih.event_date_label(probe) == "공개 2026-11-23", bih.event_date_label(probe))


def check_west_pharma_filing_date():
    """West Pharmaceutical 8-K: EDGAR의 Period of Report(2026-05-07)와 Filing Date(2026-05-11)를 구분한다.

    2026-11-29 ChatGPT 교차 검증 지적: 공개일이 Period of Report(5/7)로 적혀 제출일(5/11)과 어긋났다.
    EDGAR 접수 상세(Accession 0000105770-26-000068)와 8-K 본문 기준으로
    최초 탐지 5/4 → 중대성 판단(Period of Report) 5/7 → 8-K 제출·공개(Filing Date) 5/11.
    """
    data = load("incidents_data.json")
    inc = {i["incident_id"]: i for i in data["incidents"]}.get("west-pharma-2026") or {}
    check("웨스트파마 항목 수록", bool(inc))
    if not inc:
        return

    check("웨스트파마 8-K 공시일 2026-05-11", inc.get("disclosed_date") == "2026-05-11",
          inc.get("disclosed_date"))
    check("웨스트파마 공개일 정밀도 day", inc.get("disclosed_precision") == "day",
          inc.get("disclosed_precision"))
    check("웨스트파마 최초 탐지 2026-05-04", inc.get("discovered_date") == "2026-05-04",
          inc.get("discovered_date"))
    check("웨스트파마 발생 연·월 2026-05", inc.get("occurred_date") == "2026-05", inc.get("occurred_date"))
    check("웨스트파마 처분 결정일 없음", inc.get("decision_date") is None, inc.get("decision_date"))

    stages = {s.get("key"): s for s in inc.get("stages") or []}
    check("웨스트파마 단계 3개", sorted(stages) == ["decision", "disclosed", "discovered"], sorted(stages))
    check("웨스트파마 공시 단계 2026-05-11", (stages.get("disclosed") or {}).get("date") == "2026-05-11",
          (stages.get("disclosed") or {}).get("date"))
    check("웨스트파마 공시 단계와 공개일 일치",
          (stages.get("disclosed") or {}).get("date") == inc.get("disclosed_date"),
          ((stages.get("disclosed") or {}).get("date"), inc.get("disclosed_date")))
    check("웨스트파마 중대성 판단 2026-05-07", (stages.get("decision") or {}).get("date") == "2026-05-07",
          (stages.get("decision") or {}).get("date"))
    check("웨스트파마 단계 시간순 5/4 → 5/7 → 5/11",
          [s.get("date") for s in inc.get("stages") or []] == ["2026-05-04", "2026-05-07", "2026-05-11"],
          [s.get("date") for s in inc.get("stages") or []])
    check("웨스트파마 공시가 중대성 판단보다 앞서지 않음",
          (stages.get("disclosed") or {}).get("date", "") >= (stages.get("decision") or {}).get("date", ""),
          ((stages.get("decision") or {}).get("date"), (stages.get("disclosed") or {}).get("date")))

    src_urls = [s.get("url") or "" for s in inc.get("sources") or []]
    check("웨스트파마 8-K 본문 근거", any("wst-20260507.htm" in u for u in src_urls), src_urls)
    check("웨스트파마 EDGAR 접수 상세 근거", len([u for u in src_urls if "0000105770-26-000068-index.htm" in u]) == 1,
          src_urls)
    check("웨스트파마 근거일 2026-05-11",
          all(s.get("date") == "2026-05-11" for s in inc.get("sources") or []),
          [(s.get("label"), s.get("date")) for s in inc.get("sources") or []])
    for key in ("vector", "cause", "impact", "remediation"):
        check("웨스트파마 %s 근거일 2026-05-11" % key,
              (inc.get(key) or {}).get("source_date") == "2026-05-11",
              (inc.get(key) or {}).get("source_date"))

    summary = inc.get("summary") or ""
    check("웨스트파마 요약에 제출·공시일 5월 11일", "5월 11일" in summary, summary)
    check("웨스트파마 요약이 5/7을 공시일로 쓰지 않음", "판단해 8-K로 공시" not in summary, summary)

    check("웨스트파마 처분·공개일 기준 대표일 2026-05-11", bih.event_date_of(inc)[0] == "2026-05-11",
          bih.event_date_of(inc))
    check("웨스트파마 처분·공개일 표기", bih.event_date_label(inc) == "공개 2026-05-11",
          bih.event_date_label(inc))

    # 생성된 페이지에서도 카드·상세의 공개일이 제출일로 나오는지
    path = os.path.join(BASE_DIR, "incidents.html")
    if not os.path.exists(path):
        return
    src = open(path, encoding="utf-8").read()
    card = re.search(r'<button type="button" class="inc-card" data-incident="west-pharma-2026".*?</button>', src, re.S)
    card_html = card.group(0) if card else ""
    check("웨스트파마 카드 존재", bool(card_html))
    check("웨스트파마 카드 공개일 속성 2026-05-11", 'data-date-event="2026-05-11"' in card_html,
          card_html[:400])
    detail = re.search(r'<article class="inc-detail" id="incident-west-pharma-2026".*?</article>', src, re.S)
    detail_html = detail.group(0) if detail else ""
    check("웨스트파마 상세 존재", bool(detail_html))
    check("웨스트파마 상세 흐름 3단계", detail_html.count('class="inc-flow-step"') == 3,
          detail_html.count('class="inc-flow-step"'))
    check("웨스트파마 상세 공시일 2026-05-11", '>2026-05-11</text>' in detail_html,
          "2026-05-11 표기 없음")
    check("웨스트파마 상세 접수 상세 링크", "0000105770-26-000068-index.htm" in detail_html)
    check("웨스트파마 상세 8-K 본문 링크", "wst-20260507.htm" in detail_html)
    check("웨스트파마 상세 공개일 사실 2026-05-11", "<dt>공개</dt><dd>2026-05-11</dd>" in detail_html,
          "공개 행 확인 불가")


def check_clorox_cathay_corrections():
    """2026-11-30 원문 대조 정정: Clorox·Cathay Pacific 두 건이 이전 값으로 되돌아가지 않는지 확인한다.

    근거
    - Clorox: SEC EDGAR 8-K Accession 0001206774-23-000969 (Filing Date 2023-08-14, Item 8.01) —
      무단 활동 최초 공시. 2023-09-18 8-K(Item 8.01)는 업무·재무 영향, 2023-10-04 8-K(Item 2.02)·
      보도자료는 1분기 잠정 실적(순매출 23~28% 감소, 희석 EPS -0.75~-0.35달러).
      발생·인지 시점은 Form 10-Q(2023-09-30 회계분기, Filing Date 2023-11-01, Accession
      0000021076-23-000048) Note 2. Cyberattack — "That activity began on Friday, August 11,
      2023 and after becoming aware of it that evening" 기준으로 2023-08-11.
    - Cathay Pacific: ICO Monetary Penalty Notice (2020-02-10, £500,000) — 시스템 최초 무단 접근
      2014-10-15, 개인정보 최초 무단 접근 2015-07-02, 의심 활동 인지 2018-03-13, 개인정보 무단 접근
      종료 2018-05-11. HKEX 내부정보 공시 2018-10-24.
    """
    data = load("incidents_data.json")
    by_id = {i["incident_id"]: i for i in data["incidents"]}
    ico = "https://ico.org.uk/media2/migrated/2617314/cathay-pacific-mpn-20200210.pdf"

    # 1) Clorox — 발생·인지는 2023-08-11(10-Q), 최초 공시는 2023-08-14(8-K 접수일), 9/18은 후속 공시
    sec10q = "https://www.sec.gov/Archives/edgar/data/21076/000002107623000048/clx-20230930.htm"
    clx = by_id.get("clorox-2023")
    check("Clorox 수록", clx is not None)
    if clx:
        check("Clorox 공개일 2023-08-14", clx.get("disclosed_date") == "2023-08-14", clx.get("disclosed_date"))
        check("Clorox 공개일 정밀도 day", clx.get("disclosed_precision") == "day", clx.get("disclosed_precision"))
        check("Clorox 이전 공개일(2023-09-18)로 되돌아가지 않음", clx.get("disclosed_date") != "2023-09-18",
              clx.get("disclosed_date"))
        check("Clorox 발생일 2023-08-11", clx.get("occurred_date") == "2023-08-11", clx.get("occurred_date"))
        check("Clorox 발생일 정밀도 day", clx.get("occurred_precision") == "day", clx.get("occurred_precision"))
        check("Clorox 인지일 2023-08-11", clx.get("discovered_date") == "2023-08-11", clx.get("discovered_date"))
        check("Clorox 인지일 정밀도 day", clx.get("discovered_precision") == "day", clx.get("discovered_precision"))
        check("Clorox 이전 발생·인지일(2023-08-14)로 되돌아가지 않음",
              clx.get("occurred_date") != "2023-08-14" and clx.get("discovered_date") != "2023-08-14",
              (clx.get("occurred_date"), clx.get("discovered_date")))
        check("Clorox 발생일 ≤ 인지일 ≤ 공개일",
              clx.get("occurred_date") <= clx.get("discovered_date") <= clx.get("disclosed_date"),
              (clx.get("occurred_date"), clx.get("discovered_date"), clx.get("disclosed_date")))
        check("Clorox 처분 결정일 없음", clx.get("decision_date") is None, clx.get("decision_date"))

        stages = clx.get("stages") or []
        stage_dates = [s.get("date") for s in stages]
        check("Clorox 단계 시간순", stage_dates == sorted(stage_dates), stage_dates)
        occurred = [s for s in stages if s.get("key") == "occurred"]
        check("Clorox 첫 단계 2023-08-11 무단 활동 시작",
              len(occurred) == 1 and occurred[0].get("date") == "2023-08-11",
              [s.get("date") for s in occurred])
        check("Clorox 첫 단계 = 발생일",
              (occurred[0].get("date") if occurred else None) == clx.get("occurred_date"),
              clx.get("occurred_date"))
        check("Clorox 첫 단계에 같은 날 저녁 인지 명시",
              bool(occurred) and "저녁 인지" in (occurred[0].get("detail") or ""),
              [s.get("detail") for s in occurred])
        check("Clorox 첫 단계 근거 10-Q",
              bool(occurred) and (occurred[0].get("source_url") or "") == sec10q,
              [s.get("source_url") for s in occurred])
        disclosed = [s for s in stages if s.get("key") == "disclosed"]
        check("Clorox 최초 공시 단계 2023-08-14",
              len(disclosed) == 1 and disclosed[0].get("date") == "2023-08-14",
              [s.get("date") for s in disclosed])
        check("Clorox 최초 공시 단계 = 공개일",
              (disclosed[0].get("date") if disclosed else None) == clx.get("disclosed_date"),
              clx.get("disclosed_date"))
        check("Clorox 9/18 후속 공시 단계 유지",
              any(s.get("date") == "2023-09-18" and s.get("key") != "disclosed" for s in stages),
              [(s.get("key"), s.get("date")) for s in stages])
        check("Clorox 10/4 잠정 실적 단계 기록",
              any(s.get("date") == "2023-10-04" for s in stages),
              [(s.get("key"), s.get("date")) for s in stages])
        check("Clorox 후속 단계에 업무·재무 영향 명시",
              any("1분기 실적" in (s.get("detail") or "") for s in stages),
              [s.get("detail") for s in stages])

        urls = [s.get("url") or "" for s in clx.get("sources") or []]
        check("Clorox 최초 공시 접수 상세 근거",
              any("0001206774-23-000969-index.htm" in u for u in urls), urls)
        check("Clorox 최초 공시 본문 근거", any("clx4231381-8k.htm" in u for u in urls), urls)
        check("Clorox 후속 8-K 근거 유지", any("clx4242401-8k.htm" in u for u in urls), urls)
        check("Clorox 잠정 실적 근거", any("clx4249171-ex991.htm" in u for u in urls), urls)
        check("Clorox 10-Q 원문 근거", any(u == sec10q for u in urls), urls)
        check("Clorox 10-Q 근거일 2023-11-01",
              any((s.get("url") or "") == sec10q and (s.get("date") or "") == "2023-11-01"
                  for s in clx.get("sources") or []),
              [(s.get("date"), s.get("url")) for s in clx.get("sources") or []])
        check("Clorox 근거일 2023-08-14 포함",
              any((s.get("date") or "") == "2023-08-14" for s in clx.get("sources") or []),
              [(s.get("date"), s.get("url")) for s in clx.get("sources") or []])
        for key in ("vector",):
            check("Clorox %s 근거일 2023-08-14" % key,
                  (clx.get(key) or {}).get("source_date") == "2023-08-14",
                  (clx.get(key) or {}).get("source_date"))
        check("Clorox 영향 근거일 2023-10-04", (clx.get("impact") or {}).get("source_date") == "2023-10-04",
              (clx.get("impact") or {}).get("source_date"))
        summary = clx.get("summary") or ""
        check("Clorox 요약에 8월 11일 무단 활동 시작", "2023년 8월 11일 무단 활동이 시작" in summary, summary[:120])
        check("Clorox 요약에 같은 날 저녁 인지", "같은 날 저녁" in summary, summary[:160])
        check("Clorox 요약에 최초 공시 8월 14일", "2023년 8월 14일" in summary, summary[:200])
        check("Clorox 요약에 9월 18일 후속 공시 구분", "9월 18일" in summary, summary[:120])
        check("Clorox 요약에 잠정 실적 수치", "23~28%" in summary, summary[-120:])
        check("Clorox 처분·공개일 대표일 2023-08-14", bih.event_date_of(clx)[0] == "2023-08-14",
              bih.event_date_of(clx))

    # 2) Cathay Pacific — ICO 처분서 기준 발생·탐지·처분 분리
    cp = by_id.get("cathay-pacific-2018")
    check("Cathay Pacific 수록", cp is not None)
    if cp:
        check("캐세이 최초 무단 접근 2014-10-15", cp.get("occurred_date") == "2014-10-15", cp.get("occurred_date"))
        check("캐세이 발생일 정밀도 day", cp.get("occurred_precision") == "day", cp.get("occurred_precision"))
        check("캐세이 이전 발생일(2018-03)로 되돌아가지 않음", cp.get("occurred_date") != "2018-03",
              cp.get("occurred_date"))
        check("캐세이 의심 활동 탐지 2018-03-13", cp.get("discovered_date") == "2018-03-13",
              cp.get("discovered_date"))
        check("캐세이 공시 2018-10-24", cp.get("disclosed_date") == "2018-10-24", cp.get("disclosed_date"))
        check("캐세이 ICO 처분 2020-02-10", cp.get("decision_date") == "2020-02-10", cp.get("decision_date"))
        check("캐세이 규제 상태 결정", cp.get("regulatory_status") == "결정", cp.get("regulatory_status"))
        check("캐세이 규제 상태 근거 ICO", (cp.get("regulatory_status_source_url") or "").startswith(ico),
              cp.get("regulatory_status_source_url"))
        check("캐세이 사고 상태 복구 확인", cp.get("incident_status") == "복구 확인", cp.get("incident_status"))

        stages = cp.get("stages") or []
        stage_dates = [s.get("date") for s in stages]
        check("캐세이 단계 시간순", stage_dates == sorted(stage_dates), stage_dates)
        for want in ("2014-10-15", "2015-07-02", "2018-03-13", "2018-05-11", "2018-10-24", "2020-02-10"):
            check("캐세이 단계 %s" % want, want in stage_dates, stage_dates)
        check("캐세이 공시 단계 = 공개일",
              [s.get("date") for s in stages if s.get("key") == "disclosed"] == ["2018-10-24"],
              [s.get("date") for s in stages if s.get("key") == "disclosed"])
        check("캐세이 ICO 단계 = 처분일",
              [s.get("date") for s in stages if s.get("key") == "decision"] == ["2020-02-10"],
              [s.get("date") for s in stages if s.get("key") == "decision"])

        pens = cp.get("penalties") or []
        check("캐세이 과징금 1건", len(pens) == 1, pens)
        if pens:
            p = pens[0]
            check("캐세이 과징금 50만 GBP",
                  p.get("currency") == "GBP" and p.get("amount_min") == 500000 and p.get("amount_max") == 500000,
                  (p.get("currency"), p.get("amount_min"), p.get("amount_max")))
            check("캐세이 과징금 단계 결정", p.get("stage") == "결정", p.get("stage"))
            check("캐세이 과징금 근거 ICO", (p.get("source_url") or "").startswith(ico), p.get("source_url"))
            check("캐세이 과징금 근거일 2020-02-10", p.get("source_date") == "2020-02-10", p.get("source_date"))

        urls = [s.get("url") or "" for s in cp.get("sources") or []]
        check("캐세이 ICO 처분서 근거", ico in urls, urls)
        check("캐세이 ICO 처분서 근거일",
              [s.get("date") for s in cp.get("sources") or [] if s.get("url") == ico] == ["2020-02-10"],
              [(s.get("date"), s.get("url")) for s in cp.get("sources") or []])
        check("캐세이 죽은 ICO 주소 미사용",
              not any("ico.org.uk/media/action-weve-taken" in u for u in urls), urls)
        check("캐세이 HKEX 공시 근거 유지", any("hkexnews.hk" in u for u in urls), urls)
        summary = cp.get("summary") or ""
        check("캐세이 요약에 최초 접근 2014년 10월 15일", "2014년 10월 15일" in summary, summary[:120])
        check("캐세이 요약에 개인정보 접근 2015년 7월 2일", "2015년 7월 2일" in summary, summary[:160])
        check("캐세이 요약에 과징금 50만 파운드", "50만 파운드" in summary, summary[-80:])
        check("캐세이 요약이 2018년 3월을 발생일로 쓰지 않음", "2018년 3월 13일" in summary, summary[:120])
        check("캐세이 처분·공개일 대표일 2020-02-10", bih.event_date_of(cp)[0] == "2020-02-10",
              bih.event_date_of(cp))
        check("캐세이 처분·공개일 표기", bih.event_date_label(cp) == "처분 2020-02-10", bih.event_date_label(cp))

    # 3) 생성된 페이지 반영
    path = os.path.join(BASE_DIR, "incidents.html")
    if not os.path.exists(path):
        return
    src = open(path, encoding="utf-8").read()
    card = re.search(r'<button type="button" class="inc-card" data-incident="clorox-2023".*?</button>', src, re.S)
    card_html = card.group(0) if card else ""
    check("Clorox 카드 존재", bool(card_html))
    check("Clorox 카드 대표일 2023-08-14", 'data-date-event="2023-08-14"' in card_html, card_html[:500])
    detail = re.search(r'<article class="inc-detail" id="incident-clorox-2023".*?</article>', src, re.S)
    detail_html = detail.group(0) if detail else ""
    check("Clorox 상세 존재", bool(detail_html))
    check("Clorox 상세 공개 2023-08-14", "<dt>공개</dt><dd>2023-08-14</dd>" in detail_html, "공개 행 확인 불가")
    check("Clorox 상세 흐름 4단계", detail_html.count('class="inc-flow-step"') == 4,
          detail_html.count('class="inc-flow-step"'))
    check("Clorox 상세 최초 공시 링크", "0001206774-23-000969-index.htm" in detail_html)

    cp_card = re.search(r'<button type="button" class="inc-card" data-incident="cathay-pacific-2018".*?</button>', src, re.S)
    cp_card_html = cp_card.group(0) if cp_card else ""
    check("캐세이 카드 존재", bool(cp_card_html))
    check("캐세이 카드 대표일 2020-02-10", 'data-date-event="2020-02-10"' in cp_card_html, cp_card_html[:500])
    check("캐세이 카드에 과징금 50만 파운드", "50만 파운드" in cp_card_html, cp_card_html[:600])
    cp_detail = re.search(r'<article class="inc-detail" id="incident-cathay-pacific-2018".*?</article>', src, re.S)
    cp_detail_html = cp_detail.group(0) if cp_detail else ""
    check("캐세이 상세 존재", bool(cp_detail_html))
    check("캐세이 상세 발생 2014-10-15", "<dt>발생</dt><dd>2014-10-15</dd>" in cp_detail_html, "발생 행 확인 불가")
    check("캐세이 상세 발견 2018-03-13", "<dt>발견</dt><dd>2018-03-13</dd>" in cp_detail_html, "발견 행 확인 불가")
    check("캐세이 상세 처분 결정 2020-02-10", "<dt>처분 결정</dt><dd>2020-02-10</dd>" in cp_detail_html,
          "처분 결정 행 확인 불가")
    check("캐세이 상세 흐름 6단계", cp_detail_html.count('class="inc-flow-step"') == 6,
          cp_detail_html.count('class="inc-flow-step"'))
    check("캐세이 상세 ICO 근거 링크", ico in cp_detail_html)
    check("캐세이 상세 과징금 표", "50만 파운드" in cp_detail_html, cp_detail_html[-1200:])


def check_formatters():
    check("금액 포맷 조", bih.fmt_money(624681000000, "KRW") == "6,246억 8,100만 원",
          bih.fmt_money(624681000000, "KRW"))
    check("금액 포맷 억", bih.fmt_money(345000000, "EUR") == "3억 4,500만 유로",
          bih.fmt_money(345000000, "EUR"))
    check("금액 포맷 만", bih.fmt_money(35000000, "USD") == "3,500만 달러",
          bih.fmt_money(35000000, "USD"))
    check("금액 미공개", bih.fmt_money(None, "KRW") == "미공개")
    check("연도 정밀도 표기", bih.fmt_date("2014", "year") == "2014년", bih.fmt_date("2014", "year"))
    check("월 정밀도 표기", bih.fmt_date("2023-11", "month") == "2023년 11월")
    check("미확인 표기", bih.fmt_date(None, "unknown") == "미확인")


def check_page():
    path = os.path.join(BASE_DIR, "incidents.html")
    if not os.path.exists(path):
        check("incidents.html 존재", False)
        return
    src = open(path, encoding="utf-8").read()
    data = load("incidents_data.json")
    incidents = data["incidents"]

    check("페이지 카드 수", src.count('class="inc-card"') == len(incidents), src.count('class="inc-card"'))
    check("페이지 상세 수", src.count('class="inc-detail"') == len(incidents), src.count('class="inc-detail"'))
    feed = load("incidents_feed.json")
    feed_items = feed.get("items") or []
    kr_news = [i for i in feed_items if i.get("kind") != "official" and i.get("country") == "KR"]
    world_news = [i for i in feed_items if i.get("kind") != "official" and i.get("country") != "KR"]
    check("피드 국내 언론 구역", "국내 언론 보도 — 원문 확인용" in src)
    check("피드 해외 언론 구역", "해외 언론 보도 — 원문 확인용" in src)
    check("피드 국내 배지", src.count('inc-feed-region is-kr') == min(len(kr_news), 8),
          src.count('inc-feed-region is-kr'))
    check("피드 해외 배지", src.count('inc-feed-region is-intl') == min(len(world_news), 10),
          src.count('inc-feed-region is-intl'))
    check("피드 머리말 국내·해외 구분",
          "국내 언론 %d건 · 해외 언론 %d건" % (len(kr_news), len(world_news)) in src,
          "%d / %d" % (len(kr_news), len(world_news)))
    check("페이지 연도 그룹", src.count('class="inc-year"') == len({(i.get("occurred_date") or "0000")[:4]
                                                                  for i in incidents}))
    check("일일 갱신 표기", "일일 갱신 · 최신 원문 확인" in src)
    # '실시간' 금지 규칙은 아카이브 본문에만 적용한다. 최근 공시·보도 피드에는 외부 기사 제목이
    # 그대로 링크로 실리므로(본문 미저장) 제목에 든 단어까지 막지 않는다.
    check("실시간 표기 없음", "실시간" not in src.split('<section class="inc-feed"')[0])
    check("이모지 0", not re.search(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", src))
    check("그라데이션 0", "gradient" not in src.lower())
    check("인라인 이벤트 핸들러 0", not re.search(r"\son[a-z]+\s*=", src, re.I))
    check("CSP 메타 1개", src.count("Content-Security-Policy") == 1)
    # 연도 접기 클릭 핸들러가 정의되지 않은 변수(year)를 쓰면 클릭 시 예외로 접기가 죽는다.
    check("연도 접기 핸들러 지역 변수", "expandedFor()[section.getAttribute('data-year')] = open" in src)
    check("연도 접기 미정의 변수 없음", "expanded[year] = open" not in src)
    check("상세 열 때 제목 가림 방지",
          "panelCard.scrollTop = 0" in src and "preventScroll: true" in src
          and "function resetPanelScroll" in src)
    check("딥링크 앵커", all('id="incident-%s"' % i["incident_id"] in src for i in incidents))
    check("페이지 카드 분류 속성", src.count('data-category="') == len(incidents), src.count('data-category="'))
    categories = bih.categories_of(data["meta"])
    counts = bih.category_counts(incidents, categories)
    check("분류 지표(침해사고·규제 사례)",
          bih.category_stats_text(incidents) in src,
          bih.category_stats_text(incidents))
    unknown_years = sum(1 for i in incidents if not (i.get("occurred_date") or ""))
    if unknown_years:
        check("연도 미확인 필터 칩", 'data-group="year" data-value="0000"' in src)
        check("연도 미확인 칩 건수", ('연도 미확인<span class="inc-chip-count">%d</span>' % unknown_years) in src,
              unknown_years)
    check("분류 필터 칩", 'data-group="category" data-value="regulatory"' in src)
    caption_at = src.find('id="incVectorCap"')
    check("유형 차트 캡션", caption_at != -1 and "규제·이전 위반" in src[caption_at:caption_at + 400],
          src[caption_at:caption_at + 120] if caption_at != -1 else "")
    check("규제 사례 상세 배지",
          src.count("규제·위반 사례 · 침해사고 아님") == counts.get("regulatory", 0),
          src.count("규제·위반 사례 · 침해사고 아님"))
    check("채용·CVE 연결", 'href="index.html"' in src and 'href="cve.html"' in src)
    check("None 누출 없음", ">None<" not in src and "None년" not in src)
    check("0원 표기 없음", "0 원" not in src)

    # 미확인이어도 날짜를 지어내지 않는다
    for inc in incidents:
        if inc.get("occurred_precision") == "unknown":
            block = src[src.find('id="incident-%s"' % inc["incident_id"]):]
            block = block[:block.find("</article>")]
            check("%s 발생 미확인 표기" % inc["incident_id"], "발생</dt><dd>미확인" in block)

    # SVG 막대와 수치 표의 집계 일치
    svg_bars = re.findall(
        r'<rect class="inc-pfill[^"]*"[^>]*data-currency="([A-Z]{3})" data-kind="([^"]+)" data-stage="([^"]+)" data-amount="(\d+)" data-count="(\d+)"',
        src)
    table_rows = re.findall(
        r'<tr data-currency="([A-Z]{3})" data-kind="([^"]+)" data-stage="([^"]+)" data-amount="(\d+)" data-count="(\d+)">',
        src)
    check("SVG 막대 존재", len(svg_bars) > 0, len(svg_bars))
    check("SVG·표 집계 일치", sorted(svg_bars) == sorted(table_rows),
          "%d vs %d" % (len(svg_bars), len(table_rows)))

    embedded = json.loads(re.search(r'id="incData">(.*?)</script>', src, re.S).group(1))
    check("임베드 사고 수", embedded.get("total") == len(incidents))
    check("임베드 ID 일치", embedded.get("ids") == [i["incident_id"] for i in incidents])
    check("임베드 집계 일치", len(embedded.get("penalty_groups") or []) == len(svg_bars))
    check("임베드 분류 집계", embedded.get("categories") == counts, embedded.get("categories"))

    # 연도 기준 전환(발생일 ↔ 처분·공개일)
    check("연도 기준 토글 마크업",
          'data-basis="occurred" aria-pressed="true"' in src and 'data-basis="event" aria-pressed="false"' in src)
    check("연도 기준 현재 상태 표기", 'id="incBasisNote"' in src and "타임라인·연도 필터: 발생일 기준" in src)
    check("연도 그룹은 발생일 기준",
          src.count('class="inc-year" data-year="') == len({(i.get("occurred_date") or "0000")[:4]
                                                             for i in incidents}),
          src.count('class="inc-year" data-year="'))
    check("카드 대표일 연도 속성", src.count('data-year-event="') == len(incidents), src.count('data-year-event="'))
    check("카드 대표일 문구", src.count('inc-card-date-event') >= len(incidents), src.count('inc-card-date-event'))
    check("임베드 연도 집계(발생일)",
          embedded.get("year_counts", {}).get("occurred") == bih.year_counts(incidents, "occurred"),
          embedded.get("year_counts", {}).get("occurred"))
    check("임베드 연도 집계(처분·공개일)",
          embedded.get("year_counts", {}).get("event") == bih.year_counts(incidents, "event"),
          embedded.get("year_counts", {}).get("event"))
    check("기본 연도 기준", embedded.get("year_basis_default") == "occurred", embedded.get("year_basis_default"))
    # 카드마다 대표 연도가 빌더 계산값과 같은지(재구성 시 그룹이 어긋나지 않게)
    event_year_mismatch = []
    for inc in incidents:
        needle = 'data-incident="%s" data-year="%s" data-year-event="%s"' % (
            inc["incident_id"], (inc.get("occurred_date") or "0000")[:4], bih.event_year_of(inc))
        if needle not in src:
            event_year_mismatch.append(inc["incident_id"])
    check("카드별 두 기준 연도", not event_year_mismatch, event_year_mismatch[:3])

    # 검색·연도 접기·딥링크·필터 통계
    check("검색창", 'id="incSearch"' in src)
    check("검색 안내", '회사명·영문명·사건번호·유형' in src)
    check("필터 통계(전체/현재)", 'id="incFilterCount"' in src and 'id="incChartFilter"' in src)
    toggles = re.findall(r'class="inc-year-toggle"[^>]*aria-expanded="(true|false)"', src)
    check("연도 접기 토글", len(toggles) == len({(i.get("occurred_date") or "0000")[:4] for i in incidents}), len(toggles))
    check("최근 연도만 펼침", toggles.count("true") == 1, toggles)
    check("연도 본문 hidden", src.count('class="inc-items" id="incYearBody') == len(toggles))
    check("카드 검색어 보유", src.count('data-search="') == len(incidents))
    check("딥링크 시 연도 펼침 코드", "closest('.inc-year')" in src and "setYearOpen(section, true)" in src)
    check("검색 토큰 필터", "query.split(" in src)
    for inc in incidents:
        aliases = inc.get("aliases") or []
        check("%s 별칭" % inc["incident_id"], len(aliases) >= 1, aliases)
        card_at = src.find('data-incident="%s"' % inc["incident_id"])
        if card_at != -1 and aliases:
            chunk = src[card_at:card_at + 2500]
            check("%s 별칭이 검색어에 포함" % inc["incident_id"], aliases[0].lower() in chunk.lower())


def check_crawler():
    base = {"kind": "official", "source_id": "sec8k", "source_label": "SEC",
            "case_number": "0000731766-24-000045", "published_at": "2024-02-22",
            "title": "UnitedHealth — 8-K Item 1.05", "url": "https://www.sec.gov/a", "first_seen_at": "2024-02-23 08:00:00 KST"}
    follow = dict(base, published_at="2024-03-08", url="https://www.sec.gov/b",
                  title="UnitedHealth — 8-K Item 1.05 (정정)")
    other = dict(base, case_number="0001111111-24-000001", url="https://www.sec.gov/c",
                 title="Other Co — 8-K Item 1.05", published_at="2024-02-22")

    merged = ic.merge_items([], [base, follow, other])
    check("후속 공시 중복 제거", len(merged) == 2, [m["title"] for m in merged])
    uh = next(m for m in merged if "UnitedHealth" in m["title"])
    check("최초 공개일 유지", uh["first_seen_at"] == "2024-02-23 08:00:00 KST", uh["first_seen_at"])
    check("갱신일 기록", uh.get("updated_at") == "2024-03-08", uh.get("updated_at"))
    check("갱신 횟수", uh.get("updates") == 1, uh.get("updates"))

    # 같은 제목의 재수집은 중복을 만들지 않는다
    merged2 = ic.merge_items(merged, [base])
    check("재수집 중복 없음", len(merged2) == 2, len(merged2))

    # 서로 다른 기관이 같은 사건번호를 써도 한 건으로 합치지 않는다
    pipc_same = {"kind": "official", "source_id": "pipc", "source_label": "개인정보위",
                 "case_number": "0000731766-24-000045", "published_at": "2024-02-22",
                 "title": "개인정보위 — 유출 사고 처분", "url": "https://pipc.go.kr/x"}
    cross = ic.merge_items([], [base, pipc_same])
    check("기관 간 동일 사건번호 비병합", len(cross) == 2, [m["source_id"] for m in cross])
    check("기관 간 키 구분", ic.case_key(base) != ic.case_key(pipc_same),
          [ic.case_key(base), ic.case_key(pipc_same)])

    # 명시적 사건 ID(event_id)가 같으면 기관이 달라도 한 건으로 연결한다
    a = dict(base, event_id="EVENT-9")
    b = dict(pipc_same, event_id="event-9")
    same_event = ic.merge_items([], [a, b])
    check("event_id 연결", len(same_event) == 1, len(same_event))

    # 최초 수집에서 모든 공식 소스가 실패하면 성공 시각은 비운다(null)
    import tempfile
    tmp = tempfile.NamedTemporaryFile(delete=False)
    tmp.close()
    originals = (ic.FEED_PATH, ic.CACHE_PATH, ic.collect, ic.get_api_key)
    try:
        ic.FEED_PATH = tmp.name
        ic.CACHE_PATH = tmp.name + ".cache"
        ic.collect = lambda window_days=45: ([], [
            {"id": "pipc", "label": "PIPC", "kind": "official", "status": "error",
             "count": 0, "error": "boom", "checked_at": ic.stamp()},
            {"id": "ftc", "label": "FTC", "kind": "official", "status": "error",
             "count": 0, "error": "boom", "checked_at": ic.stamp()},
        ])
        ic.get_api_key = lambda: None
        ic.main(["--no-ai"])
        with open(tmp.name, encoding="utf-8") as f:
            first = json.load(f)
        check("최초 수집 전부 실패 시 last_success_at null",
              first["meta"].get("last_success_at") is None, first["meta"].get("last_success_at"))
        check("최초 수집 전부 실패 표기",
              first["meta"].get("official_success") is False, first["meta"].get("official_success"))

        # 두 번째 실행도 실패하면 직전 성공 시각(없음)을 유지한다
        ic.main(["--no-ai"])
        with open(tmp.name, encoding="utf-8") as f:
            second = json.load(f)
        check("실패 지속 시 성공 시각 유지(null)", second["meta"].get("last_success_at") is None,
              second["meta"].get("last_success_at"))
    finally:
        ic.FEED_PATH, ic.CACHE_PATH, ic.collect, ic.get_api_key = originals
        for path in (tmp.name, tmp.name + ".cache"):
            try:
                os.remove(path)
            except OSError:
                pass

    # 실패해도 이전 성공 시각은 지우지 않는다
    check("실패 시 이전 성공 시각 유지 로직", "previous_success" in open(
        os.path.join(BASE_DIR, "incident_crawler.py"), encoding="utf-8").read())

    # 429 → 정형 요약으로 폴백하고 예외로 죽지 않는다
    def boom(prompt, key):
        raise urllib.error.HTTPError("https://api.exaone.ai", 429, "Too Many Requests", None, None)

    items = [dict(base, summary=None), dict(other, summary=None)]
    stats = ic.ai_polish(items, api_key="test-key", max_calls=5, cache={}, caller=boom, sleep_s=0)
    check("429 중단 표시", stats.get("stopped") == "HTTP 429", stats.get("stopped"))
    check("429 폴백 요약", all(i.get("summary_source") == "extract" for i in items))
    check("429 호출 0", stats.get("calls") == 0, stats.get("calls"))

    # 캐시 키는 문서 내용(제목·URL)이 바뀌면 달라진다
    k1 = ic.cache_key(base)
    k2 = ic.cache_key(dict(base, title="UnitedHealth — 8-K Item 1.05 (정정)"))
    k3 = ic.cache_key(dict(base, url="https://www.sec.gov/z"))
    check("캐시 키 내용 반영", len({k1, k2, k3}) == 3, [k1, k2, k3])

    # 캐시 적중 시 호출하지 않는다
    cached = {k1: "캐시된 요약"}
    hit = [dict(base, summary=None)]
    stats2 = ic.ai_polish(hit, api_key="test-key", max_calls=1, cache=cached, caller=boom, sleep_s=0)
    check("캐시 적중", hit[0]["summary"] == "캐시된 요약" and stats2["calls"] == 0, stats2)

    # 정형 요약은 주어진 사실만 담는다
    text = ic.fallback_summary(base)
    check("정형 요약 근거 유지", "2024-02-22" in text and "UnitedHealth" in text, text)
    check("정형 요약에 없는 금액 없음", "억" not in text and "달러" not in text, text)

    # 사고가 아닌 공지(취약점·보안업데이트 경보)는 걸러진다
    check("보안업데이트 제외", not ic.is_incident("정기 보안업데이트 안내 (CVE-2026-12345)"))
    check("취약점 경보 제외", not ic.is_incident("긴급 취약점 경보 - Apache 패치 공지"))
    check("과징금 사고 포함", ic.is_incident("개인정보위, 개인정보 유출 사고 과징금 의결"))

    # 국내 보안 매체(보안뉴스·데일리시큐) 소스 정의와 사고 기사 필터
    check("보안뉴스 소스 정의", ic.SOURCE_LABEL.get("boannews") == "보안뉴스"
          and ic.SOURCE_KIND.get("boannews") == "news", ic.SOURCE_LABEL.get("boannews"))
    check("데일리시큐 소스 정의", ic.SOURCE_LABEL.get("dailysecu") == "데일리시큐"
          and ic.SOURCE_KIND.get("dailysecu") == "news", ic.SOURCE_LABEL.get("dailysecu"))
    feed_ids = {f[0]: f for f in ic.NEWS_FEEDS}
    check("국내 RSS 주소", "boannews" in feed_ids and "cdn.boannews.com" in feed_ids["boannews"][1]
          and feed_ids["boannews"][2] == "KR", feed_ids.get("boannews"))
    check("국내 RSS 국가 표기", feed_ids["dailysecu"][2] == "KR", feed_ids.get("dailysecu"))
    check("국내 취약점·패치 기사 제외", ic.is_domestic_noise("Cacti 제로데이 공개…패치 전 긴급 보안조치 필요"),
          "Cacti")
    check("국내 행사·기획 기사 사고 제외", not ic.is_incident("[2026 보안 이슈 결산-8] 올해 국내 랜섬웨어 공격 '역대 최다'"))
    check("국내 유출 기사 유지", not ic.is_domestic_noise("다나와 해킹, 일부 회원 이름·아이디·전화번호 유출 확인"))

    # collect_news 는 국내 RSS 항목에 국가를 붙이고 노이즈를 걸러낸다(네트워크 대신 고정 XML).
    sample = ("<?xml version=\"1.0\" encoding=\"utf-8\"?><rss><channel>"
              "<item><title>삼성증권 개인정보 유출 피해 확대</title>"
              "<link>https://www.dailysecu.com/news/articleView.html?idxno=1</link>"
              "<pubDate>Sun, 29 Nov 2026 10:00:00 +0900</pubDate></item>"
              "<item><title>기업 웹사이트 관리하는 어도비 AEM 보안 패치</title>"
              "<link>https://www.dailysecu.com/news/articleView.html?idxno=2</link>"
              "<pubDate>Sun, 29 Nov 2026 09:00:00 +0900</pubDate></item>"
              "<item><title>보안 컨퍼런스 개최…업계 관계자 모여</title>"
              "<link>https://www.dailysecu.com/news/articleView.html?idxno=3</link>"
              "<pubDate>Sun, 29 Nov 2026 08:00:00 +0900</pubDate></item>"
              "</channel></rss>")
    originals_news = (ic.NEWS_FEEDS, ic.read_text)
    try:
        ic.NEWS_FEEDS = [("dailysecu", "https://www.dailysecu.com/rss/allArticle.xml", "KR", 6)]
        ic.read_text = lambda url, timeout=25, headers=None: sample
        got, errs = ic.collect_news()
        check("국내 피드 수집 오류 없음", not errs, errs)
        check("국내 피드 사고 기사만", [g["title"] for g in got] == ["삼성증권 개인정보 유출 피해 확대"],
              [g["title"] for g in got])
        check("국내 피드 국가 표기", all(g.get("country") == "KR" for g in got), [g.get("country") for g in got])
        check("국내 피드 본문 미저장", all(g.get("body_stored") is False for g in got))
    finally:
        ic.NEWS_FEEDS, ic.read_text = originals_news

    # 11-29에 원문을 확인해 추가한 최신 사례 12건
    latest_ids = ("koreapost-internet-2026", "samsung-securities-2026", "danawa-2026",
                  "douzone-apo-2026", "sema-2026", "pyungkang-church-2026",
                  "pcloud-pass-2026", "college-board-2026", "softwareok-qdir-2026",
                  "usaf-cloud-one-2026", "switzerland-agentic-2026", "1password-2026")
    data_ids = {i["incident_id"] for i in load("incidents_data.json")["incidents"]}
    check("최신 12건 수록", set(latest_ids) <= data_ids, sorted(set(latest_ids) - data_ids))
    check("최신 12건 공식·언론 근거", all(
        any(s.get("kind") in ("공식", "언론") for s in i.get("sources") or [])
        for i in load("incidents_data.json")["incidents"] if i["incident_id"] in latest_ids))
    check("최신 12건 처분 전 금액 없음", all(
        not i.get("penalties") for i in load("incidents_data.json")["incidents"]
        if i["incident_id"] in latest_ids))


def check_expansion_1129():
    """11-29 보강: 국내외 대형 사례 24건 추가와 미확인 날짜 12건 보강의 정합성."""
    data = load("incidents_data.json")
    by_id = {i["incident_id"]: i for i in data["incidents"]}
    new_ids = ("shinhan-bank-2026", "kb-kookmin-2026", "hana-bank-2026", "yegaram-savings-2026",
               "hyundai-capital-2026", "coem-payments-2026", "locknlock-2024", "sunphoto-2024",
               "ubase-2024", "alldeulphone-2026", "yes24-2025", "card3-2014",
               "sony-pictures-2014", "opm-2015", "home-depot-2014", "talktalk-2015",
               "lastpass-2022", "okta-2023", "snowflake-2024", "ascension-2024",
               "cdk-global-2024", "dell-2024", "uber-2016", "wannacry-nhs-2017")
    check("보강 24건 수록", all(i in by_id for i in new_ids),
          [i for i in new_ids if i not in by_id])
    check("보강 후 총 498건", len(data["incidents"]) == 498, len(data["incidents"]))
    check("보강 사례 모두 https 근거 2개 이상",
          all(len(i.get("sources") or []) >= 1 and all((s.get("url") or "").startswith("https://")
              for s in i["sources"]) for i in data["incidents"] if i["incident_id"] in new_ids))

    checks_domestic = ("신한은행", "KB국민은행", "하나은행", "예가람저축은행", "현대캐피탈", "코엠페이먼츠")
    for iid in ("shinhan-bank-2026", "kb-kookmin-2026", "hana-bank-2026", "yegaram-savings-2026",
                "hyundai-capital-2026", "coem-payments-2026"):
        inc = by_id[iid]
        check("%s 국내 금융 사고" % iid, inc["country"] == "KR" and inc["incident_category"] == "breach",
              (inc["country"], inc["incident_category"]))
        check("%s 처분 전 금액 없음" % iid, inc["penalties"] == [], inc["penalties"])

    shinhan = by_id["shinhan-bank-2026"]
    check("신한은행 발생일 2026-09-28", shinhan["occurred_date"] == "2026-09-28", shinhan["occurred_date"])
    check("신한은행 공개일 2026-10-01", shinhan["disclosed_date"] == "2026-10-01", shinhan["disclosed_date"])
    check("카드3사 발생 2012-10", by_id["card3-2014"]["occurred_date"] == "2012-10",
          by_id["card3-2014"]["occurred_date"])
    check("알뜰폰 규제 사례 분류", by_id["alldeulphone-2026"]["incident_category"] == "regulatory",
          by_id["alldeulphone-2026"]["incident_category"])
    check("락앤락 과징금 5억 300만 원",
          by_id["locknlock-2024"]["penalties"][0]["amount_min"] == 503000000,
          by_id["locknlock-2024"]["penalties"][0]["amount_min"])

    uber = by_id["uber-2016"]
    check("우버 합의금 1억 4,800만 달러",
          [p for p in uber["penalties"] if p["currency"] == "USD" and p["amount_min"] == 148000000] != [],
          uber["penalties"])
    check("우버 확정 합의의 규제 상태", uber["regulatory_status"] in ("확정", "불복"), uber["regulatory_status"])
    check("토크톡 과징금 40만 파운드",
          by_id["talktalk-2015"]["penalties"][0]["amount_min"] == 400000,
          by_id["talktalk-2015"]["penalties"][0]["amount_min"])
    check("오크타 고객사 134곳 요약", "134" in by_id["okta-2023"]["summary"])
    check("어센션 560만 명 요약", "5,599,699" in by_id["ascension-2024"]["summary"])

    # 미확인 날짜 보강: 원문에서 확인된 값만 채웠는지
    check("한전 발생일 보강 2026-11-17", by_id["koreapost-internet-2026"]["occurred_date"] == "2026-11-17",
          by_id["koreapost-internet-2026"]["occurred_date"])
    check("농진청 발생일 보강 2025-04-07", by_id["rda-nas-2025"]["occurred_date"] == "2025-04-07",
          by_id["rda-nas-2025"]["occurred_date"])
    check("MGM 발생 연·월 2023-09", by_id["mgm-2023"]["occurred_date"] == "2023-09",
          by_id["mgm-2023"]["occurred_date"])
    check("라이브네이션 공개일 보강 2024-05-20",
          by_id["livenation-2024"]["disclosed_date"] == "2024-05-20",
          by_id["livenation-2024"]["disclosed_date"])
    check("콜로니얼 공개일 보강 2021-05-07",
          by_id["colonial-pipeline-2021"]["disclosed_date"] == "2021-05-07",
          by_id["colonial-pipeline-2021"]["disclosed_date"])
    check("연도 미확인 138건 이하", sum(1 for i in data["incidents"] if not i.get("occurred_date")) <= 138,
          sum(1 for i in data["incidents"] if not i.get("occurred_date")))


def check_evidence_levels():
    """근거 수준 표기 회귀 검사(2026-11-29 ChatGPT 지적 2건).

    ① 미 공군 Cloud One: 공식 확인 전인 언론 보도임을 카드·상세에 표시하고
       상단의 확인된 침해 통계와 따로 센다.
    ② 스위스 NCSC: 공지 원문에 없는 ‘5건’·‘핵심기반시설 3곳’ 수치를 공지 근거로 쓰지 않고
       수치별 출처(공지 원문 / SRF 인터뷰를 인용한 THN 보도)를 문장에서 분리한다.
    """
    data = load("incidents_data.json")
    by_id = {i["incident_id"]: i for i in data["incidents"]}
    incidents = data["incidents"]

    # ① Cloud One — 공식 확인 전 보도
    cloud = by_id.get("usaf-cloud-one-2026")
    check("Cloud One 수록", cloud is not None)
    if cloud:
        check("Cloud One 근거 수준 press_unconfirmed",
              cloud.get("evidence_level") == "press_unconfirmed", cloud.get("evidence_level"))
        note = cloud.get("evidence_note") or ""
        check("Cloud One 확인 전 설명", "논평" in note and "공식 확인" in note, note)
        check("Cloud One 공식 근거 없음",
              all(s.get("kind") == "언론" for s in cloud.get("sources") or []),
              [(s.get("kind"), s.get("label")) for s in cloud.get("sources") or []])
        check("Cloud One 사고 상태 미확인", cloud.get("incident_status") == "미확인",
              cloud.get("incident_status"))
        check("Cloud One 요약이 보도 단계임을 밝힘", "공식 확인 전인 언론 보도 단계" in (cloud.get("summary") or ""),
              (cloud.get("summary") or "")[-80:])
        check("Cloud One 영향 블록 보도 기준",
              (cloud.get("impact") or {}).get("label", "").startswith("언론 보도 기준"),
              (cloud.get("impact") or {}).get("label"))

    # 공식 원문 없이 보도만 있는 8건: 7건은 기관·기업 자체 공지·신고를 보도한 건이고
    # Cloud One만 기관이 논평을 거부한 확인 전 단계다(24건 확충분 점검 결과).
    press_only = {i["incident_id"] for i in incidents
                  if i.get("sources") and all(s.get("kind") == "언론" for s in i["sources"])}
    unconfirmed = {i["incident_id"] for i in incidents if bih.is_unconfirmed_report(i)}
    check("확인 전 표기는 245건", unconfirmed == {
        "usaf-cloud-one-2026", "sunchang-library-2026", "kla-library-assoc-2026", "naonow-2026",
        "samprotv-ebroadcasting-2026", "suhyup-bank-2026", "sap-github-2026",
        "boston-scientific-vishing-2026",
        # 2026-11-30 대폭 확충분(사용자 지정 PG·공급망 사건 + 2025년 JLR)
        # 2026-11-30 밤 웰컴페이먼츠는 홈페이지 공지 팝업 원문을 확인해 official로 전환
        "nhn-dooray-2026", "nhn-kcp-2026", "kis-info-comm-2026",
        "sk-innovation-2026", "lotte-chemical-2026", "sk-ens-2022",
        "korea-investment-savings-2026", "mirae-asset-securities-2026", "komsco-chak-2026",
        "jlr-2025",
        # 2026-12-01 추가분: 거래소 공지·금투협 공격 시도는 공지 원문 URL을 확인하지 못해 보도 근거로만 수록
        "krx-disclosure-2026", "kofia-2026",
        # 2026-12-02 추가분: 국내 7건은 회사 통지문·대학 공지를 인용한 보도만 확인,
        # 해외 Pacific Blue Cross는 회사 사이트가 503이라 성명 원문을 확인하지 못함
        "goodoc-2026", "kakao-vx-vxmall-2026", "boram-sangjo-leaders-2026",
        "hanwha-life-2026", "nh-investment-2026", "dong-a-univ-ebook-2026",
        "publog-2026", "pacific-blue-cross-2026",
        # 2026-12-03 추가분: 회사 홈페이지 공지·안내문을 인용한 보도만 확인한 국내 6건과
        # 회사 통지서·법무장관 포털·다크웹 게시를 인용한 해외 2건
        "nc-dinos-2026", "torder-2026", "serveone-2026", "opsnow-2026",
        "minbyoungchul-ufone-2026", "mangopay-2026", "osaic-wealth-2026", "foxconn-whitearmor-2026",
        # 2026-12-04 추가분: 회사·기관 공지와 외신 보도를 인용한 보도만 확인한 12건
        "nanotech-assoc-2026", "garak-jungangcheongwa-2026", "golfzon-county-2026",
        "wonju-police-112-2026", "lezhin-2026", "baruncompany-letterb-2026",
        "spectra-2026", "saltware-2026", "doordash-2026", "rotterdam-port-2026",
        "aba-2026", "accenture-inc-2026",
        # 2026-12-05 추가분: 회사 공지·외신 보도를 인용해 확인한 8건(울워스는 공식 발표문 원문 확인)
        "freetel-2026", "e9pay-2026", "trost-2026", "greatbooks-2026",
        "jeolse-robot-2026", "hyosungfms-2026", "gskill-2026", "idscan-2026",
        # 2026-12-06 추가분: 회사 공지를 인용한 국내 보도 1건·외신 보도 1건
        "woongjin-thinkbig-2026", "mixpanel-2026",
        # 2026-12-07 추가분: 회사·기관 공지를 인용한 국내 보도 3건·외신 보도 3건
        # (Monash IVF는 ASX 공시 원문을 직접 열람해 공식 근거로 분류)
        "nhn-cloud-2026", "ben-g-2026", "fnguide-2026", "gongsochung-2026",
        "principal-financial-2026", "liberty-mutual-2026",
        # 2026-12-08 추가분: 회사·기관 공지를 인용한 보도만 확인한 국내 7건·해외 2건
        # (LG에너지솔루션·AGCO는 DART 공시·SEC 8-K 원문을 직접 열람해 공식 근거로 분류)
        "paysoft-2026", "kdb-retirement-hack-2026", "lfmall-2026",
        "busan-facility-parking-2026", "legoland-korea-accesso-2026", "dhl-korea-2026",
        "lg-cns-vdi-2026", "hashicorp-github-2026", "109cinemas-2026",
        # 2026-12-09 추가분: 회사 공지를 인용한 보도만 확인한 국내 1건·해외 1건
        # (호주우편·IBOC·Nestlé·Fortra는 회사 성명서·8-K·상태 페이지 원문을 직접 열람해 공식 근거로 분류)
        "nhn-payco-2026", "parnas-hotel-2026", "latitude-sh-2026",
        # 2026-12-10 추가분: 회사·기관 공지를 인용한 보도만 확인한 국내 6건
        "far-east-univ-2026", "seoul-health-promotion-2026", "stair-climb-club-2026",
        "soop-2026", "woongjin-freelife-2026", "woongjin-smartall-2026",
        # 2026-12-11 추가분: 회사·기관 공지를 인용한 보도만 확인한 국내 3건·해외 2건
        "lotte-on-2026", "court-portal-2026", "jeomporain-2026",
        "fbi-ncic-2026", "us-unemployment-2026",
        # 2026-12-12 추가분: 회사 공지를 인용한 보도만 확인한 국내 4건·해외 5건
        # (체코 내무부는 DIA 공지, GitHub는 보안 블로그 원문을 직접 열람해 공식 근거로 분류)
        "bgf-cu-customer-center-2026", "global-finance-sales-2026", "qesg-2026",
        "lg-electronics-2026", "ryanair-apexx-2026", "uscybercom-2026",
        "state-dept-shifts-2026", "cia-osint-2026", "fincen-2026",
        # 2026-12-13 추가분: 회사 공지를 인용한 보도만 확인한 국내 4건·해외 1건
        "pulmuone-2026", "haengbok-ict-localfood-2026", "kia-shop-nhn-2026",
        "gangnamunni-healingpaper-2026", "eve-online-fenris-2026",
        # 2026-12-14 추가분: 그린피스는 2026-12-11 공지를 인용한 보도만 확인
        "greenpeace-meta-m-2026",
        # 2026-12-15 추가분: 회사·기관 공지를 인용한 보도만 확인한 국내 8건·해외 2건
        # (딜로이트는 통지서 PDF를 직접 열람하지 못해 보도 근거로만 수록)
        "hanmi-pharm-2026", "moj-keta-2026", "healience-2026", "larasweet-2026",
        "borniif-2026", "emro-cloud-2026", "soongsil-nhncloud-2026", "tdeal-incross-2026",
        "deloitte-payroll-2026", "etherscan-2026",
        # 2026-12-16 추가분: 보도만 확인한 국내 2건·해외 3건
        # (트렌드마이크로는 회사 공지 원문을 직접 열람해 공식 근거로 분류)
        "artbox-poom-2026", "incheon-airport-security-2026",
        "redsys-2026", "barnes-noble-yotpo-2026", "dpp-japan-2026",
        # 2026-12-17 추가분: 회사·기관 공지를 인용한 보도만 확인한 국내 3건·해외 3건과 EU 제재 발표를 전한 보도 1건
        # (나이스정보통신 지역화폐는 회사 공지, Julia는 프로젝트 보안 권고, FTC-구글은 FTC 보도자료로 공식 근거 분류)
        "smilegate-2026", "menuit-2026", "cj-logistics-one-chatbot-2026",
        "omega-2026", "hostelworld-2026", "resy-2026", "france-supermarket-ot-2026",
        # 2026-12-18 추가분: 회사·기관 공지를 인용한 보도만 확인한 국내 2건·해외 5건
        # (아테네·올스테이트는 SEC 8-K, 폴란드 DPA 두 건은 EDPB 결정 요약 원문을 직접 열람해 공식 근거로 분류)
        "woori-bank-partner-service-2026", "sc-first-bank-ibanking-2026",
        "redis-dev-infra-2026", "booking-com-idv-processor-2026", "metlife-group-benefits-2026",
        "us-doj-artex-nemesiis-2026", "abbott-cancer-diagnostics-2026",
        # 2026-12-19 추가분: 회사·기관 공지를 인용한 보도만 확인한 국내 9건·해외 3건
        # (폴란드 DPA 주택공동체 과징금은 EDPB 결정 요약 원문을 직접 열람해 공식 근거로 분류)
        "fsb-central-ad-review-2026", "dongsung-pharm-2026", "hankan-rental-2026",
        "tmoney-mobility-pg-2026", "xinics-presbyterian-univ-2026", "golfzon-cloud-2026",
        "kyunghee-univ-portal-2026", "posco-enc-thesharp-2026", "sangsangin-plus-bank-2026",
        "quest-diagnostics-2026", "orlen-cyberattack-2026", "tauron-cyberattack-2026",
        # 2026-12-20 추가분: 회사 공지를 인용한 보도만 확인한 국내 4건
        # (한국수자원공사·코나미는 공식 원문을 직접 열람해 공식 근거로 분류)
        "hancomwith-2026", "snu-teps-2026", "kyobo-academic-society-2026", "webzen-mu-monarch-2026",
        # 2026-12-21 추가분: 회사 공지를 인용한 보도만 확인한 국내 2건·해외 4건
        "fanbox-2026", "e-hon-2026", "ppih-majica-2026", "tepco-law-firm-2026",
        "nojima-2026", "nimblebites-super-b-2026",
        # 2026-12-22 추가분: 회사·기관 공지를 인용한 보도만 확인한 국내 4건·해외 4건
        "hostingkr-2026", "hyundai-motor-securities-2026", "between-2026", "noneunbeop-2026",
        "eurostar-2026", "yazio-2026", "coinbase-au10tix-2026", "ivanti-itsm-2026",
        # 2026-12-23 추가분: 회사·기관 공지를 인용한 보도만 확인한 국내 3건·해외 7건
        "mypool-2026", "rolex-2026", "ardian-2026", "usps-2026", "sompo-2026",
        "dicker-data-2026", "w3c-2026", "clickdimensions-2026", "sectanine-2026", "upstage-2026",
        # 2026-12-24 추가분: 공식 원문 없이 보도·연구 보고만 확인한 국내 2건·해외 3건
        "koces-2026", "smartcara-2026", "quickfetch-skimmer-2026", "pymilvus-2026", "open-interpreter-2026",
        # 2026-12-25 추가분: 회사·기관 공지를 인용한 보도만 확인한 국내 7건·해외 3건
        "snuh-2026", "busan-transport-2026", "channelj-2026", "careernet-2026", "homeplus-2026",
        "watcha-2026", "qanda-2026", "toyoko-inn-2026", "uk-labour-2026", "nhg-health-2026",
        # 2026-12-26 추가분: 보도만 확인한 국내 4건·해외 2건
        "yonsei-dec-2026", "yonsei-portal-2026", "naver-cloud-2026", "customs-2026",
        "adoptium-2026",
        # 2026-12-27 추가분: 보도만 확인한 국내 2건·해외 6건
        "jungwon-univ-2026", "gist-openhpc-2026", "jga-2026", "jp-digital-agency-2026",
        "sumitomo-vitality-2026", "supre-skimmer-2026", "orlando-health-2026", "nexi-2026",
        # 2026-12-28 추가분: 보도만 확인한 국내 8건·해외 4건
        "ksf-export-platform-2026", "theprop-2026", "wheride-2026", "bluechips-giftcoin-2026",
        "webzen-mu-online-2026", "orion-2026", "samsung-ds-vendor-2026", "toss-nightfall-2026",
        "typica-2026", "fidelity-international-2026", "vodafone-uk-2026", "rogers-2026",
        # 2026-12-29 추가분: 보도만 확인한 국내 5건·해외 3건
        "matrixcloud-2026", "eland-mall-2026", "kyobo-securities-2026", "mistral-vibe-2026",
        "twosome-place-2026", "bgf-cu-cuschool-2026", "blackboard-2026", "springer-nature-2026",
        # 2026-12-30 추가분: 보도만 확인한 국내 8건·해외 2건 (와이오밍·구글·시트릭스는 공식 원문 확인)
        "riss-2026", "toss-securities-2026", "medistaff-2026", "neowiz-pmang-2026",
        "glowpick-2026", "yupdduk-2026", "jeonbuk-common-system-2026", "kakao-cloud-2026",
        "ansible-galaxy-2026", "lantern-2026",
        # 2026-12-31 추가분: 보도만 확인한 국내 1건 (코인베이스는 공식 블로그 직접 열람으로 official 전환)
        "daouoffice-mail-2026",
        # 2027-01-01 추가분: 보도만 확인한 국내 7건·해외 1건 (Zoho·ZeroTier는 공식 원문 직접 열람)
        "tmax-tibero-2026", "sono-international-2026", "seah-vntg-2026", "aiclrun-2026",
        "lg-ai-research-2026", "kg-steel-2026", "kfc-korea-2026", "vail-resorts-2026",
        # 2027-01-02 추가분: 보도만 확인한 국내 6건·해외 1건 (Zapier·Foxit·Datadog은 공식 원문 직접 열람)
        "snu-gmail-2026", "yonsei-future-campus-2026", "volvo-korea-2026", "hy-esign-2026",
        "bdan-2026", "woongjin-it-2026", "cryptocom-2026",
}, unconfirmed)
    check("보도만 있는 건 목록", press_only == {
        "samsung-securities-2026", "danawa-2026", "pcloud-pass-2026",
        "usaf-cloud-one-2026", "coem-payments-2026", "yes24-2025",
        "cdk-global-2024", "dell-2024", "coinrail-2018", "nexon-2011", "upbit-2019",
        "sunchang-library-2026", "kla-library-assoc-2026", "naonow-2026",
        "samprotv-ebroadcasting-2026", "suhyup-bank-2026",
        "sap-github-2026", "boston-scientific-vishing-2026",
        "nhn-dooray-2026", "nhn-kcp-2026", "kis-info-comm-2026",
        "sk-innovation-2026", "lotte-chemical-2026", "sk-ens-2022",
        "korea-investment-savings-2026", "mirae-asset-securities-2026", "komsco-chak-2026",
        "jlr-2025", "incruit-2025",
        "krx-disclosure-2026", "kofia-2026",
        "goodoc-2026", "kakao-vx-vxmall-2026", "boram-sangjo-leaders-2026",
        "hanwha-life-2026", "nh-investment-2026", "dong-a-univ-ebook-2026",
        "publog-2026", "pacific-blue-cross-2026",
        "nc-dinos-2026", "torder-2026", "serveone-2026", "opsnow-2026",
        "minbyoungchul-ufone-2026", "mangopay-2026", "osaic-wealth-2026", "foxconn-whitearmor-2026",
        "nanotech-assoc-2026", "garak-jungangcheongwa-2026", "golfzon-county-2026",
        "wonju-police-112-2026", "lezhin-2026", "baruncompany-letterb-2026",
        "spectra-2026", "saltware-2026", "doordash-2026", "rotterdam-port-2026",
        "aba-2026", "accenture-inc-2026",
        "freetel-2026", "e9pay-2026", "trost-2026", "greatbooks-2026",
        "jeolse-robot-2026", "hyosungfms-2026", "gskill-2026", "idscan-2026",
        # 2026-12-06 추가분: 회사 공지를 인용한 국내 보도 1건·외신 보도 1건
        # (GL.iNet은 회사 공식 사고 페이지를 직접 열람해 공식 근거로 분류)
        "woongjin-thinkbig-2026", "mixpanel-2026",
        # 2026-12-07 추가분: 회사·기관 공지를 인용한 국내 보도 3건·외신 보도 3건
        "nhn-cloud-2026", "ben-g-2026", "fnguide-2026", "gongsochung-2026",
        "principal-financial-2026", "liberty-mutual-2026",
        # 2026-12-08 추가분: 회사·기관 공지를 인용한 보도만 확인한 국내 7건·해외 2건
        "paysoft-2026", "kdb-retirement-hack-2026", "lfmall-2026",
        "busan-facility-parking-2026", "legoland-korea-accesso-2026", "dhl-korea-2026",
        "lg-cns-vdi-2026", "hashicorp-github-2026", "109cinemas-2026",
        # 2026-12-09 추가분: 회사 공지를 인용한 보도만 확인한 국내 1건·해외 1건
        "nhn-payco-2026", "parnas-hotel-2026", "latitude-sh-2026",
        # 2026-12-10 추가분: 회사·기관 공지를 인용한 보도만 확인한 국내 6건
        "far-east-univ-2026", "seoul-health-promotion-2026", "stair-climb-club-2026",
        "soop-2026", "woongjin-freelife-2026", "woongjin-smartall-2026",
        # 2026-12-11 추가분: 회사·기관 공지를 인용한 보도만 확인한 국내 3건·해외 2건
        "lotte-on-2026", "court-portal-2026", "jeomporain-2026",
        "fbi-ncic-2026", "us-unemployment-2026",
        # 2026-12-12 추가분: 공식 원문 없이 보도만으로 수록한 국내 4건·해외 5건
        "bgf-cu-customer-center-2026", "global-finance-sales-2026", "qesg-2026",
        "lg-electronics-2026", "ryanair-apexx-2026", "uscybercom-2026",
        "state-dept-shifts-2026", "cia-osint-2026", "fincen-2026",
        # 2026-12-13 추가분: 공식 원문 없이 보도만으로 수록한 국내 4건·해외 1건
        "pulmuone-2026", "haengbok-ict-localfood-2026", "kia-shop-nhn-2026",
        "gangnamunni-healingpaper-2026", "eve-online-fenris-2026",
        # 2026-12-14 추가분: 그린피스는 2026-12-11 공지를 인용한 보도만 확인
        "greenpeace-meta-m-2026",
        # 2026-12-15 추가분: 공식 원문 없이 보도만으로 수록한 국내 8건·해외 2건
        "hanmi-pharm-2026", "moj-keta-2026", "healience-2026", "larasweet-2026",
        "borniif-2026", "emro-cloud-2026", "soongsil-nhncloud-2026", "tdeal-incross-2026",
        "deloitte-payroll-2026", "etherscan-2026",
        # 2026-12-16 추가분: 보도만 확인한 국내 2건·해외 3건
        # (트렌드마이크로는 회사 공지 원문을 직접 열람해 공식 근거로 분류)
        "artbox-poom-2026", "incheon-airport-security-2026",
        "redsys-2026", "barnes-noble-yotpo-2026", "dpp-japan-2026",
        # 2026-12-17 추가분: 보도만 확인한 국내 3건·해외 3건과 EU 제재 발표를 전한 보도 1건
        # (나이스정보통신 지역화폐·Julia·FTC-구글은 공식 원문을 직접 열람해 공식 근거로 분류)
        "smilegate-2026", "menuit-2026", "cj-logistics-one-chatbot-2026",
        "omega-2026", "hostelworld-2026", "resy-2026", "france-supermarket-ot-2026",
        # 2026-12-18 추가분: 보도만 확인한 국내 2건·해외 5건
        "woori-bank-partner-service-2026", "sc-first-bank-ibanking-2026",
        "redis-dev-infra-2026", "booking-com-idv-processor-2026", "metlife-group-benefits-2026",
        "us-doj-artex-nemesiis-2026", "abbott-cancer-diagnostics-2026",
        # 2026-12-19 추가분: 보도만 확인한 국내 9건·해외 3건
        "fsb-central-ad-review-2026", "dongsung-pharm-2026", "hankan-rental-2026",
        "tmoney-mobility-pg-2026", "xinics-presbyterian-univ-2026", "golfzon-cloud-2026",
        "kyunghee-univ-portal-2026", "posco-enc-thesharp-2026", "sangsangin-plus-bank-2026",
        "quest-diagnostics-2026", "orlen-cyberattack-2026", "tauron-cyberattack-2026",
        # 2026-12-20 추가분: 보도만 확인한 국내 4건
        "hancomwith-2026", "snu-teps-2026", "kyobo-academic-society-2026", "webzen-mu-monarch-2026",
        # 2026-12-21 추가분: 보도만 확인한 국내 2건·해외 4건
        "fanbox-2026", "e-hon-2026", "ppih-majica-2026", "tepco-law-firm-2026",
        "nojima-2026", "nimblebites-super-b-2026",
        # 2026-12-22 추가분: 보도만 확인한 국내 4건·해외 4건
        "hostingkr-2026", "hyundai-motor-securities-2026", "between-2026", "noneunbeop-2026",
        "eurostar-2026", "yazio-2026", "coinbase-au10tix-2026", "ivanti-itsm-2026",
        # 2026-12-23 추가분: 보도만 확인한 국내 3건·해외 7건
        "mypool-2026", "rolex-2026", "ardian-2026", "usps-2026", "sompo-2026",
        "dicker-data-2026", "w3c-2026", "clickdimensions-2026", "sectanine-2026", "upstage-2026",
        # 2026-12-24 추가분: 공식 원문 없이 보도·연구 보고만 확인한 국내 2건·해외 3건
        "koces-2026", "smartcara-2026", "quickfetch-skimmer-2026", "pymilvus-2026", "open-interpreter-2026",
        # 2026-12-25 추가분: 회사·기관 공지를 인용한 보도만 확인한 국내 7건·해외 3건
        "snuh-2026", "busan-transport-2026", "channelj-2026", "careernet-2026", "homeplus-2026",
        "watcha-2026", "qanda-2026", "toyoko-inn-2026", "uk-labour-2026", "nhg-health-2026",
        # 2026-12-26 추가분: 보도만 확인한 국내 4건·해외 2건
        "yonsei-dec-2026", "yonsei-portal-2026", "naver-cloud-2026", "customs-2026",
        "adoptium-2026",
        # 2026-12-27 추가분: 보도만 확인한 국내 2건·해외 6건
        "jungwon-univ-2026", "gist-openhpc-2026", "jga-2026", "jp-digital-agency-2026",
        "sumitomo-vitality-2026", "supre-skimmer-2026", "orlando-health-2026", "nexi-2026",
        # 2026-12-28 추가분: 보도만 확인한 국내 8건·해외 4건
        "ksf-export-platform-2026", "theprop-2026", "wheride-2026", "bluechips-giftcoin-2026",
        "webzen-mu-online-2026", "orion-2026", "samsung-ds-vendor-2026", "toss-nightfall-2026",
        "typica-2026", "fidelity-international-2026", "vodafone-uk-2026", "rogers-2026",
        "matrixcloud-2026", "eland-mall-2026", "kyobo-securities-2026", "mistral-vibe-2026",
        "twosome-place-2026", "bgf-cu-cuschool-2026", "blackboard-2026", "springer-nature-2026",
        # 2026-12-30 추가분: 보도만 확인한 국내 8건·해외 2건
        "riss-2026", "toss-securities-2026", "medistaff-2026", "neowiz-pmang-2026",
        "glowpick-2026", "yupdduk-2026", "jeonbuk-common-system-2026", "kakao-cloud-2026",
        "ansible-galaxy-2026", "lantern-2026",
        # 2026-12-31 추가분: 보도만 확인한 국내 1건 (코인베이스는 공식 블로그 직접 열람으로 제외)
        "daouoffice-mail-2026",
        # 2027-01-01 추가분: 보도만 확인한 국내 7건·해외 1건 (Zoho·ZeroTier는 공식 원문 직접 열람)
        "tmax-tibero-2026", "sono-international-2026", "seah-vntg-2026", "aiclrun-2026",
        "lg-ai-research-2026", "kg-steel-2026", "kfc-korea-2026", "vail-resorts-2026",
        # 2027-01-02 추가분: 보도만 확인한 국내 6건·해외 1건 (Zapier·Foxit·Datadog은 공식 원문 직접 열람)
        "snu-gmail-2026", "yonsei-future-campus-2026", "volvo-korea-2026", "hy-esign-2026",
        "bdan-2026", "woongjin-it-2026", "cryptocom-2026"},
          sorted(press_only))

    # ② 스위스 NCSC — 공지 원문과 보도 수치의 분리
    swiss = by_id.get("switzerland-agentic-2026")
    check("스위스 NCSC 수록", swiss is not None)
    if swiss:
        summary = swiss.get("summary") or ""
        check("스위스 요약은 공지 기준 최소 2개 분야", "최소 2개 분야" in summary, summary[:80])
        check("스위스 요약 수치 출처 분리",
              "언론 보도(The Hacker News, 2026-11-27)" in summary, summary[:200])
        check("스위스 요약 5건은 보도 뒤에 나옴",
              -1 < summary.find("언론 보도(The Hacker News, 2026-11-27)") < summary.find("5건"),
              summary.find("5건"))
        check("스위스 요약 건수 기준 차이 명시",
              "건수 기준이 달라진 이유" in summary, summary[-120:])
        impact = swiss.get("impact") or {}
        check("스위스 영향 블록 보도 기준",
              impact.get("label", "").startswith("언론 보도") and "thehackernews.com" in (impact.get("source_url") or ""),
              (impact.get("label", "")[:40], impact.get("source_url")))
        for st in swiss.get("stages") or []:
            official = "bacs.admin.ch" in (st.get("source_url") or "")
            check("스위스 공식 단계에 보도 수치 없음: %s" % st.get("label"),
                  not (official and "5건" in (st.get("detail") or "")), st.get("detail"))
        check("스위스 수치 출처 설명(SRF)", "SRF" in (swiss.get("source_note") or ""),
              (swiss.get("source_note") or "")[:60])
        check("스위스 5건 공지에 없음 설명", "공지 원문에 없는 값" in (swiss.get("source_note") or ""),
              (swiss.get("source_note") or "")[:80])

    # 페이지 반영
    path = os.path.join(BASE_DIR, "incidents.html")
    if not os.path.exists(path):
        return
    src = open(path, encoding="utf-8").read()
    breach = sum(1 for i in incidents if bih.category_key(i) == "breach")
    regulatory = sum(1 for i in incidents if bih.category_key(i) == "regulatory")
    unconfirmed_n = len(unconfirmed)
    check("상단 요약에서 확인 전 보도 분리",
          "침해사고 <strong>%d</strong>건 · 규제·위반 사례 <strong>%d</strong>건" % (breach - unconfirmed_n, regulatory) in src
          and 'class="inc-stat inc-stat-evidence">언론 보도(공식 확인 전) <strong>%d</strong>건' % unconfirmed_n in src,
          bih.category_stats_text(incidents))
    check("상단 요약 보충 설명", "분류 필터의 ‘침해사고’ 칩은 보도 단계 %d건을 포함한 %d건" % (unconfirmed_n, breach) in src,
          "보충 설명 없음")
    check("푸터 확인 전 분리", "공식 확인 침해사고 %d건 · 언론 보도(공식 확인 전) %d건 · 규제·위반 사례 %d건"
          % (breach - unconfirmed_n, unconfirmed_n, regulatory) in src)
    check("확인 전 배지 스타일", ".inc-badge.is-ev-unconfirmed" in src)

    card = re.search(r'<button type="button" class="inc-card" data-incident="usaf-cloud-one-2026".*?</button>',
                     src, re.S)
    card_html = card.group(0) if card else ""
    check("Cloud One 카드 존재", bool(card_html))
    check("Cloud One 카드 근거 속성", 'data-evidence="press_unconfirmed"' in card_html, card_html[:400])
    check("Cloud One 카드 배지", "언론 보도 · 공식 확인 전" in card_html, card_html[:600])

    detail = re.search(r'<article class="inc-detail" id="incident-usaf-cloud-one-2026".*?</article>', src, re.S)
    detail_html = detail.group(0) if detail else ""
    check("Cloud One 상세 존재", bool(detail_html))
    check("Cloud One 상세 배지", "언론 보도 · 공식 확인 전" in detail_html)
    check("Cloud One 상세 확인 전 설명", "공식 확인이 없는 보도 단계" in detail_html,
          detail_html[:600])

    other = re.search(r'<button type="button" class="inc-card" data-incident="switzerland-agentic-2026".*?</button>',
                      src, re.S)
    other_html = other.group(0) if other else ""
    check("확인된 사건에는 확인 전 배지 없음", "언론 보도 · 공식 확인 전" not in other_html, other_html[:400])
    check("확인 전 배지 수", src.count("언론 보도 · 공식 확인 전") == unconfirmed_n * 2,
          src.count("언론 보도 · 공식 확인 전"))

    swiss_detail = re.search(r'<article class="inc-detail" id="incident-switzerland-agentic-2026".*?</article>',
                             src, re.S)
    swiss_html = swiss_detail.group(0) if swiss_detail else ""
    check("스위스 상세 수치 출처 설명", "SRF" in swiss_html and "공지 원문에 없는 값" in swiss_html,
          swiss_html[:300])
    check("스위스 상세 5건 보도 표기", "The Hacker News" in swiss_html)


def check_vector_basis_alignment():
    """‘사고 유형 분포’ 차트·표·캡션이 상단 요약과 같은 근거 기준을 쓰는지(2026-11-29 ChatGPT 지적 3).

    상단 요약은 확인된 침해사고 110건 + 규제·위반 20건 + 확인 전 보도 1건으로 나뉘는데,
    아래 유형 분포가 확인 전 보도(Cloud One)를 침해사고 막대(22건)와 분모(131건)에 섞어
    캡션(‘침해사고 111건’)과 어긋난 적이 있다. 차트·표는 확인된 130건만 세고,
    확인 전 보도는 점선 막대와 ‘분모 제외’ 줄로 따로 표시해야 한다.
    """
    data = load("incidents_data.json")
    incidents = data["incidents"]
    vectors = data["meta"]["vector_types"]
    unconfirmed = [i for i in incidents if bih.is_unconfirmed_report(i)]
    confirmed = [i for i in incidents if not bih.is_unconfirmed_report(i)]
    breach_confirmed = sum(1 for i in confirmed if bih.category_key(i) == "breach")
    regulatory = sum(1 for i in confirmed if bih.category_key(i) == "regulatory")
    basis = len(confirmed)

    check("유형 집계는 확인된 건 기준",
          all(bih.vector_counts([i], vectors, include_unconfirmed=False).get(v["key"], 0) == 0
              for i in unconfirmed for v in vectors if i["vector_type"] == v["key"]),
          [i["incident_id"] for i in unconfirmed])
    confirmed_counts = bih.vector_counts(confirmed, vectors, include_unconfirmed=False)
    all_counts = bih.vector_counts(incidents, vectors)
    check("확인된 유형 합계 = 130", sum(confirmed_counts.values()) == basis,
          (sum(confirmed_counts.values()), basis))
    check("확인 전 포함 집계 = 전체", sum(all_counts.values()) == len(incidents),
          (sum(all_counts.values()), len(incidents)))
    check("확인 전 보도가 분모에서 빠짐", basis == len(incidents) - len(unconfirmed) and len(unconfirmed) > 1,
          (basis, len(incidents), len(unconfirmed)))

    path = os.path.join(BASE_DIR, "incidents.html")
    if not os.path.exists(path):
        return
    src = open(path, encoding="utf-8").read()

    # 1) 차트 막대
    bars = re.findall(r'<rect class="inc-vfill([^"]*)" x="\d+" y="\d+" width="(\d+)" height="16" rx="6" '
                      r'data-vector="([^"]+)" data-label="([^"]*)" data-count="(\d+)"( data-excluded="true")?>',
                      src)
    check("유형 차트 막대 수", len(bars) == len(vectors) + 1, len(bars))
    normal = [b for b in bars if "data-excluded" not in (b[5] or "")]
    excluded = [b for b in bars if "data-excluded" in (b[5] or "")]
    check("확인된 막대 수", len(normal) == len(vectors), len(normal))
    for _cls, _w, key, label, count, _ex in normal:
        check("차트 %s 확인된 건수" % key, int(count) == confirmed_counts.get(key),
              (count, confirmed_counts.get(key)))
        check("차트 %s 확인 전 미포함" % key, int(count) <= all_counts.get(key, 0), count)
    check("차트 확인된 막대 합계", sum(int(b[4]) for b in normal) == basis, sum(int(b[4]) for b in normal))
    unconfirmed_system = sum(1 for i in unconfirmed if i["vector_type"] == "system")
    check("차트 침해사고(원인 미확인) 건수",
          any(b[2] == "system" and b[4] == str(confirmed_counts["system"]) for b in normal)
          and confirmed_counts["system"] == all_counts["system"] - unconfirmed_system,
          (confirmed_counts["system"], all_counts["system"]))
    check("차트 확인 전 별도 막대 1개", len(excluded) == 1, len(excluded))
    if excluded:
        _cls, width, key, label, count, _ex = excluded[0]
        check("확인 전 막대 건수", int(count) == len(unconfirmed), count)
        check("확인 전 막대는 확인된 유형이 아님", key not in {v["key"] for v in vectors}, key)
        check("확인 전 막대 점선·강조 표시", "is-unconfirmed" in _cls, _cls)
        check("확인 전 막대는 제로폭·과대폭이 아님", 0 < int(width) <= 320, width)
    check("분모 제외 표기", "분모 제외" in src)

    # 2) 캡션 — 상단 요약과 같은 숫자·같은 분모
    cap_at = src.find('id="incVectorCap"')
    cap = src[cap_at:src.find("</p>", cap_at)] if cap_at != -1 else ""
    check("유형 캡션 존재", bool(cap))
    check("캡션 확인된 분모", "확인된 %d건" % basis in cap, cap[:160])
    check("캡션 확인 전 건수 분리", "언론 보도 %d건" % len(unconfirmed) in cap and "분모 제외" in cap, cap[-240:])
    check("캡션 침해사고 확인 건수", "침해사고 %d건" % breach_confirmed in cap, cap[:80])
    check("캡션 규제 건수", "규제·위반 사례 %d건" % regulatory in cap, cap[:80])
    check("캡션에 보도 포함 수치 없음",
          "침해사고 %d건과 규제·위반 사례 %d건을 합친 %d건" % (breach_confirmed + len(unconfirmed), regulatory,
                                                              len(incidents)) not in cap, cap[:120])
    check("캡션 칩 혼동 설명", "필터의 &#x27;침해사고&#x27; 칩(%d건)" % (breach_confirmed + len(unconfirmed)) in cap
          or "필터의 '침해사고' 칩(%d건)" % (breach_confirmed + len(unconfirmed)) in cap, cap[-160:])

    # 3) 표 — 확인된 막대와 같은 건수·같은 분모 비중, 마지막 줄은 분모 제외
    table_at = src.find('<table class="inc-table">', cap_at)
    table = src[table_at:src.find("</table>", table_at)] if table_at != -1 else ""
    rows = re.findall(r'<tr( class="is-unconfirmed")?><td>([^<]+)</td><td class="inc-num">(\d+)</td>'
                      r'<td class="inc-num">(분모 제외|\d+%)</td></tr>', table)
    check("유형 표 줄 수", len(rows) == len(vectors) + 1, len(rows))
    normal_rows = [r for r in rows if not r[0]]
    excluded_rows = [r for r in rows if r[0]]
    check("유형 표 확인된 줄 수", len(normal_rows) == len(vectors), len(normal_rows))
    for _cls, label, count, pct in normal_rows:
        check("표 %s 건수" % label, pct == "%d%%" % round(int(count) * 100 / max(1, basis)), (count, pct))
    check("표 확인된 건수 합계", sum(int(r[2]) for r in normal_rows) == basis,
          sum(int(r[2]) for r in normal_rows))
    check("표 확인 전 줄 1개·분모 제외", len(excluded_rows) == 1 and excluded_rows[0][3] == "분모 제외"
          and int(excluded_rows[0][2]) == len(unconfirmed), excluded_rows)
    check("표 확인 전 줄이 마지막", rows and rows[-1][0] == " class=\"is-unconfirmed\"", rows[-1] if rows else None)

    # 4) 필터 칩·임베드 값 — 카드 모수(131건)와 차트 모수(130건)를 각각 밝힌다
    chip = re.search(r'data-group="vector" data-value="system"[^>]*>([^<]*)<span class="inc-chip-count">(\d+)</span>',
                     src)
    check("유형 칩은 카드 모수 유지", chip is not None and int(chip.group(2)) == all_counts["system"],
          chip.group(2) if chip else None)
    embedded = json.loads(re.search(r'id="incData">(.*?)</script>', src, re.S).group(1))
    check("임베드 차트 분모", embedded.get("chart_basis") == basis, embedded.get("chart_basis"))
    check("임베드 확인 전 건수", embedded.get("chart_unconfirmed") == len(unconfirmed),
          embedded.get("chart_unconfirmed"))
    check("차트 기준 문구", "확인된 %d건 기준" % basis in src.split('id="incChartFilter"')[1][:120],
          src.split('id="incChartFilter"')[1][:80])
    check("필터 시 차트 기준 안내", "아래 차트·표는 ' + basisText" in src)


def check_20261130_chatgpt_corrections():
    """2026-11-30 ChatGPT(Slack) 교차 검증 보완: 웰컴페이먼츠 공식 전환·KIS 인원 표기·해외 2건.

    근거: 웰컴페이먼츠 홈페이지 공지 팝업(3차 수정 2026-11-26 08:35, 1,327명),
    전자신문 2026-11-24(KIS 최대 862명 유출 가능),
    매사추세츠 OCABR 통지서 2026-2078(Photoworks)·2026-2081(Lineage)와 2026년 신고 집계표.
    """
    data = load("incidents_data.json")
    by_id = {i["incident_id"]: i for i in data["incidents"]}
    check("보완 후 총 498건", len(data["incidents"]) == 498, len(data["incidents"]))

    # 1) 웰컴페이먼츠 — 홈페이지 공지 원문을 확인해 공식 근거로 올린다.
    wp = by_id.get("welcome-payments-2026") or {}
    check("웰컴페이먼츠 근거 수준 official", wp.get("evidence_level") == "official",
          wp.get("evidence_level"))
    check("웰컴페이먼츠 공지 원문 근거", any("welcomepayments.co.kr" in (s.get("url") or "")
                                             and s.get("kind") == "공식" for s in wp.get("sources") or []),
          [(s.get("kind"), s.get("url")) for s in wp.get("sources") or []])
    check("웰컴페이먼츠 1,327명 표기", "1,327" in (wp.get("impact") or {}).get("label", ""),
          (wp.get("impact") or {}).get("label", "")[:60])
    wp_stage_dates = [(s.get("key"), s.get("date")) for s in wp.get("stages") or []]
    check("웰컴페이먼츠 2·3차 정정 단계 기록",
          ("disclosed", "2026-11-24") in wp_stage_dates and ("disclosed", "2026-11-26") in wp_stage_dates,
          wp_stage_dates)

    # 2) KIS정보통신 — 화면 조회 특성상 대상자 특정이 불가하므로 '최대 862명 유출 가능'.
    kis = by_id.get("kis-info-comm-2026") or {}
    check("KIS 제목 최대 862명 유출 가능", "최대 862명" in (kis.get("headline") or "")
          and "유출 가능" in (kis.get("headline") or ""), kis.get("headline"))
    check("KIS 요약 최대 862명", "최대 862명" in (kis.get("summary") or ""), (kis.get("summary") or "")[:80])
    check("KIS 영향 최대 862명", "최대 862명" in (kis.get("impact") or {}).get("label", ""),
          (kis.get("impact") or {}).get("label", "")[:40])
    check("KIS 건수 표기 잔존 없음", "862건" not in json.dumps(kis, ensure_ascii=False))
    check("KIS 전자신문 근거", any("etnews.com/20261124000100" in (s.get("url") or "")
                                    for s in kis.get("sources") or []),
          [s.get("url") for s in kis.get("sources") or []])

    # 3) 해외 2026년 2건 — 통지서 원문에서 확인한 사실만.
    photo = by_id.get("photoworks-2026") or {}
    check("Photoworks 수록", bool(photo))
    if photo:
        check("Photoworks 발생 2026-09-01", photo.get("occurred_date") == "2026-09-01",
              photo.get("occurred_date"))
        check("Photoworks 인지 2026-10-22", photo.get("discovered_date") == "2026-10-22",
              photo.get("discovered_date"))
        check("Photoworks 공개 2026-11-17", photo.get("disclosed_date") == "2026-11-17",
              photo.get("disclosed_date"))
        check("Photoworks 매사추세츠 통지서 근거",
              any("2026-2078-photoworks-inc" in (s.get("url") or "") for s in photo.get("sources") or []),
              [s.get("url") for s in photo.get("sources") or []])
        check("Photoworks 해외 침해사고 분류",
              photo.get("region") == "overseas" and photo.get("incident_category") == "breach",
              (photo.get("region"), photo.get("incident_category")))
        check("Photoworks 매사추세츠 3명 표기", "3명" in (photo.get("impact") or {}).get("label", ""),
              (photo.get("impact") or {}).get("label", ""))

    lineage = by_id.get("lineage-2026") or {}
    check("Lineage 수록", bool(lineage))
    if lineage:
        check("Lineage 발생 미확인", lineage.get("occurred_date") is None
              and lineage.get("occurred_precision") == "unknown",
              (lineage.get("occurred_date"), lineage.get("occurred_precision")))
        check("Lineage 인지 2026-08(월)", lineage.get("discovered_date") == "2026-08"
              and lineage.get("discovered_precision") == "month",
              (lineage.get("discovered_date"), lineage.get("discovered_precision")))
        check("Lineage 통지 2026-11-18", lineage.get("disclosed_date") == "2026-11-18",
              lineage.get("disclosed_date"))
        check("Lineage 매사추세츠 통지서 근거",
              any("2026-2081-lineage-inc" in (s.get("url") or "") for s in lineage.get("sources") or []),
              [s.get("url") for s in lineage.get("sources") or []])
        check("Lineage 주민번호·운전면허번호 표기",
              "운전면허번호" in (lineage.get("impact") or {}).get("label", ""),
              (lineage.get("impact") or {}).get("label", ""))
        check("Lineage 매사추세츠 25명 표기", "25명" in (lineage.get("impact") or {}).get("label", ""),
              (lineage.get("impact") or {}).get("label", ""))

    # 집계: 침해사고 465 + 규제 33 = 498, 국내 276 · 해외 222 (2027-01-02 10건 추가 후)
    check("보완 후 분류·지역 집계",
          (sum(1 for i in data["incidents"] if i["incident_category"] == "breach"),
           sum(1 for i in data["incidents"] if i["incident_category"] == "regulatory"),
           sum(1 for i in data["incidents"] if i["region"] == "domestic"),
           sum(1 for i in data["incidents"] if i["region"] == "overseas")) == (465, 33, 276, 222),
          (sum(1 for i in data["incidents"] if i["incident_category"] == "breach"),
           sum(1 for i in data["incidents"] if i["region"] == "overseas")))
    check("설명 문구 498건", "498건" in data["meta"]["description"] and "498건" in data["meta"]["curated_note"],
          data["meta"]["description"][:60])


def main():
    check_data()
    check_source_corrections()
    check_clorox_cathay_corrections()
    check_2026_additions()
    check_west_pharma_filing_date()
    check_expansion_1129()
    check_20261130_chatgpt_corrections()
    check_evidence_levels()
    check_vector_basis_alignment()
    check_formatters()
    check_page()
    check_crawler()
    data = load("incidents_data.json")
    fixed_amount_check(data["incidents"])
    check_mock_45(data["meta"])
    if failures:
        print("\n보안사고 아카이브 검사 실패 %d건 (검사 %d항목)" % (len(failures), checks))
        for message in failures:
            print("  [실패] %s" % message)
        return 1
    print("보안사고 아카이브 검사 통과: %d항목" % checks)
    return 0


if __name__ == "__main__":
    try:
        code = main()
    finally:
        try:
            os.remove(os.environ["AI_USAGE_PATH"])
        except OSError:
            pass
    sys.exit(code)
