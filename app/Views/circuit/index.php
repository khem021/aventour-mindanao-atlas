<?php
/** @var array $circuits */
$byRegion = [];
foreach ($circuits as $c) { $byRegion[$c['region']][] = $c; }
?>
<section class="border-b border-stone-200/70 bg-gradient-to-b from-stone-100/60 to-stonebg">
    <div class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
        <h1 class="font-serif text-3xl sm:text-4xl font-bold text-forest leading-tight mb-3">Road &amp; Boat Circuits</h1>
        <p class="text-base text-stone-600 leading-relaxed max-w-2xl">
            Routes somebody could actually drive, ride or sail in the days given &mdash; ordered so the
            sea is on the right side of the vehicle and the big set pieces land where they should.
            <?= count($circuits) ?> of them, across all six regions.
        </p>
    </div>
</section>

<main class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-8 md:py-10 space-y-10">
    <?php foreach ($byRegion as $region => $list): ?>
        <section>
            <h2 class="font-serif text-xl font-bold text-forest mb-4"><?= e($region) ?></h2>
            <div class="space-y-4">
                <?php foreach ($list as $c): ?>
                    <a href="<?= e(url('/circuits/' . $c['slug'])) ?>"
                       class="group block bg-white rounded-2xl border border-stone-200/90 p-5 hover:border-forest/30 hover:shadow-md transition">
                        <div class="flex items-start justify-between gap-4">
                            <div class="min-w-0">
                                <h3 class="font-serif text-lg font-bold text-forest group-hover:text-terracotta transition"><?= e($c['name']) ?></h3>
                                <p class="text-sm text-stone-600 leading-relaxed mt-1.5"><?= e($c['summary']) ?></p>
                            </div>
                            <div class="shrink-0 text-center">
                                <div class="font-serif text-2xl font-bold text-terracotta"><?= (int) $c['days'] ?></div>
                                <div class="text-[10px] font-bold uppercase tracking-wider text-stone-400">days</div>
                                <div class="text-[11px] text-stone-500 mt-1"><?= (int) $c['stop_count'] ?> stops</div>
                            </div>
                        </div>
                    </a>
                <?php endforeach; ?>
            </div>
        </section>
    <?php endforeach; ?>
</main>
