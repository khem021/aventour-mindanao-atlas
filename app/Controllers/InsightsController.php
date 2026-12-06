<?php
declare(strict_types=1);

namespace App\Controllers;

use App\Core\HttpException;
use App\Core\Request;
use App\Core\View;
use App\Models\Analytics;
use App\Models\Destination;

final class InsightsController
{
    /**
     * The repeat-visitation dashboard. Everything on it comes from the rollup
     * tables, so the page is a handful of small reads rather than a scan of
     * the corpus.
     */
    public function index(Request $request, array $params = []): void
    {
        $headline = Analytics::headline();
        if ($headline === null) {
            throw new HttpException(503, 'The visit corpus has not been loaded yet. Run database/load.sql and database/rollups.sql.');
        }

        View::render('insights/index', [
            'title'    => 'Return Visits - AvenTour Insights',
            'h'        => $headline,
            'magnets'  => Analytics::leaderboard('DESC', 12),
            'onceOnly' => Analytics::leaderboard('ASC', 8),
            'tiers'    => Analytics::tierMix(),
            'season'   => Analytics::seasonality(),
            'monthly'  => Analytics::monthlySeries(),
            'cohorts'  => Analytics::cohorts(null, (string) $headline['last_visit']),
            'reasons'  => Analytics::reasonShift(),
            'origins'  => Analytics::originShift(),
            'regions'  => Analytics::regions(),
            'units'    => Analytics::provinces(12),
        ], 'layout/public');
    }

    /**
     * One destination's retention detail. The same data the drawer's Return
     * Visits tab shows, on a page of its own so it can be linked and read
     * without the atlas around it.
     */
    public function show(Request $request, array $params = []): void
    {
        $d = Destination::find((string) ($params['slug'] ?? ''));
        if ($d === null) {
            throw new HttpException(404, 'That destination is not in the atlas.');
        }
        $a = Analytics::forDestination((int) $d['destination_id']);
        if ($a === null) {
            throw new HttpException(503, 'No visit rollup for this destination yet.');
        }

        View::render('insights/show', [
            'title' => 'Return visits to ' . $d['name'] . ' - AvenTour',
            'd'     => $d,
            'a'     => $a,
            'h'     => Analytics::headline(),
        ], 'layout/public');
    }

    /** JSON, for anything that would rather have the numbers than the markup. */
    public function api(Request $request, array $params = []): void
    {
        $slug = (string) ($params['slug'] ?? '');
        if ($slug === '') {
            $h = Analytics::headline();
            json([
                'corpus' => $h === null ? null : [
                    'visits'             => (int) $h['visits'],
                    'visitors'           => (int) $h['visitors'],
                    'repeat_visits'      => (int) $h['repeat_visits'],
                    'repeat_visit_share' => (float) $h['repeat_visit_share'],
                    'return_visitors'    => (int) $h['return_visitors'],
                    'return_rate'        => (float) $h['return_rate'],
                    'mean_gap_days'      => (int) $h['mean_gap_days'],
                    'window'             => [$h['first_visit'], $h['last_visit']],
                    'seed'               => (int) $h['seed'],
                    'generated'          => true,
                ],
                'seasonality' => Analytics::seasonality(),
                'reasons'     => Analytics::reasonShift(),
                'origins'     => Analytics::originShift(),
                'magnets'     => Analytics::leaderboard('DESC', 12),
            ]);
        }

        $d = Destination::find($slug);
        if ($d === null) {
            json(['error' => 'not_found'], 404);
        }
        $a = Analytics::forDestination((int) $d['destination_id']);
        json([
            'slug'               => $d['slug'],
            'name'               => $d['name'],
            'loyalty_tier'       => $a['loyalty_tier'] ?? null,
            'return_rate'        => isset($a['return_rate']) ? (float) $a['return_rate'] : null,
            'repeat_visit_share' => isset($a['repeat_visit_share']) ? (float) $a['repeat_visit_share'] : null,
            'total_visits'       => isset($a['total_visits']) ? (int) $a['total_visits'] : null,
            'unique_visitors'    => isset($a['unique_visitors']) ? (int) $a['unique_visitors'] : null,
            'median_gap_days'    => isset($a['median_gap_days']) ? (int) $a['median_gap_days'] : null,
            'avg_rating'         => isset($a['avg_rating']) ? (float) $a['avg_rating'] : null,
            'first_visit_rating' => isset($a['first_visit_rating']) ? (float) $a['first_visit_rating'] : null,
            'repeat_visit_rating' => isset($a['repeat_visit_rating']) ? (float) $a['repeat_visit_rating'] : null,
            'seasonality'        => $a['seasonality'] ?? [],
            'reasons'            => $a['reasons'] ?? [],
            'origins'            => $a['origins'] ?? [],
            'generated'          => true,
        ]);
    }
}
