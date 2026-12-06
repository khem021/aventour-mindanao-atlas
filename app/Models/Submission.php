<?php
declare(strict_types=1);

namespace App\Models;

use App\Core\Database;

/**
 * Visitor-contributed spots.
 *
 * A submission is never served as a published destination. It lands PENDING
 * and stays out of the atlas until somebody with local knowledge verifies it
 * and it is written into the registry by hand. The prototype's "Publish to
 * Atlas Preview" button implied otherwise; this does not.
 *
 * The province is chosen from the real list of 36 first-level units, so a
 * verified submission can be slotted into the registry without re-keying the
 * geography. The municipality stays free text because the registry only
 * declares the ones that already host a destination.
 */
final class Submission
{
    public const TIERS = ['Hidden Gem', 'Famous Icon'];

    public const CATEGORIES = [
        'Nature & Eco'       => 'Nature & Eco-Adventure',
        'Heritage & History' => 'Heritage & History',
        'Indigenous Culture' => 'Indigenous Culture',
        'Adventure & Sport'  => 'Adventure & Sport',
        'Food & Market'      => 'Food & Market',
        'Faith & Pilgrimage' => 'Faith & Pilgrimage',
    ];

    /**
     * @param array<string,mixed> $input
     * @return array{0:array<string,string>,1:array<string,string>} [clean, errors]
     */
    public static function validate(array $input): array
    {
        $clean  = [];
        $errors = [];

        $name = trim((string) ($input['name'] ?? ''));
        if ($name === '') {
            $errors['name'] = 'Give the place a name.';
        } elseif (mb_strlen($name) > 160) {
            $errors['name'] = 'Keep the name under 160 characters.';
        }
        $clean['name'] = mb_substr($name, 0, 160);

        $muncity = trim((string) ($input['muncity_label'] ?? ''));
        if ($muncity === '') {
            $errors['muncity_label'] = 'Say which municipality or city it is in.';
        }
        $clean['muncity_label'] = mb_substr($muncity, 0, 120);

        // province_slug carries both the province label and its id
        $slug = (string) ($input['province_slug'] ?? '');
        $unit = $slug === '' ? null : Database::first(
            "SELECT p.province_id, p.name, p.region_id FROM provinces p WHERE p.slug = :slug",
            ['slug' => $slug]
        );
        if ($unit === null) {
            $errors['province_slug'] = 'Pick the province or city from the list.';
        }
        $clean['province_slug']  = $unit === null ? '' : $slug;
        $clean['province_id']    = $unit === null ? '' : (string) $unit['province_id'];
        $clean['province_label'] = $unit === null ? '' : (string) $unit['name'];
        $clean['region_id']      = $unit === null ? '' : (string) $unit['region_id'];

        $tier = (string) ($input['tier'] ?? '');
        $clean['tier'] = in_array($tier, self::TIERS, true) ? $tier : 'Hidden Gem';

        $cat = (string) ($input['category'] ?? '');
        $clean['category'] = isset(self::CATEGORIES[$cat]) ? $cat : 'Nature & Eco';

        $story = trim((string) ($input['story'] ?? ''));
        if (mb_strlen($story) < 40) {
            $errors['story'] = 'Tell us a little more -- a couple of sentences at least.';
        }
        $clean['story'] = mb_substr($story, 0, 4000);

        $fares = trim((string) ($input['fares'] ?? ''));
        if ($fares === '') {
            $errors['fares'] = 'How does somebody actually get there, and what does it cost?';
        }
        $clean['fares'] = mb_substr($fares, 0, 400);

        $clean['contributor'] = mb_substr(trim((string) ($input['contributor'] ?? '')), 0, 120);

        return [$clean, $errors];
    }

    /** @param array<string,string> $clean */
    public static function create(array $clean): int
    {
        return Database::insert(
            "INSERT INTO submissions
                 (name, muncity_label, province_id, province_label, region_id,
                  tier, category, story, fares, contributor, status, submitted_at)
             VALUES
                 (:name, :muncity, :pid, :plabel, :rid,
                  :tier, :category, :story, :fares, :contributor, 'PENDING', NOW())",
            [
                'name'        => $clean['name'],
                'muncity'     => $clean['muncity_label'],
                'pid'         => (int) $clean['province_id'],
                'plabel'      => $clean['province_label'],
                'rid'         => (int) $clean['region_id'],
                'tier'        => $clean['tier'],
                'category'    => $clean['category'],
                'story'       => $clean['story'],
                'fares'       => $clean['fares'],
                'contributor' => $clean['contributor'],
            ]
        );
    }

    /** How many are waiting, shown on the submit page so it is not a void. */
    public static function pendingCount(): int
    {
        return (int) Database::scalar("SELECT COUNT(*) FROM submissions WHERE status = 'PENDING'");
    }
}
