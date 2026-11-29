#!/usr/bin/env bash
cd "$(dirname "$0")/.."

echo "=== Контейнерлер ==="
docker compose ps
echo
echo "=== Ресурстар ==="
docker stats --no-stream
echo
echo "=== /health ==="
curl -s -w "\nHTTP код: %{http_code}\n" http://localhost:5000/health
echo
echo "=== Соңғы қателер (web) ==="
docker compose logs --tail=200 web | grep -iE "error|exception" || echo "қате жоқ"
