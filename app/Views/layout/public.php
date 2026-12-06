<?php
/**
 * The shell. Lifted from the prototype: same Tailwind config, same two fonts,
 * same stone/forest/terracotta palette, so every page the app serves looks
 * like the thing that was designed.
 *
 * @var string $title
 * @var string $content
 * @var array  $regions
 */
$flash = $GLOBALS['__flash'] ?? [];
?><!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title><?= e($title ?? 'AvenTour') ?></title>
    <meta name="description" content="A community-anchored adventure and cultural atlas of all six Mindanao regions: famous icons, hidden gems, field logistics, fares and accredited community hosts.">
    <!-- Inline so there is no favicon round trip and no 404 in the console. -->
    <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='8' fill='%23143D30'/><circle cx='16' cy='16' r='8' fill='none' stroke='%23E39B52' stroke-width='2'/><path d='M19.5 12.5l-2.2 5.3-5.3 2.2 2.2-5.3z' fill='%23E39B52'/></svg>">
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:ital,wght@0,600;0,700;1,600&display=swap" rel="stylesheet">
    <script src="https://unpkg.com/lucide@latest"></script>
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    colors: {
                        stonebg: '#FAF9F6',
                        forest: { DEFAULT: '#143D30', light: '#1E5645', dark: '#0D2920' },
                        terracotta: { DEFAULT: '#C87D32', light: '#E39B52', pale: '#FDF6EE' }
                    },
                    fontFamily: {
                        sans: ['Inter', 'sans-serif'],
                        serif: ['Playfair Display', 'serif'],
                    }
                }
            }
        }
    </script>
    <link rel="stylesheet" href="<?= e(url('assets/aventour.css')) ?>">
</head>
<body class="antialiased selection:bg-forest selection:text-white">

<div id="toast-container" class="fixed bottom-5 right-5 z-[60] flex flex-col gap-2 pointer-events-none"></div>

<header class="sticky top-0 z-40 bg-stonebg/95 backdrop-blur-md border-b border-stone-200/80">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex items-center justify-between h-16 md:h-20">
            <a href="<?= e(url('/')) ?>" class="flex items-center gap-3 group">
                <div class="w-10 h-10 rounded-xl bg-forest text-white flex items-center justify-center shadow-sm group-hover:bg-forest-light transition">
                    <i data-lucide="compass" class="w-5 h-5 text-terracotta-light"></i>
                </div>
                <div>
                    <span class="font-serif text-xl font-bold tracking-tight text-forest block leading-none">Aven<span class="text-terracotta">Tour</span></span>
                    <span class="text-[10px] uppercase tracking-widest text-stone-500 font-semibold">Adventure + Tour &bull; Mindanao</span>
                </div>
            </a>

            <nav class="hidden md:flex items-center gap-7 text-sm font-medium text-stone-600">
                <a href="<?= e(url('/')) ?>#explorer" class="hover:text-forest transition">Explore Atlas</a>
                <a href="<?= e(url('/circuits')) ?>" class="hover:text-forest transition">Circuits</a>
                <a href="<?= e(url('/insights')) ?>" class="hover:text-forest transition">Return Visits</a>
                <a href="<?= e(url('/etiquette')) ?>" class="hover:text-forest transition">Cultural Etiquette</a>
            </nav>

            <div class="flex items-center gap-2 sm:gap-3">
                <a href="<?= e(url('/submit')) ?>" class="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-medium text-forest bg-forest/5 hover:bg-forest/10 border border-forest/15 transition">
                    <i data-lucide="plus-circle" class="w-4 h-4 text-terracotta"></i>
                    <span class="hidden sm:inline">Submit a Gem</span>
                    <span class="sm:hidden">Submit</span>
                </a>
                <button type="button" onclick="AvenTour.toggleOfflineDrawer()" class="relative inline-flex items-center gap-2 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-medium bg-forest text-white hover:bg-forest-light shadow-sm transition">
                    <i data-lucide="bookmark-check" class="w-4 h-4 text-terracotta-light"></i>
                    <span class="hidden sm:inline">Offline Saved</span>
                    <span id="saved-count-badge" class="inline-flex items-center justify-center min-w-[20px] px-1.5 py-0.5 text-[11px] font-bold rounded-full bg-terracotta text-white">0</span>
                </button>
            </div>
        </div>
    </div>
</header>

<?php if ($flash !== []): ?>
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-5 space-y-2">
        <?php foreach ($flash as $msg): ?>
            <?php $ok = ($msg['type'] ?? '') === 'success'; ?>
            <div class="flex items-start gap-2.5 p-3.5 rounded-xl text-sm border <?= $ok ? 'bg-emerald-50 border-emerald-200 text-emerald-900' : 'bg-amber-50 border-amber-200 text-amber-900' ?>">
                <i data-lucide="<?= $ok ? 'check-circle-2' : 'alert-triangle' ?>" class="w-4 h-4 shrink-0 mt-0.5"></i>
                <span><?= e($msg['message'] ?? '') ?></span>
            </div>
        <?php endforeach; ?>
    </div>
<?php endif; ?>

<?= $content ?>

<footer class="border-t border-stone-200 bg-white mt-12">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-5 text-xs text-stone-500">
        <div class="flex flex-col sm:flex-row items-center justify-between gap-4">
            <div class="flex items-center gap-2">
                <span class="font-serif font-bold text-forest text-sm">Aven<span class="text-terracotta">Tour</span></span>
                <span>&bull;</span>
                <span>Adventure + Tour &mdash; Mindanao Cultural &amp; Travel Atlas</span>
            </div>
            <div class="flex items-center gap-5">
                <a href="<?= e(url('/etiquette')) ?>" class="hover:text-forest transition">Ancestral Domain Guidelines</a>
                <a href="<?= e(url('/credits')) ?>" class="hover:text-forest transition">Photography Credits</a>
                <a href="<?= e(url('/submit')) ?>" class="hover:text-forest transition">Contribute Local Data</a>
            </div>
        </div>
        <p class="max-w-3xl leading-relaxed text-stone-400">
            Fares, fees and signal notes are field estimates and move with the season and the LGU.
            We hold rights to no photography of our own: where a destination shows a picture it is
            somebody else's, reused under an open licence and
            <a href="<?= e(url('/credits')) ?>" class="underline hover:text-forest">credited here</a>.
            Where no such picture exists &mdash; which is most of the hidden gems &mdash; the card
            carries a duotone panel, because showing nothing beats showing somewhere else.
        </p>
    </div>
</footer>

<?= view('partials/offline-drawer') ?>
<?= view('partials/etiquette-modal') ?>

<script>window.AVENTOUR_BASE = <?= json_encode(url('/'), JSON_UNESCAPED_SLASHES) ?>;</script>
<script src="<?= e(url('assets/aventour.js')) ?>"></script>
<script>lucide.createIcons();</script>
</body>
</html>
