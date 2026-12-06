<?php
declare(strict_types=1);

namespace App\Controllers;

use App\Core\Database;
use App\Core\HttpException;
use App\Core\Request;
use App\Core\View;
use App\Models\Region;

final class RegionController
{
    /** A region landing page: its outline, its units, and everything in it. */
    public function show(Request $request, array $params = []): void
    {
        $slug = (string) ($params['slug'] ?? '');
        $region = Region::find($slug);
        if ($region === null) {
            throw new HttpException(404, 'No such region in Mindanao.');
        }
        $rid = (int) $region['region_id'];

        $destinations = Database::select(
            "SELECT d.slug, d.name, d.tier, d.category, d.summary, d.fee_label,
                    d.signal_label, d.signal_good, d.difficulty, d.duration_hint,
                    d.latitude, d.longitude, d.gradient,
                    m.name AS muncity, p.name AS province, p.slug AS province_slug
               FROM destinations d
               JOIN municipalities m ON m.muncity_id  = d.muncity_id
               JOIN provinces      p ON p.province_id = d.province_id
              WHERE d.region_id = :rid AND d.is_published = 1
              ORDER BY p.name, d.destination_id",
            ['rid' => $rid]
        );

        View::render('region/show', [
            'title'        => $region['name'] . ' - AvenTour',
            'region'       => $region,
            'units'        => Region::units($rid),
            'destinations' => $destinations,
            'circuits'     => Database::select(
                "SELECT slug, name, days, summary FROM circuits WHERE region_id = :rid ORDER BY circuit_id",
                ['rid' => $rid]
            ),
            'regions'      => Region::all(),
        ], 'layout/public');
    }
}
