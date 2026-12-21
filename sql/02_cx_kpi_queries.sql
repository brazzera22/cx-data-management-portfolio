-- 1. Ringkasan KPI Utama (Total Tiket, Rata-rata CSAT, NPS, & SLA Compliance)
SELECT
    COUNT(ticket_id) AS total_tickets,
    ROUND(AVG(csat_score), 2) AS avg_csat,
    ROUND(
        (COUNT(*) FILTER (WHERE nps_category = 'Promoter') * 100.0 / NULLIF(COUNT(nps_category), 0)) -
        (COUNT(*) FILTER (WHERE nps_category = 'Detractor') * 100.0 / NULLIF(COUNT(nps_category), 0)),
        2
    ) AS nps_score,
    ROUND(
        COUNT(*) FILTER (WHERE sla_status = 'Met') * 100.0 /
        NULLIF(COUNT(*) FILTER (WHERE sla_status IN ('Met', 'Breached')), 0),
        2
    ) AS sla_compliance_pct
FROM cx_tickets;

-- 2. Performa KPI per Agen (Individual Performance)
SELECT
    agent_name,
    COUNT(ticket_id) AS total_handled,
    ROUND(AVG(resolution_time_mins), 2) AS avg_resolution_mins,
    ROUND(AVG(csat_score), 2) AS avg_csat,
    COUNT(*) FILTER (WHERE sla_status = 'Met') AS sla_met,
    COUNT(*) FILTER (WHERE sla_status = 'Breached') AS sla_breached
FROM cx_tickets
GROUP BY agent_name
ORDER BY avg_csat DESC NULLS LAST;

-- 3. Distribusi Tiket Berdasarkan Kategori Masalah & Channel
SELECT
    issue_category,
    channel,
    COUNT(ticket_id) AS ticket_volume
FROM cx_tickets
GROUP BY issue_category, channel
ORDER BY ticket_volume DESC;
