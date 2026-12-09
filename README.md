# NGENIX Operations Lab

**Infrastructure monitoring and incident diagnostics lab built with Docker, Nginx, FastAPI, Prometheus and Grafana.**

An educational project designed to practice infrastructure monitoring, service availability checks, HTTP diagnostics, metrics collection and basic incident response.

## Architecture

```text
                HTTP Requests
                      |
                      v
                 Nginx :8080
                 Reverse Proxy
                      |
                      v
                 FastAPI :8000
                      |
               +------+------+
               |             |
               v             v
            /health       /metrics
                             |
                             v
                        Prometheus
                          :9090
                             |
                             v
                          Grafana
                          :3001
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Docker | Containerization |
| Docker Compose | Service orchestration |
| Nginx | Reverse proxy and HTTP routing |
| Python / FastAPI | Backend API |
| Prometheus | Metrics collection |
| Grafana | Monitoring dashboards |
| Prometheus Client | Application metrics exporter |

## Features

- HTTP request routing through Nginx.
- API health checks.
- HTTP request counter and response status metrics.
- API response latency monitoring.
- HTTP 500 error simulation.
- P95 latency calculation.
- Metrics visualization in Grafana.
- Service failure simulation and basic incident diagnostics.
- Container log inspection.

## Services

| Service | URL |
|---|---|
| API | http://localhost:8080/ |
| Health Check | http://localhost:8080/health |
| HTTP 500 Test | http://localhost:8080/api/error |
| Application Metrics | http://localhost:8080/metrics |
| Prometheus | http://localhost:9090 |
| Prometheus Targets | http://localhost:9090/targets |
| Grafana | http://localhost:3001 |

Grafana demo credentials:

- Username: `admin`
- Password: `admin`

## Getting Started

### Requirements

- Docker Desktop or Docker Engine
- Docker Compose

### Clone the repository

```bash
git clone https://github.com/XxMilOExX/ngenix-operations-lab.git
cd ngenix-operations-lab
```

### Start the environment

```bash
docker compose up -d --build
```

### Check running containers

```bash
docker compose ps
```

## Monitoring and Diagnostics

View Nginx logs:

```bash
docker compose logs --tail=50 nginx
```

View API logs:

```bash
docker compose logs --tail=50 app
```

Stop and restart the API:

```bash
docker compose stop app
docker compose start app
```

Check API availability:

```bash
curl http://localhost:8080/health
```

## Monitoring Metrics

The application exposes custom Prometheus metrics:

- `http_requests_total` — total HTTP requests grouped by endpoint and status.
- `http_request_duration_seconds` — API response duration histogram.

Example PromQL queries:

**Request rate:**

```promql
sum(rate(http_requests_total[1m]))
```

**HTTP 500 errors:**

```promql
sum(http_requests_total{status="500"})
```

**P95 API latency:**

```promql
histogram_quantile(
  0.95,
  sum by (le) (rate(http_request_duration_seconds_bucket[5m]))
)
```

## Project Goals

This lab demonstrates practical skills relevant to L1 Support, Monitoring and Junior Infrastructure roles:

- Service availability monitoring.
- HTTP status code analysis.
- Latency monitoring.
- Log inspection and troubleshooting.
- Basic incident detection and recovery.
- Docker-based service management.
## Screenshots

### Grafana Monitoring Dashboard
![Grafana Dashboard](screenshots/grafana-dashboard.png)

### Prometheus Targets
![Prometheus Targets](screenshots/prometheus-targets.png)

### Docker Containers
![Docker Containers](screenshots/docker-containers.png)

## Project Status

Educational infrastructure lab. Not intended for production use.
