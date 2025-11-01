from fastapi import FastAPI
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response

app = FastAPI(title="Anomaly API")
ANOMALY_COUNT = Counter("anomaly_events","Number of anomaly events seen")

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

@app.post("/anomaly")
def anomaly(event: dict):
    ANOMALY_COUNT.inc()
    return {"received": True}
