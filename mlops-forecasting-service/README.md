# mlops-forecasting-service

Airflow → MLflow → (stubbed) deployment. Daily retraining with simple synthetic data.

## Quickstart
```bash
make dev
docker compose up -d
# open Airflow at http://localhost:8080 (admin/admin), enable DAG 'forecasting_pipeline'
```
