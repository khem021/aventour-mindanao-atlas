<?php
/**
 * The explorer.
 *
 * Every published destination is rendered here, server-side. The filters then
 * show and hide cards rather than refetching, which is why the atlas responds
 * instantly and still works with JavaScript off -- without JS you get all 225
 * cards and the links to their own pages, which is a worse experience but not
 * a broken one.
 *
 * @var array      $destinations
 * @var array      $pins
 * @var array      $regions
 * @var array      $units
 * @var array      $categories
 * @var array      $tallies
 * @var array|null $circuit
 */
?>
<section class="relative pt-10 pb-8 md:pt-12 md:pb-10 border-b border-stone-200/70 bg-gradient-to-b from-stone-100/60 to-stonebg">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="max-w-3xl">
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-terracotta-pale border border-terracotta/25 text-terracotta text-xs font-semibold tracking-wide mb-4">
                <i data-lucide="shield-check" class="w-3.5 h-3.5"></i>
                <span>AvenTour &bull; Adventure + Tour &bull; Community-Anchored Routes</span>
            </div>
            <h1 class="font-serif text-3xl sm:text-4xl lg:text-5xl font-bold text-forest leading-tight tracking-tight mb-4">
                Where Adventure Meets Living Heritage: Explore Mindanao&rsquo;s Icons &amp; Hidden Gems
            </h1>
            <p class="text-base sm:text-lg text-stone-600 leading-relaxed mb-6">
                <?= (int) ($tallies['total'] ?? 0) ?> destinations across all six Mindanao regions and every one of
                its <?= (int) ($tallies['units'] ?? 0) ?> provinces and independent cities &mdash; pairing
                pre-colonial and indigenous histories with offline-ready commute matrices, real fares,
                and accredited community hosts.
            </p>

            <dl class="flex flex-wrap gap-x-8 gap-y-3 mb-8 text-sm">
                <?php foreach ([
                    ['sparkles', (int) ($tallies['icons'] ?? 0), 'Famous Icons'],
                    ['gem',      (int) ($tallies['gems'] ?? 0),  'Hidden Gems'],
                    ['map',      (int) ($tallies['units'] ?? 0), 'Provinces & Cities'],
                    ['route',    count($circuits ?? []),         'Road & Boat Circuits'],
                ] as [$icon, $n, $label]): ?>
                    <div class="flex items-center gap-2">
                        <i data-lucide="<?= e($icon) ?>" class="w-4 h-4 text-terracotta"></i>
                        <dt class="font-serif text-xl font-bold text-forest"><?= $n ?></dt>
                        <dd class="text-stone-500"><?= e($label) ?></dd>
                    </div>
                <?php endforeach; ?>
            </dl>
        </div>

        <!-- Search and dual-tier filter bar -->
        <div id="explorer" class="bg-white rounded-2xl p-4 sm:p-5 shadow-sm border border-stone-200/90 space-y-4">
            <div class="grid grid-cols-1 lg:grid-cols-12 gap-3">
                <div class="lg:col-span-5 relative">
                    <i data-lucide="search" class="w-4 h-4 text-stone-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none"></i>
                    <input id="search-input" type="search" autocomplete="off"
                           placeholder="Search a destination, town, province, people or keyword..."
                           class="w-full pl-10 pr-4 py-2.5 rounded-xl bg-stone-50 border border-stone-200 text-sm text-slate-800 placeholder:text-stone-400 focus:outline-none focus:ring-2 focus:ring-forest/20 focus:border-forest transition">
                </div>

                <div class="lg:col-span-4 flex items-center bg-stone-100 p-1 rounded-xl border border-stone-200/60">
                    <button type="button" data-tier="all" class="tier-btn flex-1 py-1.5 px-2.5 rounded-lg text-xs sm:text-sm font-semibold bg-white text-forest shadow-sm transition">All Spots</button>
                    <button type="button" data-tier="Famous Icon" class="tier-btn flex-1 py-1.5 px-2.5 rounded-lg text-xs sm:text-sm font-medium text-stone-600 hover:text-forest transition flex items-center justify-center gap-1">
                        <i data-lucide="sparkles" class="w-3.5 h-3.5 text-terracotta"></i> Icons
                    </button>
                    <button type="button" data-tier="Hidden Gem" class="tier-btn flex-1 py-1.5 px-2.5 rounded-lg text-xs sm:text-sm font-medium text-stone-600 hover:text-forest transition flex items-center justify-center gap-1">
                        <i data-lucide="gem" class="w-3.5 h-3.5 text-emerald-600"></i> Gems
                    </button>
                </div>

                <div class="lg:col-span-3 relative">
                    <select id="category-select" class="w-full appearance-none pl-3.5 pr-9 py-2.5 rounded-xl bg-stone-50 border border-stone-200 text-sm font-medium text-slate-700 focus:outline-none focus:ring-2 focus:ring-forest/20 focus:border-forest transition cursor-pointer">
                        <option value="all">All Categories</option>
                        <?php foreach ($categories as $cat => $n): ?>
                            <option value="<?= e($cat) ?>"><?= e($cat) ?> (<?= (int) $n ?>)</option>
                        <?php endforeach; ?>
                    </select>
                    <i data-lucide="chevron-down" class="w-4 h-4 text-stone-500 absolute right-3.5 top-1/2 -translate-y-1/2 pointer-events-none"></i>
                </div>
            </div>

            <div class="flex items-center gap-2 overflow-x-auto no-scrollbar pt-3 border-t border-stone-100">
                <span class="text-xs font-semibold uppercase tracking-wider text-stone-400 mr-1 shrink-0">Regions:</span>
                <button type="button" data-region="all" class="region-btn shrink-0 px-3 py-1.5 rounded-full text-xs font-semibold bg-forest text-white transition">All Regions</button>
                <?php foreach ($regions as $r): ?>
                    <button type="button" data-region="<?= e($r['slug']) ?>"
                            class="region-btn shrink-0 px-3 py-1.5 rounded-full text-xs font-medium bg-stone-100 text-stone-600 hover:bg-stone-200/70 transition">
                        <?= e($r['short_name']) ?> <span class="text-stone-400"><?= (int) $r['dest_count'] ?></span>
                    </button>
                <?php endforeach; ?>
            </div>

            <div id="province-row" class="hidden items-center gap-2 overflow-x-auto no-scrollbar pt-3 border-t border-stone-100">
                <span class="text-xs font-semibold uppercase tracking-wider text-stone-400 mr-1 shrink-0">Within:</span>
                <button type="button" data-province="all" class="province-btn shrink-0 px-3 py-1.5 rounded-full text-xs font-semibold bg-forest text-white transition">All</button>
                <?php foreach ($units as $regionSlug => $list): ?>
                    <?php foreach ($list as $u): ?>
                        <button type="button" data-province="<?= e($u['slug']) ?>" data-in-region="<?= e($regionSlug) ?>"
                                class="province-btn hidden shrink-0 px-3 py-1.5 rounded-full text-xs font-medium bg-stone-100 text-stone-600 hover:bg-stone-200/70 transition">
                            <?= e($u['name']) ?>
                        </button>
                    <?php endforeach; ?>
                <?php endforeach; ?>
            </div>
        </div>
    </div>
</section>

<main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 md:py-10">
    <div class="flex items-end justify-between gap-4 mb-6">
        <div>
            <h2 class="font-serif text-2xl font-bold text-forest">Curated Destinations</h2>
            <p id="results-counter" class="text-sm text-stone-500 mt-0.5">
                Showing all <?= count($destinations) ?> spots across Mindanao
            </p>
        </div>
        <button type="button" onclick="AvenTour.resetFilters()" id="reset-filters-btn"
                class="hidden shrink-0 text-xs font-semibold text-terracotta hover:underline items-center gap-1">
            <i data-lucide="rotate-ccw" class="w-3.5 h-3.5"></i> Reset Filters
        </button>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
        <div class="lg:col-span-7 xl:col-span-8">
            <div id="destinations-grid" class="grid grid-cols-1 md:grid-cols-2 gap-6">
                <?php foreach ($destinations as $d): ?>
                    <?= view('partials/card', ['d' => $d]) ?>
                <?php endforeach; ?>
            </div>

            <div id="empty-state" class="hidden bg-white rounded-2xl border border-stone-200 p-12 text-center">
                <div class="w-12 h-12 rounded-full bg-stone-100 text-stone-400 flex items-center justify-center mx-auto mb-3">
                    <i data-lucide="map-pin-off" class="w-6 h-6"></i>
                </div>
                <h3 class="font-serif text-lg font-bold text-forest mb-1">No matching destinations</h3>
                <p class="text-sm text-stone-500 mb-4">Try a different region, tier or keyword.</p>
                <button type="button" onclick="AvenTour.resetFilters()" class="px-4 py-2 rounded-xl bg-forest text-white text-sm font-medium hover:bg-forest-light transition">
                    Show all destinations
                </button>
            </div>
        </div>

        <aside id="map-section" class="lg:col-span-5 xl:col-span-4 lg:sticky lg:top-24 space-y-5">
            <?= view('partials/map', ['regions' => $regions, 'pins' => $pins, 'circuit' => $circuit]) ?>

            <div class="bg-forest text-white rounded-2xl p-4 shadow-sm">
                <div class="flex items-start gap-3">
                    <div class="w-9 h-9 rounded-xl bg-white/10 flex items-center justify-center shrink-0 mt-0.5">
                        <i data-lucide="wifi-off" class="w-4 h-4 text-terracotta-light"></i>
                    </div>
                    <div>
                        <h4 class="text-sm font-semibold text-white">Low-signal field ready</h4>
                        <p class="text-xs text-stone-200/90 leading-relaxed mt-1">
                            Mountain trails, marshes and outer islands lose mobile data, and a good many
                            entries here say so outright. Save a destination&rsquo;s
                            <strong>Offline Field Packet</strong> before you leave your jump-off terminal and
                            its routes, fares, etiquette and phrases stay readable with no signal at all.
                        </p>
                    </div>
                </div>
            </div>

            <div class="bg-white rounded-2xl border border-stone-200/90 p-4 shadow-sm">
                <h4 class="font-serif text-base font-bold text-forest mb-2 flex items-center gap-2">
                    <i data-lucide="route" class="w-4 h-4 text-terracotta"></i> Multi-day circuits
                </h4>
                <ul class="space-y-1.5 text-xs">
                    <?php foreach (array_slice($circuits ?? [], 0, 6) as $c): ?>
                        <li>
                            <a href="<?= e(url('/circuits/' . $c['slug'])) ?>" class="flex items-baseline justify-between gap-2 group">
                                <span class="font-medium text-slate-700 group-hover:text-terracotta transition"><?= e($c['name']) ?></span>
                                <span class="shrink-0 text-stone-400"><?= (int) $c['days'] ?>d</span>
                            </a>
                        </li>
                    <?php endforeach; ?>
                </ul>
                <a href="<?= e(url('/circuits')) ?>" class="inline-flex items-center gap-1 mt-3 text-xs font-semibold text-terracotta hover:underline">
                    All <?= count($circuits ?? []) ?> circuits <i data-lucide="arrow-right" class="w-3 h-3"></i>
                </a>
            </div>
        </aside>
    </div>
</main>

<!-- The drawer. Its body is fetched from /destinations/{slug}?fragment=1 so the
     slide-over and the standalone page render from one template. -->
<div id="destination-drawer" class="fixed inset-0 z-50 hidden">
    <div class="fixed inset-0 bg-slate-900/60 backdrop-blur-sm" onclick="AvenTour.closeDrawer()"></div>
    <div class="fixed inset-y-0 right-0 max-w-2xl w-full bg-stonebg shadow-2xl flex flex-col drawer-panel">
        <div id="drawer-body" class="flex-1 overflow-y-auto"></div>
    </div>
</div>

<script id="pins-data" type="application/json"><?= json_encode($pins, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES) ?></script>
