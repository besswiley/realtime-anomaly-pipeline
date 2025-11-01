# realtime-anomaly-pipeline

Kafka → Spark Structured Streaming → (placeholder) anomaly score → FastAPI → Prometheus/Grafana.

## Quickstart (local)
```bash
make dev
docker compose up -d
# in another terminal:
docker compose exec spark bash -lc 'python /opt/spark/work-dir/src/stream/spark_job.py'
# optional: start a producer
docker compose exec api python -m src.ingest.kafka_producer
```
Open API: http://localhost:8000/health
