<?php /** @var int $status @var string $message */ ?>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title><?= e($title ?? 'Error') ?></title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Playfair+Display:wght@700&display=swap" rel="stylesheet">
    <style>body{background:#FAF9F6;font-family:Inter,sans-serif}.serif{font-family:'Playfair Display',serif}</style>
</head>
<body class="min-h-screen flex items-center justify-center p-6">
    <div class="max-w-md w-full bg-white rounded-2xl border border-stone-200 shadow-sm p-8 text-center">
        <div class="serif text-5xl font-bold text-[#143D30] mb-2"><?= (int) $status ?></div>
        <p class="text-sm text-stone-600 leading-relaxed mb-6"><?= e($message !== '' ? $message : 'Something went wrong.') ?></p>
        <a href="<?= e(url('/')) ?>" class="inline-block px-5 py-2.5 rounded-xl bg-[#143D30] text-white text-sm font-semibold hover:bg-[#1E5645] transition">
            Back to the atlas
        </a>
    </div>
</body>
</html>
