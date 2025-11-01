from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from src.models.forecast import train_and_log, promote_best

default_args = {
    "owner": "allen",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5)
}

with DAG("forecasting_pipeline", default_args=default_args,
         schedule_interval="@daily", start_date=datetime(2025,1,1), catchup=False) as dag:

    train = PythonOperator(task_id="train", python_callable=train_and_log)
    promote = PythonOperator(task_id="promote", python_callable=promote_best)

    train >> promote
