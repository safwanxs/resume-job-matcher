"""Streamlit UI for Resume-Job Matcher."""

import pandas as pd
import streamlit as st

from src.benchmark_data import BENCHMARK_JDS, BENCHMARK_RESUMES
from src.evaluate import evaluate_matcher
from src.matcher import compute_match_scores

st.set_page_config(page_title="Resume-Job Matcher", layout="wide")
st.title("Resume-to-Job Matcher & Skill Gap Analyzer")

col1, col2 = st.columns(2)
with col1:
    jd_text = st.text_area(
        "Job Description",
        value=BENCHMARK_JDS[0]["text"],
        height=180,
    )
with col2:
    resume_text = st.text_area(
        "Resume Text",
        value=BENCHMARK_RESUMES[0]["text"],
        height=180,
    )

if st.button("Analyze Match", type="primary"):
    if not jd_text.strip() or not resume_text.strip():
        st.error("Please provide both a job description and a resume.")
    else:
        corpus = [r["text"] for r in BENCHMARK_RESUMES]
        res = compute_match_scores(resume_text, jd_text, corpus=corpus)
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Composite Match", f"{res['composite_score']:.1%}")
        m2.metric("TF-IDF Cosine", f"{res['tfidf_cosine']:.1%}")
        m3.metric("LSA Semantic", f"{res['lsa_semantic']:.1%}")
        m4.metric("Keyword Baseline", f"{res['keyword_baseline_jaccard']:.1%}")

        st.write("**Matched Skills:**", ", ".join(res["matched_skills"]) or "None")
        st.write("**Missing Skills (Gap):**", ", ".join(res["missing_skills"]) or "None")

st.divider()
st.subheader("Benchmark Evaluation (6 JDs × 9 Resumes)")
eval_report = evaluate_matcher()
st.dataframe(
    pd.DataFrame(
        {
            "Keyword Baseline": eval_report["keyword_baseline"],
            "TF-IDF Cosine": eval_report["tfidf_cosine"],
            "Composite Semantic": eval_report["composite_semantic"],
        }
    ).T,
    use_container_width=True,
)
