<?php
declare(strict_types=1);

namespace App\Models;

use App\Core\Database;

/**
 * Reads the repeat-visitation corpus.
 *
 * Every method here hits a rollup table, never `visits`. The 100,000 rows are
 * aggregated once by database/rollups.sql after each load; a page view that
 * scanned them would be both slow and a standing invitation for the page's
 * arithmetic to drift from the SQL that the verify script checks.
 *
 * Two different numbers are easy to confuse and are kept apart everywhere:
 *
 *   repeat visit   -- dest_visit_seq > 1: this person had been to THIS place
 *                     before. This is what the atlas is about.
 *   repeat traveller -- visit_seq > 1: this person had been somewhere before.
 *                     A much larger number that says nothing about the place.
 */
final class Analytics
{
    /** The KPI strip, plus the corpus provenance that has to travel with it. */
    public static function headline(): ?array
    {
        return Database::first(
            "SELECT h.*, c.seed, c.generated_at, c.generator, c.window_start, c.window_end
               FROM corpus_headline h
               LEFT JOIN corpus_meta c ON c.meta_id = 1
              WHERE h.headline_id = 1"
        );
    }

    /**
     * The leaderboard. $dir 'DESC' gives the magnets, 'ASC' the places people
     * see once and never return to. A floor on unique_visitors keeps a quiet
     * destination with eleven visitors off the top of the table.
     */
    public static function leaderboard(string $dir = 'DESC', int $limit = 12, int $minVisitors = 60): array
    {
        $dir = strtoupper($dir) === 'ASC' ? 'ASC' : 'DESC';
        return Database::select(
            "SELECT d.slug, d.name, d.tier, d.category, m.name AS muncity,
                    p.name AS province, r.short_name AS region,
                    t.return_rate, t.total_visits, t.unique_visitors, t.returning_visitors,
                    t.avg_rating, t.median_gap_days, t.loyalty_tier, t.rank_overall
               FROM dest_retention t
               JOIN destinations  d ON d.destination_id = t.destination_id
               JOIN municipalities m ON m.muncity_id    = d.muncity_id
               JOIN provinces     p ON p.province_id    = d.province_id
               JOIN regions       r ON r.region_id      = d.region_id
              WHERE t.unique_visitors >= :floor
              ORDER BY t.return_rate {$dir}, t.total_visits DESC
              LIMIT " . max(1, min(60, $limit)),
            ['floor' => $minVisitors]
        );
    }

    /** How the 225 destinations fall across the four loyalty tiers. */
    public static function tierMix(): array
    {
        return Database::select(
            "SELECT loyalty_tier, COUNT(*) AS destinations,
                    AVG(return_rate) AS avg_return_rate,
                    AVG(avg_rating)  AS avg_rating,
                    AVG(median_gap_days) AS avg_gap,
                    SUM(total_visits) AS visits
               FROM dest_retention
              GROUP BY loyalty_tier
              ORDER BY avg_return_rate DESC"
        );
    }

    /**
     * Calendar seasonality across the whole corpus: twelve numbers, January
     * first, with the repeat share alongside. Built from dest_month_traffic,
     * which is 13,636 rows.
     */
    public static function seasonality(?int $destinationId = null): array
    {
        $where = $destinationId === null ? '' : 'WHERE destination_id = :id';
        $bind  = $destinationId === null ? [] : ['id' => $destinationId];
        $rows  = Database::select(
            "SELECT month_num, SUM(visits) AS visits, SUM(repeat_visits) AS repeat_visits
               FROM dest_month_traffic {$where}
              GROUP BY month_num ORDER BY month_num",
            $bind
        );
        $out = [];
        for ($m = 1; $m <= 12; $m++) {
            $out[$m] = ['visits' => 0, 'repeat_visits' => 0];
        }
        foreach ($rows as $r) {
            $out[(int) $r['month_num']] = [
                'visits'        => (int) $r['visits'],
                'repeat_visits' => (int) $r['repeat_visits'],
            ];
        }
        return $out;
    }

    /** Visits per calendar month across the window, for the arrival curve. */
    public static function monthlySeries(?int $destinationId = null): array
    {
        $where = $destinationId === null ? '' : 'WHERE destination_id = :id';
        $bind  = $destinationId === null ? [] : ['id' => $destinationId];
        return Database::select(
            "SELECT ym, SUM(visits) AS visits, SUM(repeat_visits) AS repeat_visits
               FROM dest_month_traffic {$where}
              GROUP BY ym ORDER BY ym",
            $bind
        );
    }

    /**
     * Cohort retention, weighted by cohort size so a large 2023 cohort is not
     * averaged flat against a tiny 2021 one.
     *
     * A cohort that is younger than the column has not had the chance to come
     * back yet, so the cell is left absent rather than filled with a zero --
     * see the NULL branch in Chart::heatmap(). Cohorts are only kept where a
     * full `months_since` window has actually elapsed by the corpus end date.
     */
    public static function cohorts(?int $destinationId = null, string $asOf = '2026-12-06'): array
    {
        $where = $destinationId === null ? '' : 'WHERE destination_id = :id';
        $bind  = $destinationId === null ? [] : ['id' => $destinationId];
        $rows  = Database::select(
            "SELECT cohort, months_since,
                    SUM(cohort_size) AS cohort_size,
                    SUM(returned)    AS returned
               FROM dest_cohort_retention {$where}
              GROUP BY cohort, months_since
              ORDER BY cohort, months_since",
            $bind
        );
        $end   = strtotime($asOf);
        $cells = [];
        $cohortKeys = [];
        foreach ($rows as $r) {
            $cohort = (string) $r['cohort'];
            $months = (int) $r['months_since'];
            // Quarter start -> has the window closed?
            [$yy, $qq] = explode('-Q', $cohort);
            $start = strtotime(sprintf('%04d-%02d-01', (int) $yy, ((int) $qq - 1) * 3 + 1));
            if (strtotime("+{$months} months", $start) > $end) {
                continue;
            }
            $size = (int) $r['cohort_size'];
            if ($size === 0) {
                continue;
            }
            $cells[$cohort][$months] = [
                'retention'   => (int) $r['returned'] / $size,
                'returned'    => (int) $r['returned'],
                'cohort_size' => $size,
            ];
            $cohortKeys[$cohort] = true;
        }
        return ['cohorts' => array_keys($cohortKeys), 'cells' => $cells];
    }

    /**
     * Why they came the first time against why they came back. This is the
     * answer to the question the corpus exists for, so it is the one figure
     * on the page that carries two series.
     */
    public static function reasonShift(?int $destinationId = null): array
    {
        return self::shift('dest_reason_mix', 'reason', $destinationId);
    }

    /** Where they came from, first visit against repeat visit. */
    public static function originShift(?int $destinationId = null): array
    {
        return self::shift('dest_origin_mix', 'origin_type', $destinationId);
    }

    private static function shift(string $table, string $column, ?int $destinationId): array
    {
        $where = $destinationId === null ? '' : 'WHERE destination_id = :id';
        $bind  = $destinationId === null ? [] : ['id' => $destinationId];
        // Re-share from the counts rather than averaging the stored shares:
        // averaging per-destination percentages would weight a 40-visit
        // destination the same as a 3,000-visit one.
        $rows = Database::select(
            "SELECT {$column} AS k, visit_kind, SUM(n) AS n
               FROM {$table} {$where}
              GROUP BY k, visit_kind",
            $bind
        );
        $tot = ['First' => 0, 'Repeat' => 0];
        $by  = [];
        foreach ($rows as $r) {
            $by[(string) $r['k']][(string) $r['visit_kind']] = (int) $r['n'];
            $tot[(string) $r['visit_kind']] += (int) $r['n'];
        }
        $out = [];
        foreach ($by as $k => $pair) {
            $first  = $pair['First'] ?? 0;
            $repeat = $pair['Repeat'] ?? 0;
            $out[] = [
                'label'  => $k,
                'first'  => $tot['First'] > 0 ? $first / $tot['First'] : 0.0,
                'repeat' => $tot['Repeat'] > 0 ? $repeat / $tot['Repeat'] : 0.0,
                'n'      => $first + $repeat,
            ];
        }
        // Ordered by the shift itself: what gains most on the return trip
        // first, what falls away most last.
        usort($out, static fn ($a, $b) => ($b['repeat'] - $b['first']) <=> ($a['repeat'] - $a['first']));
        return $out;
    }

    /** Region rollup, joined to its name. */
    public static function regions(): array
    {
        return Database::select(
            "SELECT r.slug, r.name, r.short_name, t.*
               FROM region_retention t
               JOIN regions r ON r.region_id = t.region_id
              ORDER BY t.return_rate DESC"
        );
    }

    /** First-level unit rollup (provinces and the highly urbanised cities). */
    public static function provinces(int $limit = 40): array
    {
        return Database::select(
            "SELECT p.slug, p.name, p.unit_type, r.short_name AS region, t.*
               FROM province_retention t
               JOIN provinces p ON p.province_id = t.province_id
               JOIN regions   r ON r.region_id   = p.region_id
              ORDER BY t.return_rate DESC
              LIMIT " . max(1, min(60, $limit))
        );
    }

    /** Everything the Return Visits tab and /insights/{slug} need, for one place. */
    public static function forDestination(int $destinationId): ?array
    {
        $row = Database::first(
            "SELECT t.*, d.slug, d.name, d.tier, d.category, d.peak_months,
                    d.festival_month, d.festival_name
               FROM dest_retention t
               JOIN destinations d ON d.destination_id = t.destination_id
              WHERE t.destination_id = :id",
            ['id' => $destinationId]
        );
        if ($row === null) {
            return null;
        }
        return $row + [
            'seasonality' => self::seasonality($destinationId),
            'reasons'     => self::reasonShift($destinationId),
            'origins'     => self::originShift($destinationId),
            'cohorts'     => self::cohorts($destinationId),
            'peers'       => self::peers($destinationId),
        ];
    }

    /**
     * How this destination's return rate sits against the atlas: its rank, the
     * median, and the spread. A return rate means nothing on its own -- 25% is
     * poor for a city market and good for a three-hour hike.
     */
    public static function peers(int $destinationId): array
    {
        $row = Database::first(
            "SELECT (SELECT COUNT(*) FROM dest_retention) AS n,
                    (SELECT AVG(return_rate) FROM dest_retention) AS mean_rate,
                    (SELECT MAX(return_rate) FROM dest_retention) AS max_rate,
                    (SELECT MIN(return_rate) FROM dest_retention) AS min_rate,
                    t.rank_overall, t.return_rate
               FROM dest_retention t WHERE t.destination_id = :id",
            ['id' => $destinationId]
        );
        if ($row === null) {
            return [];
        }
        // Same category, so the comparison is between like and like.
        $row['category_rank'] = Database::first(
            "SELECT COUNT(*) + 1 AS pos,
                    (SELECT COUNT(*) FROM dest_retention t2
                      JOIN destinations d2 ON d2.destination_id = t2.destination_id
                     WHERE d2.category = (SELECT category FROM destinations WHERE destination_id = :id2)) AS of_n
               FROM dest_retention t
               JOIN destinations d ON d.destination_id = t.destination_id
              WHERE d.category = (SELECT category FROM destinations WHERE destination_id = :id3)
                AND t.return_rate > (SELECT return_rate FROM dest_retention WHERE destination_id = :id4)",
            ['id2' => $destinationId, 'id3' => $destinationId, 'id4' => $destinationId]
        );
        return $row;
    }

}
