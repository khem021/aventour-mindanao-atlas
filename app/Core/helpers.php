<?php
declare(strict_types=1);

use App\Core\Csrf;
use App\Core\View;

/** Escape for HTML. Every echoed value in a view goes through this. */
function e($value): string
{
    return htmlspecialchars((string) ($value ?? ''), ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function url(string $path = '/'): string
{
    return View::url($path);
}

function csrf(): string
{
    return Csrf::field();
}

function redirect(string $path): void
{
    header('Location: ' . url($path), true, 302);
    exit;
}

function back(string $fallback = '/'): void
{
    $ref = $_SERVER['HTTP_REFERER'] ?? '';
    if (is_string($ref) && $ref !== '') {
        header('Location: ' . $ref, true, 302);
        exit;
    }
    redirect($fallback);
}

function old(string $key, $default = ''): string
{
    global $__old;
    return (string) ($__old[$key] ?? $default);
}

function errorFor(string $key): ?string
{
    global $__errors;
    return $__errors[$key] ?? null;
}

/** Peso amounts. Fares and fees in this atlas are whole pesos. */
function peso($amount, int $decimals = 0): string
{
    return "\u{20B1}" . number_format((float) $amount, $decimals);
}

function shortDate(?string $value): string
{
    return $value ? date('d M Y', strtotime($value)) : '--';
}

function longDate(?string $value): string
{
    return $value ? date('d M Y, g:i A', strtotime($value)) : '--';
}

/** 0.4213 -> "42.1%". Return rates and shares are stored as 0..1 ratios. */
function pct($ratio, int $decimals = 1): string
{
    return number_format(((float) $ratio) * 100, $decimals) . '%';
}

/** 100000 -> "100K". Used in headline tiles where the exact digit count is noise. */
function compactNum($n): string
{
    $n = (float) $n;
    if (abs($n) >= 1000000) {
        return rtrim(rtrim(number_format($n / 1000000, 1), '0'), '.') . 'M';
    }
    if (abs($n) >= 1000) {
        return rtrim(rtrim(number_format($n / 1000, 1), '0'), '.') . 'K';
    }
    return number_format($n);
}

/** Loyalty tier -> Tailwind classes for its chip. */
function tierClass(string $tier): string
{
    switch ($tier) {
        case 'Magnet':        return 'bg-terracotta text-white';
        case 'Strong Return': return 'bg-forest text-white';
        case 'Steady':        return 'bg-emerald-100 text-emerald-900';
        default:              return 'bg-stone-200 text-stone-700';
    }
}

/** Send a JSON response and stop. Every /api route ends here. */
function json($payload, int $status = 200): void
{
    http_response_code($status);
    header('Content-Type: application/json; charset=utf-8');
    header('X-Content-Type-Options: nosniff');
    echo json_encode($payload, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

/**
 * Render a partial from inside another view.
 *
 * Views are required into View::capture() but declare no namespace of their
 * own, so inside one an unqualified `View::capture` would resolve to a global
 * `\View` that does not exist. This is the one line of indirection that lets a
 * template include another template.
 */
function view(string $template, array $data = []): string
{
    return \App\Core\View::capture($template, $data);
}
