<?php
declare(strict_types=1);

namespace App\Controllers;

use App\Core\HttpException;
use App\Core\Request;
use App\Core\View;
use App\Models\Circuit;
use App\Models\Region;

final class CircuitController
{
    public function index(Request $request, array $params = []): void
    {
        View::render('circuit/index', [
            'title'    => 'Road and Boat Circuits - AvenTour',
            'circuits' => Circuit::all(),
            'regions'  => Region::all(),
        ], 'layout/public');
    }

    public function show(Request $request, array $params = []): void
    {
        $c = Circuit::find((string) ($params['slug'] ?? ''));
        if ($c === null) {
            throw new HttpException(404, 'No such circuit.');
        }
        View::render('circuit/show', [
            'title'   => $c['name'] . ' - AvenTour',
            'c'       => $c,
            'regions' => Region::all(),
        ], 'layout/public');
    }
}
