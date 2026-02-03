#!/bin/bash
set -euo pipefail

backend_url=${BACKEND_URL:-http://localhost:8000}
frontend_url=${FRONTEND_URL:-http://localhost:3000}

curl -sS "${backend_url}/health" | grep -q '"status"'

curl -sS "${backend_url}/transactions/acc-1000" | grep -q '"transactions"'

curl -sS "${frontend_url}" | grep -q "Cloud Finance Platform"

echo "Smoke tests passed"
