CREATE TABLE IF NOT EXISTS cx_tickets (
    ticket_id VARCHAR(20) PRIMARY KEY,
    created_at TIMESTAMP NOT NULL,
    resolved_at TIMESTAMP,
    agent_name VARCHAR(100) NOT NULL,
    channel VARCHAR(50),
    issue_category VARCHAR(100),
    priority VARCHAR(20),
    status VARCHAR(20),
    csat_score NUMERIC(3, 1),
    nps_score NUMERIC(3, 1),
    resolution_time_mins NUMERIC(10, 2),
    sla_status VARCHAR(20),
    nps_category VARCHAR(20)
);
