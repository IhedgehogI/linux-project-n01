#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PORT="18100"

cd "$ROOT_DIR"
docker compose up -d --build --wait --wait-timeout 180 >/dev/null

check_json_field() {
  local domain="$1"
  local path="$2"
  local field="$3"
  local expected="$4"
  local body

  body="$(curl --fail --silent --show-error --noproxy '*' \
    --resolve "${domain}:${PORT}:127.0.0.1" \
    "http://${domain}:${PORT}${path}")"

  python3 - "$field" "$expected" "$body" <<'PY'
import json
import sys

field, expected, raw = sys.argv[1], sys.argv[2], sys.argv[3]
payload = json.loads(raw)
value = payload.get(field)
if str(value) != expected:
    raise SystemExit(f"{field}={value!r} expected={expected!r}")
PY
}

curl --fail --silent --show-error --noproxy '*' \
  --resolve "flask.lab:${PORT}:127.0.0.1" \
  "http://flask.lab:${PORT}/" | grep -q "Scraping Dashboard"

check_json_field "flask.lab" "/health" "app" "flask-dashboard"
check_json_field "django.lab" "/health/" "app" "django-portal"
check_json_field "fastapi.lab" "/health" "app" "fastapi-service"
check_json_field "fastapi.lab" "/api/student" "lab_id" "Project-01"

curl --fail --silent --show-error --noproxy '*' \
  --resolve "fastapi.lab:${PORT}:127.0.0.1" \
  "http://fastapi.lab:${PORT}/docs" | grep -q "Swagger UI"

printf 'verify=ok project=01-linux-project-n01 port=%s\n' "$PORT"
