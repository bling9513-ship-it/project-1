# -*- coding: utf-8 -*-
"""quality_scan.py — 시험 문항 전수 품질 스캔 (archive.db 기준).

측정 지표
1) 선지 길이 편차: 정답 길이 / 오답 평균 길이 비율과 길이 차이.
   정답만 유독 길면 정답이 눈에 띄므로, 기준(기본 ratio>=1.6 & diff>=10자) 초과 문항을 센다.
2) 정답 단독 괄호 부연: 정답 선지에만 괄호 부연(영문 풀네임·CVE 번호·한글 뜻풀이)이 붙은 문항.
3) 회차 내 고유사도 쌍: 같은 회차 안에서 지문 또는 선지 구성이 매우 비슷해 중복처럼 느껴지는 쌍.
4) 정답 번호 분포: 회차별 1~5번 분포.
5) 단순 소거 어미("무방하다"·"필요 없다" 등) 선지 수.

실행
    python3 exam_builder/quality_scan.py            # 요약 출력
    python3 exam_builder/quality_scan.py --json out.json
    python3 exam_builder/quality_scan.py --list     # 기준 초과 문항 목록까지 출력
"""
import argparse
import json
import os
import re
import sqlite3
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RATIO_LIMIT = 1.6
DIFF_LIMIT = 10
PAIR_LIMIT = 0.45

WEAK_DISTRACTOR = re.compile(
    r"(무방하다|무관하다|관계없다|관계가 없다|필요가 없다|필요 없다|불필요하다|"
    r"충분하다|충분히 가능하다|문제가 없다|문제없다|전혀 아니다|아무런 영향이 없다|"
    r"자유롭게 할 수 있다|언제든지 할 수 있다)"
)

PAREN = re.compile(r"[\(\（][^\)\）]{2,}[\)\）]")


STEM_NOISE = re.compile(
    r"<보기>|ㄱ\.|ㄴ\.|ㄷ\.|ㄹ\.|것은\?|것은|것으로|다음|옳은|옳지|가장|적절한|설명으로|대한|관한"
)


def norm_text(text):
    t = STEM_NOISE.sub("", text or "")
    # ㄱ~ㅎ(호환 자모)도 남겨 <보기> 조합 선지("ㄱ, ㄴ, ㄷ")를 비교할 수 있게 한다.
    return re.sub(r"[^0-9a-zA-Z가-힣ㄱ-ㅎ]", "", t)


def bigrams(text):
    t = norm_text(text)
    return {t[i:i + 2] for i in range(len(t) - 1)}


def dice(a, b):
    """문항 전체(지문+선지) 문자 2-gram Dice 계수. 같은 회차의 중복감을 재는 데 쓴다."""
    ba, bb = bigrams(a), bigrams(b)
    if not ba or not bb:
        return 0.0
    return 2 * len(ba & bb) / (len(ba) + len(bb))


def load_rows(db_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT category, category_name, round_id, round_name, subject, question_num,"
        " question_type, prompt, choices, answer, explanation"
        " FROM study_questions ORDER BY category, round_id, question_num"
    ).fetchall()
    conn.close()
    return rows


def scan(db_path):
    rows = load_rows(db_path)
    items = []
    for r in rows:
        try:
            choices = json.loads(r["choices"]) if r["choices"] else []
        except Exception:
            choices = []
        item = {
            "category": r["category"],
            "round": r["round_id"],
            "num": r["question_num"],
            "type": r["question_type"],
            "subject": r["subject"],
            "prompt": r["prompt"],
            "choices": choices,
            "answer": r["answer"],
        }
        try:
            ans_idx = int(r["answer"]) - 1
        except (TypeError, ValueError):
            ans_idx = -1
        if len(choices) >= 3 and 0 <= ans_idx < len(choices):
            others = [len(c) for i, c in enumerate(choices) if i != ans_idx]
            ans_len = len(choices[ans_idx])
            mean_other = sum(others) / len(others)
            item["ans_len"] = ans_len
            item["mean_other"] = round(mean_other, 1)
            item["ratio"] = round(ans_len / mean_other, 2) if mean_other else 0.0
            item["diff"] = round(ans_len - mean_other, 1)
            item["long"] = item["ratio"] >= RATIO_LIMIT and item["diff"] >= DIFF_LIMIT
            ans_parens = PAREN.findall(choices[ans_idx])
            other_parens = sum(len(PAREN.findall(c)) for i, c in enumerate(choices) if i != ans_idx)
            item["paren_alone"] = bool(ans_parens) and other_parens == 0
            item["weak"] = sum(1 for c in choices if WEAK_DISTRACTOR.search(c))
        else:
            item["ans_len"] = None
            item["mean_other"] = None
            item["ratio"] = None
            item["diff"] = None
            item["long"] = False
            item["paren_alone"] = False
            item["weak"] = 0
        items.append(item)

    # 회차 내 고유사도 쌍
    groups = defaultdict(list)
    for idx, it in enumerate(items):
        groups[(it["category"], it["round"])].append(idx)
    pairs = []
    for key, idxs in groups.items():
        for i in range(len(idxs)):
            for j in range(i + 1, len(idxs)):
                a, b = items[idxs[i]], items[idxs[j]]
                p = dice(a["prompt"], b["prompt"])
                c = dice(a["prompt"] + " " + " ".join(a["choices"]),
                        b["prompt"] + " " + " ".join(b["choices"]))
                score = max(p, c)
                if score >= PAIR_LIMIT:
                    pairs.append({
                        "category": key[0], "round": key[1],
                        "a": a["num"], "b": b["num"],
                        "a_prompt": a["prompt"].split("\n")[0][:60],
                        "b_prompt": b["prompt"].split("\n")[0][:60],
                        "prompt_sim": round(p, 2), "full_sim": round(c, 2),
                        "score": round(score, 2),
                    })
    pairs.sort(key=lambda x: -x["score"])

    answer_dist = defaultdict(Counter)
    for it in items:
        if it["answer"] is not None:
            answer_dist[(it["category"], it["round"])][str(it["answer"])] += 1

    def by_cat(pred):
        return dict(Counter(f"{it['category']}/{it['round']}" for it in items if pred(it)))

    total_with_choices = sum(1 for it in items if it["ans_len"] is not None)
    summary = {
        "total_questions": len(items),
        "questions_with_choices": total_with_choices,
        "long_answer_count": sum(1 for it in items if it["long"]),
        "long_answer_by_round": by_cat(lambda it: it["long"]),
        "paren_alone_count": sum(1 for it in items if it["paren_alone"]),
        "paren_alone_by_round": by_cat(lambda it: it["paren_alone"]),
        "similar_pair_count": len(pairs),
        "similar_pairs": pairs,
        "weak_distractor_count": sum(it["weak"] for it in items),
        "answer_distribution": {f"{k[0]}/{k[1]}": dict(sorted(v.items())) for k, v in sorted(answer_dist.items())},
        "limits": {"ratio": RATIO_LIMIT, "diff": DIFF_LIMIT, "pair": PAIR_LIMIT},
    }
    return summary, items


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=os.path.join(ROOT, "archive.db"))
    ap.add_argument("--json", default=None)
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()

    summary, items = scan(args.db)

    print("=== 시험 문항 품질 스캔 ===")
    print("대상: %d문항 (선지 3개 이상 %d문항)" % (summary["total_questions"], summary["questions_with_choices"]))
    print("1) 정답 길이 편차 초과(ratio>=%.2f & diff>=%d자): %d건"
          % (RATIO_LIMIT, DIFF_LIMIT, summary["long_answer_count"]))
    for k, v in sorted(summary["long_answer_by_round"].items()):
        print("     - %s: %d" % (k, v))
    print("2) 정답 단독 괄호 부연: %d건" % summary["paren_alone_count"])
    for k, v in sorted(summary["paren_alone_by_round"].items()):
        print("     - %s: %d" % (k, v))
    print("3) 회차 내 고유사도 쌍(>=%.2f): %d쌍" % (PAIR_LIMIT, summary["similar_pair_count"]))
    for p in summary["similar_pairs"][:14]:
        print("     - %s/%s q%s~q%s (%.2f) %s / %s"
              % (p["category"], p["round"], p["a"], p["b"], p["score"],
                 p["a_prompt"], p["b_prompt"]))
    print("4) 정답 번호 분포")
    for k, v in summary["answer_distribution"].items():
        print("     - %s: %s" % (k, v))
    print("5) 단순 소거 어미 선지: %d개" % summary["weak_distractor_count"])

    if args.list:
        print("\n[기준 초과 문항]")
        for it in items:
            if it["long"] or it["paren_alone"]:
                print("  %s/%s q%s  정답 %s자 / 오답평균 %s자 = %.2fx (%+.1f) %s"
                      % (it["category"], it["round"], it["num"], it["ans_len"],
                         it["mean_other"], it["ratio"], it["diff"],
                         "(정답 단독 괄호)" if it["paren_alone"] else ""))

    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(summary, f, ensure_ascii=False, indent=1)
        print("\n저장: %s" % args.json)

    return 0


if __name__ == "__main__":
    sys.exit(main())
