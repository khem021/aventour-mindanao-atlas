<?php
/**
 * @var array $regions
 * @var array $units
 * @var int   $pending
 */
?>
<section class="border-b border-stone-200/70 bg-gradient-to-b from-stone-100/60 to-stonebg">
    <div class="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-terracotta-pale border border-terracotta/25 text-terracotta text-xs font-semibold mb-4">
            <i data-lucide="plus-circle" class="w-3.5 h-3.5"></i>
            <?= $pending ?> submission<?= $pending === 1 ? '' : 's' ?> waiting to be checked
        </div>
        <h1 class="font-serif text-3xl sm:text-4xl font-bold text-forest leading-tight mb-4">Submit a Hidden Gem</h1>
        <p class="text-base text-stone-600 leading-relaxed">
            There are places in Mindanao that only the next barangay knows about. If you know one, tell us
            where it is and how somebody actually gets there.
        </p>
        <p class="text-sm text-stone-500 leading-relaxed mt-3">
            <strong class="text-forest">What happens next:</strong> your entry is logged as
            <strong>PENDING</strong> and does not appear on the map. Nothing enters the atlas until
            somebody with local knowledge has checked the access, the fees and the cultural protocols,
            because a wrong etiquette note here causes real harm.
        </p>
    </div>
</section>

<main class="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8 py-8 md:py-10">
    <form method="post" action="<?= e(url('/submit')) ?>" class="bg-white rounded-2xl border border-stone-200/90 shadow-sm p-5 sm:p-6 space-y-5 text-sm">
        <?= csrf() ?>

        <?php
        /** Renders one labelled field with its error, if any. */
        $label = static function (string $name, string $text, string $hint = ''): void {
            $err = errorFor($name);
            echo '<label class="block text-xs font-semibold uppercase tracking-wider text-stone-600 mb-1" for="' . e($name) . '">'
               . e($text) . '</label>';
            if ($hint !== '') {
                echo '<p class="text-xs text-stone-400 mb-1.5">' . e($hint) . '</p>';
            }
            if ($err !== null) {
                echo '<p class="text-xs text-rose-700 mb-1.5 flex items-center gap-1">'
                   . '<i data-lucide="alert-circle" class="w-3 h-3"></i>' . e($err) . '</p>';
            }
        };
        $inputClass = 'w-full px-3.5 py-2.5 rounded-xl border border-stone-200 focus:outline-none focus:ring-2 focus:ring-forest/20 focus:border-forest transition';
        ?>

        <div>
            <?php $label('name', 'Destination name *'); ?>
            <input id="name" name="name" type="text" required maxlength="160"
                   value="<?= old('name') ?>"
                   placeholder="e.g. Laswitan Lagoon or Bega Falls"
                   class="<?= $inputClass ?>">
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
                <?php $label('muncity_label', 'Municipality or city *'); ?>
                <input id="muncity_label" name="muncity_label" type="text" required maxlength="120"
                       value="<?= old('muncity_label') ?>"
                       placeholder="e.g. Cortes" class="<?= $inputClass ?>">
            </div>
            <div>
                <?php $label('province_slug', 'Province or independent city *'); ?>
                <select id="province_slug" name="province_slug" class="<?= $inputClass ?> bg-white">
                    <option value="">Select...</option>
                    <?php foreach ($regions as $r): ?>
                        <optgroup label="<?= e($r['short_name']) ?>">
                            <?php foreach ($units[$r['slug']] ?? [] as $u): ?>
                                <option value="<?= e($u['slug']) ?>" <?= old('province_slug') === $u['slug'] ? 'selected' : '' ?>>
                                    <?= e($u['name']) ?>
                                </option>
                            <?php endforeach; ?>
                        </optgroup>
                    <?php endforeach; ?>
                </select>
            </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
                <?php $label('tier', 'Discovery tier'); ?>
                <select id="tier" name="tier" class="<?= $inputClass ?> bg-white">
                    <option value="Hidden Gem" <?= old('tier') === 'Famous Icon' ? '' : 'selected' ?>>Hidden Gem (uncrowded, local)</option>
                    <option value="Famous Icon" <?= old('tier') === 'Famous Icon' ? 'selected' : '' ?>>Famous Icon (flagship landmark)</option>
                </select>
            </div>
            <div>
                <?php $label('category', 'Primary category'); ?>
                <select id="category" name="category" class="<?= $inputClass ?> bg-white">
                    <?php foreach (App\Models\Submission::CATEGORIES as $value => $text): ?>
                        <option value="<?= e($value) ?>" <?= old('category') === $value ? 'selected' : '' ?>><?= e($text) ?></option>
                    <?php endforeach; ?>
                </select>
            </div>
        </div>

        <div>
            <?php $label('story', 'Historical, cultural or ecological story *',
                'Why does this place matter to the people who live there? Folklore, history, who holds the land.'); ?>
            <textarea id="story" name="story" rows="5" required
                      class="<?= $inputClass ?>"><?= old('story') ?></textarea>
        </div>

        <div>
            <?php $label('fares', 'Commute and fare notes *',
                'Be specific. "PHP 50 habal-habal from the town proper, PHP 30 barangay fee, cash only."'); ?>
            <input id="fares" name="fares" type="text" required maxlength="400"
                   value="<?= old('fares') ?>" class="<?= $inputClass ?>">
        </div>

        <div>
            <?php $label('contributor', 'Your name or barangay (optional)',
                'So the verifier can follow up. Not published.'); ?>
            <input id="contributor" name="contributor" type="text" maxlength="120"
                   value="<?= old('contributor') ?>" class="<?= $inputClass ?>">
        </div>

        <div class="pt-2 flex items-center justify-end gap-2">
            <a href="<?= e(url('/')) ?>" class="px-4 py-2.5 rounded-xl text-stone-600 hover:bg-stone-100 font-medium transition">Cancel</a>
            <button type="submit" class="px-5 py-2.5 rounded-xl bg-forest text-white font-semibold hover:bg-forest-light shadow-sm transition flex items-center gap-1.5">
                <i data-lucide="send" class="w-4 h-4"></i> Submit for verification
            </button>
        </div>
    </form>
</main>
