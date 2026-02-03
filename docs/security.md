# Security

## Secrets management

- Database credentials are supplied via environment variables and Kubernetes Secrets.
- No credentials are hard-coded in application source code.

## Data handling

- SQL statements use parameterized queries to prevent injection.
- The Airflow pipeline sanitizes and normalizes incoming CSV fields before inserts.

## Runtime hardening

- Containers run as non-root where possible (backend image uses a dedicated user).
- CORS configuration is controlled via environment variables for controlled exposure.

## CI hygiene

- The CI workflow spins up isolated containers for testing and tears them down cleanly.
