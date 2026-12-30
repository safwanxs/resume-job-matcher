"""Synthetic labeled benchmark of resumes and job descriptions for evaluation."""

BENCHMARK_RESUMES = [
    {
        "id": "res_ml_1",
        "role": "ml_engineer",
        "text": "Machine Learning Engineer with 3 years building Python, scikit-learn, XGBoost, and PyTorch models. Deployed FastAPI inference services on Docker and AWS with pytest CI/CD.",
    },
    {
        "id": "res_ml_2",
        "role": "ml_engineer",
        "text": "NLP & Deep Learning specialist skilled in Python, TensorFlow, PyTorch, NLP pipelines, scikit-learn, and REST API deployment using FastAPI and Linux.",
    },
    {
        "id": "res_ds_1",
        "role": "data_scientist",
        "text": "Data Scientist experienced in SQL, Python, pandas, numpy, statistics, A/B testing, and executive dashboards in Tableau and Streamlit.",
    },
    {
        "id": "res_ds_2",
        "role": "data_scientist",
        "text": "Product Data Analyst proficient in SQL, PostgreSQL, pandas, Power BI, A/B testing, and data analysis for conversion funnels.",
    },
    {
        "id": "res_be_1",
        "role": "backend_engineer",
        "text": "Backend Engineer building scalable microservices in Python, FastAPI, Django, PostgreSQL, Redis, Docker, and Kubernetes on GCP.",
    },
    {
        "id": "res_be_2",
        "role": "backend_engineer",
        "text": "Node.js and TypeScript backend developer experienced with REST API, GraphQL, MongoDB, Redis, Docker, and AWS.",
    },
    {
        "id": "res_fe_1",
        "role": "frontend_engineer",
        "text": "Frontend Engineer crafting responsive web apps with React, TypeScript, JavaScript, HTML, CSS, and GraphQL.",
    },
    {
        "id": "res_sec_1",
        "role": "security_analyst",
        "text": "Cybersecurity Analyst focused on SIEM monitoring, Wireshark packet analysis, OWASP Top 10 auditing, IAM, and Linux hardening.",
    },
    {
        "id": "res_de_1",
        "role": "data_engineer",
        "text": "Data Engineer building ETL pipelines with Python, SQL, Spark, Airflow, PostgreSQL, and AWS.",
    },
]

BENCHMARK_JDS = [
    {
        "id": "jd_ml",
        "target_role": "ml_engineer",
        "text": "Seeking an ML Engineer proficient in Python, scikit-learn, PyTorch, and FastAPI to train, evaluate, and deploy machine learning models in Docker.",
    },
    {
        "id": "jd_ds",
        "target_role": "data_scientist",
        "text": "Looking for a Data Scientist strong in SQL, pandas, statistics, A/B testing, and building interactive Streamlit or Tableau reports.",
    },
    {
        "id": "jd_be",
        "target_role": "backend_engineer",
        "text": "Hiring a Backend Engineer to design REST API services with FastAPI or Django, PostgreSQL, Redis, and Kubernetes.",
    },
    {
        "id": "jd_fe",
        "target_role": "frontend_engineer",
        "text": "Frontend Developer needed with React, TypeScript, JavaScript, HTML, and CSS to build modern web interfaces.",
    },
    {
        "id": "jd_sec",
        "target_role": "security_analyst",
        "text": "Defensive Security Analyst needed for SIEM alert triage, Wireshark traffic inspection, OWASP reviews, and IAM auditing.",
    },
    {
        "id": "jd_de",
        "target_role": "data_engineer",
        "text": "Data Engineer to orchestrate batch pipelines using Python, SQL, Spark, Airflow, and AWS.",
    },
]
