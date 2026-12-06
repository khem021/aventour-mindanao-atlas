<?php
/**
 * @var array $region
 * @var array $units
 * @var array $destinations
 * @var array $circuits
 */
$byProvince = [];
foreach ($destinations as $d) {
    $byProvince[$d['province']][] = $d;
}
?>
<section class="border-b border-stone-200/70 bg-gradient-to-b from-stone-100/60 to-stonebg">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 md:py-10">
        <nav class="flex items-center gap-1.5 text-xs text-stone-500 mb-4">
            <a href="<?= e(url('/')) ?>" class="hover:text-forest transition">Atlas</a>
            <i data-lucide="chevron-right" class="w-3 h-3"></i>
            <span class="text-stone-400"><?= e($region['name']) ?></span>
        </nav>

        <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
            <div class="lg:col-span-7">
                <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-terracotta-pale border border-terracotta/25 text-terracotta text-xs font-semibold mb-3">
                    Region <?= e($region['roman_numeral']) ?> &bull; Seat: <?= e($region['seat']) ?>
                </div>
                <h1 class="font-serif text-3xl sm:text-4xl font-bold text-forest leading-tight mb-3"><?= e($region['name']) ?></h1>
                <p class="text-base text-stone-600 leading-relaxed mb-6"><?= e($region['blurb']) ?></p>

                <dl class="flex flex-wrap gap-x-8 gap-y-3 text-sm">
                    <?php foreach ([
                        ['map-pin',  count($destinations), 'Destinations'],
                        ['layers',   count($units),        'Provinces & Cities'],
                        ['route',    count($circuits),     'Circuits'],
                    ] as [$icon, $n, $label]): ?>
                        <div class="flex items-center gap-2">
                            <i data-lucide="<?= e($icon) ?>" class="w-4 h-4 text-terracotta"></i>
                            <dt class="font-serif text-xl font-bold text-forest"><?= $n ?></dt>
                            <dd class="text-stone-500"><?= e($label) ?></dd>
                        </div>
                    <?php endforeach; ?>
                </dl>
            </div>

            <div class="lg:col-span-5 bg-white rounded-2xl border border-stone-200/90 p-4 shadow-sm">
                <h2 class="font-serif text-base font-bold text-forest mb-3">First-level units</h2>
                <ul class="space-y-2 text-sm">
                    <?php foreach ($units as $u): ?>
                        <li class="flex items-start justify-between gap-3 pb-2 border-b border-stone-100 last:border-0">
                            <div class="min-w-0">
                                <div class="font-medium text-slate-800"><?= e($u['name']) ?></div>
                                <div class="text-xs text-stone-500">
                                    <?= e($u['unit_type']) ?><?= $u['capital'] !== '' ? ' &bull; ' . e($u['capital']) : '' ?>
                                </div>
                            </div>
                            <span class="shrink-0 text-xs font-bold text-forest bg-forest/10 px-2 py-0.5 rounded-md"><?= (int) $u['dest_count'] ?></span>
                        </li>
                    <?php endforeach; ?>
                </ul>
            </div>
        </div>

        <?php if ($circuits !== []): ?>
            <div class="mt-8 flex flex-wrap gap-3">
                <?php foreach ($circuits as $c): ?>
                    <a href="<?= e(url('/circuits/' . $c['slug'])) ?>"
                       class="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-white border border-stone-200 text-sm font-medium text-slate-700 hover:border-terracotta/50 hover:text-terracotta transition">
                        <i data-lucide="route" class="w-4 h-4 text-terracotta"></i>
                        <?= e($c['name']) ?> <span class="text-stone-400"><?= (int) $c['days'] ?>d</span>
                    </a>
                <?php endforeach; ?>
            </div>
        <?php endif; ?>
    </div>
</section>

<main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 md:py-10 space-y-10">
    <?php foreach ($byProvince as $province => $list): ?>
        <section>
            <div class="flex items-end justify-between gap-4 mb-4">
                <h2 class="font-serif text-xl font-bold text-forest"><?= e($province) ?></h2>
                <span class="text-xs text-stone-500"><?= count($list) ?> destination<?= count($list) === 1 ? '' : 's' ?></span>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6">
                <?php foreach ($list as $d): ?>
                    <?php $d['region_short'] = $region['short_name']; $d['region_slug'] = $region['slug']; ?>
                    <?= view('partials/card', ['d' => $d]) ?>
                <?php endforeach; ?>
            </div>
        </section>
    <?php endforeach; ?>
</main>
