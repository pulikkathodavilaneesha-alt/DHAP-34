
CREATE TABLE IF NOT EXISTS customer_care_emails (
    id SERIAL PRIMARY KEY,
    subject TEXT,
    sender TEXT,
    receiver TEXT,
    timestamp TEXT,
    message_body TEXT,
    thread_id TEXT,
    email_types TEXT,
    email_status TEXT,
    email_criticality TEXT,
    product_types TEXT,
    agent_effectivity TEXT,
    agent_efficiency TEXT,
    customer_satisfaction DOUBLE PRECISION
);
