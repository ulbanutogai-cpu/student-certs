# Студенттік ХҚКО: анықтамаларға тапсырыс беру жүйесі

СӨЖ № 15, 41-нұсқа. Транскрипт пен оқу анықтамасына электрондық өтініш қабылдайтын сервис.
Стек: Python (Flask), PostgreSQL 16, Docker Compose, GitHub Actions.

## Архитектура

```
Клиент --HTTP:5000--> web (Flask+gunicorn) --backend (internal)--> db (PostgreSQL)
                                                                     |
                                                              pgdata (атаулы том)
backup.sh --> pg_dump --> backups/*.sql.gz
```

## Іске қосу

```bash
cp .env.example .env     # .env ішінде паролді өзгертіңіз
./scripts/deploy.sh
```

## API

| Метод | Жол | Сипаттама |
|---|---|---|
| GET | /health | Қызмет пен ДҚ күйі (200 / 503) |
| POST | /requests | Өтінім жасау: iin, student_id, cert_type (transcript / study_certificate) |
| GET | /requests | Соңғы 100 өтінім |
| PATCH | /requests/<id>/status | Мәртебе: new, in_progress, ready, rejected |

## Тест және линтинг

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -v
flake8 app tests --max-line-length=100
```

## Бэкап және қалпына келтіру

```bash
./scripts/backup.sh
./scripts/restore.sh backups/<файл>.sql.gz
```

## Күйді тексеру

```bash
./scripts/status.sh
```
