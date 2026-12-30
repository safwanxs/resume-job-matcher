# Resume-Job Matcher

A resume-to-job-description matching and skill-gap analysis tool comparing a **Keyword Jaccard Baseline** against **TF-IDF Cosine Similarity**, **LSA (`TruncatedSVD`) Semantic Similarity**, and a weighted composite score.

## Problem

Keyword-only matching often misses relevant phrasing or fails to highlight specific missing technical skills. This project scores how well a resume aligns with a job description and reports matched and missing skills.

## Project Structure

```text
resume-job-matcher/
├── src/
│   ├── __init__.py
│   ├── skills.py          # Skill taxonomy extractor & gap analyzer
│   ├── matcher.py         # Keyword baseline, TF-IDF cosine, LSA semantic & composite ranking
│   ├── benchmark_data.py  # Synthetic labeled JDs & resumes across 6 tech roles
│   └── evaluate.py        # Benchmark evaluation (Top-1, Top-3, MRR)
├── tests/
│   └── test_matcher.py
├── app.py                 # Streamlit UI
├── requirements.txt
└── .gitignore
```

## Setup

```bash
pip install -r requirements.txt
```

## Usage

1. **Run benchmark evaluation:**
   ```bash
   python -m src.evaluate
   ```

2. **Run tests:**
   ```bash
   python -m pytest -v
   ```

3. **Launch the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

## Real Results

Evaluated on the synthetic benchmark of **6 job descriptions × 9 resumes** across 6 roles:

| Method | Top-1 Accuracy | Top-3 Hit Rate | MRR |
| :--- | :---: | :---: | :---: |
| Keyword Baseline (Jaccard) | 1.0000 | 1.0000 | 1.0000 |
| TF-IDF Cosine | 1.0000 | 1.0000 | 1.0000 |
| Composite Semantic (TF-IDF + LSA + Skill Coverage) | 1.0000 | 1.0000 | 1.0000 |

Tests: `4 passed in 4.21s` via `python -m pytest -v`.

## Limitations

- The built-in benchmark is small (6 JDs, 9 resumes) with relatively distinct role vocabularies, so all three methods score 1.0; harder, overlapping JDs are needed to separate semantic vs keyword matching.
- Skill extraction relies on a curated catalog (`SKILL_CATALOG`) rather than open-vocabulary NER.
- LSA uses `TruncatedSVD` on TF-IDF rather than pretrained transformer embeddings to stay lightweight and offline-capable.
