<?php
/**
 * The standalone, shareable, crawlable version of the drawer. Same body,
 * plus a breadcrumb and the rest of the province.
 *
 * @var array $d
 * @var array $nearby
 */
?>
<main class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-6 md:py-8">
    <nav class="flex flex-wrap items-center gap-1.5 text-xs text-stone-500 mb-4">
        <a href="<?= e(url('/')) ?>" class="hover:text-forest transition">Atlas</a>
        <i data-lucide="chevron-right" class="w-3 h-3"></i>
        <a href="<?= e(url('/regions/' . $d['region_slug'])) ?>" class="hover:text-forest transition"><?= e($d['region']) ?></a>
        <i data-lucide="chevron-right" class="w-3 h-3"></i>
        <span class="text-stone-400"><?= e($d['province']) ?></span>
    </nav>

    <div class="bg-white rounded-2xl border border-stone-200/90 shadow-sm overflow-hidden">
        <?= view('destination/drawer', ['d' => $d, 'a' => $a ?? null]) ?>
    </div>

    <?php if ($nearby !== []): ?>
        <section class="mt-10">
            <h2 class="font-serif text-xl font-bold text-forest mb-1">Also in <?= e($d['province']) ?></h2>
            <p class="text-sm text-stone-500 mb-4">Worth folding into the same trip.</p>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
                <?php foreach ($nearby as $n): ?>
                    <a href="<?= e(url('/destinations/' . $n['slug'])) ?>"
                       class="group bg-white rounded-2xl border border-stone-200/90 overflow-hidden hover:border-forest/30 hover:shadow-md transition">
                        <div class="h-16 bg-gradient-to-br <?= e($n['gradient']) ?>"></div>
                        <div class="p-3.5">
                            <div class="text-[10px] font-bold uppercase tracking-wider <?= $n['tier'] === 'Famous Icon' ? 'text-terracotta' : 'text-forest' ?>"><?= e($n['tier']) ?></div>
                            <h3 class="font-serif font-bold text-forest text-sm leading-snug group-hover:text-terracotta transition"><?= e($n['name']) ?></h3>
                            <p class="text-xs text-stone-500 mt-0.5"><?= e($n['muncity']) ?></p>
                        </div>
                    </a>
                <?php endforeach; ?>
            </div>
        </section>
    <?php endif; ?>
</main>
