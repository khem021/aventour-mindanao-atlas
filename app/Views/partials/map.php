<?php
/**
 * The regional atlas map.
 *
 * The prototype drew seven hand-placed blobs and gave each destination a
 * hardcoded x/y. That cannot scale to 225 pins and was not geographic: a pin
 * could sit in the wrong region and nothing would complain. Here the six
 * region outlines are authored in real longitude and latitude and projected
 * once --
 *
 *     x = (lon - 119.2) * 130      y = (10.5 - lat) * 130
 *
 * -- into a 990 x 820 viewBox covering lon 119.2-126.8 and lat 4.2-10.5,
 * which takes in everything from Sitangkai to Loreto on Dinagat. Pins are placed from each
 * destination's own stored coordinates by the same formula in aventour.js, so
 * a pin is in the right province because the coordinates are right, not
 * because somebody eyeballed it.
 *
 * @var array      $regions
 * @var array      $pins
 * @var array|null $circuit
 */
?>
<div class="bg-white rounded-2xl border border-stone-200/90 shadow-sm overflow-hidden">
    <div class="p-4 border-b border-stone-100 flex items-center justify-between gap-3 bg-stone-50/70">
        <div>
            <h3 class="font-serif text-lg font-bold text-forest flex items-center gap-2">
                <i data-lucide="map" class="w-4 h-4 text-terracotta"></i>
                Interactive Regional Atlas
            </h3>
            <p class="text-xs text-stone-500">Tap a pin to open its field packet &bull; tap a region to filter</p>
        </div>
        <span class="shrink-0 text-[11px] font-semibold px-2.5 py-1 rounded-full bg-forest/10 text-forest"><?= count($regions) ?> Regions</span>
    </div>

    <div class="relative bg-[#EFF4F1] p-2 select-none">
        <svg id="mindanao-svg" viewBox="0 0 990 820" class="w-full h-auto">
            <!-- graticule: every half degree, drawn from the same projection -->
            <g stroke="#DCE6E1" stroke-width="1">
                <?php for ($lat = 5; $lat <= 10; $lat++): $y = (10.5 - $lat) * 130; ?>
                    <line x1="0" y1="<?= $y ?>" x2="990" y2="<?= $y ?>"></line>
                <?php endfor; ?>
                <?php for ($lon = 120; $lon <= 126; $lon++): $x = ($lon - 119.2) * 130; ?>
                    <line x1="<?= $x ?>" y1="0" x2="<?= $x ?>" y2="820"></line>
                <?php endfor; ?>
            </g>

            <g id="region-layer">
                <?php foreach ($regions as $r): ?>
                    <path data-region="<?= e($r['slug']) ?>"
                          d="<?= e($r['svg_path']) ?>"
                          fill="<?= e($r['map_fill']) ?>"
                          stroke="#143D30" stroke-width="1.6"
                          class="region-shape cursor-pointer"
                          onclick="AvenTour.filterRegion('<?= e($r['slug']) ?>')">
                        <title><?= e($r['name']) ?> &mdash; <?= (int) $r['dest_count'] ?> destinations</title>
                    </path>
                <?php endforeach; ?>
            </g>

            <g font-family="Inter, sans-serif" font-size="15" font-weight="700" fill="#143D30" opacity="0.65" pointer-events="none">
                <?php foreach ($regions as $r): ?>
                    <text x="<?= (int) $r['label_x'] ?>" y="<?= (int) $r['label_y'] ?>" text-anchor="middle">
                        <?= e(mb_strtoupper($r['short_name'])) ?>
                    </text>
                <?php endforeach; ?>
            </g>

            <path id="circuit-line" fill="none" stroke="#C87D32" stroke-width="4"
                  stroke-linecap="round" stroke-linejoin="round" class="circuit-path hidden"></path>

            <g id="map-pins-layer"></g>
        </svg>

        <div class="mt-1 mb-1 flex items-center justify-between text-[11px] text-stone-600 px-2">
            <div class="flex items-center gap-3">
                <span class="flex items-center gap-1.5 font-medium">
                    <span class="w-2.5 h-2.5 rounded-full bg-terracotta inline-block"></span> Famous Icon
                </span>
                <span class="flex items-center gap-1.5 font-medium">
                    <span class="w-2.5 h-2.5 rounded-full bg-forest inline-block"></span> Hidden Gem
                </span>
            </div>
            <span id="map-pin-count" class="text-stone-400 italic"></span>
        </div>
    </div>

    <?php if ($circuit !== null): ?>
        <div class="p-4 bg-white border-t border-stone-100">
            <div class="flex items-start justify-between gap-3">
                <div class="min-w-0">
                    <div class="flex items-center gap-1.5">
                        <span class="w-2 h-2 rounded-full bg-terracotta shrink-0"></span>
                        <h4 class="text-xs font-bold uppercase tracking-wider text-forest">Suggested Road Circuit</h4>
                    </div>
                    <p class="text-sm font-semibold text-slate-800 mt-0.5"><?= e($circuit['name']) ?> (<?= (int) $circuit['days'] ?> Days)</p>
                    <p class="text-xs text-stone-500 truncate">
                        <?php
                        $named = array_values(array_filter($circuit['stops'], static fn($s) => $s['name'] !== null));
                        $ends  = array_slice(array_column($named, 'name'), 0, 3);
                        echo e(implode(' &rarr; ', $ends));
                        ?>
                    </p>
                </div>
                <button type="button" id="circuit-toggle-btn" onclick="AvenTour.toggleCircuit()"
                        class="shrink-0 px-3 py-2 rounded-xl text-xs font-semibold border border-terracotta/40 text-terracotta bg-terracotta-pale hover:bg-terracotta hover:text-white transition">
                    Preview Route
                </button>
            </div>

            <div id="circuit-details" class="hidden mt-3 pt-3 border-t border-stone-100 space-y-2 text-xs text-stone-600">
                <?php foreach ($circuit['stops'] as $i => $s): ?>
                    <div class="flex items-start gap-2">
                        <span class="shrink-0 px-1.5 py-0.5 rounded bg-forest text-white font-bold text-[10px]"><?= $i + 1 ?></span>
                        <div>
                            <strong class="text-slate-800"><?= e($s['name'] ?? $s['label']) ?>:</strong>
                            <?= e($s['note']) ?>
                        </div>
                    </div>
                <?php endforeach; ?>
                <a href="<?= e(url('/circuits/' . $circuit['slug'])) ?>" class="inline-flex items-center gap-1 pt-1 font-semibold text-terracotta hover:underline">
                    Full itinerary <i data-lucide="arrow-right" class="w-3 h-3"></i>
                </a>
            </div>
        </div>
        <script id="circuit-stops-data" type="application/json"><?= json_encode(
            array_values(array_map(
                static fn($s) => ['lat' => (float) $s['latitude'], 'lon' => (float) $s['longitude']],
                array_filter($circuit['stops'], static fn($s) => $s['latitude'] !== null)
            )),
            JSON_UNESCAPED_SLASHES
        ) ?></script>
    <?php endif; ?>
</div>
