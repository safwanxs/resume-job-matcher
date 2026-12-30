"""Unit tests for Resume-Job Matcher."""

import pytest

from src.benchmark_data import BENCHMARK_JDS, BENCHMARK_RESUMES
from src.evaluate import evaluate_matcher
from src.matcher import compute_match_scores, keyword_jaccard_score, rank_resumes
from src.skills import analyze_skill_gap, extract_skills


def test_extract_skills_and_gap():
    resume = "Built Python and FastAPI APIs with PostgreSQL and Docker."
    jd = "Need Python, FastAPI, Docker, and Kubernetes experience."
    skills = extract_skills(resume)
    assert "python" in skills
    assert "fastapi" in skills

    gap = analyze_skill_gap(resume, jd)
    assert "kubernetes" in gap["missing_skills"]
    assert gap["skill_coverage"] == 0.75


def test_empty_input_raises():
    with pytest.raises(ValueError):
        keyword_jaccard_score("", "Python developer")
    with pytest.raises(ValueError):
        compute_match_scores("Python developer", "   ")


def test_rank_resumes_orders_best_first():
    jd = BENCHMARK_JDS[0]["text"]
    ranked = rank_resumes(jd, BENCHMARK_RESUMES)
    assert len(ranked) == len(BENCHMARK_RESUMES)
    assert ranked[0]["composite_score"] >= ranked[-1]["composite_score"]
    assert ranked[0]["id"].startswith("res_ml")


def test_evaluate_matcher_metrics():
    report = evaluate_matcher()
    assert report["composite_semantic"]["top1_accuracy"] >= 0.8
    assert report["composite_semantic"]["mrr"] >= 0.8
