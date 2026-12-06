-- ============================================================
--  Post-load integrity checks.
--
--      C:/xampp/mysql/bin/mysql.exe -u root -t < database/queries/verify.sql
--
--  Every check prints a count that must be 0, except the headline tallies at
--  the top. The point of the file is the derived columns: is_repeat,
--  visit_seq, days_since_prev and dest_visit_seq are generated from each
--  visitor's own walk, and if any of them disagrees with the visits table
--  itself the corpus is lying about the one thing it exists to describe.
-- ============================================================
SET NAMES utf8mb4;
USE aventour;

SELECT '--- headline tallies ---' AS ``;

SELECT (SELECT COUNT(*) FROM destinations WHERE is_published = 1) AS destinations,
       (SELECT COUNT(*) FROM visits)        AS visits,
       (SELECT COUNT(*) FROM visitors)      AS visitors,
       (SELECT COUNT(*) FROM visit_reasons) AS reasons,
       (SELECT seed FROM corpus_meta)       AS seed;

SELECT ROUND(100 * SUM(is_repeat) / COUNT(*), 1) AS pct_repeat_visits,
       MIN(visit_date) AS first_visit,
       MAX(visit_date) AS last_visit
  FROM visits;

SELECT '--- every count below must be 0 ---' AS ``;

-- Referential integrity, which the bulk load skipped.
SELECT COUNT(*) AS orphan_visits_no_visitor
  FROM visits v LEFT JOIN visitors t ON t.visitor_id = v.visitor_id
 WHERE t.visitor_id IS NULL;

SELECT COUNT(*) AS orphan_visits_no_destination
  FROM visits v LEFT JOIN destinations d ON d.destination_id = v.destination_id
 WHERE d.destination_id IS NULL;

SELECT COUNT(*) AS orphan_reasons
  FROM visit_reasons r LEFT JOIN visits v ON v.visit_id = r.visit_id
 WHERE v.visit_id IS NULL;

-- The window. Nothing may predate the corpus or postdate "today".
SELECT COUNT(*) AS visits_outside_window
  FROM visits
 WHERE visit_date < '2021-01-01' OR visit_date > '2026-12-06';

SELECT COUNT(*) AS visits_before_visitors_first
  FROM visits v JOIN visitors t ON t.visitor_id = v.visitor_id
 WHERE v.visit_date < t.first_visit_date;

SELECT COUNT(*) AS visitors_with_wrong_first_or_last
  FROM visitors t
  JOIN (SELECT visitor_id, MIN(visit_date) mn, MAX(visit_date) mx, COUNT(*) n
          FROM visits GROUP BY visitor_id) a ON a.visitor_id = t.visitor_id
 WHERE a.mn <> t.first_visit_date
    OR a.mx <> t.last_visit_date
    OR a.n  <> t.total_visits;

-- The derived columns. These are the ones that matter.
SELECT COUNT(*) AS is_repeat_disagrees_with_seq
  FROM visits
 WHERE is_repeat <> (visit_seq > 1);

SELECT COUNT(*) AS first_visit_has_a_gap
  FROM visits WHERE visit_seq = 1 AND days_since_prev IS NOT NULL;

SELECT COUNT(*) AS repeat_visit_missing_gap
  FROM visits WHERE visit_seq > 1 AND days_since_prev IS NULL;

-- visit_seq must be a dense 1..n per visitor, in date order.
SELECT COUNT(*) AS visit_seq_not_dense
  FROM (SELECT visitor_id,
               MAX(visit_seq) AS top,
               COUNT(*)       AS n,
               COUNT(DISTINCT visit_seq) AS distinct_seq
          FROM visits GROUP BY visitor_id) a
 WHERE a.top <> a.n OR a.distinct_seq <> a.n;

-- days_since_prev must equal the real gap to the visitor's previous visit.
SELECT COUNT(*) AS gap_does_not_match_history
  FROM (SELECT v.visit_id,
               v.days_since_prev,
               DATEDIFF(v.visit_date,
                        LAG(v.visit_date) OVER (PARTITION BY v.visitor_id
                                                ORDER BY v.visit_seq)) AS real_gap
          FROM visits v) a
 WHERE a.real_gap IS NOT NULL AND a.days_since_prev <> a.real_gap;

-- dest_visit_seq must count this visitor's visits to THIS destination.
SELECT COUNT(*) AS dest_visit_seq_wrong
  FROM (SELECT v.visit_id, v.dest_visit_seq,
               ROW_NUMBER() OVER (PARTITION BY v.visitor_id, v.destination_id
                                  ORDER BY v.visit_seq) AS real_seq
          FROM visits v) a
 WHERE a.dest_visit_seq <> a.real_seq;

-- Value ranges.
SELECT COUNT(*) AS rating_out_of_range   FROM visits WHERE rating NOT BETWEEN 1 AND 5;
SELECT COUNT(*) AS intent_out_of_range   FROM visits WHERE revisit_intent NOT BETWEEN 1 AND 5;
SELECT COUNT(*) AS party_size_not_sane   FROM visits WHERE party_size < 1 OR party_size > 60;
SELECT COUNT(*) AS zero_spend            FROM visits WHERE spend_php = 0;

-- Registry completeness: every published destination needs its child rows.
SELECT COUNT(*) AS published_without_children
  FROM destinations d
 WHERE d.is_published = 1
   AND ((SELECT COUNT(*) FROM transit_legs    t WHERE t.destination_id = d.destination_id) < 1
     OR (SELECT COUNT(*) FROM etiquette_rules e WHERE e.destination_id = d.destination_id) < 3
     OR (SELECT COUNT(*) FROM local_phrases   p WHERE p.destination_id = d.destination_id) < 2
     OR (SELECT COUNT(*) FROM guides          g WHERE g.destination_id = d.destination_id) < 1
     OR (SELECT COUNT(*) FROM destination_story   s WHERE s.destination_id = d.destination_id) <> 1
     OR (SELECT COUNT(*) FROM destination_logistics l WHERE l.destination_id = d.destination_id) <> 1);

SELECT COUNT(*) AS first_level_units_with_no_destination
  FROM provinces p
 WHERE NOT EXISTS (SELECT 1 FROM destinations d
                    WHERE d.province_id = p.province_id AND d.is_published = 1);

SELECT COUNT(*) AS destinations_missing_from_rollup
  FROM destinations d
  LEFT JOIN dest_retention r ON r.destination_id = d.destination_id
 WHERE d.is_published = 1 AND r.destination_id IS NULL;

-- Coordinates must fall inside the map's projection window.
SELECT COUNT(*) AS coordinates_outside_the_map
  FROM destinations
 WHERE latitude  NOT BETWEEN 4.2 AND 10.5
    OR longitude NOT BETWEEN 119.2 AND 126.8;

-- A submission must never be served as a published destination.
SELECT COUNT(*) AS submissions_leaked_into_atlas
  FROM submissions s JOIN destinations d ON d.name = s.name
 WHERE s.status = 'PENDING' AND d.is_published = 1;

SELECT '--- shape, for eyeballing ---' AS ``;

SELECT loyalty_tier, COUNT(*) AS destinations,
       ROUND(AVG(return_rate) * 100, 1) AS avg_return_pct,
       ROUND(AVG(avg_rating), 2)        AS avg_rating
  FROM dest_retention GROUP BY loyalty_tier
 ORDER BY avg_return_pct DESC;

SELECT total_visits AS trips_by_one_visitor, COUNT(*) AS visitors
  FROM visitors GROUP BY total_visits ORDER BY total_visits LIMIT 12;
