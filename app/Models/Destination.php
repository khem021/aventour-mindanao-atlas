<?php
declare(strict_types=1);

namespace App\Models;

use App\Core\Database;

/**
 * The atlas. 225 curated destinations with their story, logistics, transit
 * legs, etiquette rules, phrases and community guides.
 *
 * index() is deliberately cheap and complete: the explorer ships every
 * published destination to the browser once so filtering and the map pins are
 * instant and need no round trip. The expensive child rows are only ever
 * fetched for one destination at a time, by find().
 */
final class Destination
{
    /** Card-level fields for every published destination, registry order. */
    public static function index(): array
    {
        return Database::select(
            "SELECT d.destination_id AS id, d.slug, d.name, d.tier, d.category,
                    d.summary, d.fee_label, d.fee_min, d.signal_label, d.signal_good,
                    d.difficulty, d.duration_hint, d.latitude, d.longitude,
                    d.gradient, d.peak_months, d.festival_month, d.festival_name,
                    m.name AS muncity, p.name AS province, p.slug AS province_slug,
                    r.name AS region, r.short_name AS region_short, r.slug AS region_slug,
                    i.file_name AS photo
               FROM destinations d
               JOIN municipalities m ON m.muncity_id  = d.muncity_id
               JOIN provinces      p ON p.province_id = d.province_id
               JOIN regions        r ON r.region_id   = d.region_id
               LEFT JOIN destination_images i ON i.destination_id = d.destination_id
              WHERE d.is_published = 1
              ORDER BY d.destination_id"
        );
    }

    /** One destination with every child row attached, or null. */
    public static function find(string $slug): ?array
    {
        $d = Database::first(
            "SELECT d.*, m.name AS muncity, m.unit_type AS muncity_type,
                    p.name AS province, p.slug AS province_slug, p.access_score, p.gateway,
                    r.name AS region, r.short_name AS region_short, r.slug AS region_slug,
                    r.roman_numeral
               FROM destinations d
               JOIN municipalities m ON m.muncity_id  = d.muncity_id
               JOIN provinces      p ON p.province_id = d.province_id
               JOIN regions        r ON r.region_id   = d.region_id
              WHERE d.slug = :slug AND d.is_published = 1",
            ['slug' => $slug]
        );
        if ($d === null) {
            return null;
        }
        $id = (int) $d['destination_id'];

        $d['story'] = Database::first(
            "SELECT origin, heritage, best_time FROM destination_story WHERE destination_id = :id",
            ['id' => $id]
        ) ?? ['origin' => '', 'heritage' => '', 'best_time' => ''];

        $d['logistics'] = Database::first(
            "SELECT hub, fees_detail, cash_status FROM destination_logistics WHERE destination_id = :id",
            ['id' => $id]
        ) ?? ['hub' => '', 'fees_detail' => '', 'cash_status' => ''];

        $d['legs'] = Database::select(
            "SELECT seq, mode, duration, fare_label, fare_min, fare_max
               FROM transit_legs WHERE destination_id = :id ORDER BY seq",
            ['id' => $id]
        );
        $d['rules'] = Database::select(
            "SELECT rule FROM etiquette_rules WHERE destination_id = :id ORDER BY seq",
            ['id' => $id]
        );
        $d['phrases'] = Database::select(
            "SELECT language, phrase, meaning, phonetic
               FROM local_phrases WHERE destination_id = :id ORDER BY seq",
            ['id' => $id]
        );
        $d['guides'] = Database::select(
            "SELECT name, role, contact, is_lgu_verified
               FROM guides WHERE destination_id = :id ORDER BY seq",
            ['id' => $id]
        );
        // Photography, where there is any. Most destinations have no row and
        // keep the duotone panel; the attribution travels with the file
        // because CC BY and CC BY-SA require it.
        $d['photo'] = Database::first(
            "SELECT file_name, source_title, author, licence, licence_url,
                    source_url, geo_distance_m
               FROM destination_images WHERE destination_id = :id",
            ['id' => $id]
        );

        $d['circuits'] = Database::select(
            "SELECT c.slug, c.name, c.days, s.label
               FROM circuit_stops s
               JOIN circuits c ON c.circuit_id = s.circuit_id
              WHERE s.destination_id = :id
              ORDER BY c.circuit_id, s.seq",
            ['id' => $id]
        );
        return $d;
    }

    /** Other destinations in the same province, for the "nearby" rail. */
    public static function nearby(int $provinceId, int $excludeId, int $limit = 6): array
    {
        return Database::select(
            "SELECT d.slug, d.name, d.tier, d.category, d.summary, d.gradient,
                    m.name AS muncity, i.file_name AS photo
               FROM destinations d
               JOIN municipalities m ON m.muncity_id = d.muncity_id
               LEFT JOIN destination_images i ON i.destination_id = d.destination_id
              WHERE d.province_id = :pid AND d.destination_id <> :xid AND d.is_published = 1
              ORDER BY d.traffic_weight DESC
              LIMIT " . max(1, min(24, $limit)),
            ['pid' => $provinceId, 'xid' => $excludeId]
        );
    }

    /** Headline tallies for the hero strip. */
    public static function tallies(): array
    {
        return Database::first(
            "SELECT COUNT(*) AS total,
                    SUM(tier = 'Famous Icon') AS icons,
                    SUM(tier = 'Hidden Gem')  AS gems,
                    COUNT(DISTINCT province_id) AS units,
                    COUNT(DISTINCT muncity_id)  AS muncities,
                    (SELECT COUNT(*) FROM destination_images) AS photos
               FROM destinations WHERE is_published = 1"
        ) ?? [];
    }

    /**
     * Every photograph in the atlas with its attribution, for the credits
     * page. CC BY-SA is not satisfied by a filename: the author, the licence
     * and a link back to the source file have to be reachable from the site.
     */
    public static function credits(): array
    {
        return Database::select(
            "SELECT i.*, d.slug, d.name, m.name AS muncity, p.name AS province,
                    r.short_name AS region
               FROM destination_images i
               JOIN destinations  d ON d.destination_id = i.destination_id
               JOIN municipalities m ON m.muncity_id    = d.muncity_id
               JOIN provinces     p ON p.province_id    = d.province_id
               JOIN regions       r ON r.region_id      = d.region_id
              ORDER BY r.region_id, d.name"
        );
    }

    /** The distinct category values actually in use, in menu order. */
    public static function categories(): array
    {
        return array_column(Database::select(
            "SELECT category, COUNT(*) AS n FROM destinations
              WHERE is_published = 1 GROUP BY category ORDER BY category"
        ), 'n', 'category');
    }
}
