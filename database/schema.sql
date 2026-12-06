-- ============================================================================
--  AvenTour - Mindanao Adventure & Cultural Atlas
--  MySQL 8 schema.   Run:  mysql -u root < database/schema.sql
--
--  Two halves live here:
--    1. the ATLAS  - curated and real: geography, destinations, stories,
--       logistics, etiquette, phrases, community guides, road circuits.
--    2. the CORPUS - generated and synthetic: visitors, visits, visit reasons.
--       100,000 visit rows whose purpose is to answer "where do the tourists
--       keep coming back, and why". Real dimensions, invented people.
--
--  No row in the corpus represents a real individual. See README.md.
--
--  Map projection, used everywhere a pin or an outline is drawn:
--      x = (longitude - 119.4) * 130
--      y = (10.3 - latitude)  * 130
--  which puts the whole of Mindanao including the Sulu archipelago inside a
--  950 x 780 viewBox. Latitude and longitude are the only stored geometry;
--  pixel coordinates are derived at render time so there is one source of truth.
-- ============================================================================
SET NAMES utf8mb4;

DROP DATABASE IF EXISTS aventour;
CREATE DATABASE aventour CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE aventour;

-- ===========================================================================
--  PART 1 - GEOGRAPHY (PSA PSGC)
-- ===========================================================================

CREATE TABLE regions (
    region_id     TINYINT UNSIGNED NOT NULL,
    slug          VARCHAR(48)      NOT NULL,
    psgc_code     CHAR(10)         NOT NULL,
    name          VARCHAR(80)      NOT NULL,
    roman_numeral VARCHAR(12)      NULL,
    short_name    VARCHAR(32)      NOT NULL,
    seat          VARCHAR(80)      NOT NULL,
    blurb         VARCHAR(500)     NOT NULL,
    svg_path      TEXT             NULL,
    label_x       SMALLINT         NULL,
    label_y       SMALLINT         NULL,
    map_fill      CHAR(7)          NOT NULL DEFAULT '#CBE0D6',
    sort_order    TINYINT UNSIGNED NOT NULL DEFAULT 0,
    PRIMARY KEY (region_id),
    UNIQUE KEY uq_regions_slug (slug),
    UNIQUE KEY uq_regions_psgc (psgc_code)
) ENGINE = InnoDB;

-- Provinces plus the cities that run their own tourism office and behave as a
-- first-level unit (Davao City, Cotabato City, Isabela City, Zamboanga City).
CREATE TABLE provinces (
    province_id  SMALLINT UNSIGNED NOT NULL AUTO_INCREMENT,
    region_id    TINYINT UNSIGNED  NOT NULL,
    slug         VARCHAR(64)       NOT NULL,
    psgc_code    CHAR(10)          NOT NULL,
    name         VARCHAR(80)       NOT NULL,
    capital      VARCHAR(80)       NOT NULL,
    unit_type    ENUM('Province','Highly Urbanised City','Independent City')
                 NOT NULL DEFAULT 'Province',
    -- How hard the province is to reach at all. 5 = jet airport in province,
    -- 1 = ferry plus habal-habal. Shown as an advisory and read by the
    -- generator as a traffic and return-propensity multiplier.
    access_score TINYINT UNSIGNED  NOT NULL DEFAULT 3,
    gateway      VARCHAR(160)      NOT NULL,
    blurb        VARCHAR(500)      NOT NULL,
    PRIMARY KEY (province_id),
    UNIQUE KEY uq_provinces_slug (slug),
    UNIQUE KEY uq_provinces_psgc (psgc_code),
    KEY ix_provinces_region (region_id),
    CONSTRAINT fk_provinces_region FOREIGN KEY (region_id) REFERENCES regions (region_id)
) ENGINE = InnoDB;

-- Only the cities and municipalities that host a destination.
CREATE TABLE municipalities (
    muncity_id  SMALLINT UNSIGNED NOT NULL AUTO_INCREMENT,
    province_id SMALLINT UNSIGNED NOT NULL,
    slug        VARCHAR(90)       NOT NULL,
    name        VARCHAR(100)      NOT NULL,
    unit_type   ENUM('City','Municipality') NOT NULL DEFAULT 'Municipality',
    PRIMARY KEY (muncity_id),
    UNIQUE KEY uq_muncity_slug (slug),
    KEY ix_muncity_province (province_id),
    CONSTRAINT fk_muncity_province FOREIGN KEY (province_id) REFERENCES provinces (province_id)
) ENGINE = InnoDB;

-- ===========================================================================
--  PART 2 - THE ATLAS
-- ===========================================================================

CREATE TABLE destinations (
    destination_id SMALLINT UNSIGNED NOT NULL AUTO_INCREMENT,
    slug           VARCHAR(100)      NOT NULL,
    name           VARCHAR(160)      NOT NULL,
    muncity_id     SMALLINT UNSIGNED NOT NULL,
    province_id    SMALLINT UNSIGNED NOT NULL,
    region_id      TINYINT UNSIGNED  NOT NULL,
    tier           ENUM('Famous Icon','Hidden Gem') NOT NULL,
    category       ENUM('Nature & Eco','Heritage & History','Indigenous Culture',
                        'Adventure & Sport','Food & Market','Faith & Pilgrimage')
                   NOT NULL,
    summary        VARCHAR(500)      NOT NULL,
    fee_label      VARCHAR(90)       NOT NULL,
    fee_min        SMALLINT UNSIGNED NOT NULL DEFAULT 0,
    signal_label   VARCHAR(90)       NOT NULL,
    signal_good    TINYINT(1)        NOT NULL DEFAULT 1,
    difficulty     ENUM('Easy','Moderate','Strenuous','Expedition')
                   NOT NULL DEFAULT 'Easy',
    duration_hint  VARCHAR(60)       NOT NULL DEFAULT 'Half day',
    latitude       DECIMAL(8,5)      NOT NULL,
    longitude      DECIMAL(8,5)      NOT NULL,
    hero_image_url VARCHAR(400)      NOT NULL DEFAULT '',
    gradient       VARCHAR(80)       NOT NULL DEFAULT 'from-emerald-900 to-teal-700',
    -- Curated judgement calls the visit generator reads. traffic_weight is
    -- relative annual footfall; return_propensity is how strongly the place
    -- earns a second trip (accessibility, value, depth, hospitality).
    traffic_weight SMALLINT UNSIGNED NOT NULL DEFAULT 100,
    return_propensity TINYINT UNSIGNED NOT NULL DEFAULT 50,
    -- Comma-separated month numbers that are in season, and the one festival
    -- month that spikes hardest, if any.
    peak_months    VARCHAR(40)       NOT NULL DEFAULT '1,2,3,4,5,11,12',
    festival_month TINYINT UNSIGNED  NULL,
    festival_name  VARCHAR(120)      NULL,
    is_published   TINYINT(1)        NOT NULL DEFAULT 1,
    PRIMARY KEY (destination_id),
    UNIQUE KEY uq_dest_slug (slug),
    KEY ix_dest_filter (region_id, tier, category),
    KEY ix_dest_province (province_id),
    KEY ix_dest_muncity (muncity_id),
    KEY ix_dest_tier (tier),
    FULLTEXT KEY ft_dest (name, summary),
    CONSTRAINT fk_dest_muncity  FOREIGN KEY (muncity_id)  REFERENCES municipalities (muncity_id),
    CONSTRAINT fk_dest_province FOREIGN KEY (province_id) REFERENCES provinces (province_id),
    CONSTRAINT fk_dest_region   FOREIGN KEY (region_id)   REFERENCES regions (region_id)
) ENGINE = InnoDB;

-- Tab 1 of the deep dive: where the name comes from, whose land it is,
-- when to stand there.
CREATE TABLE destination_story (
    destination_id SMALLINT UNSIGNED NOT NULL,
    origin         TEXT              NOT NULL,
    heritage       TEXT              NOT NULL,
    best_time      VARCHAR(400)      NOT NULL,
    PRIMARY KEY (destination_id),
    CONSTRAINT fk_story_dest FOREIGN KEY (destination_id)
        REFERENCES destinations (destination_id) ON DELETE CASCADE
) ENGINE = InnoDB;

-- Tab 2: the jump-off hub, what the gates charge, whether cash is the only way.
CREATE TABLE destination_logistics (
    destination_id SMALLINT UNSIGNED NOT NULL,
    hub            VARCHAR(200)      NOT NULL,
    fees_detail    VARCHAR(600)      NOT NULL,
    cash_status    VARCHAR(500)      NOT NULL,
    PRIMARY KEY (destination_id),
    CONSTRAINT fk_log_dest FOREIGN KEY (destination_id)
        REFERENCES destinations (destination_id) ON DELETE CASCADE
) ENGINE = InnoDB;

CREATE TABLE transit_legs (
    leg_id         MEDIUMINT UNSIGNED NOT NULL AUTO_INCREMENT,
    destination_id SMALLINT UNSIGNED  NOT NULL,
    seq            TINYINT UNSIGNED   NOT NULL,
    mode           VARCHAR(220)       NOT NULL,
    duration       VARCHAR(90)        NOT NULL,
    fare_label     VARCHAR(90)        NOT NULL,
    fare_min       SMALLINT UNSIGNED  NOT NULL DEFAULT 0,
    fare_max       SMALLINT UNSIGNED  NOT NULL DEFAULT 0,
    PRIMARY KEY (leg_id),
    UNIQUE KEY uq_leg_seq (destination_id, seq),
    CONSTRAINT fk_leg_dest FOREIGN KEY (destination_id)
        REFERENCES destinations (destination_id) ON DELETE CASCADE
) ENGINE = InnoDB;

CREATE TABLE etiquette_rules (
    rule_id        MEDIUMINT UNSIGNED NOT NULL AUTO_INCREMENT,
    destination_id SMALLINT UNSIGNED  NOT NULL,
    seq            TINYINT UNSIGNED   NOT NULL,
    rule           VARCHAR(500)       NOT NULL,
    PRIMARY KEY (rule_id),
    UNIQUE KEY uq_rule_seq (destination_id, seq),
    CONSTRAINT fk_rule_dest FOREIGN KEY (destination_id)
        REFERENCES destinations (destination_id) ON DELETE CASCADE
) ENGINE = InnoDB;

CREATE TABLE local_phrases (
    phrase_id      MEDIUMINT UNSIGNED NOT NULL AUTO_INCREMENT,
    destination_id SMALLINT UNSIGNED  NOT NULL,
    seq            TINYINT UNSIGNED   NOT NULL,
    language       VARCHAR(80)        NOT NULL,
    phrase         VARCHAR(160)       NOT NULL,
    meaning        VARCHAR(200)       NOT NULL,
    phonetic       VARCHAR(200)       NOT NULL,
    PRIMARY KEY (phrase_id),
    UNIQUE KEY uq_phrase_seq (destination_id, seq),
    CONSTRAINT fk_phrase_dest FOREIGN KEY (destination_id)
        REFERENCES destinations (destination_id) ON DELETE CASCADE
) ENGINE = InnoDB;

-- Community guides, cooperatives and MSMEs. Contact is an office or a desk,
-- never a named private individual's number.
CREATE TABLE guides (
    guide_id        MEDIUMINT UNSIGNED NOT NULL AUTO_INCREMENT,
    destination_id  SMALLINT UNSIGNED  NOT NULL,
    seq             TINYINT UNSIGNED   NOT NULL,
    name            VARCHAR(200)       NOT NULL,
    role            VARCHAR(220)       NOT NULL,
    contact         VARCHAR(220)       NOT NULL,
    is_lgu_verified TINYINT(1)         NOT NULL DEFAULT 1,
    PRIMARY KEY (guide_id),
    UNIQUE KEY uq_guide_seq (destination_id, seq),
    CONSTRAINT fk_guide_dest FOREIGN KEY (destination_id)
        REFERENCES destinations (destination_id) ON DELETE CASCADE
) ENGINE = InnoDB;

-- Multi-day road and island circuits drawn as a dashed line on the atlas.
CREATE TABLE circuits (
    circuit_id TINYINT UNSIGNED NOT NULL AUTO_INCREMENT,
    slug       VARCHAR(80)      NOT NULL,
    name       VARCHAR(160)     NOT NULL,
    region_id  TINYINT UNSIGNED NOT NULL,
    days       TINYINT UNSIGNED NOT NULL,
    summary    VARCHAR(400)     NOT NULL,
    overview   TEXT             NOT NULL,
    PRIMARY KEY (circuit_id),
    UNIQUE KEY uq_circuit_slug (slug),
    KEY ix_circuit_region (region_id),
    CONSTRAINT fk_circuit_region FOREIGN KEY (region_id) REFERENCES regions (region_id)
) ENGINE = InnoDB;

CREATE TABLE circuit_stops (
    stop_id        SMALLINT UNSIGNED NOT NULL AUTO_INCREMENT,
    circuit_id     TINYINT UNSIGNED  NOT NULL,
    seq            TINYINT UNSIGNED  NOT NULL,
    destination_id SMALLINT UNSIGNED NULL,
    label          VARCHAR(200)      NOT NULL,
    note           VARCHAR(400)      NOT NULL,
    PRIMARY KEY (stop_id),
    UNIQUE KEY uq_stop_seq (circuit_id, seq),
    KEY ix_stop_dest (destination_id),
    CONSTRAINT fk_stop_circuit FOREIGN KEY (circuit_id)
        REFERENCES circuits (circuit_id) ON DELETE CASCADE,
    CONSTRAINT fk_stop_dest FOREIGN KEY (destination_id)
        REFERENCES destinations (destination_id) ON DELETE SET NULL
) ENGINE = InnoDB;

-- Visitor-contributed gems. A submission is never served as a published
-- destination; it waits for a municipal tourism office to verify it.
CREATE TABLE submissions (
    submission_id   MEDIUMINT UNSIGNED NOT NULL AUTO_INCREMENT,
    name            VARCHAR(160)       NOT NULL,
    muncity_label   VARCHAR(120)       NOT NULL,
    province_id     SMALLINT UNSIGNED  NULL,
    province_label  VARCHAR(120)       NOT NULL,
    region_id       TINYINT UNSIGNED   NOT NULL,
    tier            ENUM('Famous Icon','Hidden Gem') NOT NULL DEFAULT 'Hidden Gem',
    category        ENUM('Nature & Eco','Heritage & History','Indigenous Culture',
                         'Adventure & Sport','Food & Market','Faith & Pilgrimage')
                    NOT NULL DEFAULT 'Nature & Eco',
    story           TEXT               NOT NULL,
    fares           VARCHAR(400)       NOT NULL,
    contributor     VARCHAR(120)       NOT NULL DEFAULT '',
    status          ENUM('PENDING','VERIFIED','REJECTED') NOT NULL DEFAULT 'PENDING',
    review_note     VARCHAR(400)       NOT NULL DEFAULT '',
    submitted_at    DATETIME           NOT NULL,
    reviewed_at     DATETIME           NULL,
    PRIMARY KEY (submission_id),
    KEY ix_sub_status (status, submitted_at),
    KEY ix_sub_region (region_id),
    CONSTRAINT fk_sub_region FOREIGN KEY (region_id) REFERENCES regions (region_id)
) ENGINE = InnoDB;

-- ===========================================================================
--  PART 3 - THE CORPUS (generated; 100,000 visits)
-- ===========================================================================

-- Provenance of the loaded corpus, so the dashboard can state plainly what it
-- is showing and which seed produced it. Exactly one row.
CREATE TABLE corpus_meta (
    meta_id      TINYINT UNSIGNED NOT NULL DEFAULT 1,
    seed         INT UNSIGNED     NOT NULL,
    visit_count  INT UNSIGNED     NOT NULL,
    visitor_count INT UNSIGNED    NOT NULL,
    window_start DATE             NOT NULL,
    window_end   DATE             NOT NULL,
    generated_at DATETIME         NOT NULL,
    generator    VARCHAR(120)     NOT NULL,
    PRIMARY KEY (meta_id)
) ENGINE = InnoDB;

CREATE TABLE visitors (
    visitor_id          INT UNSIGNED NOT NULL,
    origin_type         ENUM('Local Resident','Domestic Mindanao',
                             'Domestic Luzon/Visayas','OFW Balikbayan','Foreign')
                        NOT NULL,
    origin_place        VARCHAR(90)  NOT NULL,
    age_band            ENUM('18-24','25-34','35-44','45-54','55-64','65+') NOT NULL,
    traveller_type      ENUM('Solo','Couple','Family','Barkada','Tour Group','Student Trip')
                        NOT NULL,
    acquisition_channel ENUM('Word of Mouth','Social Media','Travel Blog','Tour Operator',
                             'LGU Campaign','Returning Visitor','Work Trip')
                        NOT NULL,
    first_visit_date    DATE         NOT NULL,
    last_visit_date     DATE         NOT NULL,
    total_visits        SMALLINT UNSIGNED NOT NULL,
    PRIMARY KEY (visitor_id),
    KEY ix_visitors_origin (origin_type),
    KEY ix_visitors_first (first_visit_date),
    KEY ix_visitors_total (total_visits)
) ENGINE = InnoDB;

-- The 100,000 rows. visit_seq, is_repeat and days_since_prev are derived from
-- the visitor's own ordered history by the generator, never rolled separately.
CREATE TABLE visits (
    visit_id        INT UNSIGNED      NOT NULL,
    visitor_id      INT UNSIGNED      NOT NULL,
    destination_id  SMALLINT UNSIGNED NOT NULL,
    visit_date      DATE              NOT NULL,
    visit_seq       SMALLINT UNSIGNED NOT NULL,
    is_repeat       TINYINT(1)        NOT NULL,
    -- NULL on a first visit; days since this visitor's previous visit anywhere.
    days_since_prev SMALLINT UNSIGNED NULL,
    -- NULL unless this visitor has been to THIS destination before.
    dest_visit_seq  SMALLINT UNSIGNED NOT NULL DEFAULT 1,
    party_size      TINYINT UNSIGNED  NOT NULL,
    nights_stayed   TINYINT UNSIGNED  NOT NULL,
    spend_php       MEDIUMINT UNSIGNED NOT NULL,
    rating          TINYINT UNSIGNED  NOT NULL,
    revisit_intent  TINYINT UNSIGNED  NOT NULL,
    guide_hired     TINYINT(1)        NOT NULL,
    booked_channel  ENUM('Walk-in','Online','Tour Package','LGU Desk','Homestay Direct')
                    NOT NULL,
    weather_band    ENUM('Clear','Partly Cloudy','Overcast','Rain','Storm Warning')
                    NOT NULL,
    PRIMARY KEY (visit_id),
    KEY ix_visits_dest_date (destination_id, visit_date),
    KEY ix_visits_visitor_seq (visitor_id, visit_seq),
    KEY ix_visits_dest_repeat (destination_id, is_repeat),
    KEY ix_visits_date (visit_date),
    CONSTRAINT fk_visits_visitor FOREIGN KEY (visitor_id) REFERENCES visitors (visitor_id),
    CONSTRAINT fk_visits_dest FOREIGN KEY (destination_id) REFERENCES destinations (destination_id)
) ENGINE = InnoDB;

-- Why they came, and on a repeat visit, why they came back. One to three rows
-- per visit, which is where the "keep coming back" answer actually lives.
CREATE TABLE visit_reasons (
    visit_id INT UNSIGNED NOT NULL,
    reason   ENUM('Scenery','Culture & Heritage','Adventure/Sport','Food','Festival',
                  'Family/Relatives','Work/Business','Faith','Photography',
                  'Price/Value','Hospitality','Accessibility')
             NOT NULL,
    PRIMARY KEY (visit_id, reason),
    KEY ix_reason (reason),
    CONSTRAINT fk_reason_visit FOREIGN KEY (visit_id)
        REFERENCES visits (visit_id) ON DELETE CASCADE
) ENGINE = InnoDB;

-- ===========================================================================
--  PART 4 - ROLLUPS
--  100,000 rows are never aggregated on a page view. database/rollups.sql
--  truncates and refills these after every load; the app reads only these.
-- ===========================================================================

CREATE TABLE dest_retention (
    destination_id      SMALLINT UNSIGNED NOT NULL,
    total_visits        INT UNSIGNED      NOT NULL,
    unique_visitors     INT UNSIGNED      NOT NULL,
    returning_visitors  INT UNSIGNED      NOT NULL,
    -- share of this destination's visitors who came back to it at least once
    return_rate         DECIMAL(6,5)      NOT NULL,
    -- share of this destination's visits that were not someone's first here
    repeat_visit_share  DECIMAL(6,5)      NOT NULL,
    avg_visits_per_visitor DECIMAL(6,3)   NOT NULL,
    median_gap_days     SMALLINT UNSIGNED NULL,
    avg_rating          DECIMAL(4,3)      NOT NULL,
    first_visit_rating  DECIMAL(4,3)      NOT NULL,
    repeat_visit_rating DECIMAL(4,3)      NULL,
    avg_spend           MEDIUMINT UNSIGNED NOT NULL,
    avg_revisit_intent  DECIMAL(4,3)      NOT NULL,
    guide_hire_rate     DECIMAL(6,5)      NOT NULL,
    peak_month          TINYINT UNSIGNED  NULL,
    trough_month        TINYINT UNSIGNED  NULL,
    loyalty_tier        ENUM('Magnet','Strong Return','Steady','One-and-Done') NOT NULL,
    rank_overall        SMALLINT UNSIGNED NOT NULL DEFAULT 0,
    PRIMARY KEY (destination_id),
    KEY ix_ret_rate (return_rate),
    KEY ix_ret_tier (loyalty_tier),
    CONSTRAINT fk_ret_dest FOREIGN KEY (destination_id)
        REFERENCES destinations (destination_id) ON DELETE CASCADE
) ENGINE = InnoDB;

CREATE TABLE dest_month_traffic (
    destination_id SMALLINT UNSIGNED NOT NULL,
    ym             CHAR(7)           NOT NULL,
    month_num      TINYINT UNSIGNED  NOT NULL,
    visits         INT UNSIGNED      NOT NULL,
    repeat_visits  INT UNSIGNED      NOT NULL,
    unique_visitors INT UNSIGNED     NOT NULL,
    avg_spend      MEDIUMINT UNSIGNED NOT NULL,
    PRIMARY KEY (destination_id, ym),
    KEY ix_mt_month (month_num),
    CONSTRAINT fk_mt_dest FOREIGN KEY (destination_id)
        REFERENCES destinations (destination_id) ON DELETE CASCADE
) ENGINE = InnoDB;

-- Cohort = the quarter of a visitor's FIRST visit to this destination.
-- retention = share of that cohort seen again here within `months_since` months.
CREATE TABLE dest_cohort_retention (
    destination_id SMALLINT UNSIGNED NOT NULL,
    cohort         CHAR(7)           NOT NULL,
    months_since   TINYINT UNSIGNED  NOT NULL,
    cohort_size    INT UNSIGNED      NOT NULL,
    returned       INT UNSIGNED      NOT NULL,
    retention      DECIMAL(6,5)      NOT NULL,
    PRIMARY KEY (destination_id, cohort, months_since),
    CONSTRAINT fk_coh_dest FOREIGN KEY (destination_id)
        REFERENCES destinations (destination_id) ON DELETE CASCADE
) ENGINE = InnoDB;

CREATE TABLE dest_reason_mix (
    destination_id SMALLINT UNSIGNED NOT NULL,
    visit_kind     ENUM('First','Repeat') NOT NULL,
    reason         VARCHAR(40)       NOT NULL,
    n              INT UNSIGNED      NOT NULL,
    share          DECIMAL(6,5)      NOT NULL,
    PRIMARY KEY (destination_id, visit_kind, reason),
    CONSTRAINT fk_rmix_dest FOREIGN KEY (destination_id)
        REFERENCES destinations (destination_id) ON DELETE CASCADE
) ENGINE = InnoDB;

CREATE TABLE dest_origin_mix (
    destination_id SMALLINT UNSIGNED NOT NULL,
    visit_kind     ENUM('First','Repeat') NOT NULL,
    origin_type    VARCHAR(40)       NOT NULL,
    n              INT UNSIGNED      NOT NULL,
    share          DECIMAL(6,5)      NOT NULL,
    PRIMARY KEY (destination_id, visit_kind, origin_type),
    CONSTRAINT fk_omix_dest FOREIGN KEY (destination_id)
        REFERENCES destinations (destination_id) ON DELETE CASCADE
) ENGINE = InnoDB;

CREATE TABLE province_retention (
    province_id        SMALLINT UNSIGNED NOT NULL,
    total_visits       INT UNSIGNED      NOT NULL,
    unique_visitors    INT UNSIGNED      NOT NULL,
    returning_visitors INT UNSIGNED      NOT NULL,
    return_rate        DECIMAL(6,5)      NOT NULL,
    repeat_visit_share DECIMAL(6,5)      NOT NULL,
    avg_rating         DECIMAL(4,3)      NOT NULL,
    avg_spend          MEDIUMINT UNSIGNED NOT NULL,
    destinations       SMALLINT UNSIGNED NOT NULL,
    PRIMARY KEY (province_id),
    CONSTRAINT fk_pret_prov FOREIGN KEY (province_id)
        REFERENCES provinces (province_id) ON DELETE CASCADE
) ENGINE = InnoDB;

CREATE TABLE region_retention (
    region_id          TINYINT UNSIGNED NOT NULL,
    total_visits       INT UNSIGNED     NOT NULL,
    unique_visitors    INT UNSIGNED     NOT NULL,
    returning_visitors INT UNSIGNED     NOT NULL,
    return_rate        DECIMAL(6,5)     NOT NULL,
    repeat_visit_share DECIMAL(6,5)     NOT NULL,
    avg_rating         DECIMAL(4,3)     NOT NULL,
    avg_spend          MEDIUMINT UNSIGNED NOT NULL,
    destinations       SMALLINT UNSIGNED NOT NULL,
    PRIMARY KEY (region_id),
    CONSTRAINT fk_rret_region FOREIGN KEY (region_id)
        REFERENCES regions (region_id) ON DELETE CASCADE
) ENGINE = InnoDB;

-- ------------------------------------------------------------------ headline
-- One row. The dashboard's KPI strip reads this and nothing else: the overall
-- return rate is the share of people who went back to the SAME place, which
-- cannot be derived from dest_retention (summing per-destination unique
-- visitors double-counts anyone who has been to two places) and must not be
-- recomputed from 100,000 rows on every page view. rollups.sql fills it.
CREATE TABLE corpus_headline (
    headline_id        TINYINT UNSIGNED NOT NULL DEFAULT 1,
    visits             INT UNSIGNED     NOT NULL,
    visitors           INT UNSIGNED     NOT NULL,
    repeat_visits      INT UNSIGNED     NOT NULL,
    repeat_visit_share DECIMAL(6,5)     NOT NULL,
    return_visitors    INT UNSIGNED     NOT NULL,
    return_rate        DECIMAL(6,5)     NOT NULL,
    mean_gap_days      SMALLINT UNSIGNED NOT NULL,
    avg_rating         DECIMAL(4,3)     NOT NULL,
    avg_spend          MEDIUMINT UNSIGNED NOT NULL,
    avg_party_size     DECIMAL(4,2)     NOT NULL,
    guide_hire_rate    DECIMAL(6,5)     NOT NULL,
    destinations       SMALLINT UNSIGNED NOT NULL,
    first_visit        DATE             NOT NULL,
    last_visit         DATE             NOT NULL,
    PRIMARY KEY (headline_id)
) ENGINE = InnoDB;

-- ------------------------------------------------------------- photography
-- Openly-licensed photographs, harvested from Wikimedia Commons by
-- database/seeder/harvest_images.py and confirmed by a person before being
-- picked. Most destinations have no row here and fall back to the duotone
-- panel, which stays the designed default rather than a placeholder.
--
-- author, licence and source_url are NOT NULL on purpose: CC BY and CC BY-SA
-- oblige attribution, so a row that cannot say whose photograph it is has no
-- business being served. geo_distance_m records how far the file's own geotag
-- sat from the destination when it was found -- NULL means it was matched on
-- text alone and leaned harder on the human check.
CREATE TABLE destination_images (
    image_id       SMALLINT UNSIGNED NOT NULL AUTO_INCREMENT,
    destination_id SMALLINT UNSIGNED NOT NULL,
    file_name      VARCHAR(160)  NOT NULL,
    source_title   VARCHAR(255)  NOT NULL,
    author         VARCHAR(255)  NOT NULL,
    licence        VARCHAR(80)   NOT NULL,
    licence_url    VARCHAR(255)  NULL,
    source_url     VARCHAR(400)  NOT NULL,
    geo_distance_m MEDIUMINT UNSIGNED NULL,
    PRIMARY KEY (image_id),
    UNIQUE KEY uq_img_dest (destination_id),
    CONSTRAINT fk_img_dest FOREIGN KEY (destination_id)
        REFERENCES destinations (destination_id) ON DELETE CASCADE
) ENGINE = InnoDB;
