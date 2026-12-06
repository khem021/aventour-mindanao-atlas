<?php
declare(strict_types=1);

namespace App\Models;

use App\Core\Database;

/** Multi-day road and boat circuits, with their stops in order. */
final class Circuit
{
    public static function all(): array
    {
        return Database::select(
            "SELECT c.circuit_id AS id, c.slug, c.name, c.days, c.summary,
                    r.name AS region, r.short_name AS region_short, r.slug AS region_slug,
                    COUNT(s.seq) AS stop_count
               FROM circuits c
               JOIN regions r ON r.region_id = c.region_id
               LEFT JOIN circuit_stops s ON s.circuit_id = c.circuit_id
              -- Both primary keys, so every other selected column is
              -- functionally dependent on the grouping and MySQL's
              -- only_full_group_by is satisfied. Grouping by c.circuit_id
              -- alone is enough for MariaDB, which is laxer, but it rejects
              -- the three r.* columns on MySQL 8 and TiDB.
              GROUP BY c.circuit_id, r.region_id
              ORDER BY c.circuit_id"
        );
    }

    public static function find(string $slug): ?array
    {
        $c = Database::first(
            "SELECT c.*, r.name AS region, r.short_name AS region_short,
                    r.slug AS region_slug, r.roman_numeral
               FROM circuits c
               JOIN regions r ON r.region_id = c.region_id
              WHERE c.slug = :slug",
            ['slug' => $slug]
        );
        if ($c === null) {
            return null;
        }
        // A stop with no destination_id is a waypoint, a transfer or a night's
        // stay that is not itself an atlas entry; it still belongs in the
        // itinerary, so the join has to be a LEFT one.
        $c['stops'] = Database::select(
            "SELECT s.seq, s.label, s.note, d.slug, d.name, d.tier, d.category,
                    d.latitude, d.longitude, d.gradient, d.fee_label,
                    m.name AS muncity, p.name AS province
               FROM circuit_stops s
               LEFT JOIN destinations  d ON d.destination_id = s.destination_id
               LEFT JOIN municipalities m ON m.muncity_id    = d.muncity_id
               LEFT JOIN provinces      p ON p.province_id   = d.province_id
              WHERE s.circuit_id = :id
              ORDER BY s.seq",
            ['id' => (int) $c['circuit_id']]
        );
        return $c;
    }

    /** The circuit offered on the home page map. */
    public static function featured(): ?array
    {
        $slug = Database::scalar("SELECT slug FROM circuits ORDER BY circuit_id LIMIT 1");
        return is_string($slug) ? self::find($slug) : null;
    }
}
