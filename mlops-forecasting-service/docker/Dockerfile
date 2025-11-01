FROM apache/airflow:2.10.2-python3.11
USER root
RUN pip install --no-cache-dir pandas numpy mlflow scikit-learn prophet boto3 pydantic
USER airflow
COPY dags /opt/airflow/dags
COPY src /opt/airflow/src
