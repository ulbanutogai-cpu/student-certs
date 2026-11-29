#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
set -a; source .env; set +a

mkdir -p backups
FILE="backups/certs_$(date +%Y%m%d_%H%M%S).sql.gz"

docker compose exec -T db pg_dump -U "$POSTGRES_USER" "$POSTGRES_DB" | gzip > "$FILE"

echo "Бэкап жасалды: $FILE ($(du -h "$FILE" | cut -f1))"

# 7 күннен ескі бэкаптарды өшіру
find backups -name "*.sql.gz" -mtime +7 -delete
