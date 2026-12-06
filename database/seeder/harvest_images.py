"""
Find openly-licensed photographs for the atlas on Wikimedia Commons.

    python database/seeder/harvest_images.py --stage search
    python database/seeder/harvest_images.py --stage sheets
    python database/seeder/harvest_images.py --stage fetch

The atlas shipped with no photography at all: we hold rights to none of these
places and a duotone panel is more honest than somebody else's beach. This
script is the narrow exception -- images that are genuinely free to reuse, with
their author and licence carried all the way to the page that shows them.

Three stages, deliberately separate, because the middle one needs a human (or a
model) to actually look at the pictures:

  search  queries Commons and writes out/image_candidates.json. Nothing is
          downloaded and nothing is published.
  sheets  renders out/sheets/*.jpg -- contact sheets of the candidates, each
          thumbnail numbered, for review.
  fetch   downloads only the files listed in image_picks.json, resizes them
          into public/assets/destinations/, and writes database/images.sql.

WHY GEOSEARCH MATTERS
---------------------
Searching Commons for "Paseo del Mar" returns promenades in Spain. Searching by
coordinate does not: a file geotagged 800 m from Tinuy-an Falls is almost
certainly Tinuy-an Falls. Every destination in the registry has real
coordinates, so geosearch is the primary strategy here and text search is the
fallback, never the other way round. Candidates record which strategy found
them and how far away they were, so the review stage can weigh them.

NOTHING IS TRUSTED AUTOMATICALLY
--------------------------------
A candidate is a suggestion. No image reaches the site without a human looking
at it and putting its page id in image_picks.json. A wrong photograph on a real
place is exactly the failure the no-photography rule was avoiding, and finding
it automatically rather than inventing it does not make it true.
"""

from __future__ import annotations

import argparse
import io
import json
import math
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(HERE, "out")
SHEETS = os.path.join(OUT, "sheets")
PUBLIC = os.path.join(ROOT, "public", "assets", "destinations")

API = "https://commons.wikimedia.org/w/api.php"

# A generic client name and a contact-free note: Commons asks automated clients
# to identify themselves, and this project's user does not go in a header.
UA = "AvenTour-atlas/1.0 (open-licence image harvest; educational atlas)"

# Licences we will actually ship. Everything else -- "fair use", unclear, or a
# non-commercial clause -- is dropped at search time rather than argued about
# later.
OK_LICENCE = re.compile(
    r"^(cc[ -]?by([ -]sa)?([ -]\d(\.\d)?)?|cc0|public domain|pd[ -]|"
    r"attribution|no restrictions)", re.I
)

THUMB_WIDTHS = (1280, 1024, 800, 640)   # the widths Commons will render.
FETCH_PAUSE = 1.5   # Commons rate-limits bulk downloads; be a good citizen.
GEO_RADIUS_M = 2500      # a photo this close is plausibly of the place
GEO_LIMIT = 8
TEXT_LIMIT = 6
PAUSE = 0.35             # be a polite client


# --------------------------------------------------------------------------
# the registry

def load_destinations(limit: int | None = None) -> list[dict]:
    """Read the published atlas straight out of MySQL."""
    import subprocess

    mysql = os.environ.get("MYSQL_BIN", "C:/xampp/mysql/bin/mysql.exe")
    sql = (
        "SELECT d.destination_id, d.slug, d.name, d.tier, d.category, "
        "d.latitude, d.longitude, m.name, p.name "
        "FROM destinations d "
        "JOIN municipalities m ON m.muncity_id = d.muncity_id "
        "JOIN provinces p ON p.province_id = d.province_id "
        "WHERE d.is_published = 1 ORDER BY d.tier, d.destination_id"
    )
    res = subprocess.run(
        [mysql, "-u", "root", "aventour", "-N", "-B", "-e", sql],
        capture_output=True, text=True, encoding="utf-8",
    )
    if res.returncode != 0:
        sys.exit("mysql failed: " + res.stderr.strip())

    rows = []
    for line in res.stdout.splitlines():
        if not line.strip():
            continue
        did, slug, name, tier, cat, lat, lon, muncity, province = line.split("\t")
        rows.append({
            "id": int(did), "slug": slug, "name": name, "tier": tier,
            "category": cat, "lat": float(lat), "lon": float(lon),
            "muncity": muncity, "province": province,
        })
    return rows[:limit] if limit else rows


# --------------------------------------------------------------------------
# Commons

def api(params: dict) -> dict:
    params = dict(params, action="query", format="json", formatversion="2")
    req = urllib.request.Request(
        API + "?" + urllib.parse.urlencode(params), headers={"User-Agent": UA}
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception:
            if attempt == 2:
                return {}
            time.sleep(1.5 * (attempt + 1))
    return {}


def haversine_m(a_lat, a_lon, b_lat, b_lon) -> float:
    r = 6371000.0
    p1, p2 = math.radians(a_lat), math.radians(b_lat)
    dp = math.radians(b_lat - a_lat)
    dl = math.radians(b_lon - a_lon)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


def meta_value(meta: dict, key: str) -> str:
    v = (meta.get(key) or {}).get("value", "")
    v = re.sub(r"<[^>]+>", "", str(v))          # Commons returns HTML here
    return re.sub(r"\s+", " ", v).strip()


def to_candidate(page: dict, dest: dict, strategy: str) -> dict | None:
    ii = (page.get("imageinfo") or [{}])[0]
    if not ii.get("url"):
        return None
    meta = ii.get("extmetadata") or {}
    licence = meta_value(meta, "LicenseShortName")
    if not OK_LICENCE.match(licence):
        return None

    coords = (page.get("coordinates") or [{}])[0]
    distance = None
    if coords.get("lat") is not None:
        distance = round(haversine_m(dest["lat"], dest["lon"], coords["lat"], coords["lon"]))

    return {
        "pageid": page.get("pageid"),
        "title": page.get("title", ""),
        "strategy": strategy,
        "distance_m": distance,
        "thumb": ii.get("thumburl") or ii.get("url"),
        "file_url": ii.get("url"),
        "descriptionurl": ii.get("descriptionurl", ""),
        "width": ii.get("width"), "height": ii.get("height"),
        "mime": ii.get("mime", ""),
        "licence": licence,
        "licence_url": meta_value(meta, "LicenseUrl"),
        "author": meta_value(meta, "Artist")[:200],
        "credit": meta_value(meta, "Credit")[:200],
        "caption": (meta_value(meta, "ImageDescription") or "")[:300],
        "date": meta_value(meta, "DateTimeOriginal")[:40],
    }


IIPROPS = {
    "prop": "imageinfo|coordinates",
    "iiprop": "url|size|mime|extmetadata",
    "iiurlwidth": "320",
    "iiextmetadatafilter": ("LicenseShortName|LicenseUrl|Artist|Credit|"
                            "ImageDescription|DateTimeOriginal"),
}


def by_geo(dest: dict) -> list[dict]:
    d = api(dict(IIPROPS, generator="geosearch",
                 ggscoord=f"{dest['lat']}|{dest['lon']}",
                 ggsradius=str(GEO_RADIUS_M),
                 ggslimit=str(GEO_LIMIT),
                 ggsnamespace="6"))
    out = []
    for pg in (d.get("query") or {}).get("pages", []):
        c = to_candidate(pg, dest, "geo")
        if c:
            out.append(c)
    out.sort(key=lambda c: (c["distance_m"] is None, c["distance_m"] or 0))
    return out


def by_text(dest: dict) -> list[dict]:
    """Name plus its municipality, which is what keeps Spain out of the results."""
    base = re.split(r"\s+(?:and|&)\s+", dest["name"])[0]
    base = re.sub(r"^(The|Mount|Mt\.?)\s+", "", base).strip()
    # Quoted first, because the phrase is what keeps Spain out. But a quoted
    # phrase is brittle -- Commons has six files of the Hinatuan Enchanted
    # River and none of them match the quoted name beside its municipality --
    # so an unquoted pass runs when the strict ones come back empty.
    strict = [
        f'filetype:bitmap "{base}" {dest["muncity"]}',
        f'filetype:bitmap "{base}" {dest["province"]}',
    ]
    loose = [
        f'filetype:bitmap {base} {dest["province"]}',
        f'filetype:bitmap {base}',
    ]
    seen, out = set(), []
    for q in strict + loose:
        if out and q in loose:
            break
        d = api(dict(IIPROPS, generator="search", gsrsearch=q,
                     gsrnamespace="6", gsrlimit=str(TEXT_LIMIT)))
        for pg in (d.get("query") or {}).get("pages", []):
            if pg.get("pageid") in seen:
                continue
            seen.add(pg.get("pageid"))
            c = to_candidate(pg, dest, "text")
            if c:
                out.append(c)
        time.sleep(PAUSE)
    return out


# --------------------------------------------------------------------------
# stages

def stage_search(args) -> None:
    os.makedirs(OUT, exist_ok=True)
    dests = load_destinations(args.limit)
    print(f"searching Commons for {len(dests)} destinations "
          f"(geo radius {GEO_RADIUS_M} m)\n")

    results, with_any = [], 0
    for i, dest in enumerate(dests, 1):
        geo = by_geo(dest)
        time.sleep(PAUSE)
        text = by_text(dest)

        merged, seen = [], set()
        for c in geo + text:                      # geo first: it ranks higher
            if c["pageid"] in seen:
                continue
            seen.add(c["pageid"])
            merged.append(c)

        if merged:
            with_any += 1
        results.append({**dest, "candidates": merged[:10]})
        if i % 25 == 0:
            with io.open(os.path.join(OUT, "image_candidates.partial.json"),
                         "w", encoding="utf-8") as fh:
                json.dump(results, fh, indent=1, ensure_ascii=False)
        flag = "ok " if merged else "-- "
        print(f"{flag}{i:3}/{len(dests)}  {dest['tier'][:6]:6}  "
              f"{len(geo):2} geo + {len(text):2} text  {dest['name'][:52]}", flush=True)

    path = os.path.join(OUT, "image_candidates.json")
    with io.open(path, "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=1, ensure_ascii=False)

    icons = [r for r in results if r["tier"] == "Famous Icon"]
    gems = [r for r in results if r["tier"] == "Hidden Gem"]
    print(f"\n{with_any} of {len(dests)} destinations have at least one candidate")
    for label, group in (("Famous Icon", icons), ("Hidden Gem", gems)):
        hit = sum(1 for r in group if r["candidates"])
        if group:
            print(f"  {label:12} {hit:3} of {len(group):3}  ({100*hit/len(group):.0f}%)")
    print(f"\nwrote {path}")


def stage_sheets(args) -> None:
    """Contact sheets: every candidate, numbered, grouped by destination."""
    from PIL import Image, ImageDraw, ImageFont

    os.makedirs(SHEETS, exist_ok=True)
    cand_path = args.candidates or os.path.join(OUT, "image_candidates.json")
    with io.open(cand_path, encoding="utf-8") as fh:
        data = json.load(fh)
    data = [d for d in data if d["candidates"]]

    try:
        font = ImageFont.truetype("arial.ttf", 13)
        small = ImageFont.truetype("arial.ttf", 11)
    except Exception:
        font = small = ImageFont.load_default()

    CELL, PAD, HEAD = 190, 10, 34
    per_row = 5
    rows_per_sheet = 6
    per_sheet = per_row * rows_per_sheet

    cells = []           # (dest, candidate, index-within-destination)
    for d in data:
        for j, c in enumerate(d["candidates"][:args.per_dest]):
            cells.append((d, c, j))

    print(f"{len(cells)} thumbnails across {len(data)} destinations")
    sheet_no = 0
    for start in range(0, len(cells), per_sheet):
        chunk = cells[start:start + per_sheet]
        rows = math.ceil(len(chunk) / per_row)
        W = per_row * (CELL + PAD) + PAD
        H = rows * (CELL + HEAD + PAD) + PAD
        sheet = Image.new("RGB", (W, H), "#1C1917")
        draw = ImageDraw.Draw(sheet)

        for k, (d, c, j) in enumerate(chunk):
            cx = PAD + (k % per_row) * (CELL + PAD)
            cy = PAD + (k // per_row) * (CELL + HEAD + PAD)
            try:
                req = urllib.request.Request(c["thumb"], headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=30) as r:
                    im = Image.open(io.BytesIO(r.read())).convert("RGB")
                im.thumbnail((CELL, CELL))
                sheet.paste(im, (cx + (CELL - im.width) // 2,
                                 cy + (CELL - im.height) // 2))
            except Exception:
                draw.rectangle([cx, cy, cx + CELL, cy + CELL], fill="#44403C")
                draw.text((cx + 8, cy + 8), "fetch failed", fill="#D6D3D1", font=small)

            tag = f"{d['slug']}#{j}"
            dist = "" if c["distance_m"] is None else f"  {c['distance_m']}m"
            draw.text((cx, cy + CELL + 3), d["name"][:30], fill="#FAF9F6", font=font)
            draw.text((cx, cy + CELL + 19),
                      f"{tag[:30]}  [{c['strategy']}{dist}]", fill="#A8A29E", font=small)
            time.sleep(0.05)

        path = os.path.join(SHEETS, f"sheet-{sheet_no:02}.jpg")
        sheet.save(path, quality=84, optimize=True)
        print("wrote", path)
        sheet_no += 1


def thumb_url(candidate: dict, width: int) -> str:
    """A Commons thumbnail URL at the width we actually need.

    The API hands back a small `thumb` URL of the form
    .../thumb/a/ab/Name.jpg/320px-Name.jpg. Only the pixel width needs
    changing. If the shape is not what we expect, fall back to the original
    rather than guessing.
    """
    t = candidate.get("thumb") or ""
    m = re.search(r"/(\d+)px-", t)
    if "/thumb/" in t and m:
        return t.replace(f"/{m.group(1)}px-", f"/{width}px-", 1)
    return candidate["file_url"]


def stage_fetch(args) -> None:
    """Download the picks, resize, and emit database/images.sql."""
    from PIL import Image

    picks_path = args.picks or os.path.join(HERE, "image_picks.json")
    cand_path = args.candidates or os.path.join(OUT, "image_candidates.json")
    with io.open(picks_path, encoding="utf-8") as fh:
        picks = json.load(fh)
    with io.open(cand_path, encoding="utf-8") as fh:
        by_slug = {d["slug"]: d for d in json.load(fh)}

    os.makedirs(PUBLIC, exist_ok=True)
    rows = []
    for slug, index in picks.items():
        # Keys beginning with an underscore are notes to the next reader, not
        # destinations; null means "looked at it, rejected it", which is a
        # decision worth keeping in the file rather than a blank line.
        if slug.startswith("_") or index is None:
            continue
        if slug not in by_slug:
            print("!! not in candidates:", slug)
            continue
        dest = by_slug[slug]
        if index >= len(dest["candidates"]):
            print("!! out of range:", slug, index)
            continue
        c = dest["candidates"][index]

        # Ask Wikimedia's thumbnailer rather than pulling the original.
        # Commons answers 429 to anyone fetching many full-size files, and the
        # error text asks -- reasonably -- that clients take thumbnails
        # instead: an 8 MB original is pure waste when the card wants
        # 1280x720. It serves only a fixed list of widths, though, and
        # anything else is a 400, so try the standard sizes from the one we
        # want downwards. A source narrower than 1280 is let through and
        # upscaled slightly rather than dropped.
        im = None
        for width in THUMB_WIDTHS:
            url = thumb_url(c, width)
            for attempt in range(3):
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": UA})
                    with urllib.request.urlopen(req, timeout=60) as r:
                        im = Image.open(io.BytesIO(r.read())).convert("RGB")
                    break
                except urllib.error.HTTPError as exc:
                    if exc.code == 429 and attempt < 2:
                        wait = 20 * (attempt + 1)
                        print(f"   429 on {slug}, waiting {wait}s")
                        time.sleep(wait)
                        continue
                    last = exc
                    break
                except Exception as exc:
                    last = exc
                    break
            if im is not None:
                break
        if im is None:
            print("!! download failed:", slug, last)
            continue
        time.sleep(FETCH_PAUSE)

        # One wide card image. Cropped to 16:9 from the centre, which is what
        # the card and the drawer hero both want.
        target_w, target_h = 1280, 720
        ratio = max(target_w / im.width, target_h / im.height)
        im = im.resize((round(im.width * ratio), round(im.height * ratio)), Image.LANCZOS)
        left = (im.width - target_w) // 2
        top = (im.height - target_h) // 2
        im = im.crop((left, top, left + target_w, top + target_h))

        name = f"{slug}.jpg"
        im.save(os.path.join(PUBLIC, name), "JPEG", quality=82, optimize=True,
                progressive=True)
        size = os.path.getsize(os.path.join(PUBLIC, name))
        print(f"{slug:44} {size//1024:4} KB  {c['licence']}")

        rows.append({
            "slug": slug, "file": name,
            "title": c["title"].replace("File:", ""),
            "author": c["author"] or c["credit"] or "Unknown",
            "licence": c["licence"],
            "licence_url": c["licence_url"],
            "source_url": c["descriptionurl"],
            "distance_m": c["distance_m"],
        })

    write_images_sql(rows)
    print(f"\n{len(rows)} images in public/assets/destinations/")


def sql_str(v) -> str:
    if v is None or v == "":
        return "NULL"
    return "'" + str(v).replace("\\", "\\\\").replace("'", "''") + "'"


def write_images_sql(rows: list[dict]) -> None:
    path = os.path.join(ROOT, "database", "images.sql")
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(
            "-- ============================================================\n"
            "--  Destination photography: openly-licensed files from Wikimedia\n"
            "--  Commons, each one looked at by a person before it got here.\n"
            "--\n"
            "--      C:/xampp/mysql/bin/mysql.exe -u root < database/images.sql\n"
            "--\n"
            "--  GENERATED by database/seeder/harvest_images.py --stage fetch.\n"
            "--  Do not hand-edit; change image_picks.json and re-run.\n"
            "--\n"
            "--  Every row carries its author, licence and source URL because\n"
            "--  CC BY and CC BY-SA oblige attribution, and because a reader\n"
            "--  deserves to know whose photograph they are looking at. The\n"
            "--  credits page renders this table directly.\n"
            "-- ============================================================\n"
            "SET NAMES utf8mb4;\nUSE aventour;\n\n"
            "TRUNCATE TABLE destination_images;\n\n"
            "INSERT INTO destination_images\n"
            "    (destination_id, file_name, source_title, author, licence,\n"
            "     licence_url, source_url, geo_distance_m)\nVALUES\n"
        )
        lines = []
        for r in rows:
            lines.append(
                "    ((SELECT destination_id FROM destinations WHERE slug = "
                + sql_str(r["slug"]) + "), "
                + sql_str(r["file"]) + ", " + sql_str(r["title"]) + ", "
                + sql_str(r["author"]) + ", " + sql_str(r["licence"]) + ", "
                + sql_str(r["licence_url"]) + ", " + sql_str(r["source_url"]) + ", "
                + (str(r["distance_m"]) if r["distance_m"] is not None else "NULL") + ")"
            )
        fh.write(",\n".join(lines) + ";\n\n")
        fh.write("SELECT COUNT(*) AS images_loaded FROM destination_images;\n")
    print("wrote", path)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--stage", required=True, choices=["search", "sheets", "fetch"])
    ap.add_argument("--limit", type=int, default=None, help="first N destinations")
    ap.add_argument("--candidates", default=None,
                    help="candidates JSON to read (default out/image_candidates.json)")
    ap.add_argument("--picks", default=None,
                    help="picks JSON to read (default database/seeder/image_picks.json)")
    ap.add_argument("--append", action="store_true",
                    help="keep rows already in database/images.sql")
    ap.add_argument("--per-dest", type=int, default=4,
                    help="thumbnails per destination on the contact sheets")
    main_args = ap.parse_args()
    {"search": stage_search, "sheets": stage_sheets, "fetch": stage_fetch}[main_args.stage](main_args)


if __name__ == "__main__":
    main()
