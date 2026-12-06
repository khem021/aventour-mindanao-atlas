<?php
declare(strict_types=1);

namespace App\Models;

use App\Core\Database;

/**
 * Geography. The regions carry the hand-authored SVG outlines; everything
 * else about position is derived from latitude and longitude at draw time,
 * so nothing here stores a pixel except the region label anchors.
 */
final class Region
{
    /** All six regions with their map geometry and destination counts. */
    public static function all(): array
    {
        return Database::select(
            "SELECT r.region_id AS id, r.slug, r.name, r.short_name, r.roman_numeral,
                    r.seat, r.blurb, r.svg_path, r.label_x, r.label_y, r.map_fill,
                    COUNT(d.destination_id) AS dest_count,
                    SUM(d.tier = 'Famous Icon') AS icons,
                    SUM(d.tier = 'Hidden Gem')  AS gems
               FROM regions r
               LEFT JOIN destinations d ON d.region_id = r.region_id AND d.is_published = 1
              GROUP BY r.region_id
              ORDER BY r.sort_order"
        );
    }

    public static function find(string $slug): ?array
    {
        return Database::first(
            "SELECT * FROM regions WHERE slug = :slug",
            ['slug' => $slug]
        );
    }

    /** First-level units (provinces and independent cities) of one region. */
    public static function units(int $regionId): array
    {
        return Database::select(
            "SELECT p.province_id AS id, p.slug, p.name, p.capital, p.unit_type,
                    p.access_score, p.gateway, p.blurb,
                    COUNT(d.destination_id) AS dest_count
               FROM provinces p
               LEFT JOIN destinations d ON d.province_id = p.province_id AND d.is_published = 1
              WHERE p.region_id = :rid
              GROUP BY p.province_id
              ORDER BY p.name",
            ['rid' => $regionId]
        );
    }

    /** Every unit in Mindanao, grouped by region slug, for the filter menus. */
    public static function unitsByRegion(): array
    {
        $rows = Database::select(
            "SELECT r.slug AS region_slug, p.slug, p.name, p.unit_type
               FROM provinces p JOIN regions r ON r.region_id = p.region_id
              ORDER BY r.sort_order, p.name"
        );
        $out = [];
        foreach ($rows as $row) {
            $out[$row['region_slug']][] = $row;
        }
        return $out;
    }
}
