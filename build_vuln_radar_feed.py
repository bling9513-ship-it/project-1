# -*- coding: utf-8 -*-
"""취약점 레이더(VulnRadar) 피드 빌더 — 일일 자동 갱신 파이프라인 연동판.

원본: 이 폴더의 cve_data.json (cve_crawler.py 가 매일 갱신)
출력: vuln-radar/data/kev_feed.json · kev_feed.js

원본 항목을 UI에 필요한 필드만 남겨 축약하고, 의존성 파일(package.json /
requirements.txt / pom.xml)과 대조할 수 있도록 패키지 별칭(pkg)을 붙인다.
별칭은 아래 ALIASES 표에 손으로 적은 실제 배포 패키지 이름이며, 원본 데이터의
어떤 값도 바꾸거나 새 CVE를 만들지 않는다.

build_all_from_db.py 가 cve.html 을 다시 만든 직후 이 모듈의 build() 를 호출한다.
"""
import json
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SRC = BASE_DIR / "cve_data.json"
OUT_DIR = BASE_DIR / "vuln-radar" / "data"
OUT = OUT_DIR / "kev_feed.json"

KST = timezone(timedelta(hours=9))

# CVE ID -> 의존성 패키지 식별자.
# eco: npm | pip | maven, mode: exact(이름 일치) | prefix(접두 일치)
ALIASES = {
    # --- npm ---
    "CVE-2026-145650": [{"eco": "npm", "name": "pnpm", "mode": "exact"}],
    "CVE-2026-129552": [{"eco": "npm", "name": "@tensei/auth", "mode": "exact"}],
    "CVE-2023-22894": [
        {"eco": "npm", "name": "@strapi/strapi", "mode": "exact"},
        {"eco": "npm", "name": "strapi", "mode": "exact"},
        {"eco": "npm", "name": "@strapi/core", "mode": "exact"},
    ],
    "CVE-2026-138308": [{"eco": "npm", "name": "meshcentral", "mode": "exact"}],
    "CVE-2026-137964": [{"eco": "npm", "name": "@tooljet/server", "mode": "exact"}],
    # --- pip ---
    "CVE-2026-145672": [{"eco": "pip", "name": "litellm", "mode": "exact"}],
    "CVE-2026-40217": [{"eco": "pip", "name": "litellm", "mode": "exact"}],
    "CVE-2026-145830": [{"eco": "pip", "name": "nbconvert", "mode": "exact"}],
    "CVE-2026-130082": [{"eco": "pip", "name": "django-tenants", "mode": "exact"}],
    "CVE-2026-53998": [
        {"eco": "pip", "name": "arize-phoenix", "mode": "exact"},
        {"eco": "pip", "name": "arize_phoenix", "mode": "exact"},
    ],
    "CVE-2026-126984": [
        {"eco": "pip", "name": "pulp-python", "mode": "exact"},
        {"eco": "pip", "name": "pulp_python", "mode": "exact"},
    ],
    "CVE-2026-102895": [{"eco": "pip", "name": "gpustack", "mode": "exact"}],
    "CVE-2026-129703": [{"eco": "pip", "name": "vulnerability-lookup", "mode": "exact"}],
    "CVE-2026-129706": [{"eco": "pip", "name": "vulnerability-lookup", "mode": "exact"}],
    # --- maven ---
    "CVE-2026-59415": [
        {"eco": "maven", "name": "org.springframework.ai:", "mode": "prefix"},
    ],
    "CVE-2026-129243": [{"eco": "maven", "name": "org.geoserver:", "mode": "prefix"}],
    "CVE-2026-120705": [{"eco": "maven", "name": "org.geoserver:", "mode": "prefix"}],
    "CVE-2016-3081": [
        {"eco": "maven", "name": "org.apache.struts:struts2-core", "mode": "exact"},
    ],
    "CVE-2026-90436": [
        {"eco": "maven", "name": "org.apache.axis:axis", "mode": "exact"},
        {"eco": "maven", "name": "org.apache.axis:axis-", "mode": "prefix"},
    ],
    "CVE-2026-129448": [
        {"eco": "maven", "name": "org.apache.roller:", "mode": "prefix"},
    ],
    "CVE-2026-86155": [
        {"eco": "maven", "name": "org.apache.jena:jena-fuseki", "mode": "prefix"},
    ],
    "CVE-2026-78114": [
        {"eco": "maven", "name": "org.apache.jspwiki:", "mode": "prefix"},
    ],
    "CVE-2026-136835": [
        {"eco": "maven", "name": "org.jenkins-ci.plugins:script-security", "mode": "exact"},
    ],
}

SEVERITY_ORDER = {"CRITICAL": 4, "HIGH": 3, "MEDIUM": 2, "LOW": 1, "UNKNOWN": 0}


def first_sentence(text: str, limit: int = 150) -> str:
    text = re.sub(r"\s+", " ", (text or "")).strip()
    if not text:
        return ""
    m = re.search(r"(?<=[.!?])\s", text)
    sentence = text[: m.start()] if m else text
    if len(sentence) > limit:
        sentence = sentence[: limit - 1].rstrip() + "…"
    return sentence


def build() -> dict:
    raw = json.loads(SRC.read_text(encoding="utf-8"))
    items = raw["items"]

    out_items = []
    for it in items:
        cve = it["cve_id"]
        refs = [
            {"u": r.get("url", ""), "t": (r.get("title") or "").strip()}
            for r in (it.get("references") or [])
            if r.get("url")
        ][:6]
        item = {
            "id": cve,
            "title": (it.get("title_ko") or "").strip() or cve,
            "line": first_sentence(it.get("summary_ko") or ""),
            "summary": (it.get("summary_ko") or "").strip(),
            "impact": (it.get("impact_ko") or "").strip(),
            "fix": (it.get("remediation_ko") or "").strip(),
            "cvss": it.get("cvss_score"),
            "sev": it.get("severity") or "UNKNOWN",
            "epss": it.get("epss_score"),
            "kev": bool(it.get("is_kev")),
            "kevAdded": it.get("kev_date_added") or "",
            "kevDue": it.get("kev_due_date") or "",
            "kevRansom": it.get("kev_ransomware") or "",
            "vendor": (it.get("vendor") or "").strip(),
            "product": (it.get("product") or "").strip(),
            "affected": it.get("affected_products") or [],
            "poc": it.get("poc_count") or 0,
            "pocLinks": [p for p in (it.get("poc_links") or []) if isinstance(p, str)][:3],
            "cwe": it.get("cwe") or [],
            "published": it.get("published_at") or "",
            "refs": refs,
            "pkg": ALIASES.get(cve, []),
        }
        out_items.append(item)

    out_items.sort(
        key=lambda x: (
            0 if x["kev"] else 1,
            -(SEVERITY_ORDER.get(x["sev"], 0)),
            -(x["cvss"] or 0),
            x["id"],
        )
    )

    meta = {
        "service": "VulnRadar",
        "builtAt": datetime.now(KST).strftime("%Y-%m-%d %H:%M KST"),
        "sourceCollectedAt": raw["meta"].get("collected_at", ""),
        "source": "downloads/infosec-job-crawler/cve_data.json",
        "sources": raw["meta"].get("sources", []),
        "total": len(out_items),
        "kevCount": sum(1 for i in out_items if i["kev"]),
        "pocCount": sum(1 for i in out_items if i["poc"] > 0),
        "mappedCount": sum(1 for i in out_items if i["pkg"]),
        "note": "의존성 대조는 npm·pip·maven으로 배포되는 제품만 대상으로 합니다. 대조표에 없는 제품은 피드에만 남습니다.",
    }

    payload = {"meta": meta, "items": out_items}
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    # file:// 로 바로 열어도 동작하도록 동일 페이로드를 JS 변수로도 내보낸다.
    js_out = OUT.with_suffix(".js")
    js_out.write_text(
        "window.VULN_RADAR_FEED=" + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )

    size = OUT.stat().st_size / 1024
    print(f"-> 취약점 레이더 피드: {len(out_items)}건 (KEV {meta['kevCount']} · PoC {meta['pocCount']} "
          f"· 대조 가능 {meta['mappedCount']}) {size:.0f}KB")
    return meta


if __name__ == "__main__":
    build()
