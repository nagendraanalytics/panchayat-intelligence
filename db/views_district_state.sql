DROP MATERIALIZED VIEW IF EXISTS mv_subject_district_summary CASCADE;
DROP MATERIALIZED VIEW IF EXISTS mv_district_summary CASCADE;
DROP MATERIALIZED VIEW IF EXISTS mv_state_summary CASCADE;

CREATE MATERIALIZED VIEW mv_district_summary AS
WITH latest AS (
    SELECT gs.*, g.state_code, g.district_code,
           COALESCE(g.district_name, g.district_code) AS district_name
    FROM gp_score gs
    JOIN gp g USING (gp_code)
    WHERE gs.cycle_year = (SELECT MAX(cycle_year) FROM gp_score)
)
SELECT
    state_code,
    district_code,
    district_name,
    COUNT(*) AS gp_count,
    ROUND(AVG(performance_composite)::numeric, 2) AS avg_performance,
    ROUND(AVG(status_composite)::numeric, 2) AS avg_status,
    ROUND(AVG(improvement_composite)::numeric, 2) AS avg_improvement,
    COUNT(*) FILTER (WHERE class_band = 'Excellent') AS excellent_count,
    COUNT(*) FILTER (WHERE class_band = 'Good') AS good_count,
    COUNT(*) FILTER (WHERE class_band = 'Moderate') AS moderate_count,
    COUNT(*) FILTER (WHERE class_band = 'Poor') AS poor_count,
    COUNT(*) FILTER (WHERE quadrant = 'Leader') AS leader_count,
    COUNT(*) FILTER (WHERE quadrant = 'Rising') AS rising_count,
    COUNT(*) FILTER (WHERE quadrant = 'Stagnant') AS stagnant_count,
    COUNT(*) FILTER (WHERE quadrant = 'Lagging') AS lagging_count,
    MAX(cycle_year) AS cycle_year
FROM latest
GROUP BY state_code, district_code, district_name;

CREATE UNIQUE INDEX IF NOT EXISTS idx_mv_district_pk ON mv_district_summary (state_code, district_code);

CREATE MATERIALIZED VIEW mv_state_summary AS
SELECT
    state_code,
    COUNT(*) AS gp_count,
    COUNT(DISTINCT district_code) AS district_count,
    ROUND(AVG(avg_performance)::numeric, 2) AS avg_performance,
    ROUND(AVG(avg_status)::numeric, 2) AS avg_status,
    ROUND(AVG(avg_improvement)::numeric, 2) AS avg_improvement,
    SUM(excellent_count) AS excellent_count,
    SUM(good_count) AS good_count,
    SUM(moderate_count) AS moderate_count,
    SUM(poor_count) AS poor_count
FROM mv_district_summary
GROUP BY state_code;

CREATE UNIQUE INDEX IF NOT EXISTS idx_mv_state_pk ON mv_state_summary (state_code);

CREATE MATERIALIZED VIEW mv_subject_district_summary AS
SELECT
    g.state_code,
    g.district_code,
    COALESCE(g.district_name, g.district_code) AS district_name,
    a.subject_no,
    a.tier,
    ROUND(AVG(a.status_score)::numeric, 2) AS avg_score,
    ROUND(AVG(a.improvement)::numeric, 2) AS avg_improvement,
    COUNT(*) AS gp_count
FROM assessment a
JOIN gp g USING (gp_code)
WHERE a.cycle_year = (SELECT MAX(cycle_year) FROM assessment)
GROUP BY g.state_code, g.district_code, g.district_name, a.subject_no, a.tier;

CREATE INDEX IF NOT EXISTS idx_mv_subject_district
    ON mv_subject_district_summary (state_code, district_code, subject_no);

CREATE OR REPLACE FUNCTION refresh_analytics_views() RETURNS void AS $$
BEGIN
    REFRESH MATERIALIZED VIEW CONCURRENTLY mv_district_summary;
    REFRESH MATERIALIZED VIEW CONCURRENTLY mv_state_summary;
    REFRESH MATERIALIZED VIEW mv_subject_district_summary;
END;
$$ LANGUAGE plpgsql;
