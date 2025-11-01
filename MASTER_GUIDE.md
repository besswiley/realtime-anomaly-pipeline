# Full-Stack DS/ML Master Guide

This bundle contains four production-ready templates designed to showcase
full-stack data science/engineering skills: streaming pipelines, causal
experimentation, MLOps for forecasting, and RAG with Elasticsearch.

## Common Standards
- Python packaging under `src/` with tests in `tests/`
- Quality: ruff, black, isort, mypy (configured via `pyproject.toml`)
- CI: GitHub Actions (`.github/workflows/ci.yml`) runs lint/type/tests + coverage
- Containers: Dockerfile(s) and `docker compose` for local orchestration
- Secrets: `.env.example` only; real secrets in GitHub Secrets/Actions envs
- Docs: Each repo includes Run Local, Deploy, Architecture (Mermaid), Troubleshooting
- Metrics/Obs: Prefer Prometheus + Grafana; MLflow for experiments when applicable
- Infra: Terraform skeletons provided where relevant

## Repos in this bundle
1. `realtime-anomaly-pipeline` — Kafka→Spark streaming anomaly detection with FastAPI + Grafana
2. `exp-lab-causal-analytics` — Streamlit lab for A/B testing & causal inference
3. `mlops-forecasting-service` — Airflow→MLflow→SageMaker with drift & automated retraining
4. `rag-elastic-answers` — RAG chatbot using Elasticsearch hybrid retrieval with FastAPI + Streamlit

## How to Use
1. Create four GitHub repos and copy each template folder.
2. Push to `main`; confirm CI green.
3. Add small demo datasets; record a short demo gif; pin repos to your profile.
4. Update README “Tech Choices & Tradeoffs” to reflect your final stack decisions.
