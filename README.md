# Cloud Finance Platform

Cloud Finance Platform is a production-ready, cloud-native application designed to run end-to-end inside GitHub Actions using Docker Compose while remaining Kubernetes-ready for real environments.

## Architecture

- **Backend**: FastAPI microservice with clean architecture layers (API, service, DB abstraction).
- **Frontend**: React + Vite UI served by NGINX with runtime-configurable API base URL.
- **Database**: PostgreSQL seeded with sample transactions.
- **Data Pipeline**: Apache Airflow DAG that extracts CSV data from an S3-compatible endpoint, transforms it, and loads it into PostgreSQL.
- **CI Runtime**: Docker Compose for full-stack CI execution, plus Airflow DAG validation.
- **Orchestration**: Kubernetes manifests for backend, frontend, and PostgreSQL.

## Repository layout

```
backend/            FastAPI service
frontend/           React UI
data_pipeline/      Airflow DAGs
k8s/                Kubernetes manifests
scripts/            CI helper scripts
```

## Running in CI (GitHub Actions)

The workflow `.github/workflows/ci.yml` performs:

1. Backend unit tests.
2. Airflow DAG validation via containerized `airflow dags list`.
3. Docker Compose build and startup (`docker-compose.ci.yml`).
4. Smoke tests against live backend and frontend.
5. Clean teardown of services.

## Environment configuration

Backend settings are controlled via `CFP_`-prefixed environment variables:

- `CFP_DB_HOST`
- `CFP_DB_PORT`
- `CFP_DB_NAME`
- `CFP_DB_USER`
- `CFP_DB_PASSWORD`
- `CFP_CORS_ORIGINS` (JSON list)

Frontend uses `API_BASE_URL` at runtime to locate the backend.

## Kubernetes deployment

Apply manifests in `k8s/`:

```sh
kubectl apply -f k8s/postgres-secret.yaml
kubectl apply -f k8s/postgres-init-configmap.yaml
kubectl apply -f k8s/postgres.yaml
kubectl apply -f k8s/backend.yaml
kubectl apply -f k8s/frontend.yaml
```

Build and push container images before applying manifests, or replace the image references with your registry paths.

## Documentation

See `docs/architecture.md`, `docs/security.md`, and `docs/operations.md` for deeper details.
