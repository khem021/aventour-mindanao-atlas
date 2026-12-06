<?php
declare(strict_types=1);

namespace App\Controllers;

use App\Core\Database;
use App\Core\HttpException;
use App\Core\Request;
use App\Core\View;
use App\Models\Analytics;
use App\Models\Destination;

final class DestinationController
{
    /**
     * One destination. With ?fragment=1 it returns only the drawer body --
     * the same partial the standalone page uses for its own tabs -- so the
     * explorer's slide-over and this page can never drift apart.
     */
    public function show(Request $request, array $params = []): void
    {
        $d = Destination::find((string) ($params['slug'] ?? ''));
        if ($d === null) {
            throw new HttpException(404, 'That destination is not in the atlas.');
        }

        $data = [
            'title'  => $d['name'] . ' - AvenTour',
            'd'      => $d,
            'nearby' => Destination::nearby((int) $d['province_id'], (int) $d['destination_id']),
            // null when the visit corpus has not been loaded: the drawer then
            // simply shows four tabs instead of five.
            'a'      => Analytics::forDestination((int) $d['destination_id']),
        ];

        if ($request->has('fragment')) {
            header('Content-Type: text/html; charset=utf-8');
            echo View::capture('destination/drawer', $data);
            return;
        }

        View::render('destination/show', $data, 'layout/public');
    }

    /**
     * JSON for one destination: what a saved Offline Field Packet actually
     * holds. The service worker caches this response, so it has to carry
     * everything the drawer shows -- there is no second request out in the
     * field to fall back on.
     */
    public function apiShow(Request $request, array $params = []): void
    {
        $d = Destination::find((string) ($params['slug'] ?? ''));
        if ($d === null) {
            json(['error' => 'not_found'], 404);
        }
        json([
            'slug'      => $d['slug'],
            'name'      => $d['name'],
            'tier'      => $d['tier'],
            'category'  => $d['category'],
            'summary'   => $d['summary'],
            'muncity'   => $d['muncity'],
            'province'  => $d['province'],
            'region'    => $d['region'],
            'latitude'  => (float) $d['latitude'],
            'longitude' => (float) $d['longitude'],
            'fee'       => ['label' => $d['fee_label'], 'min' => (int) $d['fee_min']],
            'signal'    => ['label' => $d['signal_label'], 'good' => (bool) $d['signal_good']],
            'difficulty' => $d['difficulty'],
            'duration'   => $d['duration_hint'],
            'story'      => $d['story'],
            'logistics'  => $d['logistics'],
            'legs'       => $d['legs'],
            'rules'      => array_column($d['rules'], 'rule'),
            'phrases'    => $d['phrases'],
            'guides'     => $d['guides'],
            'circuits'   => $d['circuits'],
            // The attribution travels with the packet. An image cached for
            // offline use is still a reuse of somebody's licensed work, and
            // the credit has to be in the thing that gets cached.
            'photo'      => $d['photo'] === null ? null : [
                'url'         => url('assets/destinations/' . $d['photo']['file_name']),
                'author'      => $d['photo']['author'],
                'licence'     => $d['photo']['licence'],
                'licence_url' => $d['photo']['licence_url'],
                'source_url'  => $d['photo']['source_url'],
            ],
            'cached_at'  => date('c'),
        ]);
    }

    /**
     * Filtered JSON list. The explorer does not need this -- it already holds
     * the whole index -- but the packet manager and anything else talking to
     * the atlas does, so the filters are honoured server-side too.
     */
    public function apiIndex(Request $request, array $params = []): void
    {
        $where  = ['d.is_published = 1'];
        $bind   = [];

        $tier = (string) $request->input('tier', '');
        if ($tier === 'Famous Icon' || $tier === 'Hidden Gem') {
            $where[] = 'd.tier = :tier';
            $bind['tier'] = $tier;
        }
        foreach (['region' => 'r.slug', 'province' => 'p.slug'] as $key => $col) {
            $value = (string) $request->input($key, '');
            if ($value !== '') {
                $where[] = "{$col} = :{$key}";
                $bind[$key] = $value;
            }
        }
        $category = (string) $request->input('category', '');
        if ($category !== '' && array_key_exists($category, Destination::categories())) {
            $where[] = 'd.category = :category';
            $bind['category'] = $category;
        }
        $q = (string) $request->input('q', '');
        if ($q !== '') {
            // LIKE rather than the FULLTEXT index: these are short queries over
            // 225 rows, and LIKE matches a partial word, which is what someone
            // typing "cantil" into the search box means.
            $where[] = '(d.name LIKE :q OR d.summary LIKE :q OR m.name LIKE :q OR p.name LIKE :q)';
            $bind['q'] = '%' . $q . '%';
        }
        $sql = "FROM destinations d
                JOIN municipalities m ON m.muncity_id  = d.muncity_id
                JOIN provinces      p ON p.province_id = d.province_id
                JOIN regions        r ON r.region_id   = d.region_id
                LEFT JOIN destination_images i ON i.destination_id = d.destination_id
                WHERE " . implode(' AND ', $where);

        $page    = $request->page();
        $perPage = max(1, min(225, $request->int('per_page', 50)));
        $total   = (int) Database::scalar("SELECT COUNT(*) {$sql}", $bind);
        $offset  = ($page - 1) * $perPage;

        $rows = Database::select(
            "SELECT d.slug, d.name, d.tier, d.category, d.summary, d.fee_label,
                    d.signal_label, d.signal_good, d.difficulty, d.duration_hint,
                    d.latitude, d.longitude, d.gradient,
                    m.name AS muncity, p.name AS province, r.short_name AS region,
                    i.file_name AS photo
             {$sql}
             ORDER BY d.destination_id
             LIMIT {$perPage} OFFSET {$offset}",
            $bind
        );
        json([
            'total'    => $total,
            'page'     => $page,
            'per_page' => $perPage,
            'rows'     => $rows,
        ]);
    }
}
