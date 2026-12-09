
from fastapi import FastAPI, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time
import random

app = FastAPI(title="NGENIX Operations Lab")

REQUESTS = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["endpoint", "status"]
)

LATENCY = Histogram(
    "http_request_duration_seconds",
    "Request latency"
)

@app.get("/")
def root():
    REQUESTS.labels("/", "200").inc()
    return {"service": "NGENIX Lab", "status": "online"}

@app.get("/health")
def health():
    REQUESTS.labels("/health", "200").inc()
    return {"status": "healthy"}

@app.get("/api/data")
def data():
    start = time.time()
    time.sleep(random.uniform(0.05, 0.3))
    LATENCY.observe(time.time() - start)
    REQUESTS.labels("/api/data", "200").inc()
    return {"message": "Hello from NGENIX Lab"}

@app.get("/api/error")
def error():
    REQUESTS.labels("/api/error", "500").inc()
    return Response(content="Internal Server Error", status_code=500)

@app.get("/metrics")
def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )
