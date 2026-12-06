<?php
declare(strict_types=1);

namespace App\Core;

/**
 * Server-rendered chart marks for the insights pages.
 *
 * No chart library. Every figure here is HTML or inline SVG built from the
 * rollup tables, which means the page renders with JavaScript off and the
 * numbers it draws are the numbers in the database -- there is no client-side
 * transform step that could quietly disagree with the SQL.
 *
 * --- the palette ------------------------------------------------------------
 *
 * The atlas identity is forest #143D30 and terracotta #C87D32. Forest itself
 * cannot carry a data mark: measured against a white chart surface it fails
 * both the lightness band (L 0.33, band 0.43-0.78) and the chroma floor
 * (0.052, floor 0.10) -- it reads as near-black, not as a series. So the
 * series green is the ramp step that does pass, #2E9B7A, which is the same hue
 * stepped up until it is legible as a mark. Validated as a pair:
 *
 *     #2E9B7A / #C87D32  ->  lightness PASS, chroma PASS,
 *                            CVD separation 8.7 (protan), normal-vision 19.4,
 *                            contrast vs white PASS
 *
 * Two series is the whole categorical need on these pages: every figure is
 * either one series (magnitude -> the sequential forest ramp) or the
 * first-visit / repeat-visit comparison (identity -> the validated pair).
 * Nothing here needs a third hue, so none is invented. Forest proper stays
 * what it is in the rest of the app: text and chrome.
 */
final class Chart
{
    /** First visit. Terracotta, unchanged from the atlas palette. */
    public const FIRST = '#C87D32';

    /** Repeat visit. The forest hue, stepped up to clear the mark checks. */
    public const REPEAT = '#2E9B7A';

    /**
     * Sequential forest ramp, light -> dark, monotone in contrast against
     * white (1.16 -> 12.07). The full range is for continuous magnitude; an
     * ordinal use starts at index 2 so the lightest step never carries meaning.
     */
    public const RAMP = [
        '#E3F1EC', '#C4E3D9', '#A6D4C4', '#85C4B0', '#5FB194',
        '#2E9B7A', '#1E7A5F', '#176448', '#124E39', '#143D30',
    ];

    private const GRID = '#E7E5E4';   // stone-200: recessive, never read directly
    private const INK  = '#44403C';   // stone-700: text ink, never a series colour

    public const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                           'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

    /** A ramp step for a 0..1 magnitude. */
    public static function rampStep(float $t, bool $ordinal = false): string
    {
        $lo = $ordinal ? 2 : 0;
        $t  = max(0.0, min(1.0, $t));
        $i  = $lo + (int) round($t * (count(self::RAMP) - 1 - $lo));
        return self::RAMP[$i];
    }

    /**
     * Meter list: a name, a bar and a figure per row, bars on one shared
     * scale. This is the form for "several ratios, one per named row" -- a
     * leaderboard of return rates is exactly that, and bars on one baseline
     * compare far more exactly than any pie or donut would.
     *
     * $rows: ['label' => string, 'value' => float, 'display' => string,
     *         'meta' => string|null, 'href' => string|null, 'tip' => string|null]
     */
    public static function meterList(array $rows, array $opts = []): string
    {
        if ($rows === []) {
            return self::empty();
        }
        $max   = (float) ($opts['max'] ?? max(array_map(static fn ($r) => (float) $r['value'], $rows)));
        $max   = $max > 0 ? $max : 1.0;
        $color = (string) ($opts['color'] ?? '');
        $shade = $color === '';   // no fixed colour: shade each bar by its own magnitude
        $rank  = (bool) ($opts['rank'] ?? false);

        $out = '<ol class="space-y-2.5 list-none">';
        foreach ($rows as $i => $r) {
            $t    = (float) $r['value'] / $max;
            $fill = $shade ? self::rampStep($t, true) : $color;
            $name = e((string) $r['label']);
            if (!empty($r['href'])) {
                $name = '<a href="' . e((string) $r['href']) . '" class="hover:text-forest hover:underline">' . $name . '</a>';
            }
            $out .= '<li class="group">'
                 .    '<div class="flex items-baseline justify-between gap-3 mb-1">'
                 .      '<span class="text-[13px] font-medium text-stone-800 truncate">'
                 .        ($rank ? '<span class="text-stone-400 tabular-nums mr-1.5">' . ($i + 1) . '</span>' : '')
                 .        $name
                 .      '</span>'
                 .      '<span class="text-[13px] font-semibold tabular-nums text-forest shrink-0">' . e((string) $r['display']) . '</span>'
                 .    '</div>'
                 .    '<div class="flex items-center gap-2">'
                 .      '<div class="relative h-2 flex-1 rounded-full bg-stone-200/70 overflow-hidden"'
                 .           (isset($r['tip']) ? ' data-tip="' . e((string) $r['tip']) . '"' : '')
                 .           '>'
                 .        '<div class="absolute inset-y-0 left-0 rounded-full transition-[width]"'
                 .             ' style="width:' . round(max(1.5, $t * 100), 2) . '%;background:' . $fill . '"></div>'
                 .      '</div>'
                 .      (isset($r['meta'])
                            ? '<span class="text-[11px] text-stone-500 tabular-nums shrink-0 w-28 text-right truncate" title="' . e((string) $r['meta']) . '">' . e((string) $r['meta']) . '</span>'
                            : '')
                 .    '</div>'
                 .  '</li>';
        }
        return $out . '</ol>';
    }

    /**
     * Dumbbell rows: first-visit share against repeat-visit share, one row per
     * reason or origin. "Before -> after per item" is the dumbbell's job, and
     * the gap between the two dots is the entire point of these pages -- it is
     * the shift in why people come, between the first trip and the next one.
     *
     * Built in HTML rather than SVG on purpose. These rows sit in cards of
     * very different widths -- a full-bleed section and a narrow sidebar
     * column -- and an SVG scaled to fit takes its text with it, so the same
     * figure ends up with 22px labels in one card and 6px labels in the next.
     * HTML text stays the size it was asked to be; only the track stretches.
     *
     * $rows: ['label' => string, 'first' => float, 'repeat' => float]  (0..1)
     */
    public static function dumbbells(array $rows, array $opts = []): string
    {
        if ($rows === []) {
            return self::empty();
        }
        $max = 0.0;
        foreach ($rows as $r) {
            $max = max($max, (float) $r['first'], (float) $r['repeat']);
        }
        $max = $max > 0 ? min(1.0, $max * 1.1) : 1.0;
        $labelCol = (string) ($opts['label_col'] ?? '9.5rem');

        $out = '<div class="space-y-0.5" role="img" aria-label="'
             . e((string) ($opts['aria'] ?? 'First visit against repeat visit share')) . '">';

        foreach ($rows as $r) {
            $f = (float) $r['first'] / $max * 100;
            $t = (float) $r['repeat'] / $max * 100;
            $gain = (float) $r['repeat'] - (float) $r['first'];
            $tip = e((string) $r['label']) . ' &mdash; first visits '
                 . number_format((float) $r['first'] * 100, 1) . '%, repeat visits '
                 . number_format((float) $r['repeat'] * 100, 1) . '%';

            $out .= '<div class="grid items-center gap-3 py-1.5 rounded-lg hover:bg-stone-50/80 transition"'
                 .  ' style="grid-template-columns:' . e($labelCol) . ' minmax(0,1fr) 4.4rem"'
                 .  ' data-tip="' . $tip . '">'
                 .    '<span class="text-[12.5px] text-stone-700 text-right truncate">' . e((string) $r['label']) . '</span>'
                 .    '<span class="relative block h-5">'
                 // The 1px rule is the row's own zero-to-max context; the 2px
                 // segment between the dots is the mark that carries the shift.
                 .      '<span class="absolute inset-x-0 top-1/2 -translate-y-1/2 h-px bg-stone-200"></span>'
                 .      '<span class="absolute top-1/2 -translate-y-1/2 h-0.5 rounded-full bg-stone-300"'
                 .           ' style="left:' . round(min($f, $t), 2) . '%;width:' . round(abs($t - $f), 2) . '%"></span>'
                 .      '<span class="absolute top-1/2 w-[11px] h-[11px] rounded-full ring-2 ring-white -translate-y-1/2 -translate-x-1/2"'
                 .           ' style="left:' . round($f, 2) . '%;background:' . self::FIRST . '"></span>'
                 .      '<span class="absolute top-1/2 w-[11px] h-[11px] rounded-full ring-2 ring-white -translate-y-1/2 -translate-x-1/2"'
                 .           ' style="left:' . round($t, 2) . '%;background:' . self::REPEAT . '"></span>'
                 .    '</span>'
                 .    '<span class="text-[11.5px] font-semibold tabular-nums text-right"'
                 .         ' style="color:' . ($gain >= 0 ? '#176448' : '#8C6239') . '">'
                 .      ($gain >= 0 ? '+' : '&minus;') . number_format(abs($gain) * 100, 1) . ' pt</span>'
                 .  '</div>';
        }

        // The axis, once, under the rows.
        $out .= '<div class="grid gap-3 pt-1" style="grid-template-columns:' . e($labelCol) . ' minmax(0,1fr) 4.4rem">'
             .  '<span></span>'
             .  '<span class="relative block h-4 border-t border-stone-200">';
        foreach ([0.0, 0.5, 1.0] as $frac) {
            $out .= '<span class="absolute top-1 text-[10px] text-stone-400 -translate-x-1/2 tabular-nums"'
                 .  ' style="left:' . ($frac * 100) . '%">' . round($max * $frac * 100) . '%</span>';
        }
        return $out . '</span><span></span></div></div>';
    }

    /**
     * Monthly curve. One series, so one hue and no legend -- the title names
     * it. The peak and the trough are the only directly labelled points;
     * printing a number on all twelve would bury the shape.
     *
     * $values: 12 numbers, January first.
     */
    public static function monthCurve(array $values, array $opts = []): string
    {
        $values = array_values($values);
        if (count($values) !== 12) {
            return self::empty();
        }
        $max = max($values);
        $min = min($values);
        if ($max <= 0) {
            return self::empty();
        }
        $w = 900;
        $h = (int) ($opts['height'] ?? 300);
        $padL = 8;
        $padR = 8;
        $padT = 24;
        $padB = 26;
        $plotW = $w - $padL - $padR;
        $plotH = $h - $padT - $padB;
        $x = static fn (int $i): float => $padL + ($plotW / 11) * $i;
        $y = static fn (float $v): float => $padT + $plotH - ($v / $max) * $plotH;

        $peak   = (int) array_search($max, $values, true);
        $trough = (int) array_search($min, $values, true);

        $line = '';
        $area = 'M ' . $x(0) . ' ' . ($padT + $plotH);
        foreach ($values as $i => $v) {
            $line .= ($i === 0 ? 'M ' : ' L ') . round($x($i), 2) . ' ' . round($y((float) $v), 2);
            $area .= ' L ' . round($x($i), 2) . ' ' . round($y((float) $v), 2);
        }
        $area .= ' L ' . $x(11) . ' ' . ($padT + $plotH) . ' Z';

        $svg = '<svg viewBox="0 0 ' . $w . ' ' . $h . '" class="w-full h-auto" role="img"'
             . ' aria-label="' . e((string) ($opts['aria'] ?? 'Visits by calendar month')) . '">'
             . '<defs><linearGradient id="cv' . substr(md5(implode(',', $values)), 0, 6) . '" x1="0" y1="0" x2="0" y2="1">'
             . '<stop offset="0%" stop-color="' . self::REPEAT . '" stop-opacity="0.26"/>'
             . '<stop offset="100%" stop-color="' . self::REPEAT . '" stop-opacity="0.02"/>'
             . '</linearGradient></defs>'
             . '<line x1="' . $padL . '" y1="' . ($padT + $plotH) . '" x2="' . ($w - $padR) . '" y2="' . ($padT + $plotH) . '"'
             . ' stroke="' . self::GRID . '" stroke-width="1"/>'
             . '<path d="' . $area . '" fill="url(#cv' . substr(md5(implode(',', $values)), 0, 6) . ')"/>'
             . '<path d="' . $line . '" fill="none" stroke="' . self::REPEAT . '" stroke-width="2"'
             . ' stroke-linecap="round" stroke-linejoin="round"/>';

        foreach ($values as $i => $v) {
            $marked = $i === $peak || $i === $trough;
            $svg .= '<g data-tip="' . self::MONTHS[$i] . ' &mdash; ' . compactNum($v) . ' visits">'
                 .  '<rect x="' . ($x($i) - $plotW / 22) . '" y="' . $padT . '" width="' . ($plotW / 11) . '"'
                 .  ' height="' . $plotH . '" fill="transparent"/>'
                 .  '<circle cx="' . round($x($i), 2) . '" cy="' . round($y((float) $v), 2) . '"'
                 .  ' r="' . ($marked ? 5 : 3.2) . '" fill="' . ($marked ? self::REPEAT : '#fff') . '"'
                 .  ' stroke="' . self::REPEAT . '" stroke-width="2"/>'
                 .  '</g>';
        }
        $svg .= '<text x="' . round($x($peak), 2) . '" y="' . max(12, round($y($max) - 10, 2)) . '" text-anchor="middle"'
             .  ' font-size="10.5" font-weight="700" fill="#176448">peak &middot; ' . self::MONTHS[$peak] . '</text>'
             .  '<text x="' . round($x($trough), 2) . '" y="' . round($y($min) + 18, 2) . '" text-anchor="middle"'
             .  ' font-size="10.5" font-weight="600" fill="#A8A29E">trough &middot; ' . self::MONTHS[$trough] . '</text>';

        foreach (self::MONTHS as $i => $m) {
            $svg .= '<text x="' . round($x($i), 2) . '" y="' . ($h - 8) . '" text-anchor="middle" font-size="9.5"'
                 .  ' fill="#A8A29E">' . $m[0] . '</text>';
        }
        return $svg . '</svg>';
    }

    /**
     * Cohort retention heatmap: continuous magnitude on a grid, so one hue,
     * more-is-darker, with a 2px surface gap between cells. The lightest step
     * is allowed here -- on a sequential scale "near zero" receding toward the
     * surface is the correct reading.
     *
     * $rowKeys: cohort labels. $colKeys: months-since values.
     * $cells[$rowKey][$colKey] = ['retention' => float, 'cohort_size' => int]
     */
    public static function heatmap(array $rowKeys, array $colKeys, array $cells, array $opts = []): string
    {
        if ($rowKeys === [] || $colKeys === []) {
            return self::empty();
        }
        $cellW = 86;
        $cellH = 34;
        $labelW = 86;
        $padT = 24;
        $w = $labelW + count($colKeys) * $cellW;
        $h = $padT + count($rowKeys) * $cellH + 8;
        $max = (float) ($opts['max'] ?? 0.0);
        if ($max <= 0) {
            foreach ($cells as $row) {
                foreach ($row as $c) {
                    $max = max($max, (float) $c['retention']);
                }
            }
            $max = $max > 0 ? $max : 1.0;
        }

        $svg = '<svg viewBox="0 0 ' . $w . ' ' . $h . '" class="w-full h-auto" role="img"'
             . ' aria-label="' . e((string) ($opts['aria'] ?? 'Cohort retention')) . '">';
        foreach ($colKeys as $j => $col) {
            $svg .= '<text x="' . ($labelW + $j * $cellW + $cellW / 2) . '" y="14" text-anchor="middle"'
                 .  ' font-size="10" font-weight="600" fill="#78716C">+' . e((string) $col) . ' mo</text>';
        }
        foreach ($rowKeys as $i => $row) {
            $cy = $padT + $i * $cellH;
            $svg .= '<text x="' . ($labelW - 10) . '" y="' . ($cy + $cellH / 2 + 3.5) . '" text-anchor="end"'
                 .  ' font-size="10.5" fill="' . self::INK . '">' . e((string) $row) . '</text>';
            foreach ($colKeys as $j => $col) {
                $c = $cells[$row][$col] ?? null;
                $cx = $labelW + $j * $cellW;
                if ($c === null) {
                    // No cell is not zero retention: this cohort has not had
                    // that many months to come back in yet. Leave it blank.
                    $svg .= '<rect x="' . ($cx + 1) . '" y="' . ($cy + 1) . '" width="' . ($cellW - 2) . '"'
                         .  ' height="' . ($cellH - 2) . '" rx="3" fill="#FAFAF9"'
                         .  ' stroke="' . self::GRID . '" stroke-width="1" stroke-dasharray="2 2"/>';
                    continue;
                }
                $t    = (float) $c['retention'] / $max;
                $fill = self::rampStep($t);
                $dark = $t > 0.55;
                $svg .= '<g data-tip="' . e((string) $row) . ' cohort, ' . e((string) $col) . ' months &mdash; '
                     .  round((float) $c['retention'] * 100, 1) . '% of ' . compactNum($c['cohort_size']) . ' came back">'
                     .  '<rect x="' . ($cx + 1) . '" y="' . ($cy + 1) . '" width="' . ($cellW - 2) . '"'
                     .  ' height="' . ($cellH - 2) . '" rx="3" fill="' . $fill . '"/>'
                     .  '<text x="' . ($cx + $cellW / 2) . '" y="' . ($cy + $cellH / 2 + 3.5) . '" text-anchor="middle"'
                     .  ' font-size="10" font-weight="600" fill="' . ($dark ? '#FFFFFF' : '#1C1917') . '">'
                     .  round((float) $c['retention'] * 100) . '%</text>'
                     .  '</g>';
            }
        }
        return $svg . '</svg>';
    }

    /**
     * Sparkline for a stat tile. No axis, no labels -- it carries shape only,
     * and the tile's own figure carries the value.
     */
    public static function sparkline(array $values, string $color = self::REPEAT): string
    {
        $values = array_values(array_map('floatval', $values));
        if (count($values) < 2) {
            return '';
        }
        $max = max($values);
        $min = min($values);
        $span = ($max - $min) > 0 ? ($max - $min) : 1.0;
        $w = 120;
        $h = 28;
        $d = '';
        foreach ($values as $i => $v) {
            $x = ($w / (count($values) - 1)) * $i;
            $y = 3 + (1 - ($v - $min) / $span) * ($h - 6);
            $d .= ($i === 0 ? 'M ' : ' L ') . round($x, 2) . ' ' . round($y, 2);
        }
        return '<svg viewBox="0 0 ' . $w . ' ' . $h . '" class="w-[120px] h-7" aria-hidden="true">'
             . '<path d="' . $d . '" fill="none" stroke="' . $color . '" stroke-width="2"'
             . ' stroke-linecap="round" stroke-linejoin="round"/></svg>';
    }

    /** A stat tile: hero figure, label, and an optional note or sparkline. */
    public static function tile(string $label, string $value, ?string $note = null, string $extra = ''): string
    {
        return '<div class="bg-white rounded-2xl border border-stone-200/80 p-5 flex flex-col gap-1">'
             . '<div class="text-[11px] font-bold uppercase tracking-wider text-stone-500">' . e($label) . '</div>'
             . '<div class="font-serif text-3xl sm:text-[2.1rem] font-bold text-forest leading-none tabular-nums">' . e($value) . '</div>'
             . ($note !== null ? '<div class="text-xs text-stone-500 leading-snug">' . e($note) . '</div>' : '')
             . ($extra !== '' ? '<div class="mt-1">' . $extra . '</div>' : '')
             . '</div>';
    }

    /**
     * The legend. Present whenever two series share a figure, so identity is
     * never carried by colour alone.
     */
    public static function legend(array $pairs): string
    {
        $out = '<div class="flex flex-wrap items-center gap-4 text-[11px] font-semibold text-stone-600">';
        foreach ($pairs as $label => $color) {
            $out .= '<span class="inline-flex items-center gap-1.5">'
                 .  '<span class="w-2.5 h-2.5 rounded-full ring-2 ring-white" style="background:' . e($color) . '"></span>'
                 .  e((string) $label) . '</span>';
        }
        return $out . '</div>';
    }

    private static function empty(): string
    {
        return '<p class="text-xs text-stone-400 italic py-6 text-center">Not enough visits here to draw this yet.</p>';
    }
}
