<?php
/**
 * Route table. Loaded by public/index.php with $router in scope.
 *
 * AvenTour has no accounts: every GET here is public. The only POST is the
 * submit-a-gem form, which Router passes through Csrf::check() like any other
 * state-changing request.
 */
declare(strict_types=1);

/** @var App\Core\Router $router */

use App\Controllers\AtlasController;
use App\Controllers\CircuitController;
use App\Controllers\DestinationController;
use App\Controllers\InsightsController;
use App\Controllers\RegionController;
use App\Controllers\SubmissionController;

// --- the explorer
$router->get('/',          [AtlasController::class, 'home']);
$router->get('/etiquette', [AtlasController::class, 'etiquette']);
$router->get('/credits',   [AtlasController::class, 'credits']);
$router->get('/circuits',  [CircuitController::class, 'index']);

// --- detail pages. ?fragment=1 on a destination returns just the drawer body,
//     which is how the explorer's slide-over fills itself: one template, not two.
$router->get('/destinations/{slug}', [DestinationController::class, 'show']);
$router->get('/regions/{slug}',      [RegionController::class, 'show']);
$router->get('/circuits/{slug}',     [CircuitController::class, 'show']);

// --- the 100,000-visit corpus. /insights is the dashboard; /insights/{slug}
//     is one destination's retention detail, and ?fragment=1 on it is the
//     drawer's fifth tab.
$router->get('/insights',        [InsightsController::class, 'index']);
$router->get('/insights/{slug}', [InsightsController::class, 'show']);

// --- JSON, for the offline field packets and the service worker cache
$router->get('/api/destinations',        [DestinationController::class, 'apiIndex']);
$router->get('/api/destinations/{slug}', [DestinationController::class, 'apiShow']);
$router->get('/api/insights',            [InsightsController::class, 'api']);
$router->get('/api/insights/{slug}',     [InsightsController::class, 'api']);

// --- contribute
$router->get('/submit',  [SubmissionController::class, 'form']);
$router->post('/submit', [SubmissionController::class, 'store']);
