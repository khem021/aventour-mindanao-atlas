<?php
/**
 * Photography credits.
 *
 * CC BY and CC BY-SA oblige attribution, and the obligation is not discharged
 * by a filename. Every photograph in the atlas is listed here with its author,
 * its licence, a link to the licence text and a link back to the file on
 * Commons -- and the same credit also sits directly under the image on the
 * destination's own page, because that is where somebody actually looking at
 * the picture will be.
 *
 * @var array $credits
 * @var array $tallies
 */
$byLicence = [];
foreach ($credits as $c) {
    $byLicence[$c['licence']] = ($byLicence[$c['licence']] ?? 0) + 1;
}
arsort($byLicence);
$illustrated = count($credits);
$total = (int) ($tallies['total'] ?? 0);
?>
<main class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-8 sm:py-12 space-y-8">

    <header class="space-y-4">
        <nav class="flex flex-wrap items-center gap-2 text-xs">
            <a href="<?= e(url('/')) ?>" class="text-stone-500 hover:text-forest">Atlas</a>
            <span class="text-stone-300">/</span>
            <span class="font-semibold text-forest">Photography credits</span>
        </nav>
        <h1 class="font-serif text-3xl sm:text-4xl font-bold text-forest leading-tight">
            Whose photographs these are
        </h1>
        <div class="grid lg:grid-cols-[1.3fr_1fr] gap-6 items-start">
            <div class="space-y-3 text-sm text-stone-600 leading-relaxed">
                <p>
                    AvenTour holds rights to no photography of its own. <strong><?= $illustrated ?></strong>
                    of the <?= $total ?> destinations in the atlas carry a picture, and every one of them is
                    somebody else's work, published under a licence that permits reuse and reproduced here
                    on that licence's terms. They are listed below with their authors.
                </p>
                <p>
                    The remaining <?= max(0, $total - $illustrated) ?> destinations show a duotone panel and
                    a category glyph instead. That is not a missing image &mdash; it is the designed state
                    for a place we have no honest picture of. Wikimedia Commons covers the famous icons
                    well and the hidden gems barely at all, and inventing something photographic to fill
                    the gap would undo the only thing this atlas is careful about.
                </p>
                <p>
                    Every candidate was matched on the file's own geotag where it had one, and every single
                    one was looked at by a person before it was accepted. If you believe a photograph here
                    is not the place it is attached to, or that your work is credited wrongly, say so
                    through the <a href="<?= e(url('/submit')) ?>" class="underline hover:text-forest">contribute form</a>
                    and it comes down.
                </p>
            </div>

            <aside class="bg-white rounded-2xl border border-stone-200/80 p-5 space-y-3">
                <div class="text-[11px] font-bold uppercase tracking-wider text-stone-500">Licences in use</div>
                <ul class="space-y-2 text-sm">
                    <?php foreach ($byLicence as $licence => $n): ?>
                        <li class="flex items-baseline justify-between gap-3">
                            <span class="text-stone-700"><?= e($licence) ?></span>
                            <span class="font-semibold text-forest tabular-nums"><?= $n ?></span>
                        </li>
                    <?php endforeach; ?>
                </ul>
                <p class="text-[11px] text-stone-500 leading-relaxed pt-1 border-t border-stone-200/70">
                    Share-alike licences apply to the photographs, not to this site's own text, data or
                    code. A reuser taking an image from here takes it on that image's own terms, which
                    the links below give in full.
                </p>
            </aside>
        </div>
    </header>

    <?php if ($credits === []): ?>
        <p class="text-sm text-stone-500 italic">No photographs are loaded. Run
            <code class="text-xs">database/images.sql</code>.</p>
    <?php else: ?>
        <section class="bg-white rounded-2xl border border-stone-200/80 overflow-hidden">
            <table class="w-full text-left text-sm">
                <thead class="bg-stone-50 text-[11px] uppercase tracking-wider text-stone-500">
                    <tr>
                        <th class="py-3 px-4 font-bold">Destination</th>
                        <th class="py-3 px-4 font-bold">Photographer</th>
                        <th class="py-3 px-4 font-bold">Licence</th>
                        <th class="py-3 px-4 font-bold text-right">Source</th>
                    </tr>
                </thead>
                <tbody>
                <?php foreach ($credits as $c): ?>
                    <tr class="border-t border-stone-200/70 align-top hover:bg-stone-50/70">
                        <td class="py-3 px-4">
                            <a href="<?= e(url('/destinations/' . $c['slug'])) ?>"
                               class="font-medium text-forest hover:underline"><?= e($c['name']) ?></a>
                            <div class="text-[11px] text-stone-500"><?= e($c['muncity']) ?>, <?= e($c['province']) ?></div>
                        </td>
                        <td class="py-3 px-4 text-stone-700"><?= e($c['author']) ?></td>
                        <td class="py-3 px-4">
                            <?php if (!empty($c['licence_url'])): ?>
                                <a href="<?= e($c['licence_url']) ?>" rel="license nofollow noopener" target="_blank"
                                   class="text-stone-700 underline hover:text-forest"><?= e($c['licence']) ?></a>
                            <?php else: ?>
                                <span class="text-stone-700"><?= e($c['licence']) ?></span>
                            <?php endif; ?>
                            <?php if ($c['geo_distance_m'] !== null): ?>
                                <div class="text-[10.5px] text-stone-400">geotagged <?= (int) $c['geo_distance_m'] ?> m away</div>
                            <?php endif; ?>
                        </td>
                        <td class="py-3 px-4 text-right">
                            <a href="<?= e($c['source_url']) ?>" rel="nofollow noopener" target="_blank"
                               class="inline-flex items-center gap-1 text-[12px] text-stone-500 hover:text-forest">
                                <?= e(mb_strimwidth($c['source_title'], 0, 34, '...')) ?>
                                <i data-lucide="external-link" class="w-3 h-3 shrink-0"></i>
                            </a>
                        </td>
                    </tr>
                <?php endforeach; ?>
                </tbody>
            </table>
        </section>
    <?php endif; ?>
</main>
