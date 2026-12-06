<?php
/**
 * One destination's retention page. The body is the same partial the drawer's
 * fifth tab renders, with a cohort heatmap and the arrival curve added --
 * things that need more width than a slide-over has.
 *
 * @var array $d
 * @var array $a
 * @var array|null $h
 */

use App\Core\Chart;

$cohortCols = [3, 6, 12, 24, 36];
$monthly    = \App\Models\Analytics::monthlySeries((int) $d['destination_id']);
?>
<main class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-8 sm:py-10 space-y-8">

    <header class="space-y-4">
        <nav class="flex flex-wrap items-center gap-2 text-xs">
            <a href="<?= e(url('/')) ?>" class="text-stone-500 hover:text-forest">Atlas</a>
            <span class="text-stone-300">/</span>
            <a href="<?= e(url('/insights')) ?>" class="text-stone-500 hover:text-forest">Return Visits</a>
            <span class="text-stone-300">/</span>
            <span class="font-semibold text-forest"><?= e($d['name']) ?></span>
        </nav>

        <div class="flex flex-wrap items-end justify-between gap-4">
            <div class="space-y-2">
                <div class="flex flex-wrap items-center gap-x-2 gap-y-1 text-xs text-stone-500">
                    <a href="<?= e(url('/regions/' . $d['region_slug'])) ?>" class="font-semibold text-terracotta uppercase tracking-wider hover:underline"><?= e($d['region']) ?></a>
                    <span>&bull;</span>
                    <span><?= e($d['muncity']) ?>, <?= e($d['province']) ?></span>
                    <span>&bull;</span>
                    <span><?= e($d['category']) ?></span>
                </div>
                <h1 class="font-serif text-3xl sm:text-4xl font-bold text-forest leading-tight"><?= e($d['name']) ?></h1>
            </div>
            <a href="<?= e(url('/destinations/' . $d['slug'])) ?>"
               class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl text-sm font-semibold text-forest bg-forest/5 hover:bg-forest/10 border border-forest/15 transition">
                <i data-lucide="book-open" class="w-4 h-4 text-terracotta"></i> Story, fares and etiquette
            </a>
        </div>
    </header>

    <?= view('partials/returns-panel', ['d' => $d, 'a' => $a]) ?>

    <!-- The two figures that need the width this page has and the drawer does not. -->
    <section class="bg-white rounded-2xl border border-stone-200/80 p-6 space-y-3">
        <h2 class="font-serif text-xl font-bold text-forest">Visits across the window</h2>
        <p class="text-xs text-stone-600 leading-relaxed">
            Month by month from <?= shortDate($h['first_visit'] ?? null) ?> to
            <?= shortDate($h['last_visit'] ?? null) ?>, repeat visits shaded within the total. The
            2021 floor and the recovery through 2022 are the generator's post-pandemic arrival curve,
            which is real in shape and invented in level.
        </p>
        <?php
        $vals  = array_map(static fn ($r) => (int) $r['visits'], $monthly);
        $reps  = array_map(static fn ($r) => (int) $r['repeat_visits'], $monthly);
        $maxV  = $vals === [] ? 0 : max($vals);
        ?>
        <?php if ($maxV > 0): ?>
            <?= Chart::legend(['All visits' => '#C4E3D9', 'Of which repeat' => Chart::REPEAT]) ?>
            <?php
            $n = count($vals);
            $w = 900; $hgt = 180; $padB = 22; $padT = 8;
            $bw = max(1.6, ($w / $n) - 1.6);
            $svg = '<svg viewBox="0 0 ' . $w . ' ' . $hgt . '" class="w-full h-auto" role="img"'
                 . ' aria-label="Visits per month to ' . e($d['name']) . '">';
            foreach ($vals as $i => $v) {
                $x  = ($w / $n) * $i;
                $hA = ($v / $maxV) * ($hgt - $padT - $padB);
                $hR = ($reps[$i] / $maxV) * ($hgt - $padT - $padB);
                $ym = $monthly[$i]['ym'];
                $svg .= '<g data-tip="' . e($ym) . ' &mdash; ' . number_format($v) . ' visits, '
                      . number_format($reps[$i]) . ' of them returns">'
                      // Total, then the repeat portion drawn over it from the
                      // same baseline: one shared baseline, not a stack, so
                      // both are read against the same zero.
                      . '<rect x="' . round($x, 2) . '" y="' . round($hgt - $padB - $hA, 2) . '" width="' . round($bw, 2) . '"'
                      . ' height="' . round($hA, 2) . '" rx="2" fill="#C4E3D9"/>'
                      . '<rect x="' . round($x, 2) . '" y="' . round($hgt - $padB - $hR, 2) . '" width="' . round($bw, 2) . '"'
                      . ' height="' . round($hR, 2) . '" rx="2" fill="' . Chart::REPEAT . '"/>'
                      . '</g>';
                if (substr($ym, 5) === '01' || $i === 0) {
                    // The first label would be centred on x=0 and lose half
                    // its characters off the left edge, so it anchors left.
                    $anchor = $i === 0 ? 'start' : 'middle';
                    $lx = $i === 0 ? $x : $x + $bw / 2;
                    $svg .= '<text x="' . round($lx, 2) . '" y="' . ($hgt - 6) . '" text-anchor="' . $anchor . '"'
                          . ' font-size="9.5" fill="#A8A29E">' . substr($ym, 0, 4) . '</text>';
                }
            }
            $svg .= '<line x1="0" y1="' . ($hgt - $padB) . '" x2="' . $w . '" y2="' . ($hgt - $padB) . '"'
                  . ' stroke="#E7E5E4" stroke-width="1"/></svg>';
            echo $svg;
            ?>
        <?php else: ?>
            <p class="text-xs text-stone-400 italic py-6 text-center">No visits recorded here.</p>
        <?php endif; ?>
    </section>

    <?php if (($a['cohorts']['cohorts'] ?? []) !== []): ?>
        <section class="bg-white rounded-2xl border border-stone-200/80 p-6 space-y-4">
            <div class="space-y-1.5">
                <h2 class="font-serif text-xl font-bold text-forest">Cohort retention here</h2>
                <p class="text-xs text-stone-600 leading-relaxed max-w-2xl">
                    Of the people whose first visit to <?= e($d['name']) ?> fell in a given quarter, the
                    share who had returned within three, six, twelve, twenty-four and thirty-six months.
                    Cells thin out quickly on a single destination &mdash; a quarter may hold only a handful
                    of first-timers &mdash; so read the columns, not individual cells. A dashed cell means
                    the window has not closed yet.
                </p>
            </div>
            <div class="overflow-x-auto">
                <div class="min-w-[420px] max-w-2xl">
                    <?= Chart::heatmap($a['cohorts']['cohorts'], $cohortCols, $a['cohorts']['cells'],
                            ['aria' => 'Cohort retention for ' . $d['name']]) ?>
                </div>
            </div>
        </section>
    <?php endif; ?>

    <section class="flex flex-wrap items-center justify-between gap-3 text-xs text-stone-500">
        <p>
            Rank <?= (int) ($a['peers']['rank_overall'] ?? 0) ?> of
            <?= (int) ($a['peers']['n'] ?? 0) ?> destinations by return rate.
        </p>
        <a href="<?= e(url('/api/insights/' . $d['slug'])) ?>" class="inline-flex items-center gap-1.5 hover:text-forest">
            <i data-lucide="braces" class="w-3.5 h-3.5"></i> This page as JSON
        </a>
    </section>
</main>
