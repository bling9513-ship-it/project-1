#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CVE 취약점 설명(explain_ko)·수동 확인(manual_check) 백필 (2026-12-17, 2단계).

기존 분석 캐시에는 새 필드가 없어 analyze_records 가 캐시 재사용으로 건너뛴다.
이 스크립트는 explain_ko 가 없는 항목을 KEV → Critical → High → 나머지 순으로 골라
캐시 항목을 비우고 재분석시킨다. 실행마다 DB·캐시에 반영되므로 나눠 호출해도 이어진다.

사용:
  python3 backfill_cve_explain.py               # 우선순위 상위 20건
  python3 backfill_cve_explain.py --limit 50
  python3 backfill_cve_explain.py --dry-run     # 대상만 확인
"""
import sys

import cve_crawler as cc
from db_manager import get_cve_reports, init_db, upsert_cve_reports

SEV_RANK = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3}


def arg_int(args, name, default):
    if name in args:
        try:
            return int(args[args.index(name) + 1])
        except (IndexError, ValueError):
            return default
    return default


def main():
    args = sys.argv[1:]
    limit = arg_int(args, "--limit", 20)
    budget = arg_int(args, "--budget", 900)
    dry_run = "--dry-run" in args

    init_db()
    rows = get_cve_reports()
    pending = [r for r in rows
               if not r.get("explain_ko")
               and str(r.get("analyzed_by") or "") != "curated"]
    pending.sort(key=lambda r: (0 if r.get("is_kev") else 1,
                                SEV_RANK.get((r.get("severity") or "").upper(), 4),
                                -(r.get("cvss_score") or 0)))
    targets = pending[:max(0, limit)]
    print(f"explain_ko 없는 항목 {len(pending)}건 → 이번 대상 {len(targets)}건 "
          f"(KEV {sum(1 for r in targets if r.get('is_kev'))}건)")
    if dry_run:
        for r in targets:
            print(f"  {r['cve_id']} · {r.get('severity')} · KEV={bool(r.get('is_kev'))} · {r.get('title_ko')}")
        return 0
    if not targets:
        return 0

    cache = cc.load_cache()
    for r in targets:
        cache["analysis"].pop(r["cve_id"], None)  # 새 필드 포함 재분석 강제
    cc.analyze_records(targets, cache, budget=budget, patient=True)
    cc.save_cache(cache)

    for r in targets:
        r.pop("_hash", None)
        r.pop("_desc_hash", None)
        r["updated_at"] = cc.now_str()
    upsert_cve_reports(targets)

    done = sum(1 for r in targets if r.get("explain_ko"))
    checked = sum(1 for r in targets if r.get("manual_check"))
    print(f"→ 반영 {len(targets)}건 (설명 {done}건 · 수동 확인 {checked}건, "
          f"나머지는 generic 절차로 표시)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
