"""Evaluate keyword baseline vs composite TF-IDF+LSA matcher on benchmark JDs."""

import json
from src.benchmark_data import BENCHMARK_JDS, BENCHMARK_RESUMES
from src.matcher import rank_resumes


def evaluate_matcher() -> dict:
    """Compute Top-1 Accuracy, Top-3 Hit Rate, and MRR for baseline vs composite matcher."""
    role_map = {r["id"]: r["role"] for r in BENCHMARK_RESUMES}

    def _metrics_for_key(score_key: str) -> dict:
        top1 = 0
        top3 = 0
        rr_sum = 0.0
        for jd in BENCHMARK_JDS:
            ranked = rank_resumes(jd["text"], BENCHMARK_RESUMES)
            ranked.sort(key=lambda x: x[score_key], reverse=True)
            roles = [role_map[r["id"]] for r in ranked]
            if roles[0] == jd["target_role"]:
                top1 += 1
            if jd["target_role"] in roles[:3]:
                top3 += 1
            rank_pos = roles.index(jd["target_role"]) + 1
            rr_sum += 1.0 / rank_pos
        n = len(BENCHMARK_JDS)
        return {
            "top1_accuracy": round(top1 / n, 4),
            "top3_hit_rate": round(top3 / n, 4),
            "mrr": round(rr_sum / n, 4),
        }

    return {
        "n_jds": len(BENCHMARK_JDS),
        "n_resumes": len(BENCHMARK_RESUMES),
        "keyword_baseline": _metrics_for_key("keyword_baseline_jaccard"),
        "tfidf_cosine": _metrics_for_key("tfidf_cosine"),
        "composite_semantic": _metrics_for_key("composite_score"),
    }


if __name__ == "__main__":
    print(json.dumps(evaluate_matcher(), indent=2))
