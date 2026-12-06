"""Generate the AvenTour visit corpus.

    python generate_visits.py --visits 100000 --seed 20261206

Writes LOAD DATA-ready CSVs to out/: visitors, visits, visit_reasons.


WHAT IS REAL AND WHAT IS NOT
============================

REAL
  * The 225 destinations, their 36 provinces and 6 regions, their coordinates,
    fees, difficulty, signal and access scores. Curated by hand from the
    registry; see dest_*.py.
  * The seasonal shape. Philippine travel runs on amihan and habagat: a dry
    peak from November to May, a wet trough from July to September, Holy Week
    in March or April and the Christmas-New Year surge. Surf destinations
    invert this -- the Pacific swell that makes Siargao and Lanuza worth the
    trip arrives with the wet season.
  * The post-pandemic arrival curve. Philippine domestic and inbound tourism
    collapsed in 2020-21, recovered through 2022, and passed pre-pandemic
    volumes in 2024. The yearly weights below follow that shape.
  * The festival months, taken from each destination's own registry entry.
  * The origin mix. Mindanao tourism is overwhelmingly domestic and
    substantially intra-Mindanao; foreign arrivals concentrate in Siargao,
    Camiguin, Davao City and Mount Apo rather than spreading evenly.

NOT REAL
  * Every visitor and every visit. There is no public 100,000-row Mindanao
    visitor log and this does not pretend to be one. These are synthetic
    people moving through real geography.
  * The absolute volumes. A destination's traffic_weight is a curated
    judgement of relative draw, not a measured arrival count. Read the
    corpus for shape and comparison, never as an estimate of how many people
    actually went to Tinuy-an last August.
  * Spend, ratings and revisit intent. Modelled, not surveyed.

WHY IT IS BUILT THIS WAY
  The question the atlas is trying to answer is "which places earn a second
  trip, and why". That only has an answer if repeat behaviour is generated as
  behaviour rather than sprinkled on as a flag. So: every visitor has a
  history, a return is drawn from a hazard that decays with time and rises
  with how much they liked the place, and is_repeat / visit_seq /
  days_since_prev / dest_visit_seq are all computed from that history. They
  agree with each other because they are derived from the same walk, not
  rolled independently.

DETERMINISM
  Everything derives from --seed. Two runs with the same seed and the same
  registry produce byte-identical CSVs. If they do not, something has started
  reading the system clock or iterating a set, and the corpus is no longer
  reproducible.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import model                                       # noqa: E402
from build_registry import REGION_MODULES          # noqa: E402

OUT = os.path.join(HERE, "out")

WINDOW_START = dt.date(2021, 1, 1)
WINDOW_END = dt.date(2026, 12, 6)       # config/config.php app.as_of

# How readily a past visitor returns. The hazard's *shape* -- decaying with the
# gap, rising with the destination's return propensity and the visitor's own
# satisfaction and proximity -- is what makes the repeat structure meaningful.
# This constant only sets its overall level, and it is calibrated so the corpus
# produces a per-destination return rate with a real spread -- a median near
# 25%, a long-weekend beach up past 50%, a summit expedition near 2% -- so all
# four loyalty tiers are populated by behaviour rather than by a cutoff. Sweep
# it with --hazard if the registry's return_propensity values change
# materially, and check the spread, not just the headline percentage: a scale
# that looks right in aggregate can still put every destination in one tier.
HAZARD_SCALE = 0.22
HAZARD_CANDIDATES = 3

# A trip to a destination you have never seen, by somebody who has travelled
# before, relative to a return to one you have. Below 1 because people who
# travel widely are rarer than people with a favourite beach.
CROSS_DESTINATION_SCALE = 0.45

# --- the post-pandemic arrival curve -----------------------------------------
# Relative volume by year. 2021 is still suppressed by travel restrictions;
# 2022 is the reopening; 2024 passes pre-pandemic; 2026 is partial (to 6 Dec).
YEAR_WEIGHT = {2021: 0.22, 2022: 0.62, 2023: 0.95, 2024: 1.20, 2025: 1.35, 2026: 1.40}

# --- seasonality --------------------------------------------------------------
# Index by month, 1-12. The default is the dry-season peak that governs most of
# the country; SURF inverts it for the Pacific swell coast.
SEASON_DEFAULT = [1.25, 1.20, 1.35, 1.40, 1.30, 1.00, 0.72, 0.65, 0.68, 0.85, 1.10, 1.30]
SEASON_SURF    = [1.15, 1.00, 0.85, 0.80, 0.85, 0.95, 1.15, 1.35, 1.45, 1.40, 1.25, 1.10]
# A festival month multiplies on top of the above.
FESTIVAL_LIFT = 2.4

SURF_SLUGS = {
    "cloud-nine-siargao", "pacifico-beach", "lanuza-surf", "dahican-beach-mati",
    "alegria-fossil-beach", "ayoke-cantilan", "magpupungko-rock-pools",
}

# --- visitor dimensions -------------------------------------------------------
# (label, share, revisit multiplier). A Surigaonon who lives an hour from
# Mabua goes back constantly; somebody who flew in from Frankfurt does not.
ORIGIN_TYPES = [
    ("Local Resident",         0.26, 2.60),
    ("Domestic Mindanao",      0.38, 1.55),
    ("Domestic Luzon/Visayas", 0.24, 0.55),
    ("OFW Balikbayan",         0.07, 0.70),
    ("Foreign",                0.05, 0.22),
]

# Where non-local visitors say they are from. Mindanao cities dominate because
# the market does.
ORIGIN_PLACES = {
    "Domestic Mindanao": [
        ("Davao City", 0.26), ("Cagayan de Oro", 0.17), ("General Santos", 0.11),
        ("Butuan City", 0.09), ("Zamboanga City", 0.08), ("Iligan City", 0.07),
        ("Surigao City", 0.06), ("Koronadal", 0.05), ("Pagadian", 0.04),
        ("Cotabato City", 0.04), ("Valencia, Bukidnon", 0.03),
    ],
    "Domestic Luzon/Visayas": [
        ("Metro Manila", 0.42), ("Cebu City", 0.20), ("Iloilo City", 0.09),
        ("Bacolod", 0.07), ("Tacloban", 0.06), ("Dumaguete", 0.05),
        ("Baguio", 0.04), ("Legazpi", 0.04), ("Naga", 0.03),
    ],
    "OFW Balikbayan": [
        ("Dubai, UAE", 0.19), ("Riyadh, Saudi Arabia", 0.15), ("Singapore", 0.13),
        ("Hong Kong", 0.11), ("Doha, Qatar", 0.09), ("Kuwait", 0.08),
        ("Toronto, Canada", 0.08), ("California, USA", 0.09), ("Milan, Italy", 0.08),
    ],
    "Foreign": [
        ("South Korea", 0.17), ("United States", 0.13), ("Australia", 0.10),
        ("Germany", 0.09), ("Japan", 0.09), ("United Kingdom", 0.08),
        ("Malaysia", 0.08), ("China", 0.07), ("France", 0.06),
        ("Canada", 0.06), ("Spain", 0.04), ("Netherlands", 0.03),
    ],
}

AGE_BANDS = [("18-24", 0.19), ("25-34", 0.32), ("35-44", 0.23),
             ("45-54", 0.14), ("55-64", 0.08), ("65+", 0.04)]

TRAVELLER_TYPES = [("Solo", 0.14), ("Couple", 0.22), ("Family", 0.26),
                   ("Barkada", 0.25), ("Tour Group", 0.08), ("Student Trip", 0.05)]

PARTY_SIZE = {"Solo": (1, 1), "Couple": (2, 2), "Family": (3, 7),
              "Barkada": (3, 9), "Tour Group": (8, 22), "Student Trip": (12, 40)}

CHANNELS = [("Word of Mouth", 0.30), ("Social Media", 0.29), ("Travel Blog", 0.10),
            ("Tour Operator", 0.09), ("LGU Campaign", 0.07),
            ("Returning Visitor", 0.08), ("Work Trip", 0.07)]

BOOKED = [("Walk-in", 0.44), ("Online", 0.19), ("Tour Package", 0.13),
          ("LGU Desk", 0.16), ("Homestay Direct", 0.08)]

# --- reasons ------------------------------------------------------------------
# Base propensity by destination category. A visit draws 1-3 of these; the
# first-visit and repeat-visit mixes differ, which is the point of the table.
CATEGORY_REASONS = {
    "Nature & Eco":       [("Scenery", 3.0), ("Photography", 1.5), ("Adventure/Sport", 1.2),
                           ("Price/Value", 0.7), ("Accessibility", 0.5), ("Food", 0.4)],
    "Heritage & History": [("Culture & Heritage", 3.0), ("Photography", 1.1),
                           ("Scenery", 0.8), ("Faith", 0.5), ("Accessibility", 0.6),
                           ("Work/Business", 0.4)],
    "Indigenous Culture": [("Culture & Heritage", 3.0), ("Hospitality", 1.3),
                           ("Photography", 1.0), ("Festival", 0.8), ("Scenery", 0.6)],
    "Adventure & Sport":  [("Adventure/Sport", 3.2), ("Scenery", 1.6),
                           ("Photography", 0.9), ("Price/Value", 0.5)],
    "Food & Market":      [("Food", 3.2), ("Price/Value", 1.4), ("Hospitality", 1.1),
                           ("Culture & Heritage", 0.9), ("Accessibility", 0.8)],
    "Faith & Pilgrimage": [("Faith", 3.0), ("Culture & Heritage", 1.6),
                           ("Photography", 0.7), ("Family/Relatives", 0.6)],
}
# Applied on a repeat visit. People come back for different reasons than they
# first came for: the scenery was the hook, the welcome and the price are why
# there is a third trip.
REPEAT_REASON_LIFT = {
    "Hospitality": 2.6, "Price/Value": 2.2, "Food": 1.8, "Family/Relatives": 2.4,
    "Accessibility": 1.9, "Festival": 1.5, "Adventure/Sport": 1.2,
    "Scenery": 0.6, "Photography": 0.5, "Culture & Heritage": 0.7, "Faith": 1.1,
}

WEATHER_BY_MONTH = {
    # (Clear, Partly Cloudy, Overcast, Rain, Storm Warning) by season
    "dry": (0.40, 0.33, 0.15, 0.11, 0.01),
    "wet": (0.15, 0.26, 0.26, 0.29, 0.04),
}
DRY_MONTHS = {11, 12, 1, 2, 3, 4, 5}


def pick(rng: random.Random, pairs: list[tuple]) -> str:
    """Weighted choice over (label, weight) pairs."""
    total = sum(w for _, w in pairs)
    r = rng.random() * total
    acc = 0.0
    for label, w in pairs:
        acc += w
        if r <= acc:
            return label
    return pairs[-1][0]


def load_destinations() -> list[dict]:
    """Import the registry and return destinations in destination_id order.

    destination_id is assigned by build_registry.py in declaration order, so
    enumerate(model.ALL, 1) reproduces exactly what is in the database.
    """
    for mod in REGION_MODULES:
        __import__(mod)
    out = []
    for i, d in enumerate(model.ALL, start=1):
        peak = {int(m) for m in d["peak"].split(",") if m.strip()}
        out.append({
            "id": i,
            "slug": d["slug"],
            "category": d["category"],
            "tier": d["tier"],
            "traffic": float(d["traffic"]),
            "ret": float(d["ret"]),
            "fee_min": float(d["fee_min"]),
            "difficulty": d["difficulty"],
            "duration": d["duration"],
            "signal_good": bool(d["signal_good"]),
            "festival_month": d["festival_month"],
            "peak": peak,
            "surf": d["slug"] in SURF_SLUGS,
        })
    return out


def month_weight(dest: dict, year: int, month: int) -> float:
    """How much of this destination's traffic lands in this month."""
    season = SEASON_SURF if dest["surf"] else SEASON_DEFAULT
    w = season[month - 1] * YEAR_WEIGHT[year]
    if month in dest["peak"]:
        w *= 1.15
    if dest["festival_month"] == month:
        w *= FESTIVAL_LIFT
    # Holy Week falls in March or April and moves the whole country.
    if month in (3, 4):
        w *= 1.12
    return w


def build_month_grid(destinations: list[dict]) -> tuple[list, list[float]]:
    """Every (destination, year, month) cell with its weight.

    Drawing a visit means picking a cell and then a day inside it, which is how
    the corpus gets both a destination mix and a seasonal shape without
    rejection sampling.
    """
    cells, weights = [], []
    for d in destinations:
        for year in range(WINDOW_START.year, WINDOW_END.year + 1):
            for month in range(1, 13):
                if year == WINDOW_END.year and month > WINDOW_END.month:
                    continue
                cells.append((d, year, month))
                weights.append(d["traffic"] * month_weight(d, year, month))
    return cells, weights


def day_in_month(rng: random.Random, year: int, month: int) -> dt.date:
    """A day in the month, weekend-weighted, never past the window end."""
    if month == 12:
        last = dt.date(year, 12, 31)
    else:
        last = dt.date(year, month + 1, 1) - dt.timedelta(days=1)
    if last > WINDOW_END:
        last = WINDOW_END
    span = last.day
    # Weekends carry more leisure travel than weekdays.
    days = list(range(1, span + 1))
    w = []
    for day in days:
        wd = dt.date(year, month, day).weekday()
        w.append(2.1 if wd >= 5 else (1.3 if wd == 4 else 1.0))
    total = sum(w)
    r = rng.random() * total
    acc = 0.0
    for day, weight in zip(days, w):
        acc += weight
        if r <= acc:
            return dt.date(year, month, day)
    return dt.date(year, month, days[-1])


def rate(rng: random.Random, dest: dict, weather: str, repeat: bool) -> int:
    """A 1-5 rating. Good places rate well; rain and a long trek cost you."""
    score = 3.55 + (dest["ret"] - 50.0) / 55.0
    if dest["tier"] == "Famous Icon":
        score += 0.18
    if weather in ("Rain", "Storm Warning"):
        score -= 0.55
    elif weather == "Clear":
        score += 0.22
    if dest["difficulty"] in ("Strenuous", "Expedition"):
        score -= 0.12
    if repeat:
        # Somebody who came back already liked it; selection, not generosity.
        score += 0.45
    score += rng.gauss(0.0, 0.72)
    return max(1, min(5, int(round(score))))


def spend(rng: random.Random, dest: dict, party: int, nights: int, origin: str) -> int:
    """Pesos spent on this visit by the whole party."""
    base = 320.0 + dest["fee_min"] * 1.7
    if dest["duration"] in ("Full day", "2 days", "3 days"):
        base += 420
    base += nights * 1250
    if origin in ("Foreign", "OFW Balikbayan"):
        base *= 1.85
    elif origin == "Domestic Luzon/Visayas":
        base *= 1.35
    elif origin == "Local Resident":
        base *= 0.55
    total = base * party * rng.uniform(0.72, 1.48)
    return int(round(total / 10.0) * 10)


def nights_for(rng: random.Random, dest: dict) -> int:
    if dest["duration"] in ("3 days", "2 days"):
        return rng.choice([1, 2, 2, 3])
    if dest["duration"] == "Full day":
        return rng.choice([0, 0, 0, 1, 1, 2])
    return rng.choice([0, 0, 0, 0, 1])


def reasons_for(rng: random.Random, dest: dict, repeat: bool) -> list[str]:
    """One to three reasons, repeat-weighted."""
    pairs = []
    for label, w in CATEGORY_REASONS[dest["category"]]:
        if repeat:
            w *= REPEAT_REASON_LIFT.get(label, 1.0)
        pairs.append((label, w))
    # Festivals and family show up everywhere, not only where the category says.
    if dest["festival_month"]:
        pairs.append(("Festival", 1.6 if not repeat else 2.3))
    pairs.append(("Family/Relatives", 0.5 * (REPEAT_REASON_LIFT["Family/Relatives"] if repeat else 1.0)))
    pairs.append(("Work/Business", 0.25))

    n = 1 if rng.random() < 0.42 else (2 if rng.random() < 0.78 else 3)
    out = []
    for _ in range(n):
        for _attempt in range(8):
            r = pick(rng, pairs)
            if r not in out:
                out.append(r)
                break
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--visits", type=int, default=100000)
    ap.add_argument("--seed", type=int, default=20261206)
    ap.add_argument("--hazard", type=float, default=HAZARD_SCALE,
                    help="return-hazard scale; see HAZARD_SCALE")
    args = ap.parse_args()

    rng = random.Random(args.seed)
    destinations = load_destinations()
    if not destinations:
        print("no destinations registered", file=sys.stderr)
        return 1

    cells, weights = build_month_grid(destinations)
    cum, acc = [], 0.0
    for w in weights:
        acc += w
        cum.append(acc)
    total_w = acc

    def draw_cell():
        import bisect
        return cells[bisect.bisect_left(cum, rng.random() * total_w)]

    # --- the walk -------------------------------------------------------------
    # Visits are generated one at a time. Each either starts a new visitor or
    # is a return by somebody who has been before; a return is drawn from the
    # pool of visitors whose hazard has fired, so repeat structure emerges from
    # the dates rather than being imposed.
    visitors: dict[int, dict] = {}
    visits: list[dict] = []
    reasons: list[tuple[int, str]] = []

    # Visitors eligible to come back, kept in date order so the hazard can be
    # evaluated against the visit being placed.
    next_visitor_id = 1

    # Pre-draw every visit's cell and date, then sort by date: a visitor's
    # history only makes sense if visits are laid down chronologically.
    planned = []
    for _ in range(args.visits):
        dest, year, month = draw_cell()
        planned.append((day_in_month(rng, year, month), dest))
    planned.sort(key=lambda t: (t[0], t[1]["id"]))

    # active[visitor_id] = everyone who has travelled, as return candidates.
    # dest_pool[dest_id] = everyone who has been to THAT destination, which is
    # the pool the headline metric is about.
    active: list[int] = []
    dest_pool: dict[int, list[int]] = {}
    visited_dest: dict[int, dict[int, int]] = {}   # visitor -> dest -> times
    dest_last: dict[tuple[int, int], dt.date] = {}  # (visitor, dest) -> last date

    for visit_no, (date, dest) in enumerate(planned, start=1):
        returner = None

        # --- 1. somebody coming back to THIS destination.
        # This is the behaviour the atlas exists to measure, so it is drawn
        # first and from the destination's own pool. Without this step a
        # returner would pick a fresh destination out of 225 and the
        # per-destination return rate would collapse to noise, which is
        # exactly what happened on the first pass.
        pool = dest_pool.get(dest["id"])
        if pool:
            for _ in range(HAZARD_CANDIDATES):
                cand = pool[rng.randrange(len(pool))]
                v = visitors[cand]
                gap = (date - dest_last[(cand, dest["id"])]).days
                if gap < 14:
                    continue
                # Hazard: decays with the gap, rises with the destination's own
                # return propensity, how much this visitor liked it, and how
                # near they live.
                h = (dest["ret"] / 100.0) * v["revisit_mult"] * v["satisfaction"]
                h *= math.exp(-gap / 520.0)
                if rng.random() < h * args.hazard:
                    returner = cand
                    break

        # --- 2. somebody who has travelled before but not to here. Keeps the
        # corpus from splitting into 225 unconnected populations: a Davao
        # family that did Eden last year turns up at Hamiguitan this year.
        if returner is None and active:
            for _ in range(HAZARD_CANDIDATES):
                cand = active[rng.randrange(len(active))]
                v = visitors[cand]
                gap = (date - v["last_date"]).days
                if gap < 9 or visited_dest.get(cand, {}).get(dest["id"]):
                    continue
                h = (dest["ret"] / 100.0) * v["revisit_mult"] * v["satisfaction"]
                h *= math.exp(-gap / 420.0)
                if rng.random() < h * args.hazard * CROSS_DESTINATION_SCALE:
                    returner = cand
                    break

        if returner is None:
            vid = next_visitor_id
            next_visitor_id += 1
            origin = pick(rng, [(o[0], o[1]) for o in ORIGIN_TYPES])
            mult = next(o[2] for o in ORIGIN_TYPES if o[0] == origin)
            place = ("Same province" if origin == "Local Resident"
                     else pick(rng, ORIGIN_PLACES[origin]))
            visitors[vid] = {
                "id": vid,
                "origin": origin,
                "place": place,
                "age": pick(rng, AGE_BANDS),
                "traveller": pick(rng, TRAVELLER_TYPES),
                "channel": pick(rng, CHANNELS),
                "first_date": date,
                "last_date": date,
                "total": 0,
                "revisit_mult": mult,
                "satisfaction": 1.0,
            }
            active.append(vid)
            vid_used = vid
            seq = 1
            gap = None
        else:
            vid_used = returner
            seq = visitors[vid_used]["total"] + 1
            gap = (date - visitors[vid_used]["last_date"]).days

        v = visitors[vid_used]
        v["total"] = seq
        v["last_date"] = date

        seen = visited_dest.setdefault(vid_used, {})
        dest_seq = seen.get(dest["id"], 0) + 1
        if dest_seq == 1:
            dest_pool.setdefault(dest["id"], []).append(vid_used)
        seen[dest["id"]] = dest_seq
        dest_last[(vid_used, dest["id"])] = date

        month = date.month
        weather = pick(rng, list(zip(
            ("Clear", "Partly Cloudy", "Overcast", "Rain", "Storm Warning"),
            WEATHER_BY_MONTH["dry" if month in DRY_MONTHS else "wet"])))

        lo, hi = PARTY_SIZE[v["traveller"]]
        party = rng.randint(lo, hi)
        nights = nights_for(rng, dest)
        is_repeat = 1 if seq > 1 else 0
        rating = rate(rng, dest, weather, bool(is_repeat))

        # How happy this visitor is overall steers whether they come back at
        # all, so it has to feed back into their hazard.
        v["satisfaction"] = max(0.25, min(2.0, 0.45 + rating * 0.22))

        guide = 1 if rng.random() < (
            0.62 if dest["difficulty"] in ("Strenuous", "Expedition") else
            0.34 if dest["category"] == "Indigenous Culture" else 0.19
        ) else 0

        intent = max(1, min(5, int(round(
            rating * 0.62 + (dest["ret"] / 100.0) * 1.9 + rng.gauss(0.0, 0.5)))))

        visits.append({
            "visit_id": visit_no,
            "visitor_id": vid_used,
            "destination_id": dest["id"],
            "visit_date": date.isoformat(),
            "visit_seq": seq,
            "is_repeat": is_repeat,
            "days_since_prev": "" if gap is None else gap,
            "dest_visit_seq": dest_seq,
            "party_size": party,
            "nights_stayed": nights,
            "spend_php": spend(rng, dest, party, nights, v["origin"]),
            "rating": rating,
            "revisit_intent": intent,
            "guide_hired": guide,
            "booked_channel": pick(rng, BOOKED),
            "weather_band": weather,
        })
        for r in reasons_for(rng, dest, bool(is_repeat)):
            reasons.append((visit_no, r))

        # Keep the candidate pool from growing without bound: a visitor whose
        # last trip was over three years ago is not coming back in this window.
        if len(active) > 60000 and visit_no % 5000 == 0:
            cutoff = date - dt.timedelta(days=1100)
            active = [a for a in active if visitors[a]["last_date"] >= cutoff]

    os.makedirs(OUT, exist_ok=True)

    def write(name: str, header: list[str], rows) -> str:
        path = os.path.join(OUT, name)
        with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(header)
            for row in rows:
                w.writerow(row)
        return path

    write("visitors.csv",
          ["visitor_id", "origin_type", "origin_place", "age_band", "traveller_type",
           "acquisition_channel", "first_visit_date", "last_visit_date", "total_visits"],
          ([v["id"], v["origin"], v["place"], v["age"], v["traveller"],
            # Somebody on their second trip onward found it by having been.
            "Returning Visitor" if v["total"] > 1 and v["channel"] == "Returning Visitor"
            else v["channel"],
            v["first_date"].isoformat(), v["last_date"].isoformat(), v["total"]]
           for v in visitors.values()))

    write("visits.csv",
          ["visit_id", "visitor_id", "destination_id", "visit_date", "visit_seq",
           "is_repeat", "days_since_prev", "dest_visit_seq", "party_size",
           "nights_stayed", "spend_php", "rating", "revisit_intent", "guide_hired",
           "booked_channel", "weather_band"],
          ([v["visit_id"], v["visitor_id"], v["destination_id"], v["visit_date"],
            v["visit_seq"], v["is_repeat"], v["days_since_prev"], v["dest_visit_seq"],
            v["party_size"], v["nights_stayed"], v["spend_php"], v["rating"],
            v["revisit_intent"], v["guide_hired"], v["booked_channel"], v["weather_band"]]
           for v in visits))

    write("visit_reasons.csv", ["visit_id", "reason"], reasons)

    write("corpus_meta.csv",
          ["meta_id", "seed", "visit_count", "visitor_count", "window_start",
           "window_end", "generated_at", "generator"],
          [[1, args.seed, len(visits), len(visitors),
            WINDOW_START.isoformat(), WINDOW_END.isoformat(),
            # Fixed, not now(): a timestamp would break byte-identical reruns.
            WINDOW_END.isoformat() + " 00:00:00",
            "generate_visits.py seed=%d" % args.seed]])

    repeats = sum(v["is_repeat"] for v in visits)
    multi = sum(1 for v in visitors.values() if v["total"] > 1)
    print(f"seed {args.seed}")
    print(f"  visits          {len(visits):,}")
    print(f"  visitors        {len(visitors):,}")
    print(f"  repeat visits   {repeats:,}  ({repeats / len(visits):.1%})")
    print(f"  return visitors {multi:,}  ({multi / len(visitors):.1%})")
    print(f"  visit_reasons   {len(reasons):,}")
    print(f"  window          {WINDOW_START} .. {WINDOW_END}")
    print(f"  written to      {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
