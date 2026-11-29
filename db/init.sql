CREATE TABLE IF NOT EXISTS cert_requests (
    id SERIAL PRIMARY KEY,
    iin CHAR(12) NOT NULL,
    student_id VARCHAR(8) NOT NULL,
    cert_type VARCHAR(30) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'new',
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);
