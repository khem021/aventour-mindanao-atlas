"""The destination record and its validation.

One registry entry describes one place completely: where it is, what it costs,
how you get there, what happened there, how to behave, and who to hire. The
constructor is strict on purpose -- a destination that reaches the atlas with no
transit legs or no story is worse than one that is missing.

traffic_weight and return_propensity are the two curated numbers the visit
generator reads. They are editorial judgements, not measurements:

  traffic_weight     relative annual footfall. 1000 = a national-tier draw
                     (Cloud 9, Mount Apo trailhead, Kadayawan), 400 = a
                     well-known provincial attraction, 120 = a day-trip spot
                     locals know, 35 = a place you need directions for.

  return_propensity  0-100, how strongly the place earns a SECOND trip. High
                     for beaches, surf, food, markets, hot springs and city
                     festivals; low for once-in-a-lifetime summits, long
                     one-way boat rides and single-object heritage stops. Not
                     the same as quality: Mount Apo is magnificent and most
                     people climb it once.
"""

CATEGORIES = {
    "Nature & Eco", "Heritage & History", "Indigenous Culture",
    "Adventure & Sport", "Food & Market", "Faith & Pilgrimage",
}
TIERS = {"Famous Icon", "Hidden Gem"}
DIFFICULTIES = {"Easy", "Moderate", "Strenuous", "Expedition"}

ALL = []           # every destination, in registry order
_SLUGS = set()
_MUNCITIES = {}    # slug -> (province_slug, name, unit_type)


def muncity(slug, name, province, unit_type="Municipality"):
    """Declare a city or municipality once; destinations refer to it by slug."""
    if slug in _MUNCITIES and _MUNCITIES[slug][0] != province:
        raise ValueError(f"municipality {slug} already declared in another province")
    _MUNCITIES[slug] = (province, name, unit_type)
    return slug


def muncities():
    return _MUNCITIES


def D(slug, name, *, muncity, province, region, tier, category,
      lat, lon, summary, fee_label, fee_min, signal_label, signal_good,
      story, logistics, legs, rules, phrases, guides,
      difficulty="Easy", duration="Half day", gradient="from-emerald-900 to-teal-700",
      traffic=120, ret=50, peak="1,2,3,4,5,11,12", festival=None, image=""):
    """Register one destination. Raises on anything incomplete."""
    if slug in _SLUGS:
        raise ValueError(f"duplicate destination slug: {slug}")
    if tier not in TIERS:
        raise ValueError(f"{slug}: bad tier {tier!r}")
    if category not in CATEGORIES:
        raise ValueError(f"{slug}: bad category {category!r}")
    if difficulty not in DIFFICULTIES:
        raise ValueError(f"{slug}: bad difficulty {difficulty!r}")
    if muncity not in _MUNCITIES:
        raise ValueError(f"{slug}: municipality {muncity!r} not declared")
    if _MUNCITIES[muncity][0] != province:
        raise ValueError(f"{slug}: municipality {muncity} is not in {province}")
    if not (4.2 <= lat <= 10.4) or not (119.3 <= lon <= 126.8):
        raise ValueError(f"{slug}: {lat},{lon} is outside Mindanao")
    if len(story) != 3 or not all(story):
        raise ValueError(f"{slug}: story must be (origin, heritage, best_time)")
    if len(logistics) != 3 or not all(logistics):
        raise ValueError(f"{slug}: logistics must be (hub, fees_detail, cash_status)")
    if len(legs) < 1:
        raise ValueError(f"{slug}: needs at least one transit leg")
    if len(rules) < 3:
        raise ValueError(f"{slug}: needs at least three etiquette rules")
    if len(phrases) < 2:
        raise ValueError(f"{slug}: needs at least two local phrases")
    if len(guides) < 1:
        raise ValueError(f"{slug}: needs at least one community guide or MSME")
    if not 0 <= ret <= 100:
        raise ValueError(f"{slug}: return propensity out of range")
    if len(summary) > 500:
        raise ValueError(f"{slug}: summary too long")

    _SLUGS.add(slug)
    rec = {
        "slug": slug, "name": name, "muncity": muncity, "province": province,
        "region": region, "tier": tier, "category": category,
        "lat": round(lat, 5), "lon": round(lon, 5), "summary": summary,
        "fee_label": fee_label, "fee_min": fee_min,
        "signal_label": signal_label, "signal_good": 1 if signal_good else 0,
        "difficulty": difficulty, "duration": duration, "gradient": gradient,
        "image": image, "traffic": traffic, "ret": ret, "peak": peak,
        "festival_month": festival[0] if festival else None,
        "festival_name": festival[1] if festival else None,
        "story": story, "logistics": logistics, "legs": legs,
        "rules": rules, "phrases": phrases, "guides": guides,
    }
    ALL.append(rec)
    return rec


def pack(*keys, extra=()):
    """Compose etiquette rules from packs plus site-specific lines."""
    from packs import RULES
    out = []
    for k in keys:
        for line in RULES[k]:
            if line not in out:
                out.append(line)
    for line in extra:
        if line not in out:
            out.append(line)
    return out


def say(key):
    from packs import PHRASES
    return list(PHRASES[key])
