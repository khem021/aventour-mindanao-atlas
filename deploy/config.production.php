<?php
/**
 * Production overrides, copied into config/config.local.php by the Dockerfile.
 *
 * config.php loads config.local.php last and lets it win, so deployment needs
 * no edit to the committed configuration and no secret is ever in the repo or
 * in the image -- every value here comes from the platform's environment.
 *
 * Set these on Vercel (Settings > Environment Variables, or `vercel env add`):
 *
 *   APP_KEY   32+ random bytes, hex. Signs the session cookie.
 *             Generate with: php -r "echo bin2hex(random_bytes(32));"
 *   DB_HOST   hostname of the hosted MySQL
 *   DB_PORT   usually 3306, or 4000 on TiDB Cloud
 *   DB_NAME   aventour
 *   DB_USER   a read-mostly user is enough; only /submit writes
 *   DB_PASS   that user's password
 *   DB_SSL_CA path to a CA bundle inside the image, if the host requires TLS.
 *             Debian's is /etc/ssl/certs/ca-certificates.crt, which covers
 *             TiDB Cloud and Aiven.
 */
declare(strict_types=1);

return [
    'app' => [
        'env' => 'production',
    ],
    'session' => [
        // Container instances share no filesystem; see app/Core/Session.php.
        'driver' => 'cookie',
        'key'    => (string) getenv('APP_KEY'),
    ],
    'db' => [
        'host'     => (string) (getenv('DB_HOST') ?: '127.0.0.1'),
        'port'     => (int) (getenv('DB_PORT') ?: 3306),
        'database' => (string) (getenv('DB_NAME') ?: 'aventour'),
        'username' => (string) (getenv('DB_USER') ?: 'root'),
        'password' => (string) getenv('DB_PASS'),
        'ssl_ca'   => (string) getenv('DB_SSL_CA'),
    ],
];
