# The seeder

Two separate jobs live here, and they share one source of truth.

| Script | Produces | Run it when |
|---|---|---|
| `build_registry.py` | `database/registry.sql` — the curated atlas | A destination is added or edited |
| `generate_visits.py` | `database/seeder/out/*.csv` — the 100,000-visit corpus | The registry changes, or you want a different seed |

The destinations are authored once, as Python data in `dest_*.py`, and consumed by both. A
destination cannot exist in the atlas but not in the corpus, or carry one set of coordinates
on the map and another in the generator, because there is only one place either could come
from.

```
model.py            the Destination / Circuit dataclasses and the enums
projection.py       lat/lon -> map pixels. THE source of truth for the projection
geo.py              the island outlines the SVG draws
packs.py            reusable etiquette and phrase packs, by language and region
circuits.py         the 13 multi-day road circuits
dest_caraga.py            \
dest_davao.py              |
dest_northern_mindanao.py  |  225 destinations, one module per region
dest_soccsksargen.py       |
dest_zamboanga.py          |
dest_barmm.py             /
build_registry.py   emits database/registry.sql
generate_visits.py  emits out/visitors.csv, visits.csv, visit_reasons.csv, corpus_meta.csv
out/                generated; not worth committing
```

---

## Regenerating the corpus

```bash
cd C:/xampp/htdocs/AdvenTour
python database/seeder/generate_visits.py --visits 100000 --seed 20261206
C:/xampp/mysql/bin/mysql.exe --local-infile=1 -u root < database/load.sql
C:/xampp/mysql/bin/mysql.exe -u root < database/rollups.sql
C:/xampp/mysql/bin/mysql.exe -u root -t < database/queries/verify.sql
```

`rollups.sql` is **not optional**. Every page reads the rollup tables; a load without it
leaves `/insights` reading a corpus that no longer exists and `dest_retention` describing the
previous one.

### Options

| Flag | Default | Effect |
|---|---|---|
| `--visits` | `100000` | How many visit rows to write |
| `--seed` | `20261206` | Everything derives from this |
| `--hazard` | `0.22` | The return-visit hazard scale. See the calibration note below |

### Determinism is a hard requirement

Everything — the visitor pool, every date, every rating, every reason — derives from `--seed`
through a single `random.Random(seed)`. Run it twice with the same seed and the CSVs are byte
for byte identical:

```bash
python database/seeder/generate_visits.py --visits 100000 --seed 20261206
md5sum database/seeder/out/*.csv > /tmp/a
python database/seeder/generate_visits.py --visits 100000 --seed 20261206
md5sum database/seeder/out/*.csv | diff - /tmp/a && echo deterministic
```

If that ever fails, something has started reading the clock, iterating a `set`, or hashing a
string — fix it rather than working around it. The reproducibility claim on `/insights` is
only worth making if it is true.

### Using a different seed

```bash
python database/seeder/generate_visits.py --visits 100000 --seed 7
```

Then load, roll up and verify as above. Every number on the dashboard will move; every
pattern will stay — repeat traffic still skews local, markets still out-return summits,
scenery still falls away between the first visit and the next. That is the clearest possible
demonstration that the patterns, not the numbers, are the content. It is worth doing once.

`corpus_meta` records the seed, the window and the generator version, and the dashboard prints
them, so a page always says which corpus it is showing.

---

## How the corpus is built

### What is real and what is not

**Real**, because it is read out of the registry or written in from documented patterns:

- every destination, its coordinates, province, category, tier and accessibility
- the shape of the year — a November–May dry-season peak, an August–October habagat trough,
  and a separate inverted curve for the Pacific swell season that governs the Siargao and
  Cantilan surf breaks
- festival months, which lift their destination by 2.4x in that month
- the post-pandemic arrival curve: 2021 suppressed to 0.22, recovery through 2022, growth to
  2026
- the relative pull of an airport-adjacent icon against a four-hour hike

**Not real**: every person, every rating, every spend figure, and all absolute volumes.

### The return walk

This is the part the project exists for, and the part that was wrong first.

Each visit, the generator decides whether this is a new traveller or somebody coming back. The
first implementation let a returner pick any of the 225 destinations, which produced a
perfectly reasonable-looking 44% repeat rate and a per-destination return rate of
approximately zero — all 225 places landed in `One-and-Done`. The corpus was busy answering a
question nobody asked ("do people travel more than once?") instead of the one it was built for
("do people come back *here*?").

The fix is a two-stage walk, in this order:

1. **Somebody coming back to this destination.** Sample from that destination's own visitor
   pool. The hazard is the destination's return propensity, scaled by the visitor's own
   revisit multiplier and satisfaction, and decayed by `exp(-gap / 520)`. A gap under 14 days
   is rejected outright.
2. **Somebody who has travelled before but not here.** Only if stage 1 found nobody. Same
   shape, a shorter decay (`exp(-gap / 420)`), and scaled down by `CROSS_DESTINATION_SCALE
   = 0.45`, because going back to a place you liked is a stronger pull than going somewhere
   new.
3. Otherwise a new traveller enters the corpus.

`--hazard` scales stage 1 and stage 2 together. It is the one knob that matters, and it was
swept to **0.22** — not to hit a target repeat rate, but to produce a realistic *spread* of
per-destination return rates:

```
min 2.3%   p25 18.6%   median 25.5%   p75 32.0%   max 54.5%
```

Raise it and everything becomes a Magnet; lower it and the four loyalty tiers collapse into
one. The spread is the output; the headline rate is a by-product.

### Derived columns

`visit_seq`, `is_repeat`, `days_since_prev` and `dest_visit_seq` are computed from each
visitor's own accumulated history as the walk proceeds — never drawn independently.
`database/queries/verify.sql` recomputes all four from the loaded table with window functions
and fails if a single row disagrees. If you change the walk, run verify before you believe
anything on the dashboard.

---

## Adding a destination

1. Add the entry to the right `dest_*.py`. Every destination needs a story, logistics, at
   least two transit legs, at least three etiquette rules, at least two phrases in a language
   actually spoken there, and at least one community host. `packs.py` carries reusable
   etiquette and phrase packs so the irreducible per-destination work is the story, the
   logistics and the transit legs.
2. Coordinates must fall inside the projection window — latitude 4.2–10.5, longitude
   119.2–126.8. `build_registry.py` raises if they do not, by design: the window is a
   deliberate frame, not a bug to work around. Turtle Islands sits 1.3° west of it and was
   dropped rather than stretch the whole map for one entry.
3. Regenerate and reload:

   ```bash
   python database/seeder/build_registry.py
   C:/xampp/mysql/bin/mysql.exe -u root < database/schema.sql
   C:/xampp/mysql/bin/mysql.exe -u root < database/registry.sql
   python database/seeder/generate_visits.py --visits 100000 --seed 20261206
   C:/xampp/mysql/bin/mysql.exe --local-infile=1 -u root < database/load.sql
   C:/xampp/mysql/bin/mysql.exe -u root < database/rollups.sql
   C:/xampp/mysql/bin/mysql.exe -u root -t < database/queries/verify.sql
   ```

   The corpus has to be regenerated too: visit rows carry a `destination_id`, and a registry
   with a new destination and an old corpus is a corpus with a hole in it.

### Security-sensitive areas

Destinations in Sulu, Basilan, Lanao del Sur and the Maguindanao interior carry an explicit
access advisory in their record. Omitting those places would be its own kind of dishonesty,
and so would listing them as though they were an ordinary afternoon out. State the actual
situation — clear the trip with the LGU and the police, travel with a local host — and let the
reader decide.

`dest_barmm.py` also documents two things that are routinely got wrong: **Sulu is not in
BARMM** (the 2024 Supreme Court ruling), and **Isabela City voted itself out in 2001**. Both
are modelled correctly.
