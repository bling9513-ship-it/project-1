# -*- coding: utf-8 -*-
"""보안사고 아카이브(incidents.html) 빌더.

데이터는 두 파일만 읽는다.
  - incidents_data.json : 공식 원문으로 검증한 사고(단일 소스, 사람이 관리)
  - incidents_feed.json : incident_crawler.py 가 매일 갱신하는 최근 공시 목록

화면 구성
  상단  '일일 갱신 · 최신 원문 확인' 표기(실시간 아님) + 마지막 수집 성공 시각 + 요약 지표(전체 기준·현재 필터 기준)
  가운데 검색(회사명·별칭·사건번호·유형) + 분류·연도·지역·유형·사고 상태·규제 상태 필터 + 연도별 타임라인 카드
         분류 칩은 침해사고와 규제·위반 사례(유출·침해 없이 처분만 받은 건)를 나눈 집계다.
         최근 연도만 펼치고 이전 연도는 접어 둔다(검색·필터 시 일치 그룹 자동 펼침, 딥링크도 펼침)
         카드 → 상세 패널(딥링크 #incident-{id}) : 확인된 단계만 잇는 사고 흐름 SVG + 근거 링크
  하단  유형 분포와 통화별·종류·확정 단계별 처분 규모 인라인 SVG 차트 + 수치 표
        최근 공시(공식 우선, 언론은 원문 연결용)

전 페이지 공통 규칙: 이모지 0 · 네온 그라데이션 없음 · secjobs-theme 라이트/다크 ·
ui_shell 내비게이션 · html_guard CSP(SHA-256) · PC(1280)/모바일(390) 반응형.
"""
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from html import escape as esc

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import ui_shell
from html_guard import harden_html, safe_json_for_script, safe_url

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "incidents_data.json")
FEED_PATH = os.path.join(BASE_DIR, "incidents_feed.json")
PAGE_PATH = os.path.join(BASE_DIR, "incidents.html")

REGION_LABEL = {"domestic": "국내", "overseas": "해외"}
CURRENCY_UNIT = {"KRW": "원", "USD": "달러", "EUR": "유로", "GBP": "파운드"}
CURRENCY_ORDER = ["KRW", "USD", "EUR", "GBP"]
REGULATORY_CLASS = {"확정": "is-final", "결정": "is-decided", "조사": "is-review",
                    "불복": "is-appeal", "미확인": "is-unknown"}
# 분류: 침해사고(breach)와, 유출·침해 없이 처분만 받은 규제·위반 사례(regulatory)를 나눠 센다.
CATEGORY_CLASS = {"breach": "is-cat-breach", "regulatory": "is-cat-regulatory"}
DEFAULT_CATEGORIES = [{"key": "breach", "label": "침해사고"},
                      {"key": "regulatory", "label": "규제·위반 사례"}]
INCIDENT_CLASS = {"복구 확인": "is-recovered", "대응 중": "is-ongoing", "미확인": "is-unknown"}
# 근거 수준: 기관·기업의 공식 원문이나 당사자 확인이 없는 보도 단계는 확인된 침해와 따로 센다.
EVIDENCE_UNCONFIRMED = "press_unconfirmed"
EVIDENCE_LABEL = "언론 보도 · 공식 확인 전"
# 유형 분포 차트·표에서 확인된 막대와 구분해 쓰는 별도 범주 이름.
UNCONFIRMED_SERIES = "언론 보도(공식 확인 전)"


def e(value):
    return esc(str(value), quote=True)


# 수집 피드의 제목에는 매체가 붙인 그림문자(예: ⚡)가 섞여 온다. 페이지 규칙상 이모지를 쓰지 않으므로
# 화면에 실을 때만 걷어내고 원본 JSON 값은 그대로 둔다.
EMOJI_RE = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200D]")


def plain_title(value):
    return " ".join(EMOJI_RE.sub(" ", str(value or "")).split())


def fmt_money(amount, currency):
    """큰 금액을 조·억·만 단위로 읽기 쉽게 적는다(반올림 없이 내림)."""
    if amount is None:
        return "미공개"
    unit = CURRENCY_UNIT.get(currency, currency)
    n = int(amount)
    eok = n // 100_000_000
    man = (n % 100_000_000) // 10_000
    won = n % 10_000
    if eok >= 10_000:
        jo, eok = divmod(eok, 10_000)
        parts = ["%s조" % format(jo, ",")]
        if eok:
            parts.append("%s억" % format(eok, ","))
        return " ".join(parts) + " " + unit
    if eok:
        text = "%s억" % format(eok, ",")
        if man:
            text += " %s만" % format(man, ",")
        return text + " " + unit
    if man:
        text = "%s만" % format(man, ",")
        if won:
            text += " %s" % format(won, ",")
        return text + " " + unit
    return "%s %s" % (format(n, ","), unit)


def fmt_date(value, precision):
    if not value or precision == "unknown":
        return "미확인"
    if precision == "year":
        return "%s년" % value[:4]
    if precision == "month":
        return "%s년 %d월" % (value[:4], int(value[5:7]))
    return value


def parse_stamp(text):
    for fmt in ("%Y-%m-%d %H:%M:%S KST", "%Y-%m-%dT%H:%M:%S"):
        try:
            return datetime.strptime(str(text).strip(), fmt).replace(tzinfo=timezone(timedelta(hours=9)))
        except (TypeError, ValueError):
            continue
    return None


def load_data():
    with open(DATA_PATH, encoding="utf-8") as f:
        data = json.load(f)
    return data


def load_feed():
    if not os.path.exists(FEED_PATH):
        return None
    try:
        with open(FEED_PATH, encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return None


# ---------------------------------------------------------------------------
# 집계
# ---------------------------------------------------------------------------
def penalty_groups(incidents):
    """(통화, 종류, 단계)별 처분 규모 집계. 막대는 최소 금액 합계, 표는 범위까지 적는다."""
    groups = {}
    for inc in incidents:
        for pen in inc.get("penalties") or []:
            key = (pen["currency"], pen["kind"], pen["stage"])
            g = groups.setdefault(key, {"currency": pen["currency"], "kind": pen["kind"],
                                        "stage": pen["stage"], "count": 0,
                                        "sum_min": 0, "sum_max": 0, "orgs": []})
            g["count"] += 1
            g["sum_min"] += int(pen["amount_min"] or 0)
            g["sum_max"] += int(pen["amount_max"] or pen["amount_min"] or 0)
            g["orgs"].append(inc["org"])
    order = {c: i for i, c in enumerate(CURRENCY_ORDER)}
    return sorted(groups.values(), key=lambda g: (order.get(g["currency"], 9), g["kind"], g["stage"]))


def categories_of(meta):
    return meta.get("incident_categories") or DEFAULT_CATEGORIES


def category_key(inc):
    return inc.get("incident_category") or "breach"


def category_label(inc, meta):
    key = category_key(inc)
    for c in categories_of(meta):
        if c["key"] == key:
            return c["label"]
    return key


def category_counts(incidents, categories):
    counts = {c["key"]: 0 for c in categories}
    for inc in incidents:
        key = category_key(inc)
        counts[key] = counts.get(key, 0) + 1
    return counts


def unconfirmed_breach_count(incidents):
    return sum(1 for i in incidents if is_unconfirmed_report(i) and category_key(i) == "breach")


def category_stats_text(incidents):
    """상단 요약의 분류별 건수. 확인 전 언론 보도는 별도 지표(evidence_stat_text)로 빠진다."""
    breach = sum(1 for i in incidents if category_key(i) == "breach")
    regulatory = sum(1 for i in incidents if category_key(i) == "regulatory")
    unconfirmed = unconfirmed_breach_count(incidents)
    return ("침해사고 <strong>%d</strong>건 · 규제·위반 사례 <strong>%d</strong>건"
            % (breach - unconfirmed, regulatory))


def evidence_stat_text(incidents):
    """상단 요약에서 확인된 침해 통계와 따로 세는 확인 전 언론 보도 건수."""
    unconfirmed = unconfirmed_breach_count(incidents)
    if not unconfirmed:
        return ""
    return ('<span class="inc-stat inc-stat-evidence">언론 보도(공식 확인 전) '
            '<strong>%d</strong>건</span>' % unconfirmed)


def vector_counts(incidents, vector_types, include_unconfirmed=True):
    """유형별 건수. 차트·표는 확인된 건만 세고(include_unconfirmed=False),
    상단 유형 필터 칩은 카드와 같은 모수(확인 전 보도 포함)를 쓴다."""
    counts = {v["key"]: 0 for v in vector_types}
    for inc in incidents:
        if not include_unconfirmed and is_unconfirmed_report(inc):
            continue
        if inc["vector_type"] in counts:
            counts[inc["vector_type"]] += 1
    return counts


def years_of(incidents):
    """연도 필터의 기본값은 '사고가 일어난 해'다.
    연도만 알려진 사고도 같은 기준으로 센다."""
    years = set()
    for inc in incidents:
        d = inc.get("occurred_date")
        if d:
            years.add(int(d[:4]))
    return sorted(years, reverse=True)


def event_date_of(inc):
    """처분·공개일 기준의 대표 날짜.

    결정일(decision_date)과 공개일(disclosed_date) 중 더 늦은 날짜를 쓴다. 둘 다 없으면
    (None, 'unknown', None)을 돌려주고 연도 그룹에서는 '0000'(연도 미확인)으로 묶는다.
    반환값은 (날짜, 정밀도, 표기 접두어)이며 접두어는 '처분' 또는 '공개'다.
    """
    candidates = []
    if inc.get("decision_date") and inc.get("decision_precision", "unknown") != "unknown":
        candidates.append((inc["decision_date"], inc.get("decision_precision", "day"), "처분"))
    if inc.get("disclosed_date") and inc.get("disclosed_precision", "unknown") != "unknown":
        candidates.append((inc["disclosed_date"], inc.get("disclosed_precision", "day"), "공개"))
    if not candidates:
        return None, "unknown", None
    return max(candidates, key=lambda item: item[0])


def event_year_of(inc):
    date, _precision, _kind = event_date_of(inc)
    return date[:4] if date else "0000"


def event_date_label(inc):
    date, precision, kind = event_date_of(inc)
    if not date:
        return "처분·공개일 미확인"
    if not kind:
        return "처분·공개일 미확인"
    return "%s %s" % (kind, fmt_date(date, precision))


def year_counts(incidents, basis):
    """연도 기준별 연도 칩 건수(내림차순 정렬된 dict)."""
    counts = {}
    for inc in incidents:
        year = (inc.get("occurred_date") or "0000")[:4] if basis == "occurred" else event_year_of(inc)
        counts[year] = counts.get(year, 0) + 1
    ordered = sorted((y for y in counts if y != "0000"), key=int, reverse=True)
    if counts.get("0000"):
        ordered.append("0000")
    return {y: counts[y] for y in ordered}


# ---------------------------------------------------------------------------
# 조각 렌더링
# ---------------------------------------------------------------------------
def badge(text, cls):
    return '<span class="inc-badge %s">%s</span>' % (cls, e(text))


def evidence_level(inc):
    return inc.get("evidence_level") or "official"


def is_unconfirmed_report(inc):
    """기관·기업의 공식 확인 없이 언론 보도만 있는 건인지."""
    return evidence_level(inc) == EVIDENCE_UNCONFIRMED


def evidence_badge(inc):
    if not is_unconfirmed_report(inc):
        return ""
    return badge(EVIDENCE_LABEL, "ev is-ev-unconfirmed")


def source_link(label, url, date=None, extra_class=""):
    safe = safe_url(url)
    when = ' <span class="inc-src-date">%s</span>' % e(date) if date else ""
    return ('<a class="inc-src %s" href="%s" target="_blank" rel="noopener noreferrer">%s%s</a>'
            % (extra_class, e(safe), e(label), when))


def render_filters(data, incidents):
    """검색창과 연도 기준 전환 토글(칩 필터는 render_filter_rows)."""
    return render_search() + render_basis_toggle()


def render_basis_toggle():
    """연도 그룹·필터를 '발생일'과 '처분·공개일' 중 무엇으로 묶을지 고르는 토글."""
    return ('<div class="inc-filter-row inc-basis-row">'
            '<span class="inc-filter-label" id="incBasisLabel">연도 기준</span>'
            '<div class="inc-basis" role="group" aria-labelledby="incBasisLabel">'
            '<button type="button" class="inc-basis-btn is-active" data-basis="occurred" aria-pressed="true">발생일 기준</button>'
            '<button type="button" class="inc-basis-btn" data-basis="event" aria-pressed="false">처분·공개일 기준</button>'
            '</div>'
            '<span class="inc-basis-hint" id="incBasisHint">처분·공개일 기준을 고르면 2026년에 처분·공시된 사건까지 2026년으로 묶입니다</span>'
            '</div>')


def render_filter_rows(data, incidents):
    """검색창 아래 칩 필터(연도·지역·유형·상태). 모바일에서는 접었다 펼친다."""
    m = data["meta"]
    years = years_of(incidents)
    rows = []

    def chip(group, value, label, active=False, count=None):
        pressed = "true" if active else "false"
        cnt = '<span class="inc-chip-count">%d</span>' % count if count is not None else ""
        return ('<button type="button" class="inc-chip%s" data-group="%s" data-value="%s" '
                'aria-pressed="%s">%s%s</button>'
                % (" is-active" if active else "", group, e(value), pressed, e(label), cnt))

    cats = categories_of(m)
    ccounts = category_counts(incidents, cats)
    rows.append('<div class="inc-filter-row" role="group" aria-label="분류 필터">'
                '<span class="inc-filter-label" id="incCategoryLabel">분류</span>'
                '<div class="inc-chips" role="group" aria-labelledby="incCategoryLabel">')
    rows.append(chip("category", "all", "전체", True, len(incidents)))
    for c in cats:
        rows.append(chip("category", c["key"], c["label"], False, ccounts.get(c["key"], 0)))
    rows.append('</div></div>')

    rows.append('<div class="inc-filter-row" role="group" aria-label="연도 필터">'
                '<span class="inc-filter-label" id="incYearLabel">연도</span>'
                '<div class="inc-chips" role="group" aria-labelledby="incYearLabel">')
    rows.append(chip("year", "all", "전체", True, len(incidents)))
    for y in years:
        n = sum(1 for i in incidents if (i.get("occurred_date") or "").startswith(str(y)))
        rows.append(chip("year", str(y), str(y), False, n))
    # 발생 연도를 확인하지 못한 사고도 연도 필터로 닿을 수 있게 별도 칩을 둔다.
    unknown_years = sum(1 for i in incidents if not (i.get("occurred_date") or ""))
    if unknown_years:
        rows.append(chip("year", "0000", "연도 미확인", False, unknown_years))
    rows.append('</div></div>')

    region_counts = {"all": len(incidents), "domestic": 0, "overseas": 0}
    for inc in incidents:
        region_counts[inc["region"]] = region_counts.get(inc["region"], 0) + 1
    rows.append('<div class="inc-filter-row" role="group" aria-label="지역 필터">'
                '<span class="inc-filter-label" id="incRegionLabel">지역</span>'
                '<div class="inc-chips" role="group" aria-labelledby="incRegionLabel">')
    rows.append(chip("region", "all", "전체", True, region_counts["all"]))
    rows.append(chip("region", "domestic", "국내", False, region_counts["domestic"]))
    rows.append(chip("region", "overseas", "해외", False, region_counts["overseas"]))
    rows.append('</div></div>')

    vcounts = vector_counts(incidents, m["vector_types"])
    rows.append('<div class="inc-filter-row" role="group" aria-label="유형 필터">'
                '<span class="inc-filter-label" id="incVectorLabel">유형</span>'
                '<div class="inc-chips" role="group" aria-labelledby="incVectorLabel">')
    rows.append(chip("vector", "all", "전체", True, len(incidents)))
    for v in m["vector_types"]:
        rows.append(chip("vector", v["key"], v["label"], False, vcounts[v["key"]]))
    rows.append('</div></div>')

    for group, label, values, key in (
            ("incident", "사고 상태", m["incident_statuses"], "incident_status"),
            ("regulatory", "규제 상태", m["regulatory_statuses"], "regulatory_status")):
        counts = {v: sum(1 for i in incidents if i[key] == v) for v in values}
        rows.append('<div class="inc-filter-row" role="group" aria-label="%s 필터">'
                    '<span class="inc-filter-label" id="inc%sLabel">%s</span>'
                    '<div class="inc-chips" role="group" aria-labelledby="inc%sLabel">'
                    % (label, group, label, group))
        rows.append(chip(group, "all", "전체", True, len(incidents)))
        for v in values:
            rows.append(chip(group, v, v, False, counts[v]))
        rows.append('</div></div>')
    return "".join(rows)


def search_text(inc, meta=None):
    """검색창이 찾을 수 있는 문구를 한 문자열로 모은다(회사명·영문명·별칭·사건번호·유형·업종·제목)."""
    parts = [inc.get("org"), inc.get("org_en"), inc.get("headline"), inc.get("industry"),
             inc.get("case_number"), (inc.get("vector") or {}).get("label")]
    parts.extend(inc.get("aliases") or [])
    if meta is not None:
        parts.append(category_label(inc, meta))
    for v in inc.get("sources") or []:
        parts.append(v.get("label"))
    return " ".join(str(p).lower() for p in parts if p)


def render_card(inc, meta=None):
    year = (inc.get("occurred_date") or "0000")[:4]
    event_year = event_year_of(inc)
    region = REGION_LABEL.get(inc["region"], inc["region"])
    first_pen = (inc.get("penalties") or [{}])[0]
    pen_text = ""
    if first_pen:
        amount = first_pen.get("amount_max") if first_pen.get("amount_min") != first_pen.get("amount_max") \
            else first_pen.get("amount_min")
        pen_text = ('<span class="inc-card-pen">%s %s <span class="inc-card-pen-stage">%s</span></span>'
                    % (e(first_pen.get("kind")), e(fmt_money(amount, first_pen.get("currency"))),
                       e(first_pen.get("stage"))))
    else:
        pen_text = '<span class="inc-card-pen is-none">처분 금액 미확인</span>'
    return (
        '<button type="button" class="inc-card" data-incident="{id}" data-year="{year}" '
        'data-year-event="{event_year}" data-date-occ="{date_raw}" data-date-event="{event_raw}" '
        'data-region="{region_key}" data-vector="{vector}" data-incident-status="{istatus}" '
        'data-regulatory-status="{rstatus}" data-category="{category}" data-evidence="{evidence}" data-search="{search}" '
        'aria-haspopup="dialog" aria-label="{org} 상세 열기">'
        '<span class="inc-card-top"><span class="inc-card-org">{org}</span>'
        '<span class="inc-card-region">{region}</span></span>'
        '<span class="inc-card-title">{headline}</span>'
        '<span class="inc-card-meta"><span class="inc-card-date">'
        '<span class="inc-card-date-occ">{date}</span>'
        '<span class="inc-card-date-event" hidden>{event_label}</span></span>'
        '{ibadge}{rbadge}{evbadge}</span>'
        '{pen}'
        '<span class="inc-card-more">상세·근거 보기</span>'
        '</button>'
    ).format(
        id=e(inc["incident_id"]), year=e(year), event_year=e(event_year), region_key=e(inc["region"]),
        vector=e(inc["vector_type"]),
        date_raw=e(inc.get("occurred_date") or ""), event_raw=e(event_date_of(inc)[0] or ""),
        istatus=e(inc["incident_status"]), rstatus=e(inc["regulatory_status"]),
        category=e(category_key(inc)),
        evidence=e(evidence_level(inc)),
        search=e(search_text(inc, meta)),
        org=e(inc["org"]), region=e(region), headline=e(inc["headline"]),
        date=e(fmt_date(inc.get("occurred_date"), inc.get("occurred_precision", "unknown"))),
        event_label=e(event_date_label(inc)),
        ibadge=badge(inc["incident_status"], "st " + INCIDENT_CLASS.get(inc["incident_status"], "is-unknown")),
        rbadge=badge(inc["regulatory_status"], "rg " + REGULATORY_CLASS.get(inc["regulatory_status"], "is-unknown")),
        evbadge=evidence_badge(inc),
        pen=pen_text,
    )


def render_timeline(incidents, meta=None):
    by_year = {}
    for inc in incidents:
        year = (inc.get("occurred_date") or "0000")[:4]
        by_year.setdefault(year, []).append(inc)
    out = []
    years = sorted(by_year, key=lambda y: (y != "0000", y), reverse=True)
    for idx, year in enumerate(years):
        items = sorted(by_year[year], key=lambda i: (i.get("occurred_date") or ""), reverse=True)
        label = "%s년" % year if year != "0000" else "연도 미확인"
        # 최근 연도만 처음부터 펼쳐 두고, 나머지는 접어 둔다.
        expanded = idx == 0
        out.append('<section class="inc-year" data-year="%s" data-basis="occurred">' % e(year))
        out.append('  <h2 class="inc-year-head">')
        out.append('    <button type="button" class="inc-year-toggle" data-year-toggle="%s" '
                   'aria-expanded="%s" aria-controls="incYearBody%s">' % (e(year), "true" if expanded else "false", e(year)))
        out.append('      <span class="inc-year-label">%s</span>' % e(label))
        out.append('      <span class="inc-year-count">%d건</span>' % len(items))
        out.append('      <span class="inc-year-hint">%s</span>' % ("접기" if expanded else "펼치기"))
        out.append('      <svg class="inc-year-chevron" viewBox="0 0 20 20" aria-hidden="true">'
                   '<path d="M5 7.5 10 12.5 15 7.5" fill="none" stroke="currentColor" stroke-width="1.8" '
                   'stroke-linecap="round" stroke-linejoin="round"></path></svg>')
        out.append('    </button>')
        out.append('  </h2>')
        out.append('  <div class="inc-items" id="incYearBody%s"%s>' % (e(year), "" if expanded else " hidden"))
        for inc in items:
            out.append(render_card(inc, meta))
        out.append('  </div>')
        out.append('</section>')
    return "\n".join(out)


def render_search():
    return ('<div class="inc-filter-row inc-search-row">'
            '<label class="inc-filter-label" for="incSearch">검색</label>'
            '<div class="inc-search-field">'
            '<svg class="inc-search-icon" viewBox="0 0 20 20" aria-hidden="true">'
            '<circle cx="8.5" cy="8.5" r="5.5" fill="none" stroke="currentColor" stroke-width="1.8"></circle>'
            '<path d="M13 13l4 4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"></path>'
            '</svg>'
            '<input type="search" id="incSearch" class="inc-search-input" autocomplete="off" '
            'placeholder="회사명·영문명·사건번호·유형 검색" aria-describedby="incSearchHint">'
            '<button type="button" class="inc-search-clear" id="incSearchClear" hidden>지우기</button>'
            '</div>'
            '<span class="inc-search-hint" id="incSearchHint">예: 쿠팡, Coupang, GS25, 과징금</span>'
            '</div>')


def render_flow_svg(inc):
    stages = sorted(inc.get("stages") or [], key=lambda s: (s.get("date") or ""))
    n = len(stages)
    width = 620
    row_h = 66
    gap = 16
    height = max(1, n) * row_h + max(0, n - 1) * gap + 8
    out = ['<svg class="inc-flow" viewBox="0 0 %d %d" role="img" aria-label="%s 사고 흐름 %d단계">'
           % (width, height, e(inc["org"]), n)]
    for i, st in enumerate(stages):
        y = 4 + i * (row_h + gap)
        out.append('  <g class="inc-flow-step">')
        out.append('    <rect class="inc-flow-box" x="1" y="%d" width="%d" height="%d" rx="12"></rect>'
                   % (y, width - 2, row_h))
        out.append('    <text class="inc-flow-no" x="22" y="%d">%02d</text>' % (y + 26, i + 1))
        out.append('    <text class="inc-flow-date" x="22" y="%d">%s</text>' % (y + 48, e(st.get("date_label") or "미확인")))
        out.append('    <text class="inc-flow-label" x="132" y="%d">%s</text>' % (y + 38, e(st["label"])))
        out.append('  </g>')
        if i < n - 1:
            out.append('  <line class="inc-flow-link" x1="60" y1="%d" x2="60" y2="%d"></line>'
                       % (y + row_h + 2, y + row_h + gap - 2))
            out.append('  <path class="inc-flow-arrow" d="M56 %d L60 %d L64 %d Z"></path>'
                       % (y + row_h + gap - 6, y + row_h + gap - 1, y + row_h + gap - 6))
    out.append('</svg>')
    return "".join(out), stages


def render_detail(inc):
    stages_svg, stages = render_flow_svg(inc)
    confirmed = not is_unconfirmed_report(inc)
    facts = [
        ("사건번호", e(inc.get("case_number") or "미확인")),
        ("발생", e(fmt_date(inc.get("occurred_date"), inc.get("occurred_precision", "unknown")))),
        ("발견", e(fmt_date(inc.get("discovered_date"), inc.get("discovered_precision", "unknown")))),
        ("공개", e(fmt_date(inc.get("disclosed_date"), inc.get("disclosed_precision", "unknown")))),
        ("처분 결정", e(fmt_date(inc.get("decision_date"), inc.get("decision_precision", "unknown")))),
        ("지역·업종", e("%s · %s" % (REGION_LABEL.get(inc["region"], inc["region"]), inc["industry"]))),
    ]
    out = ['<article class="inc-detail" id="incident-%s" data-incident="%s" hidden>' % (e(inc["incident_id"]), e(inc["incident_id"]))]
    out.append('<header class="inc-detail-head">')
    out.append('<p class="inc-detail-org">%s</p>' % e(inc["org"]))
    out.append('<h2 class="inc-detail-title">%s</h2>' % e(inc["headline"]))
    badges = [badge(inc["incident_status"], "st " + INCIDENT_CLASS.get(inc["incident_status"], "is-unknown")),
              badge(inc["regulatory_status"], "rg " + REGULATORY_CLASS.get(inc["regulatory_status"], "is-unknown"))]
    if category_key(inc) == "regulatory":
        badges.append(badge("규제·위반 사례 · 침해사고 아님", "cat " + CATEGORY_CLASS["regulatory"]))
    if is_unconfirmed_report(inc):
        badges.append(evidence_badge(inc))
    out.append('<p class="inc-detail-badges">%s</p>' % " ".join(badges))
    out.append('</header>')
    out.append('<p class="inc-detail-summary">%s</p>' % e(inc["summary"]))
    if is_unconfirmed_report(inc):
        out.append('<p class="inc-note inc-evidence-note">%s</p>'
                   % e(inc.get("evidence_note") or "기관·기업의 공식 확인 전인 언론 보도 단계입니다."))
    if inc.get("source_note"):
        out.append('<p class="inc-note">%s</p>' % e(inc["source_note"]))
    out.append('<dl class="inc-facts">')
    for label, value in facts:
        out.append('<div><dt>%s</dt><dd>%s</dd></div>' % (e(label), value))
    out.append('</dl>')
    if inc.get("case_number_note"):
        out.append('<p class="inc-note">%s</p>' % e(inc["case_number_note"]))

    out.append('<h3 class="inc-h3">사고 흐름</h3>')
    out.append('<p class="inc-sub">%s</p>' % ("공식 문서에서 확인된 단계만 이어 붙였습니다. 비어 있는 단계는 날짜가 확인되지 않아 표시하지 않습니다."
                                             if confirmed else
                                             "공식 확인 전 보도에서 전해진 단계만 이어 붙였습니다. 공격 주체·피해 범위처럼 확인되지 않은 항목은 비워 뒀습니다."))
    out.append(stages_svg)
    out.append('<ol class="inc-stage-list">')
    for st in stages:
        out.append('<li><span class="inc-stage-date">%s</span><span class="inc-stage-body">'
                   '<strong>%s</strong> — %s %s</span></li>'
                   % (e(st.get("date_label") or "미확인"), e(st["label"]), e(st["detail"]),
                      source_link("근거", st.get("source_url"), None, "is-inline")))
    out.append('</ol>')

    out.append('<h3 class="inc-h3">%s</h3>' % ("확인된 내용" if confirmed else "보도된 내용"))
    out.append('<div class="inc-blocks">')
    for label, key in (("사고 유형", "vector"), ("확인된 원인" if confirmed else "보도된 원인", "cause"),
                       ("영향", "impact"), ("복구·보안 대처", "remediation")):
        block = inc.get(key) or {}
        out.append('<section class="inc-block"><h4>%s</h4><p>%s</p>%s</section>'
                   % (e(label), e(block.get("label") or "미확인"),
                      source_link("근거 원문", block.get("source_url"), block.get("source_date"))))
    out.append('</div>')

    out.append('<h3 class="inc-h3">처분</h3>')
    if inc.get("penalties"):
        out.append('<div class="inc-table-wrap"><table class="inc-table inc-pen-table">'
                   '<thead><tr><th scope="col">종류</th><th scope="col">금액</th>'
                   '<th scope="col">단계</th><th scope="col">근거</th></tr></thead><tbody>')
        for pen in inc["penalties"]:
            amount = fmt_money(pen["amount_min"], pen["currency"])
            if pen.get("amount_max") and pen["amount_max"] != pen["amount_min"]:
                amount = "%s ~ %s" % (amount, fmt_money(pen["amount_max"], pen["currency"]))
            out.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s%s</td></tr>'
                       % (e(pen["kind"]), e(amount), e(pen["stage"]),
                          source_link("근거", pen.get("source_url"), pen.get("source_date")),
                          ('<br><span class="inc-note">%s</span>' % e(pen["note"])) if pen.get("note") else ""))
        out.append('</tbody></table></div>')
    else:
        out.append('<p class="inc-sub">공식 처분 금액이 확인되지 않았습니다(미확인).</p>')

    out.append('<h3 class="inc-h3">공식 근거</h3>')
    out.append('<ul class="inc-source-list">')
    for src in inc.get("sources") or []:
        out.append('<li>%s</li>' % source_link("%s — %s" % (src.get("kind", "공식"), src.get("label")),
                                               src.get("url"), src.get("date")))
    out.append('</ul>')
    out.append('<p class="inc-checked">상태 확인일 %s · 금액·날짜는 위 원문에서 확인된 값만 적었습니다.</p>'
               % e(inc.get("incident_status_checked_on") or "미확인"))
    out.append('</article>')
    return "\n".join(out)


def render_vector_chart(counts, vector_types, extra_rows=None):
    """유형별 막대. extra_rows 는 분모에서 뺀 별도 범주(확인 전 보도)로,
    점선·앰버 막대와 ‘분모 제외’ 값 표기로 확인된 막대와 구별한다."""
    rows = [(v["key"], v["label"], counts.get(v["key"], 0), False) for v in vector_types]
    for row in extra_rows or []:
        rows.append((row["key"], row["label"], row["count"], True))
    max_n = max([n for _k, _l, n, _x in rows] + [1])
    width, row_h, label_w = 560, 34, 140
    track_w = width - label_w - 100
    height = len(rows) * row_h + 12
    out = ['<svg class="inc-chart inc-vector-chart" viewBox="0 0 %d %d" role="img" '
           'aria-label="유형별 사고 건수(확인된 건 기준, 확인 전 보도는 별도)">' % (width, height)]
    for i, (key, label, n, excluded) in enumerate(rows):
        y = 6 + i * row_h
        bar_w = int(track_w * (n / max_n)) if n else 0
        out.append('<g class="inc-vrow%s">' % (" is-excluded" if excluded else ""))
        out.append('<text class="inc-vlabel%s" x="0" y="%d">%s</text>'
                   % (" is-excluded" if excluded else "", y + 19, e(label)))
        out.append('<rect class="inc-vtrack" x="%d" y="%d" width="%d" height="16" rx="6"></rect>'
                   % (label_w, y + 5, track_w))
        out.append('<rect class="inc-vfill%s" x="%d" y="%d" width="%d" height="16" rx="6" '
                   'data-vector="%s" data-label="%s" data-count="%d"%s></rect>'
                   % (" is-unconfirmed" if excluded else "", label_w, y + 5, bar_w, e(key), e(label), n,
                      ' data-excluded="true"' if excluded else ""))
        value = ("%d건 · 분모 제외" % n) if excluded else ("%d건" % n)
        out.append('<text class="inc-vvalue%s" x="%d" y="%d">%s</text>'
                   % (" is-unconfirmed" if excluded else "", width - 122 if excluded else width - 92,
                      y + 19, value))
        out.append('</g>')
    out.append('</svg>')
    return "".join(out)


def render_penalty_chart(groups):
    if not groups:
        return '<p class="inc-sub">집계할 처분 금액이 없습니다.</p>', []
    by_currency = {}
    for g in groups:
        by_currency.setdefault(g["currency"], []).append(g)
    width, row_h, head_h = 560, 36, 30
    out = []
    for currency in [c for c in CURRENCY_ORDER if c in by_currency]:
        rows = by_currency[currency]
        max_amount = max(g["sum_min"] for g in rows) or 1
        height = head_h + len(rows) * row_h + 10
        out.append('<figure class="inc-chart-fig">')
        out.append('<figcaption class="inc-chart-cap">%s(%s) 처분 규모 — 통화 안에서 최대값 기준 상대 길이</figcaption>'
                   % (e(currency), e(CURRENCY_UNIT.get(currency, ""))))
        out.append('<svg class="inc-chart inc-pen-chart" viewBox="0 0 %d %d" role="img" '
                   'aria-label="%s 처분 규모">' % (width, height, e(currency)))
        for i, g in enumerate(rows):
            y = head_h + i * row_h
            bar_w = max(3, int((width - 300) * (g["sum_min"] / max_amount)))
            label = "%s · %s" % (g["kind"], g["stage"])
            value = fmt_money(g["sum_min"], currency)
            out.append('<g class="inc-prow">')
            out.append('<text class="inc-plabel" x="0" y="%d">%s</text>' % (y + 22, e(label)))
            out.append('<rect class="inc-ptrack" x="140" y="%d" width="%d" height="18" rx="7"></rect>'
                       % (y + 8, width - 300))
            out.append('<rect class="inc-pfill inc-c-%s" x="140" y="%d" width="%d" height="18" rx="7" '
                       'data-currency="%s" data-kind="%s" data-stage="%s" data-amount="%d" data-count="%d"></rect>'
                       % (currency.lower(), y + 8, bar_w, e(currency), e(g["kind"]), e(g["stage"]),
                          g["sum_min"], g["count"]))
            out.append('<text class="inc-pvalue" x="%d" y="%d">%s (%d건)</text>'
                       % (width - 150, y + 22, e(value), g["count"]))
            out.append('</g>')
        out.append('</svg>')
        out.append('</figure>')
    return "".join(out), groups


def render_penalty_table(groups):
    if not groups:
        return ""
    out = ['<div class="inc-table-wrap"><table class="inc-table inc-pen-summary">',
           '<thead><tr><th scope="col">통화</th><th scope="col">종류</th><th scope="col">단계</th>'
           '<th scope="col">건수</th><th scope="col">합계(최소 기준)</th><th scope="col">범위</th></tr></thead><tbody>']
    for g in groups:
        rng = fmt_money(g["sum_max"], g["currency"]) if g["sum_max"] != g["sum_min"] else "—"
        out.append('<tr data-currency="%s" data-kind="%s" data-stage="%s" data-amount="%d" data-count="%d">'
                   '<td>%s</td><td>%s</td><td>%s</td><td class="inc-num">%d</td>'
                   '<td class="inc-num">%s</td><td class="inc-num">%s</td></tr>'
                   % (e(g["currency"]), e(g["kind"]), e(g["stage"]), g["sum_min"], g["count"],
                      e(g["currency"]), e(g["kind"]), e(g["stage"]), g["count"],
                      e(fmt_money(g["sum_min"], g["currency"])), e(rng)))
    out.append('</tbody></table></div>')
    out.append('<p class="inc-note">합계는 공개된 최소 금액을 더한 값입니다. 범위가 있는 합의금은 최대 금액을 함께 적었습니다.</p>')
    return "".join(out)


def render_feed(feed):
    if not feed:
        return ('<section class="inc-feed" aria-labelledby="incFeedTitle"><h2 id="incFeedTitle">최근 공시</h2>'
                '<p class="inc-sub">아직 수집본이 없습니다. incident_crawler.py 를 실행하면 공식 공시 목록이 채워집니다.</p></section>')
    meta = feed.get("meta") or {}
    items = feed.get("items") or []
    official = [i for i in items if i.get("kind") == "official"]
    news = [i for i in items if i.get("kind") != "official"]
    domestic_news = [i for i in news if i.get("country") == "KR"]
    overseas_news = [i for i in news if i.get("country") != "KR"]
    out = ['<section class="inc-feed" aria-labelledby="incFeedTitle">']
    out.append('<div class="inc-feed-head"><h2 id="incFeedTitle">최근 공시·보도</h2>'
               '<p class="inc-feed-meta">마지막 수집 성공 <strong>%s</strong> · 공식 %d건 · 국내 언론 %d건 · 해외 언론 %d건</p></div>'
               % (e(meta.get("last_success_at") or "미확인"), len(official),
                  len(domestic_news), len(overseas_news)))
    out.append('<p class="inc-sub">공식 기관 공시를 먼저 싣습니다. 언론 보도는 사건 발견과 원문 연결에만 쓰고 본문은 저장·게시하지 않습니다.</p>')
    out.append('<div class="inc-source-status" role="list" aria-label="수집 소스 상태">')
    for s in meta.get("sources") or []:
        status = s.get("status")
        cls = "is-ok" if status == "ok" else ("is-empty" if status == "empty" else "is-error")
        label = {"ok": "정상", "empty": "새 항목 없음", "error": "일시 실패"}.get(status, status)
        title = s.get("error") or ""
        out.append('<span class="inc-status-chip %s" role="listitem" title="%s">%s · %s</span>'
                   % (cls, e(title), e(s.get("label")), e(label)))
    out.append('</div>')

    def row(item):
        kind = "공식" if item.get("kind") == "official" else "언론"
        cls = "is-official" if item.get("kind") == "official" else "is-news"
        region = ""
        if item.get("kind") != "official":
            is_kr = item.get("country") == "KR"
            region = ('<span class="inc-feed-region %s">%s</span>'
                      % ("is-kr" if is_kr else "is-intl", "국내" if is_kr else "해외"))
        # 정형 요약은 제목·출처·날짜를 그대로 잇는 문장이라, 제목을 이미 보여 준 줄에서는 반복하지 않는다.
        summary = "" if item.get("summary_source") in ("extract", None) else (item.get("summary") or "")
        note = ""
        if item.get("kind") != "official":
            note = '<span class="inc-feed-note">원문 링크 · 본문 미저장%s</span>' % (
                "" if item.get("reuse_allowed") else " · 재사용 미허용")
        sum_html = '<p class="inc-feed-sum">%s</p>' % e(summary) if summary else ""
        upd = ('<span class="inc-feed-upd">갱신 %s</span>' % e(item.get("updated_at"))) \
            if item.get("updated_at") else ""
        return ('<li class="inc-feed-item %s"><div class="inc-feed-row">'
                '<span class="inc-feed-kind">%s</span>%s'
                '<span class="inc-feed-date">%s</span>'
                '<a class="inc-feed-link" href="%s" target="_blank" rel="noopener noreferrer">%s</a>%s'
                '</div>%s'
                '<p class="inc-feed-by">%s %s</p></li>'
                % (cls, e(kind), region, e(item.get("published_at") or "날짜 미확인"),
                   e(safe_url(item.get("url"))), e(plain_title(item.get("title")) or "(제목 없음)"), upd,
                   sum_html, e(item.get("source_label") or ""), note))

    out.append('<ul class="inc-feed-list">')
    for item in official[:16]:
        out.append(row(item))
    out.append('</ul>')
    if domestic_news:
        out.append('<h3 class="inc-h3">국내 언론 보도 — 원문 확인용</h3><ul class="inc-feed-list is-news-list">')
        for item in domestic_news[:8]:
            out.append(row(item))
        out.append('</ul>')
    if overseas_news:
        out.append('<h3 class="inc-h3">해외 언론 보도 — 원문 확인용</h3><ul class="inc-feed-list is-news-list">')
        for item in overseas_news[:10]:
            out.append(row(item))
        out.append('</ul>')
    ai = meta.get("ai") or {}
    out.append('<p class="inc-note">요약 다듬기: AI %d건 · 캐시 %d건 · 정형 요약 %d건%s</p>'
               % (ai.get("polished", 0), ai.get("cached", 0), ai.get("fallback", 0),
                  (" · 한도 도달로 중단(%s)" % e(ai.get("stopped"))) if ai.get("stopped") else ""))
    out.append('</section>')
    return "".join(out)


# ---------------------------------------------------------------------------
# CSS
# ---------------------------------------------------------------------------
CSS = """
    :root {
      --font-sans: "Pretendard Variable", Pretendard, -apple-system, BlinkMacSystemFont, system-ui, Roboto, sans-serif;
      --bg-page: #f8fafc;
      --bg-surface: #ffffff;
      --bg-subtle: #f1f5f9;
      --bg-muted: #e2e8f0;
      --border-subtle: #f1f5f9;
      --border-default: #e2e8f0;
      --border-strong: #cbd5e1;
      --text-primary: #0f172a;
      --text-secondary: #475569;
      --text-muted: #94a3b8;
      --accent-primary: #2563eb;
      --accent-hover: #1d4ed8;
      --accent-subtle: #eff6ff;
      --ok-bg: #ecfdf5; --ok-text: #047857; --ok-border: #a7f3d0;
      --no-bg: #fef2f2; --no-text: #b91c1c; --no-border: #fecaca;
      --warn-bg: #fffbeb; --warn-text: #b45309; --warn-border: #fde68a;
      --mut-bg: #f1f5f9; --mut-text: #64748b; --mut-border: #e2e8f0;
      --inc-c-krw: #2563eb;
      --inc-c-usd: #0284c7;
      --inc-c-eur: #7c3aed;
      --inc-c-gbp: #0d9488;
      --card-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.04), 0 1px 2px -1px rgba(0, 0, 0, 0.02);
    }

    [data-theme="dark"] {
      --bg-page: #09090b;
      --bg-surface: #18181b;
      --bg-subtle: #27272a;
      --bg-muted: #3f3f46;
      --border-subtle: #1f1f23;
      --border-default: #27272a;
      --border-strong: #3f3f46;
      --text-primary: #f4f4f5;
      --text-secondary: #a1a1aa;
      --text-muted: #71717a;
      --accent-primary: #3b82f6;
      --accent-hover: #60a5fa;
      --accent-subtle: rgba(59, 130, 246, 0.15);
      --ok-bg: rgba(16, 185, 129, 0.12); --ok-text: #6ee7b7; --ok-border: rgba(16, 185, 129, 0.32);
      --no-bg: rgba(239, 68, 68, 0.12); --no-text: #fca5a5; --no-border: rgba(239, 68, 68, 0.32);
      --warn-bg: rgba(245, 158, 11, 0.12); --warn-text: #fcd34d; --warn-border: rgba(245, 158, 11, 0.35);
      --mut-bg: #27272a; --mut-text: #a1a1aa; --mut-border: #3f3f46;
      --inc-c-krw: #60a5fa;
      --inc-c-usd: #38bdf8;
      --inc-c-eur: #a78bfa;
      --inc-c-gbp: #2dd4bf;
      --card-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.3);
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    html { scroll-behavior: smooth; }
    body {
      font-family: var(--font-sans);
      background: var(--bg-page);
      color: var(--text-primary);
      line-height: 1.5;
      letter-spacing: -0.02em;
      word-break: keep-all;
      -webkit-font-smoothing: antialiased;
    }
    .container { max-width: 1180px; margin: 0 auto; padding: 34px 20px 72px; }

    .inc-hero { margin-bottom: 22px; }
    .inc-eyebrow {
      display: inline-block; font-size: 11.5px; font-weight: 700; letter-spacing: 0.08em;
      color: var(--accent-primary); margin-bottom: 10px;
    }
    .inc-title { font-size: 30px; font-weight: 800; letter-spacing: -0.045em; margin-bottom: 10px; }
    .inc-lead { max-width: 760px; font-size: 15px; color: var(--text-secondary); }
    .inc-stats { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 16px; }
    .inc-stat {
      display: inline-flex; align-items: center; gap: 6px; padding: 7px 12px;
      border: 1px solid var(--border-default); border-radius: 999px;
      background: var(--bg-surface); font-size: 12.5px; color: var(--text-secondary);
    }
    .inc-stat strong { color: var(--text-primary); font-weight: 700; }
    .inc-stat-evidence { background: var(--warn-bg); border-color: var(--warn-border); color: var(--warn-text); }
    .inc-stat-evidence strong { color: var(--warn-text); }

    .inc-notice {
      display: flex; flex-wrap: wrap; align-items: center; gap: 8px 14px;
      margin: 18px 0 8px; padding: 12px 15px;
      border: 1px solid var(--border-default); border-radius: 14px; background: var(--bg-surface);
      font-size: 12.5px; color: var(--text-secondary);
    }
    .inc-notice strong { color: var(--text-primary); }
    .inc-notice .inc-dot { width: 7px; height: 7px; border-radius: 50%; background: #10b981; flex: 0 0 auto; }
    .inc-notice-warn { color: var(--warn-text); }

    .inc-filters {
      margin: 18px 0 6px; padding: 14px 0 4px;
      border-top: 1px solid var(--border-subtle); border-bottom: 1px solid var(--border-subtle);
    }
    .inc-filter-row { display: flex; align-items: flex-start; gap: 12px; padding: 6px 0; }
    .inc-filter-label {
      flex: 0 0 62px; padding-top: 7px; font-size: 11.5px; font-weight: 700;
      letter-spacing: 0.02em; color: var(--text-muted);
    }
    .inc-chips {
      display: flex; flex: 1 1 auto; flex-wrap: wrap; gap: 6px; min-width: 0;
    }
    .inc-chip {
      display: inline-flex; align-items: center; gap: 5px;
      padding: 6px 11px; border: 1px solid var(--border-default); border-radius: 999px;
      background: var(--bg-surface); color: var(--text-secondary);
      font-family: inherit; font-size: 12.5px; font-weight: 600; cursor: pointer;
      transition: transform 140ms ease, border-color 140ms ease, background-color 140ms ease, color 140ms ease;
    }
    .inc-chip:hover { border-color: var(--border-strong); color: var(--text-primary); }
    .inc-chip:active { transform: scale(0.97); }
    .inc-chip:focus-visible { outline: 2px solid var(--accent-primary); outline-offset: 2px; }
    .inc-chip.is-active {
      border-color: var(--accent-primary); background: var(--accent-subtle); color: var(--accent-primary);
    }
    .inc-chip-count { font-size: 10.5px; color: var(--text-muted); font-weight: 700; }
    .inc-chip.is-active .inc-chip-count { color: var(--accent-primary); }

    .inc-search-row { align-items: center; }
    .inc-search-field {
      position: relative; display: flex; align-items: center; gap: 6px;
      flex: 1 1 260px; max-width: 430px;
      border: 1px solid var(--border-default); border-radius: 999px;
      background: var(--bg-surface); padding: 0 12px;
      transition: border-color 140ms ease;
    }
    .inc-search-field:focus-within { border-color: var(--accent-primary); }
    .inc-search-icon { width: 15px; height: 15px; flex: 0 0 auto; color: var(--text-muted); }
    .inc-search-input {
      flex: 1 1 auto; min-width: 0; border: 0; background: none; padding: 8px 0;
      font-family: inherit; font-size: 13px; color: var(--text-primary); outline: none;
    }
    .inc-search-input::-webkit-search-cancel-button { display: none; }
    .inc-search-clear {
      border: 0; background: var(--bg-subtle); color: var(--text-secondary);
      font-family: inherit; font-size: 11px; font-weight: 700; padding: 3px 8px;
      border-radius: 999px; cursor: pointer;
    }
    .inc-search-clear:hover { color: var(--text-primary); }
    .inc-search-hint { font-size: 11px; color: var(--text-muted); }

    .inc-basis-row { flex-wrap: wrap; align-items: center; }
    .inc-basis {
      display: inline-flex; padding: 3px; gap: 3px; border: 1px solid var(--border-default);
      border-radius: 999px; background: var(--bg-subtle); flex: 0 1 auto;
    }
    .inc-basis-btn {
      border: 0; border-radius: 999px; padding: 5px 12px; background: none;
      color: var(--text-secondary); font-family: inherit; font-size: 12.5px; font-weight: 700;
      cursor: pointer; transition: background-color 140ms ease, color 140ms ease;
    }
    .inc-basis-btn:hover { color: var(--text-primary); }
    .inc-basis-btn:focus-visible { outline: 2px solid var(--accent-primary); outline-offset: 2px; }
    .inc-basis-btn.is-active { background: var(--bg-surface); color: var(--accent-primary); box-shadow: var(--card-shadow); }
    .inc-basis-hint { font-size: 11px; color: var(--text-muted); flex: 1 1 220px; min-width: 0; }
    .inc-basis-note { font-size: 11.5px; color: var(--text-muted); }
    .inc-card-date span[hidden] { display: none; }
    .inc-filter-toggle { display: none; }
    .inc-filter-body[hidden] { display: none; }
    .inc-stat-filter { border-color: var(--accent-primary); color: var(--accent-primary); }
    .inc-stat-filter strong { color: inherit; }

    .inc-result { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; margin: 14px 0 4px; }
    .inc-count { font-size: 12.5px; color: var(--text-secondary); }
    .inc-reset {
      border: 0; background: none; padding: 4px 2px; color: var(--accent-primary);
      font-family: inherit; font-size: 12.5px; font-weight: 600; cursor: pointer; text-decoration: underline;
      text-underline-offset: 3px;
    }
    .inc-empty {
      margin: 26px 0; padding: 26px; text-align: center; border: 1px dashed var(--border-strong);
      border-radius: 14px; color: var(--text-muted); font-size: 13.5px;
    }

    .inc-timeline { margin-top: 10px; }
    .inc-year { position: relative; padding: 20px 0 6px 22px; }
    .inc-year::before {
      content: ""; position: absolute; left: 5px; top: 34px; bottom: 6px; width: 2px;
      background: var(--border-default); border-radius: 2px;
    }
    .inc-year-head { position: relative; font-size: 16px; font-weight: 800; letter-spacing: -0.03em; margin-bottom: 12px; }
    .inc-year-head::before {
      content: ""; position: absolute; left: -21px; top: 9px; width: 10px; height: 10px;
      border-radius: 50%; background: var(--accent-primary); border: 2px solid var(--bg-page);
    }
    .inc-year-toggle {
      display: inline-flex; align-items: center; gap: 7px; padding: 2px 4px 2px 0;
      border: 0; background: none; color: inherit; font: inherit; cursor: pointer;
      border-radius: 8px;
    }
    .inc-year-toggle:hover .inc-year-label { color: var(--accent-primary); }
    .inc-year-toggle:focus-visible { outline: 2px solid var(--accent-primary); outline-offset: 3px; }
    .inc-year-label { transition: color 140ms ease; }
    .inc-year-count { font-size: 11.5px; font-weight: 600; color: var(--text-muted); }
    .inc-year-hint { font-size: 11px; font-weight: 600; color: var(--text-muted); }
    .inc-year-chevron {
      width: 17px; height: 17px; color: var(--text-muted);
      transition: transform 160ms ease;
    }
    .inc-year-toggle[aria-expanded="false"] .inc-year-chevron { transform: rotate(-90deg); }
    .inc-items { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
    .inc-items[hidden] { display: none; }

    .inc-card {
      display: flex; flex-direction: column; gap: 8px; width: 100%; text-align: left;
      padding: 16px 17px; border: 1px solid var(--border-default); border-radius: 16px;
      background: var(--bg-surface); color: inherit; font-family: inherit; cursor: pointer;
      box-shadow: var(--card-shadow);
      transition: transform 160ms ease, border-color 160ms ease, box-shadow 160ms ease;
    }
    .inc-card:hover { border-color: var(--border-strong); }
    .inc-card:active { transform: scale(0.99); }
    .inc-card:focus-visible { outline: 2px solid var(--accent-primary); outline-offset: 2px; }
    .inc-card[hidden], .inc-year[hidden], .inc-chips[hidden] { display: none; }
    .inc-card-top { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
    .inc-card-org { font-size: 12px; font-weight: 700; color: var(--text-secondary); }
    .inc-card-region {
      font-size: 10.5px; font-weight: 700; color: var(--text-muted);
      border: 1px solid var(--border-default); border-radius: 999px; padding: 2px 8px;
    }
    .inc-card-title { font-size: 15.5px; font-weight: 700; letter-spacing: -0.03em; line-height: 1.38; }
    .inc-card-meta { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }
    .inc-card-date { font-size: 11.5px; color: var(--text-muted); }
    .inc-card-pen { font-size: 12.5px; font-weight: 700; color: var(--text-primary); }
    .inc-card-pen.is-none { color: var(--text-muted); font-weight: 600; }
    .inc-card-pen-stage { font-size: 10.5px; font-weight: 700; color: var(--text-muted); }
    .inc-card-more { font-size: 11.5px; font-weight: 600; color: var(--accent-primary); }

    .inc-badge {
      display: inline-flex; align-items: center; padding: 2px 8px; border-radius: 999px;
      font-size: 10.5px; font-weight: 700; border: 1px solid transparent; white-space: nowrap;
    }
    .inc-badge.is-recovered { background: var(--ok-bg); color: var(--ok-text); border-color: var(--ok-border); }
    .inc-badge.is-ongoing { background: var(--warn-bg); color: var(--warn-text); border-color: var(--warn-border); }
    .inc-badge.is-unknown { background: var(--mut-bg); color: var(--mut-text); border-color: var(--mut-border); }
    .inc-badge.is-final { background: var(--ok-bg); color: var(--ok-text); border-color: var(--ok-border); }
    .inc-badge.is-decided { background: var(--accent-subtle); color: var(--accent-primary); border-color: var(--accent-primary); }
    .inc-badge.is-review { background: var(--warn-bg); color: var(--warn-text); border-color: var(--warn-border); }
    .inc-badge.is-appeal { background: var(--no-bg); color: var(--no-text); border-color: var(--no-border); }
    .inc-badge.is-cat-regulatory { background: var(--bg-subtle); color: var(--text-secondary); border-color: var(--border-default); }
    .inc-badge.is-ev-unconfirmed { background: var(--warn-bg); color: var(--warn-text); border-color: var(--warn-border); }
    .inc-stat-note { margin-top: 8px; font-size: 11.5px; color: var(--text-muted); line-height: 1.55; }
    .inc-evidence-note { color: var(--warn-text); }

    .inc-section-title { font-size: 18px; font-weight: 800; letter-spacing: -0.03em; margin: 40px 0 6px; }
    .inc-section-sub { font-size: 13px; color: var(--text-secondary); margin-bottom: 14px; }

    .inc-charts { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 18px; }
    .inc-chart-card {
      border: 1px solid var(--border-default); border-radius: 16px; background: var(--bg-surface);
      padding: 16px 17px; min-width: 0;
    }
    .inc-chart-card h3 { font-size: 14px; font-weight: 700; margin-bottom: 10px; }
    .inc-chart { display: block; width: 100%; height: auto; }
    .inc-chart-fig { margin-bottom: 12px; }
    .inc-chart-fig + .inc-chart-fig { border-top: 1px solid var(--border-subtle); padding-top: 12px; }
    .inc-chart-fig:last-child { margin-bottom: 0; }
    .inc-chart-cap { font-size: 11.5px; color: var(--text-muted); margin-bottom: 8px; }
    .inc-vlabel, .inc-plabel { fill: var(--text-secondary); font-size: 12px; font-family: var(--font-sans); }
    .inc-vvalue, .inc-pvalue { fill: var(--text-primary); font-size: 12px; font-weight: 700; font-family: var(--font-sans); }
    .inc-vtrack, .inc-ptrack { fill: var(--bg-subtle); }
    .inc-vfill { fill: var(--accent-primary); }
    /* 공식 확인 전 보도는 분모에서 빠진 별도 범주임을 점선·앰버로 구분한다. */
    .inc-vfill.is-unconfirmed { fill: var(--warn-bg); stroke: var(--warn-border); stroke-width: 1.5;
      stroke-dasharray: 4 3; }
    .inc-vvalue.is-unconfirmed, .inc-vlabel.is-excluded { fill: var(--warn-text); }
    .inc-table tr.is-unconfirmed td { color: var(--warn-text); background: var(--warn-bg); }
    .inc-chart-note { margin-top: 8px; font-size: 11.5px; color: var(--text-muted); }
    .inc-pfill.inc-c-krw { fill: var(--inc-c-krw); }
    .inc-pfill.inc-c-usd { fill: var(--inc-c-usd); }
    .inc-pfill.inc-c-eur { fill: var(--inc-c-eur); }
    .inc-pfill.inc-c-gbp { fill: var(--inc-c-gbp); }

    .inc-table-wrap { overflow-x: auto; border: 1px solid var(--border-default); border-radius: 14px; background: var(--bg-surface); }
    .inc-table { width: 100%; border-collapse: collapse; font-size: 12.5px; }
    .inc-table th, .inc-table td { padding: 10px 12px; text-align: left; border-bottom: 1px solid var(--border-subtle); vertical-align: top; }
    .inc-table th { font-size: 11.5px; font-weight: 700; color: var(--text-muted); background: var(--bg-subtle); white-space: nowrap; }
    .inc-table tr:last-child td { border-bottom: 0; }
    .inc-table .inc-num { font-variant-numeric: tabular-nums; white-space: nowrap; }
    .inc-note { margin-top: 8px; font-size: 11.5px; color: var(--text-muted); line-height: 1.55; }

    .inc-src {
      color: var(--accent-primary); text-decoration: none; font-size: 12px; font-weight: 600;
      text-underline-offset: 3px;
    }
    .inc-src:hover { text-decoration: underline; }
    .inc-src-date { color: var(--text-muted); font-weight: 500; }
    .inc-src.is-inline { white-space: nowrap; }

    .inc-feed { margin-top: 42px; }
    .inc-feed-head { display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 8px; }
    .inc-feed-head h2 { font-size: 18px; font-weight: 800; letter-spacing: -0.03em; }
    .inc-feed-meta { font-size: 12px; color: var(--text-muted); }
    .inc-feed-meta strong { color: var(--text-secondary); }
    .inc-source-status { display: flex; flex-wrap: wrap; gap: 6px; margin: 10px 0 14px; }
    .inc-status-chip {
      display: inline-flex; align-items: center; gap: 5px; padding: 4px 9px;
      border-radius: 999px; border: 1px solid var(--border-default); font-size: 10.5px; font-weight: 600;
      color: var(--text-secondary); background: var(--bg-surface);
    }
    .inc-status-chip::before { content: ""; width: 6px; height: 6px; border-radius: 50%; background: var(--text-muted); }
    .inc-status-chip.is-ok::before { background: #10b981; }
    .inc-status-chip.is-empty::before { background: var(--text-muted); }
    .inc-status-chip.is-error { color: var(--warn-text); border-color: var(--warn-border); }
    .inc-status-chip.is-error::before { background: #f59e0b; }

    .inc-feed-list { list-style: none; display: grid; gap: 8px; }
    .inc-feed-item {
      padding: 12px 14px; border: 1px solid var(--border-default); border-radius: 12px;
      background: var(--bg-surface);
    }
    .inc-feed-row { display: flex; flex-wrap: wrap; align-items: baseline; gap: 8px; }
    .inc-feed-kind {
      font-size: 10px; font-weight: 800; letter-spacing: 0.02em; padding: 2px 7px; border-radius: 6px;
      background: var(--bg-subtle); color: var(--text-secondary);
    }
    .inc-feed-item.is-official .inc-feed-kind { background: var(--accent-subtle); color: var(--accent-primary); }
    .inc-feed-region {
      font-size: 10px; font-weight: 800; padding: 2px 7px; border-radius: 6px;
      border: 1px solid var(--border-default); color: var(--text-secondary);
    }
    .inc-feed-region.is-kr { border-color: #bfdbfe; color: #1d4ed8; background: #eff6ff; }
    .inc-feed-region.is-intl { color: var(--text-muted); }
    .inc-feed-date { font-size: 11px; color: var(--text-muted); font-variant-numeric: tabular-nums; }
    .inc-feed-link { font-size: 13.5px; font-weight: 600; color: var(--text-primary); text-decoration: none; }
    .inc-feed-link:hover { text-decoration: underline; text-underline-offset: 3px; }
    .inc-feed-sum { margin-top: 4px; font-size: 12px; color: var(--text-secondary); }
    .inc-feed-by { margin-top: 3px; font-size: 10.5px; color: var(--text-muted); }
    .inc-feed-upd {
      font-size: 10px; font-weight: 700; color: var(--warn-text);
      border: 1px solid var(--warn-border); border-radius: 6px; padding: 1px 6px; margin-left: 2px;
    }
    .inc-feed-note { margin-left: 4px; }
    .inc-feed-list.is-news-list { opacity: 0.96; }

    /* ----- 상세 패널(모달) ----- */
    .inc-panel {
      position: fixed; inset: 0; z-index: 95; display: flex; align-items: flex-end; justify-content: center;
      background: rgba(15, 23, 42, 0.56); padding: 0;
    }
    html.inc-panel-open body { overflow: hidden; }
    .inc-panel[hidden], .inc-detail[hidden] { display: none; }
    .inc-panel-card {
      width: min(820px, 100%); max-height: 90vh; overflow-y: auto; -webkit-overflow-scrolling: touch;
      background: var(--bg-surface); border: 1px solid var(--border-default);
      border-top-left-radius: 20px; border-top-right-radius: 20px;
      padding: 8px 22px 30px; box-shadow: 0 -18px 44px -24px rgba(15, 23, 42, 0.45);
    }
    .inc-panel-bar {
      position: sticky; top: 0; display: flex; align-items: center; justify-content: space-between;
      gap: 10px; padding: 8px 0 10px; background: var(--bg-surface); z-index: 2;
    }
    .inc-panel-label { font-size: 11.5px; font-weight: 700; letter-spacing: 0.04em; color: var(--text-muted); }
    .inc-panel-close {
      display: inline-flex; align-items: center; justify-content: center; width: 34px; height: 34px;
      border: 1px solid var(--border-default); border-radius: 10px; background: var(--bg-page);
      color: var(--text-secondary); cursor: pointer;
    }
    .inc-panel-close:hover { background: var(--bg-subtle); color: var(--text-primary); }
    .inc-panel-close svg { width: 16px; height: 16px; }

    .inc-detail { display: block; }
    .inc-detail[hidden] { display: none; }
    .inc-detail-org { font-size: 12px; font-weight: 700; color: var(--text-secondary); }
    .inc-detail-title { font-size: 21px; font-weight: 800; letter-spacing: -0.035em; line-height: 1.35; margin: 4px 0 8px; }
    .inc-detail-badges { display: flex; gap: 6px; flex-wrap: wrap; }
    .inc-detail-summary { margin-top: 12px; font-size: 13.5px; color: var(--text-secondary); }
    .inc-facts {
      display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px;
      margin: 14px 0 6px; padding: 12px; border: 1px solid var(--border-default);
      border-radius: 12px; background: var(--bg-subtle);
    }
    .inc-facts dt { font-size: 10.5px; font-weight: 700; color: var(--text-muted); margin-bottom: 2px; }
    .inc-facts dd { font-size: 12.5px; font-weight: 600; color: var(--text-primary); }
    .inc-h3 { font-size: 13.5px; font-weight: 800; letter-spacing: -0.02em; margin: 22px 0 6px; }
    .inc-sub { font-size: 11.5px; color: var(--text-muted); margin-bottom: 8px; }

    .inc-flow { display: block; width: 100%; height: auto; margin: 4px 0 6px; }
    .inc-flow-box { fill: var(--bg-page); stroke: var(--border-default); }
    .inc-flow-no { fill: var(--text-muted); font-size: 11px; font-weight: 700; font-family: var(--font-sans); }
    .inc-flow-date { fill: var(--text-secondary); font-size: 11px; font-weight: 600; font-family: var(--font-sans); }
    .inc-flow-label { fill: var(--text-primary); font-size: 13px; font-weight: 700; font-family: var(--font-sans); }
    .inc-flow-link { stroke: var(--border-strong); stroke-width: 1.6; }
    .inc-flow-arrow { fill: var(--border-strong); }
    .inc-stage-list { list-style: none; display: grid; gap: 7px; margin-top: 6px; }
    .inc-stage-list li { display: flex; gap: 10px; align-items: flex-start; font-size: 12px; color: var(--text-secondary); }
    .inc-stage-date { flex: 0 0 88px; font-weight: 700; color: var(--text-primary); font-variant-numeric: tabular-nums; }
    .inc-stage-body strong { color: var(--text-primary); }

    .inc-blocks { display: grid; gap: 8px; }
    .inc-block { padding: 11px 13px; border: 1px solid var(--border-default); border-radius: 12px; background: var(--bg-surface); }
    .inc-block h4 { font-size: 11px; font-weight: 700; color: var(--text-muted); margin-bottom: 4px; }
    .inc-block p { font-size: 12.5px; color: var(--text-primary); margin-bottom: 5px; }
    .inc-source-list { list-style: none; display: grid; gap: 6px; font-size: 12.5px; }
    .inc-checked { margin-top: 14px; font-size: 11px; color: var(--text-muted); }

    .inc-footer {
      margin-top: 44px; padding-top: 16px; border-top: 1px solid var(--border-subtle);
      font-size: 11.5px; color: var(--text-muted); line-height: 1.7;
    }
    .inc-footer a { color: var(--text-secondary); }

    @media (max-width: 960px) {
      .inc-items { grid-template-columns: 1fr; }
      .inc-charts { grid-template-columns: 1fr; }
      .inc-facts { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }

    @media (max-width: 768px) {
      .container { padding: 22px 14px 48px; }
      .inc-title { font-size: 23px; }
      .inc-lead { font-size: 13.5px; }
      .inc-stat { padding: 6px 10px; font-size: 11.5px; }
      .inc-notice { font-size: 11.5px; padding: 10px 12px; }
      .inc-filter-row { flex-direction: column; gap: 5px; align-items: stretch; }
      .inc-filter-label { flex: none; padding-top: 0; }
      .inc-search-field { flex: none; width: 100%; max-width: none; }
      .inc-search-hint { display: block; }
      .inc-filter-toggle {
        display: inline-flex; align-items: center; gap: 6px; align-self: flex-start;
        margin: 6px 0 2px; padding: 7px 13px;
        border: 1px solid var(--border-default); border-radius: 999px;
        background: var(--bg-surface); color: var(--text-secondary);
        font-family: inherit; font-size: 12.5px; font-weight: 700; cursor: pointer;
      }
      .inc-filter-toggle:focus-visible { outline: 2px solid var(--accent-primary); outline-offset: 2px; }
      .inc-filter-toggle-hint { font-size: 11px; font-weight: 600; color: var(--text-muted); }
      .inc-filter-toggle-chevron { width: 15px; height: 15px; transition: transform 160ms ease; }
      .inc-filter-toggle[aria-expanded="true"] .inc-filter-toggle-chevron { transform: rotate(180deg); }
      .inc-chips { flex-wrap: nowrap; overflow-x: auto; max-width: 100%; padding-bottom: 4px; -webkit-overflow-scrolling: touch; }
      .inc-chip { flex: 0 0 auto; }
      .inc-year { padding-left: 18px; }
      .inc-year::before { left: 3px; }
      .inc-year-head::before { left: -18px; }
      .inc-card { padding: 14px 14px; border-radius: 14px; }
      .inc-card-title { font-size: 14.5px; }
      .inc-panel-card { padding: 6px 14px 26px; border-radius: 18px 18px 0 0; max-height: 92vh; }
      .inc-detail-title { font-size: 18px; }
      .inc-facts { grid-template-columns: repeat(2, minmax(0, 1fr)); padding: 10px; }
      .inc-stage-list li { flex-direction: column; gap: 2px; }
      .inc-stage-date { flex: none; }
      .inc-table { font-size: 12px; }
    }

    @media (max-width: 380px) {
      .inc-title { font-size: 21px; }
      .inc-card-org { font-size: 11.5px; }
      .inc-facts { grid-template-columns: 1fr; }
    }

    @media (prefers-reduced-motion: reduce) {
      html { scroll-behavior: auto; }
      .inc-chip, .inc-card, .inc-panel-card { transition: none; }
    }
"""


JS = """
(function () {
  'use strict';

  /* ---------- 테마(다른 페이지와 같은 secjobs-theme 키) ---------- */
  (function initTheme() {
    var toggle = document.getElementById('themeToggle');
    var moon = document.getElementById('moonIcon');
    var sun = document.getElementById('sunIcon');
    function setTheme(dark) {
      if (dark) {
        document.documentElement.setAttribute('data-theme', 'dark');
        if (moon) moon.style.display = 'none';
        if (sun) sun.style.display = 'block';
      } else {
        document.documentElement.removeAttribute('data-theme');
        if (moon) moon.style.display = 'block';
        if (sun) sun.style.display = 'none';
      }
    }
    var saved = null;
    try { saved = localStorage.getItem('secjobs-theme'); } catch (e) {}
    setTheme(saved === 'dark' || (!saved && window.matchMedia('(prefers-color-scheme: dark)').matches));
    if (toggle) {
      toggle.addEventListener('click', function () {
        var dark = document.documentElement.getAttribute('data-theme') === 'dark';
        setTheme(!dark);
        try { localStorage.setItem('secjobs-theme', dark ? 'light' : 'dark'); } catch (e) {}
      });
    }
  })();

  var cards = Array.prototype.slice.call(document.querySelectorAll('.inc-card'));
  var years = Array.prototype.slice.call(document.querySelectorAll('.inc-year'));
  var chips = Array.prototype.slice.call(document.querySelectorAll('.inc-chip'));
  var timelineEl = document.querySelector('.inc-timeline');
  var basisBtns = Array.prototype.slice.call(document.querySelectorAll('.inc-basis-btn'));
  var basisNote = document.getElementById('incBasisNote');
  var yearChipsWrap = document.querySelector('.inc-chips[aria-labelledby="incYearLabel"]');
  var embedded = {};
  try { embedded = JSON.parse(document.getElementById('incData').textContent) || {}; } catch (err) { embedded = {}; }
  var yearCounts = embedded.year_counts || { occurred: {}, event: {} };
  var countEl = document.getElementById('incCount');
  var filterCountEl = document.getElementById('incFilterCount');
  var chartFilterEl = document.getElementById('incChartFilter');
  var emptyEl = document.getElementById('incEmpty');
  var resetBtn = document.getElementById('incReset');
  var searchEl = document.getElementById('incSearch');
  var searchClear = document.getElementById('incSearchClear');
  var panel = document.getElementById('incPanel');
  var panelBody = panel ? panel.querySelector('.inc-panel-body') : null;
  var closeBtn = document.getElementById('incPanelClose');
  var lastOpener = null;
  var total = cards.length;
  var state = { category: 'all', year: 'all', region: 'all', vector: 'all', incident: 'all', regulatory: 'all' };
  var query = '';
  var basis = 'occurred';
  var expanded = { occurred: {}, event: {} };

  function basisKey() { return basis === 'event' ? 'event' : 'occurred'; }
  function expandedFor() { return expanded[basisKey()]; }
  function cardYearValue(card) {
    return card.getAttribute(basisKey() === 'event' ? 'data-year-event' : 'data-year') || '0000';
  }
  function cardDateValue(card) {
    return card.getAttribute(basisKey() === 'event' ? 'data-date-event' : 'data-date-occ') || '';
  }

  /* 최근 연도만 기본으로 펼치고 나머지는 접어 둔다. */
  function defaultExpandedFor(sections) {
    var next = {};
    sections.forEach(function (section, idx) {
      next[section.getAttribute('data-year')] = idx === 0;
    });
    return next;
  }

  function matches(card) {
    var ok = (state.category === 'all' || card.getAttribute('data-category') === state.category)
      && (state.year === 'all' || cardYearValue(card) === state.year)
      && (state.region === 'all' || card.getAttribute('data-region') === state.region)
      && (state.vector === 'all' || card.getAttribute('data-vector') === state.vector)
      && (state.incident === 'all' || card.getAttribute('data-incident-status') === state.incident)
      && (state.regulatory === 'all' || card.getAttribute('data-regulatory-status') === state.regulatory);
    if (!ok || !query) return ok;
    var hay = (card.getAttribute('data-search') || '') + ' ' + (card.textContent || '').toLowerCase();
    return query.split(/\\s+/).every(function (token) { return hay.indexOf(token) !== -1; });
  }

  function isFiltered() {
    return query !== '' || Object.keys(state).some(function (k) { return state[k] !== 'all'; });
  }

  function setYearOpen(section, open) {
    var body = section.querySelector('.inc-items');
    var toggle = section.querySelector('[data-year-toggle]');
    if (body) body.hidden = !open;
    if (toggle) {
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      var hint = toggle.querySelector('.inc-year-hint');
      if (hint) hint.textContent = open ? '접기' : '펼치기';
    }
  }

  function apply() {
    var visible = 0;
    var perYear = {};
    cards.forEach(function (card) {
      var ok = matches(card);
      card.hidden = !ok;
      if (ok) {
        visible += 1;
        var key = cardYearValue(card);
        perYear[key] = (perYear[key] || 0) + 1;
      }
    });
    var filtered = isFiltered();
    years.forEach(function (section) {
      var year = section.getAttribute('data-year');
      var has = !!perYear[year];
      section.hidden = !has;
      if (filtered) {
        // 검색·필터가 걸리면 일치하는 연도는 자동으로 펼친다.
        setYearOpen(section, has);
      } else {
        setYearOpen(section, expandedFor()[year] !== false);
      }
    });
    if (countEl) countEl.textContent = filtered ? (visible + '건 / 전체 ' + total + '건') : (visible + '건');
    if (filterCountEl) filterCountEl.textContent = String(visible);
    if (chartFilterEl) {
      var chartBasis = embedded.chart_basis || total;
      var chartUnconfirmed = embedded.chart_unconfirmed || 0;
      var basisText = '확인된 ' + chartBasis + '건 기준'
        + (chartUnconfirmed ? ' · 확인 전 보도 ' + chartUnconfirmed + '건 별도' : '');
      chartFilterEl.textContent = filtered
        ? ('현재 필터 ' + visible + '건 / 전체 ' + total + '건 — 아래 차트·표는 ' + basisText)
        : basisText;
    }
    if (emptyEl) emptyEl.hidden = visible !== 0;
    document.documentElement.setAttribute('data-inc-filtered', filtered ? 'true' : 'false');
  }

  function refreshChips(group) {
    chips.filter(function (c) { return c.getAttribute('data-group') === group; }).forEach(function (c) {
      var on = c.getAttribute('data-value') === state[group];
      c.classList.toggle('is-active', on);
      c.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
  }

  chips.forEach(function (chip) {
    bindChip(chip);
  });

  function bindChip(chip) {
    chip.addEventListener('click', function () {
      var group = chip.getAttribute('data-group');
      state[group] = chip.getAttribute('data-value');
      refreshChips(group);
      apply();
    });
  }

  if (resetBtn) {
    resetBtn.addEventListener('click', function () {
      state = { category: 'all', year: 'all', region: 'all', vector: 'all', incident: 'all', regulatory: 'all' };
      query = '';
      if (searchEl) searchEl.value = '';
      if (searchClear) searchClear.hidden = true;
      Object.keys(state).forEach(refreshChips);
      expanded[basisKey()] = defaultExpandedFor(years);
      apply();
    });
  }

  if (searchEl) {
    searchEl.addEventListener('input', function () {
      query = (searchEl.value || '').trim().toLowerCase();
      if (searchClear) searchClear.hidden = query === '';
      apply();
    });
    searchEl.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && searchEl.value) {
        event.preventDefault();
        event.stopPropagation();
        searchEl.value = '';
        query = '';
        if (searchClear) searchClear.hidden = true;
        apply();
      }
    });
  }
  if (searchClear) {
    searchClear.addEventListener('click', function () {
      if (searchEl) searchEl.value = '';
      query = '';
      searchClear.hidden = true;
      if (searchEl) searchEl.focus();
      apply();
    });
  }

  if (timelineEl) {
    timelineEl.addEventListener('click', function (event) {
      var toggle = event.target && event.target.closest ? event.target.closest('[data-year-toggle]') : null;
      if (!toggle || !timelineEl.contains(toggle)) return;
      var section = toggle.closest('.inc-year');
      if (!section) return;
      var body = section.querySelector('.inc-items');
      var open = body ? body.hidden : true;
      expandedFor()[section.getAttribute('data-year')] = open;
      setYearOpen(section, open);
    });
  }

  var filterToggle = document.getElementById('incFilterToggle');
  var filterBody = document.getElementById('incFilterBody');
  var filtersMq = window.matchMedia('(max-width: 768px)');

  function setFilterOpen(open) {
    if (filterBody) filterBody.hidden = !open;
    if (filterToggle) {
      filterToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      var hint = filterToggle.querySelector('.inc-filter-toggle-hint');
      if (hint) hint.textContent = open ? '접기' : '더보기';
    }
  }

  /* 모바일에서는 칩 필터를 접어 사고 카드가 첫 화면에 보이게 한다. */
  setFilterOpen(!filtersMq.matches);
  if (filterToggle) {
    filterToggle.addEventListener('click', function () {
      setFilterOpen(filterBody ? filterBody.hidden : false);
    });
  }
  if (filtersMq.addEventListener) {
    filtersMq.addEventListener('change', function (event) { setFilterOpen(!event.matches); });
  }

  /* ---------- 연도 기준 전환(발생일 ↔ 처분·공개일) ---------- */
  function chipHTML(group, value, label, active, count) {
    return '<button type="button" class="inc-chip' + (active ? ' is-active' : '') + '" data-group="' + group +
      '" data-value="' + value + '" aria-pressed="' + (active ? 'true' : 'false') + '">' + label +
      (count === null || count === undefined ? '' : '<span class="inc-chip-count">' + count + '</span>') +
      '</button>';
  }

  function rebuildYearChips() {
    if (!yearChipsWrap) return;
    var counts = yearCounts[basisKey()] || {};
    var list = Object.keys(counts).filter(function (y) { return y !== '0000'; })
      .sort(function (a, b) { return Number(b) - Number(a); });
    if (counts['0000']) list.push('0000');
    var html = chipHTML('year', 'all', '전체', state.year === 'all', total);
    list.forEach(function (year) {
      html += chipHTML('year', year, year === '0000' ? '연도 미확인' : year, state.year === year, counts[year]);
    });
    yearChipsWrap.innerHTML = html;
    chips = Array.prototype.slice.call(document.querySelectorAll('.inc-chip'));
    chips.forEach(function (chip) { bindChip(chip); });
    refreshChips('year');
  }

  function buildTimeline() {
    if (!timelineEl) return;
    var groups = {};
    cards.forEach(function (card) {
      var key = cardYearValue(card);
      (groups[key] = groups[key] || []).push(card);
    });
    var list = Object.keys(groups).filter(function (y) { return y !== '0000'; })
      .sort(function (a, b) { return Number(b) - Number(a); });
    if (groups['0000']) list.push('0000');
    var frag = document.createDocumentFragment();
    list.forEach(function (year, idx) {
      var items = groups[year].slice().sort(function (a, b) {
        return cardDateValue(b).localeCompare(cardDateValue(a));
      });
      var section = document.createElement('section');
      section.className = 'inc-year';
      section.setAttribute('data-year', year);
      section.setAttribute('data-basis', basisKey());
      var open = idx === 0;
      var head = document.createElement('h2');
      head.className = 'inc-year-head';
      head.innerHTML = '<button type="button" class="inc-year-toggle" data-year-toggle="' + year +
        '" aria-expanded="' + (open ? 'true' : 'false') + '" aria-controls="incYearBody' + year + '">' +
        '<span class="inc-year-label">' + (year === '0000' ? '연도 미확인' : year + '년') + '</span>' +
        '<span class="inc-year-count">' + items.length + '건</span>' +
        '<span class="inc-year-hint">' + (open ? '접기' : '펼치기') + '</span>' +
        '<svg class="inc-year-chevron" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 7.5 10 12.5 15 7.5" ' +
        'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"></path></svg>' +
        '</button>';
      var body = document.createElement('div');
      body.className = 'inc-items';
      body.id = 'incYearBody' + year;
      body.hidden = !open;
      items.forEach(function (card) { body.appendChild(card); });
      section.appendChild(head);
      section.appendChild(body);
      frag.appendChild(section);
    });
    timelineEl.innerHTML = '';
    timelineEl.appendChild(frag);
    years = Array.prototype.slice.call(timelineEl.querySelectorAll('.inc-year'));
    var map = expandedFor();
    years.forEach(function (section, idx) {
      var key = section.getAttribute('data-year');
      if (map[key] === undefined) map[key] = idx === 0;
    });
  }

  function syncCardDates() {
    var eventBasis = basisKey() === 'event';
    cards.forEach(function (card) {
      var occ = card.querySelector('.inc-card-date-occ');
      var ev = card.querySelector('.inc-card-date-event');
      if (occ) occ.hidden = eventBasis;
      if (ev) ev.hidden = !eventBasis;
    });
  }

  function setBasis(next) {
    basis = next === 'event' ? 'event' : 'occurred';
    basisBtns.forEach(function (btn) {
      var on = btn.getAttribute('data-basis') === basis;
      btn.classList.toggle('is-active', on);
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    if (basisNote) {
      basisNote.textContent = basisKey() === 'event'
        ? '타임라인·연도 필터: 처분·공개일 기준' : '타임라인·연도 필터: 발생일 기준';
    }
    var counts = yearCounts[basisKey()] || {};
    if (state.year !== 'all' && !counts[state.year]) state.year = 'all';
    buildTimeline();
    rebuildYearChips();
    syncCardDates();
    apply();
  }

  basisBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      if (btn.getAttribute('data-basis') === basisKey()) return;
      setBasis(btn.getAttribute('data-basis'));
    });
  });

  /* ---------- 상세 패널 ---------- */
  var focusables = [];
  function refreshFocusables() {
    if (!panel) return;
    focusables = Array.prototype.slice.call(panel.querySelectorAll('a[href], button:not([disabled])'))
      .filter(function (el) { return el.offsetParent !== null; });
  }

  function openPanel(id, push) {
    if (!panel || !panelBody) return;
    var detail = document.getElementById('incident-' + id);
    if (!detail) return;
    // 접혀 있는 연도 안의 사고도 딥링크로 오면 그 연도를 펼쳐 둔다.
    var card = document.querySelector('.inc-card[data-incident="' + id + '"]');
    var section = card && card.closest ? card.closest('.inc-year') : null;
    if (section) {
      expandedFor()[section.getAttribute('data-year')] = true;
      setYearOpen(section, true);
    }
    Array.prototype.slice.call(panelBody.querySelectorAll('.inc-detail')).forEach(function (el) {
      el.hidden = el !== detail;
    });
    panel.hidden = false;
    document.documentElement.classList.add('inc-panel-open');
    refreshFocusables();
    // 상세로 포커스를 옮길 때 스크롤이 따라 움직이면 제목이 잘리므로, 스크롤 없이 초점만 준다.
    try { (closeBtn || detail).focus({ preventScroll: true }); }
    catch (err) { (closeBtn || detail).focus(); }
    var panelCard = panel.querySelector('.inc-panel-card');
    if (panelCard) panelCard.scrollTop = 0;
    if (push) {
      try { history.pushState({ incident: id }, '', '#incident-' + id); } catch (err) { /* 해시만 바꾼다 */ }
    }
  }

  function closePanel(restoreHash) {
    if (!panel || panel.hidden) return;
    panel.hidden = true;
    document.documentElement.classList.remove('inc-panel-open');
    if (restoreHash) {
      try { history.replaceState(null, '', location.pathname + location.search); } catch (err) {}
    }
    if (lastOpener && lastOpener.focus) lastOpener.focus();
  }

  cards.forEach(function (card) {
    card.addEventListener('click', function () {
      window.location.href = 'incidents/' + card.getAttribute('data-incident') + '.html';
    });
  });

  if (closeBtn) closeBtn.addEventListener('click', function () { closePanel(true); });
  if (panel) {
    panel.addEventListener('click', function (event) {
      if (event.target === panel) closePanel(true);
    });
  }

  document.addEventListener('keydown', function (event) {
    if (!panel || panel.hidden) return;
    if (event.key === 'Escape') {
      event.preventDefault();
      closePanel(true);
      return;
    }
    if (event.key === 'Tab' && focusables.length) {
      var first = focusables[0];
      var last = focusables[focusables.length - 1];
      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault(); last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault(); first.focus();
      }
    }
  });

  function openFromHash() {
    var hash = location.hash || '';
    if (hash.indexOf('#incident-') === 0) {
      openPanel(hash.slice('#incident-'.length), false);
    } else {
      closePanel(false);
    }
  }

  window.addEventListener('hashchange', openFromHash);
  window.addEventListener('popstate', openFromHash);
  expanded[basisKey()] = defaultExpandedFor(years);
  openFromHash();
  apply();

  // 해시로 바로 들어오면 브라우저의 조각 스크롤이 패널 카드를 밀어 제목을 가리므로 한 번 되돌린다.
  function resetPanelScroll() {
    var pc = panel ? panel.querySelector('.inc-panel-card') : null;
    if (!pc || !panel || panel.hidden) return;
    pc.scrollTop = 0;
  }
  if (panel && !panel.hidden) {
    resetPanelScroll();
    if (window.requestAnimationFrame) {
      window.requestAnimationFrame(function () {
        resetPanelScroll();
        window.setTimeout(resetPanelScroll, 60);
      });
    }
  }
})();
"""


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Infosec Archive · 보안사고 아카이브</title>
  <meta name="description" content="기관·기업 원문과 언론 보도로 확인한 국내외 개인정보·보안사고 __TOTAL__건을 검색·연도·지역·유형·상태로 살펴보고, 사고 흐름과 과징금·합의금 규모, 최근 공시·보도를 한 페이지에서 확인합니다.">
  <link rel="icon" type="image/png" href="logo.png">
  <link rel="apple-touch-icon" href="logo.png">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.css">
  <style>__CSS__</style>
  <script>
    (function () {
      try {
        var saved = localStorage.getItem('secjobs-theme');
        if (saved === 'dark' || (!saved && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
          document.documentElement.setAttribute('data-theme', 'dark');
        }
      } catch (e) {}
    })();
  </script>
</head>
<body>

  <header class="navbar">
    <div class="nav-container">
      <div class="nav-brand">
        <a href="index.html" style="display:flex;align-items:center;gap:8px;text-decoration:none;color:inherit;">
          <img src="logo.png" alt="Infosec Archive 로고" class="brand-logo-img">
          <span class="brand-name">Infosec Archive</span>
        </a>
      </div>
      <div class="nav-actions">
        <div class="update-meta">
          <span class="live-dot"></span>
          <span>__META__</span>
        </div>
        <button class="icon-btn" id="themeToggle" title="화면 테마 변경" aria-label="화면 테마 변경">
          <svg id="moonIcon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path>
          </svg>
          <svg id="sunIcon" style="display:none;" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <circle cx="12" cy="12" r="5"></circle>
            <line x1="12" y1="1" x2="12" y2="3"></line>
            <line x1="12" y1="21" x2="12" y2="23"></line>
            <line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line>
            <line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line>
            <line x1="1" y1="12" x2="3" y2="12"></line>
            <line x1="21" y1="12" x2="23" y2="12"></line>
            <line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line>
            <line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line>
          </svg>
        </button>
        <a href="https://github.com/bling9513-ship-it/project-1" target="_blank" rel="noopener noreferrer" class="icon-btn" title="GitHub 저장소 바로가기" aria-label="GitHub 저장소 바로가기">
          <svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
            <path fill-rule="evenodd" clip-rule="evenodd" d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.53 1.032 1.53 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0112 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0022 12.017C22 6.484 17.522 2 12 2z"></path>
          </svg>
        </a>
      </div>
    </div>
  </header>

  <main class="container">

    <section class="inc-hero" aria-labelledby="incTitle">
      <span class="inc-eyebrow">SECURITY INCIDENT ARCHIVE</span>
      <h1 class="inc-title" id="incTitle">보안사고 아카이브</h1>
      <p class="inc-lead">기관·기업 공지와 공시, 언론 보도로 확인한 국내외 침해사고와 규제·위반 사례를 한곳에 모았습니다. 기관·기업의 공식 확인 전인 보도 단계 사건은 카드와 상세에 따로 표시하고, 사고 흐름·처분 금액·근거 링크를 함께 봅니다. 2026년에 조사가 시작돼 아직 처분 전인 사건도 넣었고, 연도는 발생일과 처분·공개일 중 골라서 묶을 수 있습니다.</p>
      <div class="inc-stats">
        <span class="inc-stat">__CATEGORY_STATS__</span>
        __EVIDENCE_STAT__
        <span class="inc-stat">국내 <strong>__DOMESTIC__</strong> · 해외 <strong>__OVERSEAS__</strong></span>
        <span class="inc-stat">규제 확정 <strong>__FINAL__</strong>건</span>
        <span class="inc-stat">공식 근거 링크 <strong>__SOURCES__</strong>개</span>
        <span class="inc-stat inc-stat-filter">현재 필터 <strong id="incFilterCount">__TOTAL__</strong>건 · 전체 <strong>__TOTAL__</strong>건</span>
      </div>
      __STAT_NOTE__
    </section>

    <div class="inc-notice" role="status">
      <span class="inc-dot" aria-hidden="true"></span>
      <strong>일일 갱신 · 최신 원문 확인</strong>
      <span>마지막 수집 성공 <strong>__LAST_SUCCESS__</strong></span>
      <span>수록 검증일 __CHECKED_ON__</span>
      <span class="__FEED_CLASS__">__FEED_NOTE__</span>
    </div>

    <div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;border:1px solid #4da3ff;border-radius:14px;padding:14px 18px;margin:16px 0;">
      <span><strong>매주 월요일, 공식 출처로 검증한 보안사고 브리핑</strong><br>새로 확인된 사고와 실무 체크포인트를 5분 분량으로 무료로 보내드립니다.</span>
      <a href="https://page.stibee.com/subscriptions/536486" style="background:#4da3ff;color:#06121f;font-weight:800;padding:10px 18px;border-radius:10px;text-decoration:none;">무료 구독하기</a>
    </div>

    <section class="inc-filters" aria-label="사고 필터">
      __FILTERS__
      <button type="button" class="inc-filter-toggle" id="incFilterToggle" aria-expanded="true" aria-controls="incFilterBody">
        <span class="inc-filter-toggle-label">필터</span>
        <span class="inc-filter-toggle-hint">접기</span>
        <svg class="inc-filter-toggle-chevron" viewBox="0 0 20 20" aria-hidden="true">
          <path d="M5 7.5 10 12.5 15 7.5" fill="none" stroke="currentColor" stroke-width="1.8"
                stroke-linecap="round" stroke-linejoin="round"></path>
        </svg>
      </button>
      <div class="inc-filter-body" id="incFilterBody">
      __FILTER_ROWS__
      </div>
    </section>

    <div class="inc-result">
      <p class="inc-count" id="incCount" role="status" aria-live="polite">__TOTAL__건</p>
      <span class="inc-basis-note" id="incBasisNote">타임라인·연도 필터: 발생일 기준</span>
      <button type="button" class="inc-reset" id="incReset">필터 초기화</button>
    </div>

    <p class="inc-empty" id="incEmpty" hidden>조건에 맞는 사고가 없습니다. 다른 필터를 골라 보세요.</p>

    <div class="inc-timeline">
__TIMELINE__
    </div>

    <h2 class="inc-section-title">유형 분포와 처분 규모</h2>
    <p class="inc-section-sub">사고 유형 분포와, 공개된 처분 금액을 통화·종류·단계별로 나눈 합계입니다. 서로 다른 통화는 환산하지 않고 통화 안에서만 비교합니다. <span id="incChartFilter">__CHART_BASIS_LABEL__</span></p>
    <div class="inc-charts">
      <div class="inc-chart-card">
        <h3>사고 유형 분포</h3>
        <p class="inc-chart-cap" id="incVectorCap">__VECTOR_CAP__</p>
        __VECTOR_CHART__
        __VECTOR_TABLE__
      </div>
      <div class="inc-chart-card">
        <h3>처분 규모(통화·종류·단계)</h3>
        __PEN_CHART__
      </div>
    </div>
    <h3 class="inc-h3">처분 규모 수치 표</h3>
    __PEN_TABLE__

    __FEED__

    <footer class="inc-footer">
      <p>수록 __TOTAL__건(공식 확인 침해사고 __BREACH_CONFIRMED__건 · 언론 보도(공식 확인 전) __UNCONFIRMED_BREACH__건 · 규제·위반 사례 __REGULATORY__건)은 2026-11-29에 기관·기업 원문과 언론 보도를 직접 열람해 확인했습니다. 원문에서 확인되지 않은 날짜·금액은 비우고 '미확인'으로 적었습니다.</p>
      <p>최근 공시는 개인정보보호위원회, 미국 FTC, SEC EDGAR 8-K(Item 1.05), EDPB, 영국 ICO 공개 자료에서 매일 수집하고, 국내는 보안뉴스·데일리시큐, 해외는 The Hacker News·BleepingComputer·Dark Reading의 보도 중 실제 침해사고·유출 기사만 제목·링크로 싣습니다. 언론 보도는 사건 발견과 원문 연결에만 쓰고 본문을 저장하지 않습니다. 취약점·보안업데이트 경보는 사고가 아니므로 넣지 않습니다.</p>
      <p><a href="cve.html">CVE 리포트</a> · <a href="security-reference.html">점검 백과사전</a> · <a href="index.html">채용공고</a></p>
    </footer>

  </main>

  <div class="inc-panel" id="incPanel" hidden>
    <div class="inc-panel-card" role="dialog" aria-modal="true" aria-labelledby="incPanelLabel">
      <div class="inc-panel-bar">
        <span class="inc-panel-label" id="incPanelLabel">사고 상세</span>
        <button type="button" class="inc-panel-close" id="incPanelClose" aria-label="상세 닫기">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">
            <path d="M6 6l12 12M18 6L6 18"></path>
          </svg>
        </button>
      </div>
      <div class="inc-panel-body">
__DETAILS__
      </div>
    </div>
  </div>

  <noscript><p class="container inc-note">상세 패널과 필터는 브라우저 스크립트로 동작합니다. 스크립트를 켜면 카드별 사고 흐름과 근거를 볼 수 있습니다.</p></noscript>

  <script type="application/json" id="incData">__DATA__</script>
  <script>__JS__</script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# build
# ---------------------------------------------------------------------------
def build():
    data = load_data()
    incidents = data["incidents"]
    meta = data["meta"]
    feed = load_feed()

    kst = timezone(timedelta(hours=9))
    built_at = datetime.now(kst).strftime("%Y-%m-%d %H:%M KST")
    last_success = ((feed or {}).get("meta") or {}).get("last_success_at") or "미수집"
    feed_ok = bool((feed or {}).get("meta", {}).get("official_success"))
    feed_note = "공식 소스 수집 정상" if feed_ok else "공식 소스 일부 실패 — 직전 검증본 유지"

    sources_count = sum(len(i.get("sources") or []) for i in incidents)
    final_count = sum(1 for i in incidents if i["regulatory_status"] == "확정")
    domestic = sum(1 for i in incidents if i["region"] == "domestic")

    cats = categories_of(meta)
    ccounts = category_counts(incidents, cats)
    breach_count = ccounts.get("breach", 0)
    regulatory_count = ccounts.get("regulatory", 0)
    unconfirmed_breach = unconfirmed_breach_count(incidents)
    breach_confirmed = breach_count - unconfirmed_breach
    category_stats = category_stats_text(incidents)
    evidence_stat = evidence_stat_text(incidents)
    stat_note = ""
    if unconfirmed_breach:
        stat_note = ('<p class="inc-stat-note">침해사고 수는 기관·기업의 공식 원문이나 당사자 확인이 있는 건만 세고, '
                     '공식 확인 전인 언론 보도 %d건은 따로 표기했습니다. 분류 필터의 ‘침해사고’ 칩은 '
                     '보도 단계 %d건을 포함한 %d건입니다.</p>'
                     % (unconfirmed_breach, unconfirmed_breach, breach_count))
    groups = penalty_groups(incidents)
    pen_chart, _ = render_penalty_chart(groups)
    # 차트·표는 상단 요약과 같은 근거 기준(확인된 침해사고 + 규제·위반)으로 센다.
    # 공식 확인 전 언론 보도는 분모(130건)에서 빼고 별도 범주로 보여 준다.
    vcounts = vector_counts(incidents, meta["vector_types"], include_unconfirmed=False)
    chart_basis = len(incidents) - unconfirmed_breach
    chart_basis_label = "확인된 %d건 기준" % chart_basis
    if unconfirmed_breach:
        chart_basis_label += " · 확인 전 보도 %d건 별도" % unconfirmed_breach
    vector_chart = render_vector_chart(
        vcounts, meta["vector_types"],
        [{"key": "unconfirmed", "label": UNCONFIRMED_SERIES, "count": unconfirmed_breach}]
        if unconfirmed_breach else None)
    vector_cap = ("침해사고 %d건과 규제·위반 사례 %d건을 합친 확인된 %d건 기준입니다. 유형 분포의 '규제·이전 위반'(%d건)은 "
                  "유출·시스템 침해 없이 법령상 의무 위반으로 처분된 건이라 침해사고 건수와 따로 봅니다."
                  % (breach_confirmed, regulatory_count, chart_basis,
                     vcounts.get("regulatory", 0)))
    if unconfirmed_breach:
        vector_cap += (" 공식 확인 전인 언론 보도 %d건은 확인된 %d건에 넣지 않고 점선 막대와 "
                       "표 마지막 줄('분모 제외')로 따로 표시했습니다. 상단 분류 필터의 '침해사고' 칩(%d건)은 "
                       "이 보도 단계 %d건을 포함한 수입니다."
                       % (unconfirmed_breach, chart_basis, breach_count, unconfirmed_breach))
    vector_table = ('<div class="inc-table-wrap"><table class="inc-table"><thead><tr>'
                    '<th scope="col">유형</th><th scope="col">건수</th><th scope="col">비중</th></tr></thead><tbody>'
                    + "".join('<tr><td>%s</td><td class="inc-num">%d</td><td class="inc-num">%d%%</td></tr>'
                              % (e(v["label"]), vcounts[v["key"]],
                                 round(vcounts[v["key"]] * 100 / max(1, chart_basis)))
                              for v in meta["vector_types"]))
    if unconfirmed_breach:
        vector_table += ('<tr class="is-unconfirmed"><td>%s</td><td class="inc-num">%d</td>'
                         '<td class="inc-num">분모 제외</td></tr>'
                         % (e(UNCONFIRMED_SERIES), unconfirmed_breach))
    vector_table += ('</tbody></table></div>'
                     '<p class="inc-chart-note">건수·비중은 확인된 %d건(침해사고 %d건 + 규제·위반 %d건) 기준입니다.'
                     '%s</p>'
                     % (chart_basis, breach_confirmed, regulatory_count,
                        (" 공식 확인 전 언론 보도 %d건은 분모에서 빼고 앰버 점선 막대와 마지막 줄로 표시했습니다."
                         % unconfirmed_breach) if unconfirmed_breach else ""))

    embedded = {
        "total": len(incidents),
        "ids": [i["incident_id"] for i in incidents],
        "years": years_of(incidents),
        "year_counts": {"occurred": year_counts(incidents, "occurred"),
                        "event": year_counts(incidents, "event")},
        "year_basis_default": "occurred",
        "categories": ccounts,
        "chart_basis": chart_basis,
        "chart_unconfirmed": unconfirmed_breach,
        "penalty_groups": [{k: g[k] for k in ("currency", "kind", "stage", "count", "sum_min", "sum_max")}
                           for g in groups],
    }

    html = (HTML_TEMPLATE
            .replace("__CSS__", CSS)
            .replace("__JS__", JS)
            .replace("__META__", "일일 갱신 · 원문 확인")
            .replace("__TOTAL__", str(len(incidents)))
            .replace("__CATEGORY_STATS__", category_stats)
            .replace("__EVIDENCE_STAT__", evidence_stat)
            .replace("__STAT_NOTE__", stat_note)
            .replace("__BREACH_CONFIRMED__", str(breach_confirmed))
            .replace("__UNCONFIRMED_BREACH__", str(unconfirmed_breach))
            .replace("__BREACH__", str(breach_count))
            .replace("__REGULATORY__", str(regulatory_count))
            .replace("__DOMESTIC__", str(domestic))
            .replace("__OVERSEAS__", str(len(incidents) - domestic))
            .replace("__FINAL__", str(final_count))
            .replace("__SOURCES__", str(sources_count))
            .replace("__LAST_SUCCESS__", e(last_success))
            .replace("__CHECKED_ON__", e(meta.get("curated_checked_on") or "미확인"))
            .replace("__FEED_CLASS__", "inc-feed-state" if feed_ok else "inc-notice-warn")
            .replace("__FEED_NOTE__", e(feed_note))
            .replace("__FILTERS__", render_filters(data, incidents))
            .replace("__FILTER_ROWS__", render_filter_rows(data, incidents))
            .replace("__TIMELINE__", render_timeline(incidents, meta))
            .replace("__VECTOR_CHART__", vector_chart)
            .replace("__CHART_BASIS_LABEL__", e(chart_basis_label))
            .replace("__VECTOR_CAP__", e(vector_cap))
            .replace("__VECTOR_TABLE__", vector_table)
            .replace("__PEN_CHART__", pen_chart)
            .replace("__PEN_TABLE__", render_penalty_table(groups))
            .replace("__FEED__", render_feed(feed))
            .replace("__DETAILS__", "\n".join(render_detail(i) for i in incidents))
            .replace("__DATA__", safe_json_for_script(json.dumps(embedded, ensure_ascii=False))))

    html = ui_shell.apply(html, "incidents")
    html = harden_html(html)
    with open(PAGE_PATH, "w", encoding="utf-8") as f:
        f.write(html)

    return {
        "incidents": len(incidents),
        "breach": breach_count,
        "regulatory": regulatory_count,
        "domestic": domestic,
        "overseas": len(incidents) - domestic,
        "final": final_count,
        "sources": sources_count,
        "penalty_groups": len(groups),
        "feed_official": ((feed or {}).get("meta") or {}).get("official", 0),
        "feed_news": ((feed or {}).get("meta") or {}).get("news", 0),
        "last_success": last_success,
        "built_at": built_at,
    }


if __name__ == "__main__":
    result = build()
    print("[incidents] incidents.html 생성 완료")
    for key, value in result.items():
        print("  %s: %s" % (key, value))
