<?php
/**
 * The deep-dive body: hero, action bar and the five tabs.
 *
 * This is the only place the tabs exist. The explorer's slide-over fetches it
 * from /destinations/{slug}?fragment=1 and the standalone page includes it
 * directly, so the two cannot drift.
 *
 * The fifth tab, "Return Visits", is the generated 100,000-visit corpus
 * speaking about this one place. It is rendered server-side with the rest of
 * the body rather than fetched on demand, so a saved Offline Field Packet
 * carries it into the field along with everything else.
 *
 * @var array      $d
 * @var array|null $a  Analytics::forDestination(), or null if the corpus is absent
 */
$a = $a ?? null;
$isFamous = $d['tier'] === 'Famous Icon';
$glyphs = [
    'Nature & Eco'       => 'trees',
    'Heritage & History' => 'landmark',
    'Indigenous Culture' => 'swatch-book',
    'Adventure & Sport'  => 'mountain-snow',
    'Food & Market'      => 'utensils',
    'Faith & Pilgrimage' => 'church',
];
$glyph = $glyphs[$d['category']] ?? 'map-pin';
// Phrases carry their own language label per row, because a destination can
// legitimately mix two -- an Islamic greeting and a Cebuano trade phrase, say.
$languages = array_values(array_unique(array_column($d['phrases'], 'language')));
?>
<div data-destination="<?= e($d['slug']) ?>" data-name="<?= e($d['name']) ?>">

    <div class="relative h-52 sm:h-60 shrink-0 bg-gradient-to-br <?= e($d['gradient']) ?> overflow-hidden">
        <?php $photo = $d['photo'] ?? null; ?>
        <?php if ($photo !== null): ?>
            <img src="<?= e(url('assets/destinations/' . $photo['file_name'])) ?>"
                 alt="<?= e($d['name']) ?>" width="1280" height="720" decoding="async"
                 class="absolute inset-0 w-full h-full object-cover">
        <?php else: ?>
            <i data-lucide="<?= e($glyph) ?>" class="absolute right-6 bottom-12 w-28 h-28 text-white/15"></i>
        <?php endif; ?>
        <div class="absolute inset-0 bg-gradient-to-t from-forest-dark/95 via-forest-dark/35 to-transparent"></div>

        <div class="absolute top-4 left-4 right-4 flex items-start justify-between gap-2">
            <span class="px-3 py-1 rounded-full text-xs font-bold shadow-sm inline-flex items-center gap-1 <?= $isFamous ? 'bg-terracotta text-white' : 'bg-forest text-white' ?>">
                <i data-lucide="<?= $isFamous ? 'sparkles' : 'gem' ?>" class="w-3 h-3"></i> <?= e($d['tier']) ?>
            </span>
            <button type="button" data-drawer-close
                    class="w-9 h-9 rounded-full bg-black/40 hover:bg-black/60 text-white flex items-center justify-center backdrop-blur-md transition hidden">
                <i data-lucide="x" class="w-5 h-5"></i>
            </button>
        </div>

        <div class="absolute bottom-4 left-5 right-5 text-white">
            <div class="flex flex-wrap items-center gap-x-2 gap-y-0.5 text-xs text-stone-200 mb-1">
                <a href="<?= e(url('/regions/' . $d['region_slug'])) ?>" class="font-semibold text-terracotta-light uppercase tracking-wider hover:underline">
                    <?= e($d['region']) ?>
                </a>
                <span>&bull;</span>
                <span><?= e($d['muncity']) ?>, <?= e($d['province']) ?></span>
            </div>
            <h2 class="font-serif text-2xl sm:text-3xl font-bold leading-tight"><?= e($d['name']) ?></h2>
        </div>
    </div>

    <?php if (($d['photo'] ?? null) !== null): ?>
        <!-- The credit sits directly under the photograph it belongs to.
             CC BY-SA is not satisfied by a line on some other page. -->
        <div class="px-5 py-1.5 bg-stone-100 border-b border-stone-200 text-[10.5px] text-stone-500 leading-snug">
            <i data-lucide="camera" class="w-3 h-3 inline-block align-[-1px] mr-0.5"></i>
            <?= e($d['photo']['author']) ?>,
            <a href="<?= e($d['photo']['source_url']) ?>" rel="nofollow noopener" target="_blank" class="underline hover:text-forest">Wikimedia Commons</a>
            <?php if (!empty($d['photo']['licence_url'])): ?>
                &middot; <a href="<?= e($d['photo']['licence_url']) ?>" rel="license nofollow noopener" target="_blank" class="underline hover:text-forest"><?= e($d['photo']['licence']) ?></a>
            <?php else: ?>
                &middot; <?= e($d['photo']['licence']) ?>
            <?php endif; ?>
        </div>
    <?php endif; ?>

    <div class="px-5 py-3 bg-white border-b border-stone-200 flex flex-wrap items-center justify-between gap-3">
        <div class="flex flex-wrap items-center gap-x-4 gap-y-1 text-xs text-stone-600">
            <span class="flex items-center gap-1.5 font-medium">
                <i data-lucide="ticket" class="w-3.5 h-3.5 text-terracotta"></i> <?= e($d['fee_label']) ?>
            </span>
            <span class="flex items-center gap-1.5 font-medium <?= $d['signal_good'] ? '' : 'text-amber-800' ?>">
                <i data-lucide="<?= $d['signal_good'] ? 'signal' : 'signal-zero' ?>" class="w-3.5 h-3.5 text-forest"></i> <?= e($d['signal_label']) ?>
            </span>
            <span class="flex items-center gap-1.5 font-medium">
                <i data-lucide="footprints" class="w-3.5 h-3.5 text-forest"></i> <?= e($d['difficulty']) ?> &bull; <?= e($d['duration_hint']) ?>
            </span>
        </div>

        <button type="button"
                data-packet-btn="<?= e($d['slug']) ?>"
                onclick="AvenTour.savePacket('<?= e($d['slug']) ?>', <?= e(json_encode($d['name'], JSON_UNESCAPED_UNICODE)) ?>)"
                class="inline-flex items-center gap-2 px-3.5 py-2 rounded-xl text-xs font-semibold bg-forest text-white hover:bg-forest-light shadow-sm transition">
            <i data-lucide="download-cloud" class="w-4 h-4 text-terracotta-light"></i>
            <span>Download Offline Field Packet</span>
        </button>
    </div>

    <div class="bg-stone-100/90 px-4 pt-2 border-b border-stone-200 flex items-center gap-1 overflow-x-auto no-scrollbar">
        <?php foreach ([
            'story'     => 'Story & Roots',
            'logistics' => 'Logistics & Fares',
            'etiquette' => 'Etiquette & Phrases',
            'guides'    => 'Guides & MSMEs',
        ] + ($a !== null ? ['returns' => 'Return Visits'] : []) as $key => $label): $first = $key === 'story'; ?>
            <button type="button" data-tab-btn="<?= $key ?>" onclick="AvenTour.showTab(this, '<?= $key ?>')"
                    class="tab-btn px-3.5 py-2.5 text-xs sm:text-sm whitespace-nowrap border-b-2 transition <?= $first ? 'font-semibold text-forest border-forest' : 'font-medium text-stone-500 hover:text-forest border-transparent' ?>">
                <?= e($label) ?>
            </button>
        <?php endforeach; ?>
    </div>

    <div class="p-5 sm:p-6">
        <!-- Story & Roots -->
        <div data-tab-panel="story" class="space-y-5">
            <div class="bg-white p-5 rounded-2xl border border-stone-200/80 space-y-3">
                <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-terracotta">
                    <i data-lucide="book-open" class="w-4 h-4"></i> Historical &amp; folklore roots
                </div>
                <p class="text-sm text-slate-700 leading-relaxed"><?= e($d['story']['origin']) ?></p>
            </div>
            <div class="bg-white p-5 rounded-2xl border border-stone-200/80 space-y-3">
                <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-forest">
                    <i data-lucide="landmark" class="w-4 h-4"></i> Indigenous &amp; community heritage
                </div>
                <p class="text-sm text-slate-700 leading-relaxed"><?= e($d['story']['heritage']) ?></p>
            </div>
            <div class="bg-terracotta-pale p-4 rounded-2xl border border-terracotta/25 flex items-start gap-3">
                <i data-lucide="sun" class="w-5 h-5 text-terracotta shrink-0 mt-0.5"></i>
                <div class="text-xs sm:text-sm text-slate-800">
                    <strong class="block text-forest mb-0.5">Optimal field window</strong>
                    <?= e($d['story']['best_time']) ?>
                </div>
            </div>
            <?php if (!empty($d['festival_name'])): ?>
                <div class="bg-white p-4 rounded-2xl border border-stone-200/80 flex items-start gap-3">
                    <i data-lucide="party-popper" class="w-5 h-5 text-terracotta shrink-0 mt-0.5"></i>
                    <div class="text-xs sm:text-sm text-slate-800">
                        <strong class="block text-forest mb-0.5"><?= e($d['festival_name']) ?></strong>
                        Held in <?= e(date('F', mktime(0, 0, 0, (int) $d['festival_month'], 1))) ?>.
                        If your dates fall near it, build the trip around it.
                    </div>
                </div>
            <?php endif; ?>
            <?php if ($d['circuits'] !== []): ?>
                <div class="bg-white p-4 rounded-2xl border border-stone-200/80">
                    <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-forest mb-2">
                        <i data-lucide="route" class="w-4 h-4 text-terracotta"></i> On these circuits
                    </div>
                    <ul class="space-y-1.5 text-sm">
                        <?php foreach ($d['circuits'] as $c): ?>
                            <li class="flex items-baseline justify-between gap-3">
                                <a href="<?= e(url('/circuits/' . $c['slug'])) ?>" class="font-medium text-slate-700 hover:text-terracotta transition"><?= e($c['name']) ?></a>
                                <span class="shrink-0 text-xs text-stone-500"><?= e($c['label']) ?></span>
                            </li>
                        <?php endforeach; ?>
                    </ul>
                </div>
            <?php endif; ?>
        </div>

        <!-- Field Logistics & Fares -->
        <div data-tab-panel="logistics" class="hidden space-y-5">
            <div class="bg-white p-5 rounded-2xl border border-stone-200/80">
                <div class="text-xs font-bold uppercase tracking-wider text-stone-400 mb-1">Primary jump-off airport / hub</div>
                <div class="text-sm font-bold text-forest flex items-start gap-2">
                    <i data-lucide="plane-landing" class="w-4 h-4 text-terracotta shrink-0 mt-0.5"></i>
                    <?= e($d['logistics']['hub']) ?>
                </div>

                <div class="mt-4 space-y-3">
                    <div class="text-xs font-bold uppercase tracking-wider text-stone-400">Step-by-step transit matrix</div>
                    <?php foreach ($d['legs'] as $leg): ?>
                        <div class="p-3.5 rounded-xl bg-stone-50 border border-stone-200/70 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                            <div class="min-w-0">
                                <span class="text-[11px] font-bold text-terracotta uppercase">Leg <?= (int) $leg['seq'] ?></span>
                                <div class="text-sm font-semibold text-slate-800"><?= e($leg['mode']) ?></div>
                                <div class="text-xs text-stone-500">Est. travel time: <?= e($leg['duration']) ?></div>
                            </div>
                            <span class="self-start sm:self-center shrink-0 px-3 py-1 rounded-lg bg-forest/10 text-forest text-xs font-bold">
                                <?= e($leg['fare_label']) ?>
                            </span>
                        </div>
                    <?php endforeach; ?>
                    <?php
                    $low  = array_sum(array_column($d['legs'], 'fare_min'));
                    $high = array_sum(array_column($d['legs'], 'fare_max'));
                    if ($high > 0): ?>
                        <div class="flex items-center justify-between px-3.5 py-2 rounded-xl bg-forest text-white text-xs font-semibold">
                            <span>Ground transport, one way, from the hub</span>
                            <span><?= $low === $high ? e(peso($low)) : e(peso($low)) . ' &ndash; ' . e(peso($high)) ?></span>
                        </div>
                        <p class="text-[11px] text-stone-400 leading-relaxed">
                            Legs priced per boat or per vehicle are charged once for the party, not per person.
                            Air fares are excluded because they move daily.
                        </p>
                    <?php endif; ?>
                </div>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div class="bg-white p-4 rounded-2xl border border-stone-200/80">
                    <div class="flex items-center gap-2 text-xs font-bold text-forest mb-1.5">
                        <i data-lucide="receipt" class="w-4 h-4 text-terracotta"></i> Fees &amp; environmental tariffs
                    </div>
                    <p class="text-xs text-stone-600 leading-relaxed"><?= e($d['logistics']['fees_detail']) ?></p>
                </div>
                <div class="bg-white p-4 rounded-2xl border border-stone-200/80">
                    <div class="flex items-center gap-2 text-xs font-bold text-forest mb-1.5">
                        <i data-lucide="wallet" class="w-4 h-4 text-terracotta"></i> Cash, ATM &amp; signal notes
                    </div>
                    <p class="text-xs text-stone-600 leading-relaxed"><?= e($d['logistics']['cash_status']) ?></p>
                </div>
            </div>

            <div class="bg-white p-4 rounded-2xl border border-stone-200/80 grid grid-cols-2 sm:grid-cols-4 gap-3 text-center">
                <?php foreach ([
                    ['compass', 'Coordinates', number_format((float) $d['latitude'], 4) . ', ' . number_format((float) $d['longitude'], 4)],
                    ['footprints', 'Difficulty', $d['difficulty']],
                    ['clock', 'Time needed', $d['duration_hint']],
                    ['gauge', 'Unit access', str_repeat('&#9679;', (int) $d['access_score']) . str_repeat('&#9675;', 5 - (int) $d['access_score'])],
                ] as [$icon, $label, $value]): ?>
                    <div>
                        <i data-lucide="<?= e($icon) ?>" class="w-4 h-4 text-terracotta mx-auto mb-1"></i>
                        <div class="text-[10px] font-bold uppercase tracking-wider text-stone-400"><?= e($label) ?></div>
                        <div class="text-xs font-semibold text-slate-700 mt-0.5"><?= $label === 'Unit access' ? $value : e($value) ?></div>
                    </div>
                <?php endforeach; ?>
            </div>
            <p class="text-[11px] text-stone-400 leading-relaxed">
                Unit access rates the province or city, not the site: five dots means a jet airport inside
                the unit, one means a ferry and then a habal-habal. <?= e($d['gateway']) ?>
            </p>
        </div>

        <!-- Cultural Etiquette & Phrases -->
        <div data-tab-panel="etiquette" class="hidden space-y-5">
            <div class="bg-white p-5 rounded-2xl border border-stone-200/80 space-y-3">
                <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-forest">
                    <i data-lucide="shield-alert" class="w-4 h-4 text-terracotta"></i> Respectful visitor advisories
                </div>
                <ul class="space-y-2.5">
                    <?php foreach ($d['rules'] as $r): ?>
                        <li class="flex items-start gap-2.5 text-sm text-slate-700">
                            <i data-lucide="check-circle-2" class="w-4 h-4 text-emerald-600 shrink-0 mt-0.5"></i>
                            <span><?= e($r['rule']) ?></span>
                        </li>
                    <?php endforeach; ?>
                </ul>
            </div>

            <div class="bg-white p-5 rounded-2xl border border-stone-200/80 space-y-3">
                <div class="flex items-center justify-between gap-2 flex-wrap">
                    <span class="text-xs font-bold uppercase tracking-wider text-terracotta">
                        Local greetings<?= $languages === [] ? '' : ' (' . e(implode(', ', $languages)) . ')' ?>
                    </span>
                    <span class="text-[11px] text-stone-400">Tap the speaker to hear it read</span>
                </div>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
                    <?php foreach ($d['phrases'] as $p): ?>
                        <div class="p-3.5 rounded-xl bg-stone-50 border border-stone-200/80 flex items-start justify-between gap-2">
                            <div class="min-w-0">
                                <div class="font-serif font-bold text-forest text-base">&ldquo;<?= e($p['phrase']) ?>&rdquo;</div>
                                <div class="text-xs text-slate-700 font-medium"><?= e($p['meaning']) ?></div>
                                <div class="text-[11px] text-stone-400 italic mt-0.5">/<?= e($p['phonetic']) ?>/</div>
                                <div class="text-[10px] font-semibold uppercase tracking-wider text-terracotta mt-1"><?= e($p['language']) ?></div>
                            </div>
                            <button type="button"
                                    onclick="AvenTour.speak(<?= e(json_encode($p['phrase'], JSON_UNESCAPED_UNICODE)) ?>, <?= e(json_encode($p['phonetic'], JSON_UNESCAPED_UNICODE)) ?>)"
                                    class="w-9 h-9 rounded-full bg-forest text-white hover:bg-terracotta flex items-center justify-center shrink-0 transition"
                                    title="Listen">
                                <i data-lucide="volume-2" class="w-4 h-4"></i>
                            </button>
                        </div>
                    <?php endforeach; ?>
                </div>
                <p class="text-[11px] text-stone-400 leading-relaxed">
                    Each phrase is labelled with the language it actually belongs to. Where an indigenous
                    greeting could not be verified we give the greeting genuinely used locally instead of
                    inventing one, and say which language that is.
                </p>
            </div>

            <button type="button" onclick="AvenTour.openEtiquette()" class="w-full py-2.5 rounded-xl text-xs font-semibold text-forest bg-forest/5 border border-forest/15 hover:bg-forest/10 transition">
                Read the full AvenTour cultural charter
            </button>
        </div>

        <!-- Local Guides & MSMEs -->
        <div data-tab-panel="guides" class="hidden space-y-4">
            <div class="bg-emerald-50/80 border border-emerald-200/80 p-4 rounded-2xl text-xs text-emerald-950 leading-relaxed">
                <strong>Community first.</strong> These are the offices, associations and cooperatives that
                actually control access here &mdash; the people to call before you travel, not a booking
                platform. Where a listing is marked verified, it is an LGU desk or an accredited
                community association rather than a private operator.
            </div>

            <?php foreach ($d['guides'] as $g): ?>
                <div class="bg-white p-4 rounded-2xl border border-stone-200/90 flex items-start gap-3">
                    <div class="w-10 h-10 rounded-xl bg-forest/10 text-forest flex items-center justify-center shrink-0">
                        <i data-lucide="users" class="w-5 h-5"></i>
                    </div>
                    <div class="min-w-0">
                        <?php if ((int) $g['is_lgu_verified'] === 1): ?>
                            <div class="inline-flex items-center gap-1 text-[10px] font-bold uppercase tracking-wider text-emerald-700 bg-emerald-50 px-2 py-0.5 rounded-md mb-1">
                                <i data-lucide="badge-check" class="w-3 h-3"></i> LGU / community verified
                            </div>
                        <?php endif; ?>
                        <h4 class="font-bold text-slate-800 text-sm"><?= e($g['name']) ?></h4>
                        <p class="text-xs text-stone-600 mt-0.5"><?= e($g['role']) ?></p>
                        <p class="text-xs text-terracotta font-medium mt-1.5 flex items-start gap-1">
                            <i data-lucide="map-pin" class="w-3 h-3 shrink-0 mt-0.5"></i> <?= e($g['contact']) ?>
                        </p>
                    </div>
                </div>
            <?php endforeach; ?>

            <p class="text-[11px] text-stone-400 leading-relaxed">
                Contacts are office and association names rather than phone numbers: numbers here change
                with the term of office, and a municipal tourism desk is reachable and accountable in a
                way a lapsed mobile number is not.
            </p>
        </div>

        <!-- Return Visits -->
        <?php if ($a !== null): ?>
            <div data-tab-panel="returns" class="hidden">
                <?= view('partials/returns-panel', ['d' => $d, 'a' => $a]) ?>
            </div>
        <?php endif; ?>
    </div>

    <div class="px-5 pb-6">
        <a href="<?= e(url('/destinations/' . $d['slug'])) ?>" data-drawer-only
           class="hidden items-center justify-center gap-1.5 w-full py-2.5 rounded-xl text-xs font-semibold text-forest border border-stone-200 bg-white hover:bg-stone-50 transition">
            Open the full page for <?= e($d['name']) ?> <i data-lucide="external-link" class="w-3.5 h-3.5"></i>
        </a>
    </div>
</div>
