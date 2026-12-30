"""Resume-to-JD matching comparing keyword baseline vs TF-IDF + LSA semantic similarity."""

import re
import numpy as np
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.skills import analyze_skill_gap


def _tokenize(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9\+\#\.]{2,}", text.lower()))


def keyword_jaccard_score(resume_text: str, jd_text: str) -> float:
    """Simple baseline: Jaccard similarity over lowercased tokens."""
    if not resume_text.strip() or not jd_text.strip():
        raise ValueError("Both resume_text and jd_text must be non-empty.")
    r_tokens = _tokenize(resume_text)
    j_tokens = _tokenize(jd_text)
    union = r_tokens | j_tokens
    if not union:
        return 0.0
    return round(len(r_tokens & j_tokens) / len(union), 4)


def compute_match_scores(
    resume_text: str,
    jd_text: str,
    corpus: list[str] | None = None,
) -> dict:
    """Compute keyword baseline, TF-IDF cosine, LSA semantic similarity, and skill gaps."""
    if not resume_text.strip() or not jd_text.strip():
        raise ValueError("Both resume_text and jd_text must be non-empty.")

    baseline = keyword_jaccard_score(resume_text, jd_text)

    docs = [jd_text, resume_text]
    if corpus:
        docs.extend([d for d in corpus if d.strip()])

    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    tfidf_matrix = vectorizer.fit_transform(docs)
    tfidf_sim = float(cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0, 0])

    # LSA semantic similarity when corpus has enough documents/features
    n_components = min(10, tfidf_matrix.shape[0] - 1, tfidf_matrix.shape[1] - 1)
    if n_components >= 2:
        svd = TruncatedSVD(n_components=n_components, random_state=42)
        lsa_matrix = svd.fit_transform(tfidf_matrix)
        lsa_sim = float(cosine_similarity(lsa_matrix[0:1], lsa_matrix[1:2])[0, 0])
        lsa_sim = max(0.0, min(1.0, lsa_sim))
    else:
        lsa_sim = tfidf_sim

    skills = analyze_skill_gap(resume_text, jd_text)
    composite = round(0.45 * tfidf_sim + 0.25 * lsa_sim + 0.30 * skills["skill_coverage"], 4)

    return {
        "keyword_baseline_jaccard": baseline,
        "tfidf_cosine": round(tfidf_sim, 4),
        "lsa_semantic": round(lsa_sim, 4),
        "composite_score": composite,
        **skills,
    }


def rank_resumes(jd_text: str, resumes: list[dict], corpus: list[str] | None = None) -> list[dict]:
    """Rank a list of {'id': ..., 'text': ...} resumes against a job description."""
    if not jd_text.strip():
        raise ValueError("jd_text must be non-empty.")
    if not resumes:
        raise ValueError("resumes list must not be empty.")

    all_texts = [r["text"] for r in resumes] + (corpus or [])
    results = []
    for item in resumes:
        scores = compute_match_scores(item["text"], jd_text, corpus=all_texts)
        results.append({"id": item["id"], **scores})

    results.sort(key=lambda x: x["composite_score"], reverse=True)
    return results
