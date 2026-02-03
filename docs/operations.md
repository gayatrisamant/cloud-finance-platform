# Operations

## Local development

Use Docker Compose to run the full stack:

```sh
docker compose -f docker-compose.ci.yml up -d --build
```

Smoke-test services:

```sh
scripts/ci_smoke_tests.sh
```

Tear down:

```sh
docker compose -f docker-compose.ci.yml down -v
```

## Airflow DAG validation

Validate the DAG without running a scheduler:

```sh
docker run --rm \
  -v "$PWD/data_pipeline/dags:/opt/airflow/dags" \
  apache/airflow:2.8.1 airflow dags list
```

## Kubernetes operations

1. Build and push backend/frontend images to your registry.
2. Update `k8s/backend.yaml` and `k8s/frontend.yaml` with the registry references.
3. Apply manifests in order:

```sh
kubectl apply -f k8s/postgres-secret.yaml
kubectl apply -f k8s/postgres-init-configmap.yaml
kubectl apply -f k8s/postgres.yaml
kubectl apply -f k8s/backend.yaml
kubectl apply -f k8s/frontend.yaml
```
