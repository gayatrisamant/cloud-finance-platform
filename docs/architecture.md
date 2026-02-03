# Architecture

## Overview

Cloud Finance Platform is composed of a FastAPI backend, React frontend, PostgreSQL database, and an Apache Airflow data pipeline. The runtime model targets GitHub Actions with Docker Compose while remaining Kubernetes-ready.

## Backend

- **API layer**: `backend/app/api/routes.py`
- **Service layer**: `backend/app/services/transactions.py`
- **DB abstraction**: `backend/app/db/connection.py`
- **Config**: `CFP_` environment variables are mapped with Pydantic settings.
- **Observability**: request latency logging for every HTTP request.

## Data Pipeline

The Airflow DAG `transactions_etl` performs:

1. Extract CSV from an S3-compatible endpoint.
2. Transform rows into normalized transaction payloads.
3. Load data into PostgreSQL using parameterized SQL.

The DAG is validated in CI by running `airflow dags list` in a container (no scheduler required).

## Frontend

The React UI fetches transactions from the backend and renders a table. The API base URL is injected at runtime via `config.js`, enabling deployment into different environments without rebuilding images.

## CI Runtime

Docker Compose spins up Postgres, backend, and frontend for smoke tests. The CI workflow validates the pipeline, runs unit tests, and tears everything down cleanly.

## Kubernetes

Manifests in `k8s/` include Deployments, Services, Secrets, and a PVC for PostgreSQL. Images are referenced as `cloud-finance-backend:latest` and `cloud-finance-frontend:latest` and should be replaced with registry tags as needed.
