#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""incidents_data.json -> incidents/<id>.html 상세 페이지 + sitemap.xml 생성.

검색 유입용 정적 페이지. 공식 확인/언론 보도 구분과 날짜 정밀도를 그대로 표기한다.
실행: python3 build_incident_pages.py
"""
import html
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "incidents_data.json")
OUT_DIR = os.path.join(BASE_DIR, "incidents")
SITE = "https://bling9513-ship-it.github.io/project-1"
SUBSCRIBE_URL = "https://page.stibee.com/subscriptions/536486"

VECTOR_LABEL = {
    "ransomware": "랜섬웨어",
    "credential": "계정·토큰 탈취",
    "web": "웹·시스템 취약점",
    "db": "대규모 DB 침해",
    "system": "침해사고(원인 미확인)",
    "regulatory": "규제·이전 위반",
}
CURRENCY = {"KRW": "원", "USD": "달러", "EUR": "유로", "GBP": "파운드"}

CSS = """
:root{--bg:#0b1220;--card:#111a2e;--text:#e8edf7;--muted:#9fb0cc;--accent:#4da3ff;--amber:#ffb454;--line:#22304d}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font-family:-apple-system,'Segoe UI','Malgun Gothic',sans-serif;line-height:1.65}
.wrap{max-width:820px;margin:0 auto;padding:28px 20px 64px}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
.eyebrow{font-size:.78rem;letter-spacing:.14em;color:var(--muted)}
h1{font-size:1.7rem;line-height:1.35;margin:10px 0 6px}
.headline{color:var(--muted);font-size:1.02rem;margin:0 0 18px}
.badge{display:inline-block;padding:2px 10px;border-radius:999px;font-size:.8rem;font-weight:700;border:1px solid var(--line)}
.badge.official{color:#7ee2a8}.badge.press{color:var(--amber)}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px;margin:16px 0}
.card h2{font-size:1.05rem;margin:0 0 10px}
table{width:100%;border-collapse:collapse}td,th{padding:8px 6px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
th{color:var(--muted);font-weight:600;width:110px}
ul{margin:6px 0;padding-left:20px}li{margin:6px 0}
.cta{border-color:var(--accent)}
.btn{display:inline-block;background:var(--accent);color:#06121f;font-weight:800;padding:11px 20px;border-radius:10px;margin-top:8px}
.small{color:var(--muted);font-size:.88rem}
"""


def esc(value):
    return html.escape(str(value or ""), quote=True)


def date_label(inc, field):
    value = inc.get(field)
    if not value:
        return "미확인"
    precision = inc.get(field.replace("_date", "_precision")) or "day"
    text = str(value)
    if precision == "month":
        return text[:7] + " (월 단위 확인)"
    if precision == "year":
        return text[:4] + " (연 단위 확인)"
    return text[:10]


def is_official(inc):
    return any((s or {}).get("kind") == "공식" for s in inc.get("sources") or [])


def amount_text(penalty):
    currency = CURRENCY.get(penalty.get("currency"), penalty.get("currency") or "")
    low, high = penalty.get("amount_min"), penalty.get("amount_max")
    if low is None:
        return "금액 미공개"
    if high and high != low:
        return f"{low:,}~{high:,}{currency}"
    return f"{low:,}{currency}"


def related(inc, items):
    same = [x for x in items if x["incident_id"] != inc["incident_id"]
            and (x.get("industry") == inc.get("industry") and inc.get("industry")
                 or x.get("vector_type") == inc.get("vector_type"))]
    same.sort(key=lambda x: x.get("disclosed_date") or "", reverse=True)
    return same[:3]


def render(inc, items):
    org = inc.get("org") or inc["incident_id"]
    official = is_official(inc)
    category = "규제·위반 사례" if inc.get("incident_category") == "regulatory" else "보안사고"
    title = f"{org} {category} 타임라인 — 발생·발견·공개일 | Infosec Archive"
    summary = (inc.get("summary") or inc.get("headline") or "")[:150]
    url = f"{SITE}/incidents/{inc['incident_id']}.html"
    badge = ('<span class="badge official">공식 확인</span>' if official
             else '<span class="badge press">언론 보도 · 공식 확인 전</span>')

    rows = "".join(
        f"<tr><th>{label}</th><td>{esc(date_label(inc, field))}</td></tr>"
        for label, field in [("발생일", "occurred_date"), ("발견일", "discovered_date"),
                             ("공개일", "disclosed_date"), ("처분일", "decision_date")])

    facts = []
    for label, key in [("침해 경로", "vector"), ("원인", "cause"), ("영향", "impact"), ("조치", "remediation")]:
        value = inc.get(key)
        text = value.get("label") if isinstance(value, dict) else value
        if text:
            facts.append(f"<tr><th>{label}</th><td>{esc(text)}</td></tr>")
    facts.append(f"<tr><th>사고 유형</th><td>{esc(VECTOR_LABEL.get(inc.get('vector_type'), inc.get('vector_type') or '미확인'))}</td></tr>")
    facts.append(f"<tr><th>상태</th><td>사고 {esc(inc.get('incident_status') or '미확인')} · 규제 {esc(inc.get('regulatory_status') or '미확인')}</td></tr>")

    stages = "".join(
        f"<li><b>{esc(s.get('date_label') or s.get('date') or '날짜 미확인')}</b> — {esc(s.get('label'))}"
        + (f"<br><span class='small'>{esc(s.get('detail'))}</span>" if s.get("detail") else "") + "</li>"
        for s in inc.get("stages") or [])
    penalties = "".join(
        f"<li>{esc(p.get('kind') or '처분')} {esc(amount_text(p))} ({esc(p.get('stage') or '단계 미확인')})"
        + (f" — {esc(p.get('note'))}" if p.get("note") else "") + "</li>"
        for p in inc.get("penalties") or [])
    sources = "".join(
        f"<li>[{esc(s.get('kind') or '근거')}] <a href=\"{esc(s.get('url'))}\" rel=\"noopener\">{esc(s.get('label') or s.get('url'))}</a>"
        + (f" <span class='small'>{esc(s.get('date'))}</span>" if s.get("date") else "") + "</li>"
        for s in inc.get("sources") or [])
    rel = "".join(
        f"<li><a href=\"{esc(x['incident_id'])}.html\">{esc(x.get('org'))} — {esc(x.get('headline') or '')}</a></li>"
        for x in related(inc, items))

    jsonld = json.dumps({
        "@context": "https://schema.org", "@type": "Article",
        "headline": title, "description": summary, "url": url,
        "author": {"@type": "Organization", "name": "Infosec Archive"},
        "datePublished": (inc.get("disclosed_date") or "")[:10] or None,
    }, ensure_ascii=False)

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(summary)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(summary)}">
<meta property="og:url" content="{url}">
<script type="application/ld+json">{jsonld}</script>
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<p class="eyebrow"><a href="{SITE}/incidents.html">← 보안사고 아카이브</a></p>
<h1>{esc(org)} {category} 타임라인</h1>
<p class="headline">{esc(inc.get('headline') or '')}</p>
<p>{badge}</p>
<div class="card"><h2>요약</h2><p>{esc(inc.get('summary') or '요약이 아직 없습니다.')}</p></div>
<div class="card"><h2>타임라인</h2><table>{rows}</table>
{f"<ul>{stages}</ul>" if stages else ""}</div>
<div class="card"><h2>사고 정보</h2><table>{''.join(facts)}</table>
{f"<h2>처분</h2><ul>{penalties}</ul>" if penalties else ""}</div>
<div class="card"><h2>공식 근거 링크</h2><ul>{sources or '<li>근거 링크가 아직 없습니다.</li>'}</ul>
<p class="small">공식 확인 전인 내용은 언론 보도 단계로 구분해 표시합니다. 오류를 발견하시면 알려주세요. 확인 후 정정하고 이력을 남깁니다.</p></div>
<div class="card cta"><h2>매주 월요일, 이런 사고를 5분 브리핑으로</h2>
<p>공식 출처로 검증한 보안사고 타임라인을 무료로 보내드립니다.</p>
<a class="btn" href="{SUBSCRIBE_URL}">무료 주간 브리핑 구독하기</a></div>
{f"<div class='card'><h2>관련 사고</h2><ul>{rel}</ul></div>" if rel else ""}
</div>
</body>
</html>
"""


def main():
    with open(DATA_PATH, encoding="utf-8") as f:
        data = json.load(f)
    items = data["incidents"]
    os.makedirs(OUT_DIR, exist_ok=True)
    urls = [f"{SITE}/incidents.html"]
    for inc in items:
        path = os.path.join(OUT_DIR, inc["incident_id"] + ".html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(render(inc, items))
        urls.append(f"{SITE}/incidents/{inc['incident_id']}.html")
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sitemap += [f"<url><loc>{u}</loc></url>" for u in urls]
    sitemap.append("</urlset>")
    with open(os.path.join(BASE_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sitemap) + "\n")
    print(f"generated {len(items)} incident pages + sitemap ({len(urls)} urls)")


if __name__ == "__main__":
    main()
