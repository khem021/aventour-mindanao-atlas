<?php
/**
 * The charter itself, in one place so the modal and the standalone /etiquette
 * page cannot say different things.
 */
$items = [
    ['users-round', 'Free, prior and informed consent in ancestral domains',
     'A great many of the waterfalls, mountains, caves and lakes in this atlas sit inside Lumad, '
     . 'Subanen, Manobo, Bagobo, T\'boli, Blaan, Higaonon, Mandaya or Talaandig ancestral domain. '
     . 'Register at the barangay or municipal tourism desk, hire the community\'s own guides, and '
     . 'accept it when a council says a place is closed. The answer is theirs to give.'],

    ['moon-star', 'Mosques, churches and sacred ground',
     'In BARMM, Zamboanga and the Sulu archipelago, cover shoulders and knees; women cover hair in '
     . 'and near a mosque; remove shoes before a prayer hall. Avoid Friday congregational prayer. '
     . 'During Ramadan, eat and drink out of sight in daylight. At a tampat, a sunduk burial ground '
     . 'or a torogan, ask before you photograph anything and never pose on a grave.'],

    ['swatch-book', 'Buy the real thing, from the person who made it',
     'T\'nalak, inaul, pis siyabit, seputangan, tepo and malong landap are months of counted work. '
     . 'Buy from the weaver or the cooperative rather than a reseller, and do not bargain down a '
     . 'posted price or a standard LGU boat and guide tariff. Never step over a loom or across '
     . 'stretched warp threads.'],

    ['shield-alert', 'Security advisories are information, not decoration',
     'Several entries here carry a note to clear the trip with the municipality, the province and '
     . 'the police first. In parts of Sulu, Basilan, Lanao del Sur and the Maguindanao interior '
     . 'that is a real condition of travel, and access closes at short notice. The LGU is the only '
     . 'reliable source on the day. If any of them says no, that is the answer.'],

    ['leaf', 'Leave the place able to carry the next visitor',
     'Carry your rubbish out, including from islands and sandbars with no collection. No soap or '
     . 'shampoo in a spring, a cave pool or a stream a barangay drinks from. No white light on a '
     . 'turtle nesting beach. Do not touch coral, buy turtle shell or giant clam, collect sand or '
     . 'shells, or feed wildlife anything but what the site sells you.'],

    ['camera-off', 'A village is not a viewpoint',
     'Rio Hondo, Day-asan, Sitangkai and the Sama Dilaut stilt villages are streets where people '
     . 'live. Go with a local guide, keep your voice down, do not photograph into a house or '
     . 'photograph a person without asking, and do not hand money or sweets to children -- give '
     . 'through the community association instead.'],
];
?>
<div class="space-y-3 text-sm text-stone-600 leading-relaxed">
    <?php foreach ($items as $i => [$icon, $heading, $body]): ?>
        <div class="p-4 rounded-xl bg-stone-50 border border-stone-200/70">
            <strong class="text-forest flex items-start gap-2 mb-1.5">
                <i data-lucide="<?= e($icon) ?>" class="w-4 h-4 text-terracotta shrink-0 mt-0.5"></i>
                <span><?= $i + 1 ?>. <?= e($heading) ?></span>
            </strong>
            <p class="pl-6"><?= e($body) ?></p>
        </div>
    <?php endforeach; ?>
</div>
