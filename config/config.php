<?php
/**
 * AvenTour configuration.
 *
 * Copy to config.local.php to override on a given machine; config.local.php is
 * loaded last and wins. Never commit real credentials here.
 */
declare(strict_types=1);

$config = [
    'app' => [
        'name'     => 'AvenTour',
        'tagline'  => 'Adventure + Tour - Mindanao Cultural & Travel Atlas',
        'env'      => 'development',
        'timezone' => 'Asia/Manila',
        // "today" for the generated visit corpus; analytics windows end here so
        // the dashboard does not drift against the dataset.
        'as_of'    => '2026-12-06',
    ],
    'db' => [
        'host'     => '127.0.0.1',
        'port'     => 3306,
        'database' => 'aventour',
        'username' => 'root',
        'password' => '',
    ],
    // Where session state lives. 'native' is PHP's own file-backed session,
    // right for XAMPP. A serverless deployment overrides this to 'cookie',
    // because container instances share no filesystem -- see app/Core/Session.php.
    'session' => [
        'driver' => 'native',
        'key'    => '',
    ],
    'paths' => [
        'root'  => dirname(__DIR__),
        'views' => dirname(__DIR__) . '/app/Views',
        'logs'  => dirname(__DIR__) . '/storage/logs',
    ],
    'pagination' => ['per_page' => 24],
];

$local = __DIR__ . '/config.local.php';
if (is_file($local)) {
    $config = array_replace_recursive($config, require $local);
}

return $config;
