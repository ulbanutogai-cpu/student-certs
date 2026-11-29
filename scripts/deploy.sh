#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

[ -f .env ] || { echo "ERROR: .env табылмады. Орындаңыз: cp .env.example .env"; exit 1; }

echo "==> Контейнерлерді құрастыру және іске қосу..."
docker compose up -d --build

echo "==> /health тексеру..."
for i in $(seq 1 20); do
  if curl -fs http://localhost:5000/health > /dev/null; then
    echo "OK: қосымша жұмыс істеп тұр"
    docker compose ps
    exit 0
  fi
  echo "  күту ($i/20)..."
  sleep 3
done

echo "ERROR: қосымша жауап бермеді"
docker compose logs --tail=50 web
exit 1
