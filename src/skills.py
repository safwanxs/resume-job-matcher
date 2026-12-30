"""Skill extraction and gap analysis utilities."""

import re

SKILL_CATALOG = [
    "python", "sql", "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch",
    "xgboost", "nlp", "machine learning", "deep learning", "data analysis",
    "statistics", "a/b testing", "tableau", "power bi", "plotly", "streamlit",
    "fastapi", "flask", "django", "docker", "kubernetes", "git", "linux",
    "aws", "gcp", "azure", "spark", "airflow", "postgresql", "mongodb",
    "redis", "react", "typescript", "javascript", "node.js", "html", "css",
    "cybersecurity", "siem", "wireshark", "owasp", "cryptography", "iam",
    "ci/cd", "rest api", "graphql", "pytest",
]


def extract_skills(text: str) -> list[str]:
    """Extract normalized skills present in text using word-boundary matching."""
    if not text or not text.strip():
        return []
    lowered = text.lower()
    found = []
    for skill in SKILL_CATALOG:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"
        if re.search(pattern, lowered):
            found.append(skill)
    return sorted(found)


def analyze_skill_gap(resume_text: str, jd_text: str) -> dict:
    """Compare resume skills against job description skills."""
    resume_skills = set(extract_skills(resume_text))
    jd_skills = set(extract_skills(jd_text))
    matched = sorted(resume_skills & jd_skills)
    missing = sorted(jd_skills - resume_skills)
    extra = sorted(resume_skills - jd_skills)
    coverage = round(len(matched) / len(jd_skills), 4) if jd_skills else 0.0
    return {
        "matched_skills": matched,
        "missing_skills": missing,
        "extra_skills": extra,
        "skill_coverage": coverage,
    }
