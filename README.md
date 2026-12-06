# AvenTour — Mindanao Adventure & Cultural Atlas

A browsable atlas of **225 destinations across all six Mindanao regions and all 36 of its
provinces and highly urbanised cities**, with field logistics, real fares, cultural etiquette,
local-language phrases and accredited community hosts for every one of them — plus a
**100,000-visit repeat-visitation corpus** behind a dashboard that answers the question the
project was built around: *which places earn a second trip, and why?*

PHP 8 + MariaDB on XAMPP. No Composer, no framework, no build step.

---

## The honesty notice, first

This project mixes real curated data with a generated dataset, and it is worth being exact
about which is which before anything else.

### Real

| What | Source |
|---|---|
| The 225 destinations — names, provinces, municipalities, coordinates, categories | Hand-curated, province by province, in `database/registry.sql` |
| Geography — the map is an equirectangular projection of real latitude/longitude | `database/seeder/projection.py` is the single source of truth; the SVG and the JS mirror it |
| Transit legs, fare bands, fee labels, signal notes | Field estimates, written as estimates and labelled as such |
| Etiquette rules, local-language phrases, the language attribution on each phrase | Curated per destination; a phrase row carries its own `language`, because one destination can legitimately mix two |
| Community hosts and MSMEs | Office, association and cooperative **names**, not phone numbers — numbers change with the term of office |
| Security and access advisories for Sulu, Basilan, Lanao del Sur and the Maguindanao interior | Stated plainly, neither omitted nor sensationalised |
| Seasonality — the dry-season window, the August–October habagat trough, festival months, the Pacific swell season | Real Philippine patterns, written **into** the generator |

### Generated

Everything in `visitors`, `visits` and `visit_reasons` — 100,000 visits by 55,654 invented
people — and therefore everything on `/insights` and in the Return Visits tab.

**No public dataset records 100,000 individual visits to Mindanao destinations.** Rather than
fabricate one and call it real, the corpus is declared synthetic everywhere it appears: on the
dashboard header, under every per-destination panel, and in the JSON (`"generated": true`).

What that corpus is good for: **relative patterns**. That a public market earns more second
trips than a summit hike. That repeat traffic skews heavily local. That price, food and family
rise as motives between the first visit and the next while scenery and photography fall away.
Those relationships were built from how travel actually works, and demonstrating them is the
point.

What it is **not** good for: any absolute number. Queen Tuna Park did not receive the visit
count shown. No rating, spend figure or party size corresponds to a person. Do not cite a cell
of that dashboard as a fact about a place.

### Photography

AvenTour holds rights to no photography of its own. **53 of the 225 destinations** carry a
picture; all 53 are other people's work, taken from Wikimedia Commons under licences that
permit reuse, and reproduced on those licences' terms. Every one is credited by author and
licence on `/credits` and under the photograph on its own page, because CC BY and CC BY-SA
oblige attribution and a filename does not discharge it.

The remaining **172 destinations show a duotone panel and a category glyph**. That is the
designed state for a place we have no honest picture of, not a missing image. Commons covers
the famous icons reasonably and the hidden gems barely at all.

How the 53 were chosen: `database/seeder/harvest_images.py` searches Commons by the file's own
geotag first and by text second; every candidate was then looked at by a person on a contact
sheet, and every surviving pick had its Commons title checked. The title check rejected twelve
images that looked right — among them Hinulugang Taktak in Antipolo standing in for Taktak
Falls in Siargao, and Sagbayan Dam in Bohol for Danao Lake. The accepted picks and the
rejections both live in `database/seeder/image_picks.json`.

---

## Running it

```bash
# 1. XAMPP: start Apache and MySQL, then
C:/xampp/mysql/bin/mysql.exe -u root -e "select version()"      # expect 10.4.x MariaDB

# 2. Schema and the curated atlas
C:/xampp/mysql/bin/mysql.exe -u root < database/schema.sql
C:/xampp/mysql/bin/mysql.exe -u root < database/registry.sql

# 3. Generate the corpus (deterministic — see database/seeder/README.md)
python database/seeder/generate_visits.py --visits 100000 --seed 20261206

# 4. Load it and materialise the rollups
C:/xampp/mysql/bin/mysql.exe --local-infile=1 -u root < database/load.sql
C:/xampp/mysql/bin/mysql.exe -u root < database/rollups.sql

# 5. Verify — all 21 checks must print 0
C:/xampp/mysql/bin/mysql.exe -u root -t < database/queries/verify.sql

# 6. Serve
php -S 127.0.0.1:8091 -t public public/router.php
```

Apache users: the root `.htaccess` redirects into `public/`, which rewrites to the front
controller. `php -S` with `public/router.php` does the same thing without Apache.

---

## Layout

```
config/config.php           db name, timezone, app.as_of
config/routes.php           the route table

app/Core/                   the house micro-framework, shared with the sibling projects here:
                            Router, View, Database, Config, Request, Paginator, Csrf,
                            Session, HttpException, helpers.php
app/Core/Chart.php          server-rendered chart marks (see "Charts" below)
app/Models/                 Destination, Region, Circuit, Submission, Analytics
app/Controllers/            Atlas, Destination, Region, Circuit, Submission, Insights
app/Views/                  layout/public.php + page templates + partials

public/index.php            front controller
public/assets/aventour.css  the prototype's style block, lifted unchanged
public/assets/aventour.js   filtering, the map, the drawer, offline packets, chart tooltips
public/sw.js                the service worker that makes a saved packet survive a signal drop

database/schema.sql         DDL, including the rollup tables
database/registry.sql       the curated atlas: regions, provinces, destinations, circuits
database/seeder/            the corpus generator (its own README)
database/load.sql           LOAD DATA LOCAL INFILE for the generated CSVs
database/rollups.sql        materialises every analytics table after a load
database/queries/verify.sql 21 post-load integrity checks, all of which must return 0
database/seeder/harvest_images.py   finds openly-licensed photographs on Wikimedia Commons
database/images.sql         the accepted photographs with their attribution

Dockerfile.vercel           FrankenPHP image for a container host (see "Deploying")
vercel.json                 points Vercel's Container preset at it
deploy/Caddyfile            document root + front-controller rewrite, replacing .htaccess
deploy/config.production.php   reads credentials from the environment
deploy/README.md            the full deployment procedure
```

### Routes

| Route | What it is |
|---|---|
| `GET /` | The explorer: search, region/tier/category filters, the SVG map, 225 cards |
| `GET /destinations/{slug}` | A destination's full page; `?fragment=1` returns the drawer body only |
| `GET /regions/{slug}` | Region landing page |
| `GET /circuits`, `/circuits/{slug}` | The 13 multi-day road circuits |
| `GET /insights` | **The repeat-visitation dashboard** |
| `GET /insights/{slug}` | One destination's retention detail |
| `GET /etiquette` | The cultural charter, also served into a modal |
| `GET,POST /submit` | Submit a gem; CSRF-protected, writes `submissions` as `PENDING` |
| `GET /api/destinations`, `/api/destinations/{slug}` | JSON; what an offline packet actually holds |
| `GET /api/insights`, `/api/insights/{slug}` | The dashboard figures as JSON |

A submission is **never** served as a published destination. `verify.sql` checks it.

---

## The data model, in one page

The atlas is a destination plus six kinds of child row: `destination_story` (1:1),
`destination_logistics` (1:1), `transit_legs`, `etiquette_rules`, `local_phrases` and `guides`.
Every published destination is required to carry at least one transit leg, three etiquette
rules, two phrases and one guide; `published_without_children` in `verify.sql` fails the build
if any does not.

The corpus is `visitors` → `visits` → `visit_reasons`. Four columns on `visits` are *derived*,
never randomised independently:

- `visit_seq` — 1..n, dense, in date order, per visitor
- `is_repeat` — exactly `visit_seq > 1`
- `days_since_prev` — the real gap to that visitor's previous visit, `NULL` on the first
- `dest_visit_seq` — that visitor's visits **to this destination**

`verify.sql` recomputes all four from the loaded table with window functions and fails if any
row disagrees with its own history. The corpus is invented; it is not incoherent.

### Two numbers that are easy to confuse

| | Meaning |
|---|---|
| **repeat visit** (`dest_visit_seq > 1`) | This person had been to **this destination** before. 35,221 visits — 35.2%. |
| repeat traveller (`visit_seq > 1`) | This person had been **anywhere** before. 44,346 visits. Easy to produce; says nothing about the place. |

Every figure in the app uses the first. The headline "28.4% came back" is the share of
travellers who returned to a *specific place* they had already visited.

### Rollups

No page aggregates 100,000 rows. `database/rollups.sql` materialises
`corpus_headline` (one row, the KPI strip), `dest_retention`, `dest_month_traffic`,
`dest_reason_mix`, `dest_origin_mix`, `dest_cohort_retention`, `province_retention` and
`region_retention`. `/insights` renders in about 140 ms warm; the home page, which ships all
225 cards so filtering needs no round trip, in about 90 ms.

Two things in `rollups.sql` are deliberately two-pass rather than inline: the median gap in
`dest_retention` and in `corpus_headline`. Both need `LAG()` over a partition, and **MariaDB
will not correlate a derived table with the outer query**, so each is filled by a separate
`UPDATE ... JOIN`.

---

## The map

Pins are not hand-placed. Only latitude and longitude are stored; pixels are derived by one
equirectangular projection:

```
x = (lon - 119.2) * 130
y = (10.5 - lat) * 130        viewBox 990 x 820
```

That window is set at its edges by Loreto on Dinagat (10.35 N) and Sitangkai in Tawi-Tawi
(119.39 E). The formula lives in three mirrored places — `database/seeder/projection.py`,
`app/Views/partials/map.php` and `public/assets/aventour.js` — and `verify.sql`'s
`coordinates_outside_the_map` check fails if a destination is entered outside it. Pins land in
the right province because the coordinates are right, not because somebody nudged them.

## Charts

`app/Core/Chart.php` renders every figure server-side as HTML or inline SVG. No chart library,
no client-side transform step that could quietly disagree with the SQL, and the dashboard
renders with JavaScript off. `public/assets/aventour.js` adds one delegated tooltip over any
element carrying `data-tip`; under every figure a `<details>` gives the same numbers as a
table, so the hover layer is a convenience and never the only path to a value.

The palette is the atlas palette, validated rather than assumed. Forest `#143D30` **cannot**
carry a data mark — against a white chart surface it fails both the lightness band (L 0.33,
band 0.43–0.78) and the chroma floor (0.052, floor 0.10), so it reads as near-black rather
than as a series. The series green is the ramp step that passes, `#2E9B7A`, which is the same
hue stepped up until it is legible. Measured as a pair with terracotta:

```
#2E9B7A / #C87D32   lightness PASS · chroma PASS
                    CVD separation ΔE 8.7 (protan) · normal vision ΔE 19.4
                    contrast vs white PASS
```

Two series is the entire categorical need: every figure is either one series (magnitude → the
sequential forest ramp, light to dark, monotone in contrast from 1.16 to 12.07) or the
first-visit/repeat-visit comparison (identity → the validated pair). No third hue is invented.
Forest proper stays what it is everywhere else in the app: text and chrome.

## Offline Field Packets

Saving a packet writes the slug to `localStorage` and puts three entries in Cache Storage: the
destination's JSON, its full page, and its drawer fragment. The service worker serves those
cache-first, **matched exactly including the query string** — with `ignoreSearch` the
`?fragment=1` request would be answered with the whole document and the slide-over would
render a page inside itself. Everything else is network-first with a cache fallback, because
the atlas is a live database and a stale home page is worse than no page.

Tested the way the plan asked: save two packets, go offline, reload, open a saved destination.
It serves 200 from cache with all five tabs intact.

---

## Deploying

The project runs on XAMPP as written. For a public URL there are two shapes of host:

**A plain PHP host** (shared hosting, or a VPS running Apache or nginx) takes the project
unchanged. Point the vhost at `public/`, keep the default `native` session driver, and the two
`.htaccess` files do exactly what they were written for.

**A serverless container host** (Vercel, Cloud Run) needs four files and one code change, all
of which are in place: `Dockerfile.vercel`, `deploy/Caddyfile`, `vercel.json` and
`deploy/config.production.php`, plus the `cookie` session driver in `app/Core/Session.php` —
because container instances share no filesystem, so a file-backed CSRF token cannot survive a
redirect. Vercel hosts no database, so MySQL has to live elsewhere.

`deploy/README.md` has the full procedure: loading the corpus into a hosted MySQL, the seven
environment variables, and what to expect from cold starts and log retention.

## What a reviewer should check

```bash
# determinism — same seed, byte-identical CSVs
python database/seeder/generate_visits.py --visits 100000 --seed 20261206
md5sum database/seeder/out/*.csv

# integrity — 21 checks, all zero
C:/xampp/mysql/bin/mysql.exe -u root -t < database/queries/verify.sql

# the error log should be empty after a walkthrough
cat storage/logs/php-error.log
```

Current shape of the corpus:

```
visits 100,000 · visitors 55,654 · repeat visits 35,221 (35.2%) · returned to a place 15,814 (28.4%)
per-destination return rate: min 2.3% · median 25.5% · max 54.5%
Magnet 22 (44.4% return, 4.26 rating)   Strong Return 71 (32.2%, 3.87)
Steady 96 (21.9%, 3.55)                 One-and-Done 36 (10.0%, 3.13)
```

The leaderboard reads the way it should: Paseo del Mar, the CDO Divisoria night market, Queen
Tuna Park, Marbel public market, Cloud 9. Markets, baywalks and surf breaks earn second trips;
remote summits and single historical sites mostly do not. That is the finding the generator
was built to produce, and seeing it come back out of 100,000 rows of SQL is the check that it
worked.
