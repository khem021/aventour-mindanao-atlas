<?php
declare(strict_types=1);

namespace App\Core;

/**
 * Session state: CSRF token, flash messages, and the old input a failed form
 * is redrawn from.
 *
 * Two drivers, because the project has two homes.
 *
 * `native` is PHP's own session: a file in the server's temp directory. That
 * is right on XAMPP and on any single long-lived host.
 *
 * `cookie` keeps the whole payload in one signed cookie instead, and exists
 * for serverless deployment (Vercel's container runtime, Cloud Run, Lambda).
 * There, every request may land on a different instance with its own empty
 * filesystem, so a token written by the POST handler is simply gone by the
 * time the redirect comes back -- the submit form would fail intermittently
 * with "your session expired", which is the worst kind of bug to chase. The
 * payload here is tiny (a token and at most one form's worth of input), so a
 * cookie carries it comfortably and no shared store is needed.
 *
 * The cookie is HMAC-signed with app.session.key: the client can read it, but
 * cannot forge one. Nothing secret is ever put in it.
 */
final class Session
{
    private const COOKIE = 'av_state';

    /** Browsers drop cookies over ~4 KB; stay well under with headroom. */
    private const MAX_BYTES = 3600;

    private static bool $cookieDriver = false;

    /** Untyped on purpose: store() returns it by reference. */
    private static $data = [];

    public static function start(): void
    {
        self::$cookieDriver = Config::get('session.driver', 'native') === 'cookie';

        if (self::$cookieDriver) {
            self::$data = self::decode((string) ($_COOKIE[self::COOKIE] ?? ''));
            return;
        }
        if (session_status() === PHP_SESSION_ACTIVE) {
            return;
        }
        session_set_cookie_params([
            'httponly' => true,
            'samesite' => 'Lax',
            'secure'   => self::isHttps(),
        ]);
        session_start();
    }

    /** The live store, by reference, whichever driver is in play. */
    private static function &store(): array
    {
        if (self::$cookieDriver) {
            return self::$data;
        }
        if (!isset($_SESSION) || !is_array($_SESSION)) {
            $_SESSION = [];
        }
        return $_SESSION;
    }

    public static function get(string $key, $default = null)
    {
        $store = &self::store();
        return $store[$key] ?? $default;
    }

    public static function put(string $key, $value): void
    {
        $store = &self::store();
        $store[$key] = $value;
        self::persist();
    }

    public static function forget(string $key): void
    {
        $store = &self::store();
        unset($store[$key]);
        self::persist();
    }

    /** One-request message, read once then gone. */
    public static function flash(string $type, string $message): void
    {
        $store = &self::store();
        $store['_flash'][] = ['type' => $type, 'message' => $message];
        self::persist();
    }

    public static function takeFlash(): array
    {
        return self::take('_flash');
    }

    /** Keeps submitted values so a failed form can be redrawn. */
    public static function flashInput(array $input, array $errors): void
    {
        unset($input['_token'], $input['password']);
        $store = &self::store();
        $store['_old']    = $input;
        $store['_errors'] = $errors;
        self::persist();
    }

    public static function takeOld(): array
    {
        return self::take('_old');
    }

    public static function takeErrors(): array
    {
        return self::take('_errors');
    }

    /** Read a key and clear it in one go. */
    private static function take(string $key): array
    {
        $store = &self::store();
        $value = $store[$key] ?? [];
        unset($store[$key]);
        self::persist();
        return is_array($value) ? $value : [];
    }

    public static function regenerate(): void
    {
        if (self::$cookieDriver) {
            // No session id to rotate. Rotating the CSRF token is the
            // equivalent act and is what callers actually want.
            $store = &self::store();
            unset($store['_csrf']);
            self::persist();
            return;
        }
        session_regenerate_id(true);
    }

    public static function destroy(): void
    {
        if (self::$cookieDriver) {
            self::$data = [];
            self::writeCookie('', time() - 42000);
            return;
        }
        $_SESSION = [];
        if (ini_get('session.use_cookies')) {
            $p = session_get_cookie_params();
            setcookie(session_name(), '', time() - 42000, $p['path'], $p['domain'], (bool) $p['secure'], (bool) $p['httponly']);
        }
        session_destroy();
    }

    // --- cookie driver internals ------------------------------------------

    /**
     * Write the cookie now rather than at shutdown.
     *
     * Every mutation in this application happens before any output: the POST
     * handlers flash and redirect, and index.php drains flash/old/errors
     * before the router runs. Waiting for a shutdown hook would mean calling
     * setcookie() after headers were sent, which does nothing and warns. If
     * output has somehow already begun the value was consumed in-process
     * anyway, so skipping the write loses nothing.
     */
    private static function persist(): void
    {
        if (!self::$cookieDriver || headers_sent()) {
            return;
        }
        $data = self::$data;
        if ($data === []) {
            if (isset($_COOKIE[self::COOKIE])) {
                self::writeCookie('', time() - 42000);
            }
            return;
        }
        $value = self::encode($data);

        // Old input is the only part that can grow: a long submission story
        // is thousands of bytes. Drop it rather than emit a cookie the
        // browser will silently refuse, which would take the CSRF token with
        // it. The form redraws empty; the errors still show.
        if (strlen($value) > self::MAX_BYTES && isset($data['_old'])) {
            unset($data['_old']);
            $value = self::encode($data);
        }
        if (strlen($value) > self::MAX_BYTES) {
            return;
        }
        self::writeCookie($value, 0);
    }

    private static function writeCookie(string $value, int $expires): void
    {
        setcookie(self::COOKIE, $value, [
            'expires'  => $expires,
            'path'     => '/',
            'httponly' => true,
            'samesite' => 'Lax',
            'secure'   => self::isHttps(),
        ]);
        $_COOKIE[self::COOKIE] = $value;
    }

    private static function encode(array $data): string
    {
        $body = self::b64(json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES));
        return $body . '.' . self::b64(hash_hmac('sha256', $body, self::key(), true));
    }

    /** @return array<string,mixed> empty on a missing, malformed or unsigned value */
    private static function decode(string $raw): array
    {
        if ($raw === '' || strpos($raw, '.') === false) {
            return [];
        }
        [$body, $sig] = explode('.', $raw, 2);
        $expected = self::b64(hash_hmac('sha256', $body, self::key(), true));
        if (!hash_equals($expected, $sig)) {
            return [];
        }
        $data = json_decode((string) self::unb64($body), true);
        return is_array($data) ? $data : [];
    }

    private static function key(): string
    {
        $key = (string) Config::get('session.key', '');
        if ($key !== '') {
            return $key;
        }
        // No APP_KEY set. Fine on a developer machine; on a deployment it
        // means every instance derives the same weak key, so the signature
        // proves nothing. README says to set it; say so in the log too.
        error_log('AvenTour: session.key is empty -- set APP_KEY. Falling back to a derived key.');
        return hash('sha256', 'aventour|' . (string) Config::get('db.database'), true);
    }

    private static function b64(string $bin): string
    {
        return rtrim(strtr(base64_encode($bin), '+/', '-_'), '=');
    }

    private static function unb64(string $text): string
    {
        return (string) base64_decode(strtr($text, '-_', '+/'), true);
    }

    private static function isHttps(): bool
    {
        if (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off') {
            return true;
        }
        // Vercel, and every other proxy that terminates TLS for us.
        return ($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '') === 'https';
    }
}
