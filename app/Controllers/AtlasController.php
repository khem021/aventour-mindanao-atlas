<?php
declare(strict_types=1);

namespace App\Controllers;

use App\Core\Request;
use App\Core\View;
use App\Models\Circuit;
use App\Models\Destination;
use App\Models\Region;

final class AtlasController
{
    /**
     * The explorer. Every published destination is rendered server-side and
     * also handed to the browser as a small index; the filters then show and
     * hide cards instead of refetching, which is what makes the atlas feel
     * instant and keeps it working with JavaScript switched off.
     */
    public function home(Request $request, array $params = []): void
    {
        $destinations = Destination::index();

        // The map needs one row per destination: a position and enough to
        // label the pin. Pixels are derived in map.js from the same
        // projection the SVG outlines were authored in.
        $pins = array_map(static fn(array $d): array => [
            'slug'     => $d['slug'],
            'name'     => $d['name'],
            'tier'     => $d['tier'],
            'category' => $d['category'],
            'region'   => $d['region_slug'],
            'province' => $d['province'],
            'lat'      => (float) $d['latitude'],
            'lon'      => (float) $d['longitude'],
        ], $destinations);

        View::render('atlas/home', [
            'title'        => 'AvenTour - Mindanao Adventure & Cultural Atlas',
            'destinations' => $destinations,
            'pins'         => $pins,
            'regions'      => Region::all(),
            'units'        => Region::unitsByRegion(),
            'categories'   => Destination::categories(),
            'tallies'      => Destination::tallies(),
            'circuit'      => Circuit::featured(),
            'circuits'     => Circuit::all(),
        ], 'layout/public');
    }

    /** The cultural charter, served standalone as well as in the modal. */
    public function etiquette(Request $request, array $params = []): void
    {
        View::render('atlas/etiquette', [
            'title'   => 'Cultural & Adventure Charter - AvenTour',
            'regions' => Region::all(),
        ], 'layout/public');
    }

    /**
     * Photography credits. Separate from the charter because it is a licence
     * obligation rather than guidance: CC BY and CC BY-SA require the author
     * and the licence to be reachable, and a page that lists them is the
     * clearest way to be sure they are.
     */
    public function credits(Request $request, array $params = []): void
    {
        View::render('atlas/credits', [
            'title'   => 'Photography credits - AvenTour',
            'credits' => Destination::credits(),
            'tallies' => Destination::tallies(),
        ], 'layout/public');
    }
}
