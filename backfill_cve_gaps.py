#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""과거 회차 CVE 미보강분 일괄 백필 (2026-12-08).

왜 필요한가
- 12-08 이전 회차는 상세 보강이 개별 조회(20회/분 제한)로 실패해, DB(cve_reports)에
  제품명·벤더가 빈 항목 22건, CVSS 미산정 32건, 영향 제품 없음 48건이 남아 있었다.
- cve_crawler 의 /vulnerability/bulk 보강 로직(CNA + ADP 원문)을 그대로 써서 한 번에 메운다.

원칙
- 원본 CVE 레코드(CNA·ADP)에 실제로 없는 값은 추정하지 않는다. 없으면 미산정(UNKNOWN) 그대로 둔다.
- EXAONE/큐레이션 한국어 분석문은 보존한다. 값이 바뀐 폴백 문구만 데이터 기준으로 다시 쓰고,
  분석문 안의 'CVSS는 미평가…' 표현만 실제 점수로 치환한다.

실행
    python3 backfill_cve_gaps.py            # 미보강분 조회·보강·DB 적재
    python3 backfill_cve_gaps.py --dry-run  # 조회 결과만 확인(DB 쓰기 없음)
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)
os.chdir(BASE_DIR)

import cve_crawler as C  # noqa: E402
from db_manager import get_cve_reports, upsert_cve_reports, init_db  # noqa: E402

CACHE_PATH = os.path.join(BASE_DIR, "_work", "circl_gap_cache.json")
SNAPSHOT_PATH = os.path.join(BASE_DIR, "_work", "backfill_result.json")
# CIRCL 이 죽어 있을 때(2026-12-08 503 Backend fetch failed) 쓰는 같은 원본 레코드 경로.
# CVE Program 공식 CVE Services 로, CIRCL 이 미러하는 CVE 5.x 레코드와 스키마가 같다.
CVEORG_URL = "https://cveawg.mitre.org/api/cve/{cve_id}"
UA = "InfosecArchive/1.0 (+https://github.com/bling9513-ship-it/project-1)"


def fetch_cveorg(ids, cache, gap=0.6, retries=3):
    """공식 CVE Services 에서 개별 조회(0.6초 간격). 받은 레코드는 캐시에 남긴다."""
    got = 0
    for cid in ids:
        for attempt in range(retries):
            try:
                req = urllib.request.Request(CVEORG_URL.format(cve_id=cid),
                                             headers={"User-Agent": UA, "Accept": "application/json"})
                with urllib.request.urlopen(req, timeout=30) as resp:
                    rec = json.loads(resp.read().decode("utf-8"))
                if rec.get("cveMetadata"):
                    cache[cid] = rec
                    got += 1
                break
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    break
                if attempt == retries - 1:
                    print(f"  [CVEORG] {cid} 실패: {e}")
                else:
                    time.sleep(3 * (attempt + 1))
            except Exception as e:  # noqa: BLE001 — 타임아웃·연결 오류
                if attempt == retries - 1:
                    print(f"  [CVEORG] {cid} 실패: {e}")
                else:
                    time.sleep(3 * (attempt + 1))
        time.sleep(gap)
    return got


def gap_reasons(rec):
    """이 레코드에서 비어 있는 필드 이름 목록."""
    reasons = []
    if not (rec.get("vendor") or "").strip() or not (rec.get("product") or "").strip():
        reasons.append("제품")
    if rec.get("cvss_score") is None:
        reasons.append("CVSS")
    if not rec.get("affected_products"):
        reasons.append("영향제품")
    if not rec.get("cwe"):
        reasons.append("CWE")
    return reasons


def stats(records):
    return {
        "total": len(records),
        "제품명누락": sum(1 for r in records if gap_reasons(r) and
                     ("제품" in gap_reasons(r))),
        "CVSS미산정": sum(1 for r in records if r.get("cvss_score") is None),
        "영향제품없음": sum(1 for r in records if not r.get("affected_products")),
        "CWE없음": sum(1 for r in records if not r.get("cwe")),
        "미평가문구": sum(1 for r in records
                     if "미평가" in ((r.get("title_ko") or "") + (r.get("summary_ko") or "")
                                    + (r.get("impact_ko") or "") + (r.get("remediation_ko") or ""))),
    }


def load_cache():
    try:
        with open(CACHE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save_cache(cache):
    os.makedirs(os.path.dirname(CACHE_PATH), exist_ok=True)
    tmp = CACHE_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False)
    os.replace(tmp, CACHE_PATH)


def fetch_lookup(ids, attempts=3, wait=60, source="auto"):
    """상세 레코드 확보 — CIRCL 일괄 조회 우선, 죽어 있으면 CVE Services 개별 조회.
    성공분은 _work 캐시에 남겨 재실행 시 재요청을 줄인다."""
    cache = load_cache()
    todo = [i for i in ids if not cache.get(i)]
    for n in range(1, attempts + 1):
        if not todo:
            break
        print(f"  [백필] CIRCL 일괄 조회 {len(todo)}건 (시도 {n}/{attempts})")
        got = C.circl_bulk_records(todo, chunk=100)
        for cid, rec in got.items():
            cache[cid] = rec
        save_cache(cache)
        todo = [i for i in todo if not cache.get(i)]
        if todo and n < attempts:
            print(f"  [백필] 미수신 {len(todo)}건 — {wait}초 후 재시도")
            time.sleep(wait)
    if todo and source in ("auto", "cveorg"):
        print(f"  [백필] CIRCL 미수신 {len(todo)}건 → CVE Services 개별 조회로 전환")
        fetch_cveorg(todo, cache)
        save_cache(cache)
        todo = [i for i in todo if not cache.get(i)]
    if todo:
        print(f"  [백필] 끝내 받지 못한 CVE {len(todo)}건: {', '.join(todo[:10])}"
              + (" …" if len(todo) > 10 else ""))
    return {i: cache[i] for i in ids if cache.get(i)}


def cvss_source(circl_rec, parsed):
    """CVSS 값이 CNA 원문에서 왔는지 ADP 컨테이너에서 왔는지."""
    if not parsed or parsed.get("cvss_score") is None:
        return ""
    containers = (circl_rec or {}).get("containers") or {}
    if isinstance(containers, list):
        containers = containers[0] if containers and isinstance(containers[0], dict) else {}
    cna = (containers.get("cna") or {}) if isinstance(containers, dict) else {}
    for m in cna.get("metrics") or []:
        for key in ("cvssV4_0", "cvssV3_1", "cvssV3_0", "cvssV2_0"):
            cd = (m or {}).get(key)
            if isinstance(cd, dict) and cd.get("baseScore") is not None:
                return "CNA"
    return "ADP"


def fix_placeholder_titles(targets):
    """'영향 제품 …' 처럼 원문 표현이 제목 앞머리에 남은 경우, 보강된 제품명으로 바꾼다.
    (EXAONE 문장은 보존하되 제품명이 없어 생긴 자리표시자만 정리한다.)"""
    fixed = []
    for r in targets:
        label = C.clean(C.product_label(r), 70)
        if not label or label == "영향 제품":
            continue
        for field in ("title_ko", "summary_ko"):
            text = (r.get(field) or "").strip()
            if not text.startswith("영향 제품"):
                continue
            r[field] = label + text[len("영향 제품"):]
            fixed.append((r["cve_id"], field, r[field][:80]))
    return fixed


def fill_affected_from_product(targets):
    """CNA affected 가 자리표시자(n/a)뿐이어도 KEV·NVD 가 준 제품명이 있으면 영향 제품 칸을 채운다.
    (버전 범위가 없으니 제품명만 넣고, 이는 원본 KEV 제품 표기 기준임을 보고에 남긴다.)"""
    filled = []
    for r in targets:
        if r.get("affected_products"):
            continue
        label = C.clean(C.product_label(r), 70)
        if not label or label in ("복수 제품",):
            continue
        r["affected_products"] = [label]
        filled.append((r["cve_id"], label))
    return filled


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="DB에 적재하지 않고 결과만 확인")
    ap.add_argument("--attempts", type=int, default=2)
    ap.add_argument("--wait", type=int, default=45)
    ap.add_argument("--source", choices=("auto", "circl", "cveorg"), default="auto",
                    help="auto: CIRCL 일괄 → 실패 시 CVE Services 개별 조회")
    args = ap.parse_args()

    init_db()
    records = get_cve_reports()
    before = stats(records)
    print(f"=== [백필] DB 전체 {before['total']}건 ===")
    print(f"  전: 제품명누락 {before['제품명누락']} · CVSS미산정 {before['CVSS미산정']} · "
          f"영향제품없음 {before['영향제품없음']} · CWE없음 {before['CWE없음']} · 미평가문구 {before['미평가문구']}")

    targets = [r for r in records if gap_reasons(r)]
    print(f"  보강 대상 {len(targets)}건")
    if not targets:
        print("  보강할 항목이 없습니다.")
        return 0

    snap_before = {r["cve_id"]: (r.get("vendor"), r.get("product"), r.get("cvss_score"),
                                 len(r.get("affected_products") or []), tuple(r.get("cwe") or []),
                                 r.get("title_ko"), r.get("summary_ko"), r.get("severity"))
                   for r in targets}

    lookup = fetch_lookup([r["cve_id"] for r in targets], attempts=args.attempts,
                          wait=args.wait, source=args.source)
    print(f"  CIRCL 확보 {len(lookup)}/{len(targets)}건")

    C.enrich_records(targets, lookup=lookup, only_empty_identity=True)
    title_fixes = fix_placeholder_titles(targets)
    affected_fills = fill_affected_from_product(targets)
    if affected_fills:
        print(f"  영향 제품 칸에 제품명 보충 {len(affected_fills)}건 "
              f"({', '.join(c for c, _ in affected_fills)})")

    changed = []
    prov = {"CNA": [], "ADP": []}
    for r in targets:
        src = cvss_source(lookup.get(str(r["cve_id"]).upper()), C.parse_circl_record(
            lookup.get(str(r["cve_id"]).upper())))
        if src:
            prov[src].append(r["cve_id"])
        now = (r.get("vendor"), r.get("product"), r.get("cvss_score"),
               len(r.get("affected_products") or []), tuple(r.get("cwe") or []),
               r.get("title_ko"), r.get("summary_ko"), r.get("severity"))
        if now != snap_before[r["cve_id"]]:
            changed.append(r["cve_id"])

    after = stats(records)
    print(f"  후: 제품명누락 {after['제품명누락']} · CVSS미산정 {after['CVSS미산정']} · "
          f"영향제품없음 {after['영향제품없음']} · CWE없음 {after['CWE없음']} · 미평가문구 {after['미평가문구']}")
    print(f"  변경 {len(changed)}건 · CVSS 출처 CNA {len(prov['CNA'])}건 / ADP {len(prov['ADP'])}건")
    if title_fixes:
        for cid, field, text in title_fixes:
            print(f"    자리표시자 정리 {cid} {field} → {text}")

    still = [(r["cve_id"], gap_reasons(r)) for r in targets if gap_reasons(r)]
    if still:
        print(f"  원본에 값이 없어 남긴 항목 {len(still)}건")
        for cid, left in still:
            print(f"    {cid}: {', '.join(left)}")

    os.makedirs(os.path.dirname(SNAPSHOT_PATH), exist_ok=True)
    with open(SNAPSHOT_PATH, "w", encoding="utf-8") as f:
        json.dump({"before": before, "after": after, "changed": changed,
                   "cvss_source": {k: v for k, v in prov.items()},
                   "still": still, "title_fixes": title_fixes}, f, ensure_ascii=False, indent=1)

    if args.dry_run:
        print("  --dry-run: DB 적재를 건너뜁니다.")
        return 0
    if not changed:
        print("  변경된 레코드가 없어 DB 적재를 건너뜁니다.")
        return 0
    for r in targets:
        r.pop("_hash", None)
        r.setdefault("updated_at", C.now_str())
    count = upsert_cve_reports([r for r in targets if r["cve_id"] in set(changed)])
    print(f"  DB 적재 완료: {count}건 (archive.db · cve_reports)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
