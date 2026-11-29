import os
from contextlib import contextmanager

import psycopg2
from psycopg2.extras import RealDictCursor
from flask import Flask, jsonify, request

from app.validators import is_valid_iin, is_valid_student_id

app = Flask(__name__)

CERT_TYPES = {"transcript", "study_certificate"}
STATUSES = {"new", "in_progress", "ready", "rejected"}


def get_conn():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "db"),
        dbname=os.environ.get("POSTGRES_DB", "certs"),
        user=os.environ.get("POSTGRES_USER", "certs_user"),
        password=os.environ.get("POSTGRES_PASSWORD", ""),
        connect_timeout=3,
    )


@contextmanager
def cursor(dict_rows=False):
    """Транзакцияны бекітіп, байланысты міндетті түрде жабады."""
    conn = get_conn()
    try:
        factory = RealDictCursor if dict_rows else None
        with conn:
            with conn.cursor(cursor_factory=factory) as cur:
                yield cur
    finally:
        conn.close()


@app.get("/health")
def health():
    try:
        get_conn().close()
        return jsonify(status="ok", db="up"), 200
    except Exception as exc:
        app.logger.error("DB health check failed: %s", exc)
        return jsonify(status="error", db="down"), 503


@app.post("/requests")
def create_request():
    data = request.get_json(silent=True) or {}
    iin = data.get("iin", "")
    sid = data.get("student_id", "")
    cert = data.get("cert_type", "")

    if not is_valid_iin(iin):
        return jsonify(error="Invalid IIN"), 400
    if not is_valid_student_id(sid):
        return jsonify(error="Invalid student ID"), 400
    if cert not in CERT_TYPES:
        return jsonify(error="Invalid cert_type"), 400

    with cursor(dict_rows=True) as cur:
        cur.execute(
            "INSERT INTO cert_requests (iin, student_id, cert_type) "
            "VALUES (%s, %s, %s) RETURNING id, status",
            (iin, sid, cert),
        )
        row = cur.fetchone()
    app.logger.info("Request created id=%s type=%s", row["id"], cert)
    return jsonify(row), 201


@app.get("/requests")
def list_requests():
    with cursor(dict_rows=True) as cur:
        cur.execute(
            "SELECT id, student_id, cert_type, status, created_at "
            "FROM cert_requests ORDER BY id DESC LIMIT 100"
        )
        return jsonify(cur.fetchall())


@app.patch("/requests/<int:req_id>/status")
def update_status(req_id):
    status = (request.get_json(silent=True) or {}).get("status")
    if status not in STATUSES:
        return jsonify(error="Invalid status"), 400
    with cursor() as cur:
        cur.execute(
            "UPDATE cert_requests SET status=%s WHERE id=%s", (status, req_id)
        )
        if cur.rowcount == 0:
            return jsonify(error="Not found"), 404
    return jsonify(id=req_id, status=status)
