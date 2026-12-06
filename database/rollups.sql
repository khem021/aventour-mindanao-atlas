-- ============================================================
--  Materialise the repeat-visitation analytics.
--
--      C:/xampp/mysql/bin/mysql.exe -u root < database/rollups.sql
--
--  Run after every load.sql. A page must never aggregate 100,000 rows: the
--  dashboard reads these tables, which are small enough to scan whole.
--
--  "Return rate" here means the share of a destination's visitors who had
--  already been to THAT destination before -- dest_visit_seq > 1 -- not the
--  share who had travelled anywhere before. The second number is easy to
--  produce and tells you nothing about the place.
-- ============================================================
SET NAMES utf8mb4;
USE aventour;

TRUNCATE TABLE dest_cohort_retention;
TRUNCATE TABLE dest_origin_mix;
TRUNCATE TABLE dest_reason_mix;
TRUNCATE TABLE dest_month_traffic;
TRUNCATE TABLE dest_retention;
TRUNCATE TABLE province_retention;
TRUNCATE TABLE region_retention;
TRUNCATE TABLE corpus_headline;

-- ---------------------------------------------------------------- per month
INSERT INTO dest_month_traffic
    (destination_id, ym, month_num, visits, repeat_visits, unique_visitors, avg_spend)
SELECT v.destination_id,
       DATE_FORMAT(v.visit_date, '%Y-%m'),
       MONTH(v.visit_date),
       COUNT(*),
       SUM(v.dest_visit_seq > 1),
       COUNT(DISTINCT v.visitor_id),
       AVG(v.spend_php)
  FROM visits v
 GROUP BY v.destination_id, DATE_FORMAT(v.visit_date, '%Y-%m'), MONTH(v.visit_date);

-- ------------------------------------------------------------- reason mix
-- Split first-visit from repeat-visit reasons. The comparison between the two
-- is the whole answer to "why do they come back": people arrive for the
-- scenery and return for the welcome, the price and the food.
INSERT INTO dest_reason_mix (destination_id, visit_kind, reason, n, share)
SELECT x.destination_id, x.visit_kind, x.reason, x.n,
       x.n / SUM(x.n) OVER (PARTITION BY x.destination_id, x.visit_kind)
  FROM (SELECT v.destination_id,
               IF(v.dest_visit_seq > 1, 'Repeat', 'First') AS visit_kind,
               r.reason,
               COUNT(*) AS n
          FROM visit_reasons r
          JOIN visits v ON v.visit_id = r.visit_id
         GROUP BY v.destination_id, visit_kind, r.reason) x;

-- ------------------------------------------------------------- origin mix
INSERT INTO dest_origin_mix (destination_id, visit_kind, origin_type, n, share)
SELECT x.destination_id, x.visit_kind, x.origin_type, x.n,
       x.n / SUM(x.n) OVER (PARTITION BY x.destination_id, x.visit_kind)
  FROM (SELECT v.destination_id,
               IF(v.dest_visit_seq > 1, 'Repeat', 'First') AS visit_kind,
               t.origin_type,
               COUNT(*) AS n
          FROM visits v
          JOIN visitors t ON t.visitor_id = v.visitor_id
         GROUP BY v.destination_id, visit_kind, t.origin_type) x;

-- --------------------------------------------------------- cohort retention
-- Of the people whose FIRST visit to this destination fell in quarter Q, what
-- share had come back by N months later. This is the only honest way to
-- compare a 2021 cohort with a 2025 one, which has had less time to return.
INSERT INTO dest_cohort_retention
    (destination_id, cohort, months_since, cohort_size, returned, retention)
SELECT f.destination_id,
       f.cohort,
       m.months_since,
       COUNT(DISTINCT f.visitor_id),
       COUNT(DISTINCT CASE WHEN r.visitor_id IS NOT NULL THEN f.visitor_id END),
       COUNT(DISTINCT CASE WHEN r.visitor_id IS NOT NULL THEN f.visitor_id END)
           / COUNT(DISTINCT f.visitor_id)
  FROM (
        SELECT destination_id, visitor_id,
               CONCAT(YEAR(MIN(visit_date)), '-Q', QUARTER(MIN(visit_date))) AS cohort,
               MIN(visit_date) AS first_at
          FROM visits
         GROUP BY destination_id, visitor_id
       ) f
  JOIN (SELECT 3 AS months_since UNION ALL SELECT 6 UNION ALL SELECT 12
        UNION ALL SELECT 24 UNION ALL SELECT 36) m
  LEFT JOIN visits r
         ON r.destination_id = f.destination_id
        AND r.visitor_id     = f.visitor_id
        AND r.visit_date      > f.first_at
        AND r.visit_date     <= f.first_at + INTERVAL m.months_since MONTH
 GROUP BY f.destination_id, f.cohort, m.months_since;

-- ------------------------------------------------------- per destination
INSERT INTO dest_retention
    (destination_id, total_visits, unique_visitors, returning_visitors, return_rate,
     repeat_visit_share, avg_visits_per_visitor, median_gap_days, avg_rating,
     first_visit_rating, repeat_visit_rating, avg_spend, avg_revisit_intent,
     guide_hire_rate, peak_month, trough_month, loyalty_tier, rank_overall)
SELECT  s.destination_id,
        s.total_visits,
        s.unique_visitors,
        s.returning_visitors,
        s.returning_visitors / s.unique_visitors,
        s.repeat_visits / s.total_visits,
        s.total_visits / s.unique_visitors,
        s.median_gap_days,
        s.avg_rating,
        s.first_visit_rating,
        s.repeat_visit_rating,
        s.avg_spend,
        s.avg_revisit_intent,
        s.guide_hire_rate,
        s.peak_month,
        s.trough_month,
        -- Tiers are cut on the return rate, which is the metric the atlas is
        -- actually about. A Magnet is not necessarily the best place; it is
        -- the place people go back to.
        CASE WHEN s.returning_visitors / s.unique_visitors >= 0.40 THEN 'Magnet'
             WHEN s.returning_visitors / s.unique_visitors >= 0.28 THEN 'Strong Return'
             WHEN s.returning_visitors / s.unique_visitors >= 0.15 THEN 'Steady'
             ELSE 'One-and-Done' END,
        RANK() OVER (ORDER BY s.returning_visitors / s.unique_visitors DESC,
                              s.total_visits DESC)
FROM (
    SELECT v.destination_id,
           COUNT(*)                        AS total_visits,
           COUNT(DISTINCT v.visitor_id)    AS unique_visitors,
           COUNT(DISTINCT CASE WHEN v.dest_visit_seq > 1 THEN v.visitor_id END)
                                           AS returning_visitors,
           SUM(v.dest_visit_seq > 1)       AS repeat_visits,
           AVG(v.rating)                   AS avg_rating,
           AVG(CASE WHEN v.dest_visit_seq = 1 THEN v.rating END) AS first_visit_rating,
           AVG(CASE WHEN v.dest_visit_seq > 1 THEN v.rating END) AS repeat_visit_rating,
           AVG(v.spend_php)                AS avg_spend,
           AVG(v.revisit_intent)           AS avg_revisit_intent,
           AVG(v.guide_hired)              AS guide_hire_rate,
           -- Filled in below: a correlated subquery cannot sit inside a
           -- derived table here, and the gap needs a window function.
           NULL                            AS median_gap_days,
           (SELECT MONTH(m.visit_date) FROM visits m
             WHERE m.destination_id = v.destination_id
             GROUP BY MONTH(m.visit_date) ORDER BY COUNT(*) DESC, MONTH(m.visit_date)
             LIMIT 1)                      AS peak_month,
           (SELECT MONTH(m.visit_date) FROM visits m
             WHERE m.destination_id = v.destination_id
             GROUP BY MONTH(m.visit_date) ORDER BY COUNT(*) ASC, MONTH(m.visit_date)
             LIMIT 1)                      AS trough_month
      FROM visits v
     GROUP BY v.destination_id
) s;

-- The typical gap between two visits BY THE SAME PERSON TO THIS DESTINATION.
-- visits.days_since_prev is the gap since their previous trip anywhere, which
-- is a different and much shorter number; using it here would claim people
-- return to Tinuy-an far sooner than they actually do. One pass over the
-- window function, then a join -- MariaDB will not correlate a derived table
-- with the outer query, so this cannot be done inline above.
UPDATE dest_retention r
  JOIN (
        SELECT destination_id, AVG(gap) AS avg_gap
          FROM (SELECT destination_id,
                       DATEDIFF(visit_date,
                                LAG(visit_date) OVER (PARTITION BY visitor_id, destination_id
                                                      ORDER BY visit_date)) AS gap
                  FROM visits) g
         WHERE gap IS NOT NULL
         GROUP BY destination_id
       ) a ON a.destination_id = r.destination_id
   SET r.median_gap_days = ROUND(a.avg_gap);

-- ---------------------------------------------------------------- headline
-- The KPI strip. Computed once here, from the full table, so no page view
-- ever has to. return_visitors counts a person once if they went back to any
-- single destination at least twice -- dest_visit_seq > 1 -- which is a
-- stricter and more useful number than "has travelled more than once".
INSERT INTO corpus_headline
    (headline_id, visits, visitors, repeat_visits, repeat_visit_share,
     return_visitors, return_rate, mean_gap_days, avg_rating, avg_spend,
     avg_party_size, guide_hire_rate, destinations, first_visit, last_visit)
SELECT 1,
       COUNT(*),
       COUNT(DISTINCT v.visitor_id),
       SUM(v.dest_visit_seq > 1),
       SUM(v.dest_visit_seq > 1) / COUNT(*),
       COUNT(DISTINCT CASE WHEN v.dest_visit_seq > 1 THEN v.visitor_id END),
       COUNT(DISTINCT CASE WHEN v.dest_visit_seq > 1 THEN v.visitor_id END)
           / COUNT(DISTINCT v.visitor_id),
       0,
       AVG(v.rating),
       AVG(v.spend_php),
       AVG(v.party_size),
       AVG(v.guide_hired),
       COUNT(DISTINCT v.destination_id),
       MIN(v.visit_date),
       MAX(v.visit_date)
  FROM visits v;

-- The typical wait before somebody comes back to the same place. Same reason
-- as dest_retention.median_gap_days: the window function cannot sit inside
-- the aggregate above.
UPDATE corpus_headline h
  JOIN (
        SELECT AVG(gap) AS avg_gap
          FROM (SELECT DATEDIFF(visit_date,
                                LAG(visit_date) OVER (PARTITION BY visitor_id, destination_id
                                                      ORDER BY visit_date)) AS gap
                  FROM visits) g
         WHERE gap IS NOT NULL
       ) a
   SET h.mean_gap_days = ROUND(a.avg_gap)
 WHERE h.headline_id = 1;

-- -------------------------------------------------------- province / region
INSERT INTO province_retention
    (province_id, total_visits, unique_visitors, returning_visitors,
     return_rate, repeat_visit_share, avg_rating, avg_spend, destinations)
SELECT d.province_id, COUNT(*), COUNT(DISTINCT v.visitor_id),
       COUNT(DISTINCT CASE WHEN v.dest_visit_seq > 1 THEN v.visitor_id END),
       COUNT(DISTINCT CASE WHEN v.dest_visit_seq > 1 THEN v.visitor_id END)
           / COUNT(DISTINCT v.visitor_id),
       SUM(v.dest_visit_seq > 1) / COUNT(*),
       AVG(v.rating), AVG(v.spend_php),
       COUNT(DISTINCT v.destination_id)
  FROM visits v JOIN destinations d ON d.destination_id = v.destination_id
 GROUP BY d.province_id;

INSERT INTO region_retention
    (region_id, total_visits, unique_visitors, returning_visitors,
     return_rate, repeat_visit_share, avg_rating, avg_spend, destinations)
SELECT d.region_id, COUNT(*), COUNT(DISTINCT v.visitor_id),
       COUNT(DISTINCT CASE WHEN v.dest_visit_seq > 1 THEN v.visitor_id END),
       COUNT(DISTINCT CASE WHEN v.dest_visit_seq > 1 THEN v.visitor_id END)
           / COUNT(DISTINCT v.visitor_id),
       SUM(v.dest_visit_seq > 1) / COUNT(*),
       AVG(v.rating), AVG(v.spend_php),
       COUNT(DISTINCT v.destination_id)
  FROM visits v JOIN destinations d ON d.destination_id = v.destination_id
 GROUP BY d.region_id;

SELECT 'dest_retention' AS rollup, COUNT(*) AS rows_in FROM dest_retention
UNION ALL SELECT 'dest_month_traffic',    COUNT(*) FROM dest_month_traffic
UNION ALL SELECT 'dest_reason_mix',       COUNT(*) FROM dest_reason_mix
UNION ALL SELECT 'dest_origin_mix',       COUNT(*) FROM dest_origin_mix
UNION ALL SELECT 'dest_cohort_retention', COUNT(*) FROM dest_cohort_retention
UNION ALL SELECT 'province_retention',    COUNT(*) FROM province_retention
UNION ALL SELECT 'region_retention',      COUNT(*) FROM region_retention
UNION ALL SELECT 'corpus_headline',       COUNT(*) FROM corpus_headline;
