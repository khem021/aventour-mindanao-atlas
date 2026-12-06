<?php
/**
 * One destination card.
 *
 * Where an openly-licensed photograph of the place exists and somebody has
 * confirmed it really is the place, the card shows it. Most destinations have
 * none -- Commons has good coverage of the famous icons and almost none of the
 * hidden gems -- and those keep the duotone gradient the registry assigns plus
 * a category glyph. The panel is the designed default, not a placeholder, and
 * the two sit side by side in the grid without either looking broken.
 *
 * @var array  $d      card-level destination row
 * @var string $region label for the region line (short_name, usually)
 */
$isFamous = $d['tier'] === 'Famous Icon';
$glyphs = [
    'Nature & Eco'       => 'trees',
    'Heritage & History' => 'landmark',
    'Indigenous Culture' => 'swatch-book',
    'Adventure & Sport'  => 'mountain-snow',
    'Food & Market'      => 'utensils',
    'Faith & Pilgrimage' => 'church',
];
$glyph  = $glyphs[$d['category']] ?? 'map-pin';
$region = $d['region_short'] ?? $d['region'] ?? '';
?>
<article data-card
         data-slug="<?= e($d['slug']) ?>"
         data-tier="<?= e($d['tier']) ?>"
         data-region="<?= e($d['region_slug'] ?? '') ?>"
         data-province="<?= e($d['province_slug'] ?? '') ?>"
         data-category="<?= e($d['category']) ?>"
         data-haystack="<?= e(mb_strtolower(($d['name'] ?? '') . ' ' . ($d['muncity'] ?? '') . ' ' . ($d['province'] ?? '') . ' ' . ($d['region'] ?? '') . ' ' . ($d['category'] ?? '') . ' ' . ($d['summary'] ?? ''))) ?>"
         class="group bg-white rounded-2xl border border-stone-200/90 overflow-hidden shadow-sm hover:shadow-md hover:border-forest/30 transition-all duration-300 flex flex-col">

    <a href="<?= e(url('/destinations/' . $d['slug'])) ?>"
       onclick="return AvenTour.openDrawer('<?= e($d['slug']) ?>', event)"
       class="relative h-40 block bg-gradient-to-br <?= e($d['gradient']) ?> overflow-hidden">
        <?php if (!empty($d['photo'])): ?>
            <img src="<?= e(url('assets/destinations/' . $d['photo'])) ?>"
                 alt="<?= e($d['name']) ?>" loading="lazy" decoding="async"
                 width="1280" height="720"
                 class="absolute inset-0 w-full h-full object-cover group-hover:scale-105 transition duration-700">
        <?php else: ?>
            <i data-lucide="<?= e($glyph) ?>" class="absolute right-4 bottom-10 w-16 h-16 text-white/15 group-hover:text-white/25 group-hover:scale-110 transition duration-500"></i>
        <?php endif; ?>
        <div class="absolute inset-0 bg-gradient-to-t from-black/60 via-black/10 to-transparent"></div>

        <div class="absolute top-3 left-3 right-3 flex items-center justify-between gap-2">
            <span class="inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-[11px] font-bold tracking-wide shadow-sm <?= $isFamous ? 'bg-terracotta text-white' : 'bg-forest text-white' ?>">
                <i data-lucide="<?= $isFamous ? 'sparkles' : 'gem' ?>" class="w-3 h-3"></i>
                <?= e($d['tier']) ?>
            </span>
            <button type="button"
                    onclick="event.preventDefault(); event.stopPropagation(); AvenTour.toggleSave('<?= e($d['slug']) ?>', <?= e(json_encode($d['name'], JSON_UNESCAPED_UNICODE)) ?>)"
                    data-save-btn="<?= e($d['slug']) ?>"
                    title="Save for offline travel"
                    class="w-8 h-8 rounded-full flex items-center justify-center backdrop-blur-md transition bg-black/40 text-white hover:bg-black/65">
                <i data-lucide="bookmark" class="w-4 h-4"></i>
            </button>
        </div>

        <div class="absolute bottom-3 left-3.5 right-3.5 flex items-end justify-between gap-2 text-white">
            <div class="text-xs font-medium min-w-0">
                <span class="text-terracotta-light font-semibold"><?= e($region) ?></span>
                <span class="opacity-75 block truncate"><?= e($d['muncity'] ?? '') ?>, <?= e($d['province'] ?? '') ?></span>
            </div>
            <span class="shrink-0 px-2 py-0.5 rounded-md bg-black/45 backdrop-blur-sm text-[11px] font-medium">
                <?= e($d['category']) ?>
            </span>
        </div>
    </a>

    <div class="p-4 sm:p-5 flex-1 flex flex-col justify-between gap-4">
        <div>
            <h3 class="font-serif text-lg font-bold text-forest leading-snug mb-1.5">
                <a href="<?= e(url('/destinations/' . $d['slug'])) ?>"
                   onclick="return AvenTour.openDrawer('<?= e($d['slug']) ?>', event)"
                   class="hover:text-terracotta transition"><?= e($d['name']) ?></a>
            </h3>
            <p class="text-xs sm:text-sm text-stone-600 leading-relaxed"><?= e($d['summary']) ?></p>
        </div>

        <div class="pt-3 border-t border-stone-100 flex flex-wrap items-center gap-2 text-[11px]">
            <span class="inline-flex items-center gap-1 font-medium px-2 py-1 rounded-lg <?= $d['signal_good'] ? 'text-emerald-700 bg-emerald-50' : 'text-amber-800 bg-amber-50' ?>">
                <i data-lucide="<?= $d['signal_good'] ? 'wifi' : 'wifi-off' ?>" class="w-3 h-3"></i>
                <?= e($d['signal_label']) ?>
            </span>
            <span class="inline-flex items-center gap-1 font-semibold text-stone-700 bg-stone-100 px-2 py-1 rounded-lg">
                <i data-lucide="ticket" class="w-3 h-3 text-terracotta"></i>
                <?= e($d['fee_label']) ?>
            </span>
            <?php if (!empty($d['difficulty'])): ?>
                <span class="inline-flex items-center gap-1 font-medium text-stone-600 bg-stone-50 border border-stone-200/70 px-2 py-1 rounded-lg">
                    <i data-lucide="footprints" class="w-3 h-3 text-forest"></i>
                    <?= e($d['difficulty']) ?><?= !empty($d['duration_hint']) ? ' &bull; ' . e($d['duration_hint']) : '' ?>
                </span>
            <?php endif; ?>
        </div>
    </div>
</article>
