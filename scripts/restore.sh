#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
set -a; source .env; set +a

FILE="${1:?Қолданылуы: ./scripts/restore.sh backups/файл.sql.gz}"
[ -f "$FILE" ] || { echo "ERROR: файл табылмады: $FILE"; exit 1; }

echo "==> Таза базаны қайта жасау..."
docker compose exec -T db psql -U "$POSTGRES_USER" -d postgres \
  -c "DROP DATABASE IF EXISTS $POSTGRES_DB WITH (FORCE);" \
  -c "CREATE DATABASE $POSTGRES_DB OWNER $POSTGRES_USER;"

echo "==> Дампты қалпына келтіру..."
gunzip -c "$FILE" | docker compose exec -T db psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"

echo "Дайын. Тексеру:"
docker compose exec -T db psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" \
  -c "SELECT COUNT(*) FROM cert_requests;"
