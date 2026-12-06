-- ============================================================
--  Bulk-load the generated visit corpus.
--
--      cd C:/xampp/htdocs/AdvenTour
--      database/seeder/out/*.csv  must exist -- run
--          python database/seeder/generate_visits.py --visits 100000 --seed 20261206
--      then
--          C:/xampp/mysql/bin/mysql.exe --local-infile=1 -u root < database/load.sql
--
--  LOAD DATA LOCAL INFILE, not 100,000 INSERTs: the difference is seconds
--  against minutes. Foreign key checks are off for the load because visits
--  reference visitors that are still being written, and back on at the end --
--  database/queries/verify.sql re-checks the relationships that were skipped.
-- ============================================================
SET NAMES utf8mb4;
USE aventour;

SET FOREIGN_KEY_CHECKS = 0;
SET UNIQUE_CHECKS = 0;
SET autocommit = 0;

TRUNCATE TABLE visit_reasons;
TRUNCATE TABLE visits;
TRUNCATE TABLE visitors;
TRUNCATE TABLE corpus_meta;

LOAD DATA LOCAL INFILE 'database/seeder/out/visitors.csv'
INTO TABLE visitors
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(visitor_id, origin_type, origin_place, age_band, traveller_type,
 acquisition_channel, first_visit_date, last_visit_date, total_visits);

-- days_since_prev is empty on a first visit and must land as NULL, not 0:
-- 0 would mean "came back the same day", which is a different claim.
LOAD DATA LOCAL INFILE 'database/seeder/out/visits.csv'
INTO TABLE visits
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(visit_id, visitor_id, destination_id, visit_date, visit_seq, is_repeat,
 @days_since_prev, dest_visit_seq, party_size, nights_stayed, spend_php,
 rating, revisit_intent, guide_hired, booked_channel, weather_band)
SET days_since_prev = NULLIF(@days_since_prev, '');

LOAD DATA LOCAL INFILE 'database/seeder/out/visit_reasons.csv'
INTO TABLE visit_reasons
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(visit_id, reason);

LOAD DATA LOCAL INFILE 'database/seeder/out/corpus_meta.csv'
INTO TABLE corpus_meta
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(meta_id, seed, visit_count, visitor_count, window_start, window_end,
 generated_at, generator);

COMMIT;
SET autocommit = 1;
SET UNIQUE_CHECKS = 1;
SET FOREIGN_KEY_CHECKS = 1;

SELECT 'visitors' AS loaded, COUNT(*) AS rows_in FROM visitors
UNION ALL SELECT 'visits',        COUNT(*) FROM visits
UNION ALL SELECT 'visit_reasons', COUNT(*) FROM visit_reasons
UNION ALL SELECT 'corpus_meta',   COUNT(*) FROM corpus_meta;
