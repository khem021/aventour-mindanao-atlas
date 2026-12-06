<?php
/** @var array $c */
?>
<section class="border-b border-stone-200/70 bg-gradient-to-b from-stone-100/60 to-stonebg">
    <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8 md:py-10">
        <nav class="flex items-center gap-1.5 text-xs text-stone-500 mb-4">
            <a href="<?= e(url('/')) ?>" class="hover:text-forest transition">Atlas</a>
            <i data-lucide="chevron-right" class="w-3 h-3"></i>
            <a href="<?= e(url('/circuits')) ?>" class="hover:text-forest transition">Circuits</a>
            <i data-lucide="chevron-right" class="w-3 h-3"></i>
            <span class="text-stone-400"><?= e($c['region_short']) ?></span>
        </nav>

        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-terracotta-pale border border-terracotta/25 text-terracotta text-xs font-semibold mb-3">
            <i data-lucide="route" class="w-3.5 h-3.5"></i>
            <?= (int) $c['days'] ?> days &bull; <?= count($c['stops']) ?> stops &bull; <?= e($c['region']) ?>
        </div>
        <h1 class="font-serif text-3xl sm:text-4xl font-bold text-forest leading-tight mb-4"><?= e($c['name']) ?></h1>
        <p class="text-base text-stone-700 leading-relaxed max-w-3xl"><?= e($c['overview']) ?></p>
    </div>
</section>

<main class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8 md:py-10">
    <h2 class="font-serif text-xl font-bold text-forest mb-5">The itinerary</h2>

    <ol class="relative space-y-4 pl-8 border-l-2 border-dashed border-terracotta/40">
        <?php foreach ($c['stops'] as $s): ?>
            <li class="relative">
                <span class="absolute -left-[2.3rem] top-1 w-6 h-6 rounded-full flex items-center justify-center text-[11px] font-bold ring-4 ring-stonebg <?= $s['slug'] === null ? 'bg-stone-300 text-stone-700' : 'bg-forest text-white' ?>">
                    <?= (int) $s['seq'] ?>
                </span>

                <div class="bg-white rounded-2xl border border-stone-200/90 p-4 <?= $s['slug'] === null ? 'border-dashed bg-stone-50/60' : '' ?>">
                    <div class="text-[10px] font-bold uppercase tracking-wider text-terracotta mb-0.5"><?= e($s['label']) ?></div>

                    <?php if ($s['slug'] === null): ?>
                        <h3 class="font-serif text-base font-bold text-stone-600">Transfer or overnight</h3>
                    <?php else: ?>
                        <h3 class="font-serif text-lg font-bold text-forest">
                            <a href="<?= e(url('/destinations/' . $s['slug'])) ?>" class="hover:text-terracotta transition"><?= e($s['name']) ?></a>
                        </h3>
                        <div class="flex flex-wrap items-center gap-x-3 gap-y-1 text-xs text-stone-500 mt-0.5">
                            <span><?= e($s['muncity']) ?>, <?= e($s['province']) ?></span>
                            <span class="font-medium <?= $s['tier'] === 'Famous Icon' ? 'text-terracotta' : 'text-forest' ?>"><?= e($s['tier']) ?></span>
                            <span><?= e($s['fee_label']) ?></span>
                        </div>
                    <?php endif; ?>

                    <p class="text-sm text-stone-700 leading-relaxed mt-2"><?= e($s['note']) ?></p>
                </div>
            </li>
        <?php endforeach; ?>
    </ol>

    <p class="mt-8 text-xs text-stone-400 leading-relaxed">
        Day labels are a suggested shape, not a timetable. Boat crossings, upland roads and festival
        dates all move, and several stops here need the LGU contacted in advance &mdash; each
        destination page says which.
    </p>
</main>
