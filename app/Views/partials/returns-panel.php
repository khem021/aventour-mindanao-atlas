<?php
/**
 * One destination's repeat-visitation panel.
 *
 * Served two ways, like the destination drawer: the explorer's fifth tab
 * fetches it from /returns/{slug} and /insights/{slug} includes it directly.
 * Everything comes from dest_retention and its sibling rollups.
 *
 * @var array $d  destination (Destination::find)
 * @var array $a  analytics   (Analytics::forDestination)
 */

use App\Core\Chart;

$tierStyle = [
    'Magnet'        => ['bg-forest text-white',            'magnet'],
    'Strong Return' => ['bg-terracotta text-white',        'repeat-2'],
    'Steady'        => ['bg-amber-100 text-amber-900',     'activity'],
    'One-and-Done'  => ['bg-stone-200 text-stone-700',     'circle-slash'],
];
[$tierClass, $tierIcon] = $tierStyle[$a['loyalty_tier']] ?? ['bg-stone-200 text-stone-700', 'circle'];

$returnRate = (float) $a['return_rate'];
$meanRate   = (float) ($a['peers']['mean_rate'] ?? 0);
$rank       = (int)   ($a['peers']['rank_overall'] ?? 0);
$ofN        = (int)   ($a['peers']['n'] ?? 0);
$catPos     = (int)   ($a['peers']['category_rank']['pos'] ?? 0);
$catOf      = (int)   ($a['peers']['category_rank']['of_n'] ?? 0);

$firstRating  = (float) $a['first_visit_rating'];
$repeatRating = $a['repeat_visit_rating'] === null ? null : (float) $a['repeat_visit_rating'];

$monthVisits = array_map(static fn ($m) => $m['visits'], $a['seasonality']);
?>
<div class="space-y-5">

    <!-- The verdict, in one line, before any chart. -->
    <div class="bg-white p-5 rounded-2xl border border-stone-200/80 space-y-4">
        <div class="flex flex-wrap items-start justify-between gap-3">
            <div class="space-y-1">
                <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-terracotta">
                    <i data-lucide="repeat" class="w-4 h-4"></i> Do people come back?
                </div>
                <p class="text-sm text-slate-700 leading-relaxed max-w-xl">
                    <?= pct($returnRate) ?> of the <?= compactNum($a['unique_visitors']) ?> people recorded at
                    <strong><?= e($d['name']) ?></strong> came back to it at least once &mdash;
                    <?= $returnRate >= $meanRate ? 'above' : 'below' ?> the atlas median of <?= pct($meanRate) ?>.
                    <?php if ($a['median_gap_days'] !== null): ?>
                        Those who returned waited about <?= (int) $a['median_gap_days'] ?> days.
                    <?php endif; ?>
                </p>
            </div>
            <span class="px-3 py-1.5 rounded-full text-xs font-bold shadow-sm inline-flex items-center gap-1.5 shrink-0 <?= $tierClass ?>">
                <i data-lucide="<?= e($tierIcon) ?>" class="w-3.5 h-3.5"></i> <?= e($a['loyalty_tier']) ?>
            </span>
        </div>

        <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 pt-1">
            <?php foreach ([
                ['Return rate',  pct($returnRate),                           $rank > 0 ? 'rank ' . $rank . ' of ' . $ofN : null],
                ['Repeat visits', pct((float) $a['repeat_visit_share']),      'of ' . compactNum($a['total_visits']) . ' visits'],
                ['Trips / person', number_format((float) $a['avg_visits_per_visitor'], 2), 'recorded average'],
                ['Revisit intent', number_format((float) $a['avg_revisit_intent'], 2) . ' / 5', 'what they said on exit'],
            ] as [$label, $value, $note]): ?>
                <div class="rounded-xl bg-stone-50 border border-stone-200/70 p-3">
                    <div class="text-[10px] font-bold uppercase tracking-wider text-stone-500"><?= e($label) ?></div>
                    <div class="font-serif text-xl font-bold text-forest tabular-nums leading-tight"><?= e($value) ?></div>
                    <?php if ($note !== null): ?>
                        <div class="text-[10.5px] text-stone-500"><?= e($note) ?></div>
                    <?php endif; ?>
                </div>
            <?php endforeach; ?>
        </div>

        <?php if ($catPos > 0 && $catOf > 1): ?>
            <p class="text-[11.5px] text-stone-500 leading-relaxed border-t border-stone-200/70 pt-3">
                A return rate only means something next to comparable places: among the
                <?= $catOf ?> <?= e(strtolower($d['category'])) ?> destinations in the atlas, this one ranks
                <strong><?= $catPos ?></strong>. A city market earns a second trip far more easily than a
                day-long hike does, and the tier above is cut on the raw rate, not on the category.
            </p>
        <?php endif; ?>
    </div>

    <!-- Did the second trip go better than the first? -->
    <div class="bg-white p-5 rounded-2xl border border-stone-200/80 space-y-3">
        <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-forest">
            <i data-lucide="star" class="w-4 h-4 text-terracotta"></i> First trip against the next one
        </div>
        <?= Chart::legend(['First visit' => Chart::FIRST, 'Repeat visit' => Chart::REPEAT]) ?>
        <?= Chart::meterList([
            ['label' => 'Rating, first visit',  'value' => $firstRating,  'display' => number_format($firstRating, 2) . ' / 5',
             'meta' => null, 'tip' => 'Mean rating given by people on their first visit here'],
        ], ['max' => 5.0, 'color' => Chart::FIRST]) ?>
        <?php if ($repeatRating !== null): ?>
            <?= Chart::meterList([
                ['label' => 'Rating, repeat visit', 'value' => $repeatRating, 'display' => number_format($repeatRating, 2) . ' / 5',
                 'meta' => null, 'tip' => 'Mean rating given by people who had been here before'],
            ], ['max' => 5.0, 'color' => Chart::REPEAT]) ?>
            <p class="text-[11.5px] text-stone-500 leading-relaxed">
                <?php $delta = $repeatRating - $firstRating; ?>
                Returning visitors rate it <strong><?= number_format(abs($delta), 2) ?></strong> points
                <?= $delta >= 0 ? 'higher' : 'lower' ?> than first-timers do. A place that climbs on the
                second trip is usually one where the welcome, not the view, is the draw.
            </p>
        <?php else: ?>
            <p class="text-[11.5px] text-stone-500">Nobody in the corpus has come back here yet, so there is no second-trip rating to compare.</p>
        <?php endif; ?>
    </div>

    <!-- Seasonality -->
    <div class="bg-white p-5 rounded-2xl border border-stone-200/80 space-y-3">
        <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-forest">
            <i data-lucide="calendar-days" class="w-4 h-4 text-terracotta"></i> When they turn up
        </div>
        <?= Chart::monthCurve($monthVisits, ['aria' => 'Visits to ' . $d['name'] . ' by calendar month', 'height' => 260]) ?>
        <p class="text-[11.5px] text-stone-500 leading-relaxed">
            Visits by calendar month, all six years stacked together.
            <?php if (!empty($d['peak_months'])): ?>
                The registry lists <strong><?= e($d['peak_months']) ?></strong> as the good window here<?php
            endif; ?><?php if (!empty($d['festival_name']) && !empty($d['festival_month'])): ?>,
                and <strong><?= e($d['festival_name']) ?></strong> lands in
                <?= e(Chart::MONTHS[(int) $d['festival_month'] - 1]) ?><?php endif; ?>.
        </p>
    </div>

    <!-- Reason shift: the whole point -->
    <div class="bg-white p-5 rounded-2xl border border-stone-200/80 space-y-3">
        <div class="flex flex-wrap items-center justify-between gap-2">
            <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-forest">
                <i data-lucide="git-compare-arrows" class="w-4 h-4 text-terracotta"></i> Why they came, and why they came back
            </div>
            <?= Chart::legend(['First visit' => Chart::FIRST, 'Repeat visit' => Chart::REPEAT]) ?>
        </div>
        <?= Chart::dumbbells($a['reasons'], ['aria' => 'Reason shares, first visit against repeat visit, for ' . $d['name']]) ?>
        <p class="text-[11.5px] text-stone-500 leading-relaxed">
            Each row is a reason's share of all reasons given, on first visits against repeat visits.
            The figure on the right is the shift in percentage points. Reasons that gain are what
            actually earns the second trip.
        </p>
        <details class="text-[11.5px]">
            <summary class="cursor-pointer text-stone-500 hover:text-forest font-medium">Show the numbers</summary>
            <table class="mt-2 w-full text-left tabular-nums">
                <thead class="text-stone-500">
                    <tr><th class="py-1 font-semibold">Reason</th><th class="py-1 font-semibold text-right">First</th><th class="py-1 font-semibold text-right">Repeat</th><th class="py-1 font-semibold text-right">Shift</th></tr>
                </thead>
                <tbody class="text-stone-700">
                <?php foreach ($a['reasons'] as $r): ?>
                    <tr class="border-t border-stone-200/70">
                        <td class="py-1"><?= e($r['label']) ?></td>
                        <td class="py-1 text-right"><?= pct($r['first']) ?></td>
                        <td class="py-1 text-right"><?= pct($r['repeat']) ?></td>
                        <td class="py-1 text-right"><?= ($r['repeat'] - $r['first']) >= 0 ? '+' : '&minus;' ?><?= number_format(abs($r['repeat'] - $r['first']) * 100, 1) ?> pt</td>
                    </tr>
                <?php endforeach; ?>
                </tbody>
            </table>
        </details>
    </div>

    <!-- Origin shift -->
    <div class="bg-white p-5 rounded-2xl border border-stone-200/80 space-y-3">
        <div class="flex flex-wrap items-center justify-between gap-2">
            <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-forest">
                <i data-lucide="users" class="w-4 h-4 text-terracotta"></i> Who comes back
            </div>
            <?= Chart::legend(['First visit' => Chart::FIRST, 'Repeat visit' => Chart::REPEAT]) ?>
        </div>
        <?= Chart::dumbbells($a['origins'], ['aria' => 'Visitor origin shares, first visit against repeat visit', 'label_col' => '11rem']) ?>
        <p class="text-[11.5px] text-stone-500 leading-relaxed">
            Repeat traffic leans local almost everywhere in the corpus: people who live within a
            jeepney ride return, and long-haul arrivals mostly do not.
        </p>
    </div>

    <div class="flex flex-wrap items-center justify-between gap-3 pt-1">
        <p class="text-[11px] text-stone-400 leading-relaxed max-w-lg">
            These figures come from a generated 100,000-visit corpus, not from counted arrivals.
            The geography, seasons and fares in the other tabs are real; the visitors are not.
            <a href="<?= e(url('/insights')) ?>" class="underline hover:text-forest">How the corpus was built</a>.
        </p>
        <a href="<?= e(url('/insights/' . $d['slug'])) ?>"
           class="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs font-semibold text-forest bg-forest/5 hover:bg-forest/10 border border-forest/15 transition shrink-0">
            <i data-lucide="external-link" class="w-3.5 h-3.5 text-terracotta"></i> Open the full retention page
        </a>
    </div>
</div>
