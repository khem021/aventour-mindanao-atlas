"""Emit database/registry.sql from the Python registry.

The registry is Python and not SQL because two consumers need it: this script,
which writes the atlas tables, and generate_visits.py, which needs every
destination's traffic weight, seasonality and return propensity to produce the
visit corpus. Keeping one source avoids the two drifting apart.

    python build_registry.py

Writes ../registry.sql. Nothing is inserted directly; load it with
    mysql -u root < database/registry.sql
"""
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import geo                     # noqa: E402
from projection import px      # noqa: E402
import model                   # noqa: E402
from model import ALL, muncities  # noqa: E402

# Importing a region module registers its destinations as a side effect.
REGION_MODULES = [
    "dest_caraga",
    "dest_davao",
    "dest_northern_mindanao",
    "dest_soccsksargen",
    "dest_zamboanga",
    "dest_barmm",
]

OUT = os.path.join(os.path.dirname(HERE), "registry.sql")

REGION_BY_SLUG = {r["slug"]: r["region_id"] for r in geo.REGIONS}


def q(value) -> str:
    """Quote a value for MySQL."""
    if value is None:
        return "NULL"
    if isinstance(value, bool):
        return "1" if value else "0"
    if isinstance(value, (int, float)):
        return str(value)
    s = str(value)
    s = s.replace("\\", "\\\\").replace("'", "''")
    return "'" + s + "'"


def rows(table: str, columns: list[str], values: list[tuple], out) -> None:
    """Write one multi-row INSERT, chunked so no statement gets unwieldy."""
    if not values:
        return
    out.write(f"\n-- {table}: {len(values)} rows\n")
    chunk = 200
    for start in range(0, len(values), chunk):
        part = values[start:start + chunk]
        out.write(f"INSERT INTO {table} ({', '.join(columns)}) VALUES\n")
        out.write(",\n".join("  (" + ", ".join(q(v) for v in row) + ")" for row in part))
        out.write(";\n")


def main() -> int:
    for mod in REGION_MODULES:
        try:
            __import__(mod)
        except ModuleNotFoundError:
            print(f"  (skipping {mod}.py -- not written yet)")

    if not ALL:
        print("no destinations registered", file=sys.stderr)
        return 1

    # ---- province ids are assigned in declaration order, same as AUTO_INCREMENT
    province_id = {}
    for i, p in enumerate(geo.PROVINCES, start=1):
        province_id[p[0]] = i

    muncity_id = {}
    muncity_rows = []
    for i, (slug, (prov_slug, name, unit)) in enumerate(sorted(muncities().items()), start=1):
        if prov_slug not in province_id:
            print(f"municipality {slug}: unknown province {prov_slug}", file=sys.stderr)
            return 1
        muncity_id[slug] = i
        muncity_rows.append((i, province_id[prov_slug], slug, name, unit))

    dest_id = {d["slug"]: i for i, d in enumerate(ALL, start=1)}

    out = io.StringIO()
    out.write(
        "-- ============================================================\n"
        "--  AvenTour curated atlas registry -- GENERATED FILE\n"
        "--\n"
        "--  Do not edit by hand. Edit database/seeder/geo.py and the\n"
        "--  dest_*.py region files, then run:\n"
        "--      python database/seeder/build_registry.py\n"
        "--\n"
        f"--  {len(geo.REGIONS)} regions, {len(geo.PROVINCES)} first-level units,\n"
        f"--  {len(muncity_rows)} cities and municipalities,\n"
        f"--  {len(ALL)} destinations.\n"
        "-- ============================================================\n"
        "SET NAMES utf8mb4;\n"
        "USE aventour;\n"
        "SET FOREIGN_KEY_CHECKS = 0;\n"
        "TRUNCATE TABLE guides;\n"
        "TRUNCATE TABLE local_phrases;\n"
        "TRUNCATE TABLE etiquette_rules;\n"
        "TRUNCATE TABLE transit_legs;\n"
        "TRUNCATE TABLE destination_logistics;\n"
        "TRUNCATE TABLE destination_story;\n"
        "TRUNCATE TABLE circuit_stops;\n"
        "TRUNCATE TABLE circuits;\n"
        "TRUNCATE TABLE destinations;\n"
        "TRUNCATE TABLE municipalities;\n"
        "TRUNCATE TABLE provinces;\n"
        "TRUNCATE TABLE regions;\n"
        "SET FOREIGN_KEY_CHECKS = 1;\n"
    )

    # ---------------------------------------------------------------- regions
    rows("regions",
         ["region_id", "slug", "psgc_code", "name", "roman_numeral", "short_name",
          "seat", "blurb", "svg_path", "label_x", "label_y", "map_fill", "sort_order"],
         [(r["region_id"], r["slug"], r["psgc_code"], r["name"], r["roman_numeral"],
           r["short_name"], r["seat"], r["blurb"], geo.region_svg(r),
           int(round(px(*r["label"])[0])), int(round(px(*r["label"])[1])),
           r["map_fill"], r["sort_order"]) for r in geo.REGIONS],
         out)

    # ------------------------------------------------------------- provinces
    rows("provinces",
         ["province_id", "region_id", "slug", "psgc_code", "name", "capital",
          "unit_type", "access_score", "gateway", "blurb"],
         [(province_id[p[0]], p[3], p[0], p[1], p[2], p[4], p[5], p[6], p[7], p[8])
          for p in geo.PROVINCES],
         out)

    # -------------------------------------------------------- municipalities
    rows("municipalities",
         ["muncity_id", "province_id", "slug", "name", "unit_type"],
         muncity_rows, out)

    # -------------------------------------------------------- destinations
    dest_rows, story_rows, log_rows = [], [], []
    leg_rows, rule_rows, phrase_rows, guide_rows = [], [], [], []

    for d in ALL:
        did = dest_id[d["slug"]]
        if d["region"] not in REGION_BY_SLUG:
            print(f"{d['slug']}: unknown region {d['region']}", file=sys.stderr)
            return 1
        dest_rows.append((
            did, d["slug"], d["name"], muncity_id[d["muncity"]],
            province_id[d["province"]], REGION_BY_SLUG[d["region"]],
            d["tier"], d["category"], d["summary"], d["fee_label"], d["fee_min"],
            d["signal_label"], d["signal_good"], d["difficulty"], d["duration"],
            d["lat"], d["lon"], d["image"], d["gradient"],
            d["traffic"], d["ret"], d["peak"],
            d["festival_month"], d["festival_name"], 1,
        ))
        story_rows.append((did, d["story"][0], d["story"][1], d["story"][2]))
        log_rows.append((did, d["logistics"][0], d["logistics"][1], d["logistics"][2]))
        for i, leg in enumerate(d["legs"], start=1):
            leg_rows.append((did, i, leg[0], leg[1], leg[2], leg[3], leg[4]))
        for i, rule in enumerate(d["rules"], start=1):
            rule_rows.append((did, i, rule))
        for i, ph in enumerate(d["phrases"], start=1):
            phrase_rows.append((did, i, ph[0], ph[1], ph[2], ph[3]))
        for i, g in enumerate(d["guides"], start=1):
            guide_rows.append((did, i, g[0], g[1], g[2], g[3]))

    rows("destinations",
         ["destination_id", "slug", "name", "muncity_id", "province_id", "region_id",
          "tier", "category", "summary", "fee_label", "fee_min", "signal_label",
          "signal_good", "difficulty", "duration_hint", "latitude", "longitude",
          "hero_image_url", "gradient", "traffic_weight", "return_propensity",
          "peak_months", "festival_month", "festival_name", "is_published"],
         dest_rows, out)
    rows("destination_story", ["destination_id", "origin", "heritage", "best_time"],
         story_rows, out)
    rows("destination_logistics", ["destination_id", "hub", "fees_detail", "cash_status"],
         log_rows, out)
    rows("transit_legs",
         ["destination_id", "seq", "mode", "duration", "fare_label", "fare_min", "fare_max"],
         leg_rows, out)
    rows("etiquette_rules", ["destination_id", "seq", "rule"], rule_rows, out)
    rows("local_phrases",
         ["destination_id", "seq", "language", "phrase", "meaning", "phonetic"],
         phrase_rows, out)
    rows("guides",
         ["destination_id", "seq", "name", "role", "contact", "is_lgu_verified"],
         guide_rows, out)

    # ------------------------------------------------------------- circuits
    try:
        import circuits as circ
    except ModuleNotFoundError:
        circ = None
    if circ:
        c_rows, s_rows = [], []
        for i, c in enumerate(circ.CIRCUITS, start=1):
            c_rows.append((i, c["slug"], c["name"], REGION_BY_SLUG[c["region"]],
                           c["days"], c["summary"], c["overview"]))
            for j, stop in enumerate(c["stops"], start=1):
                target = dest_id.get(stop[0]) if stop[0] else None
                if stop[0] and target is None:
                    print(f"circuit {c['slug']}: unknown destination {stop[0]}",
                          file=sys.stderr)
                    return 1
                s_rows.append((i, j, target, stop[1], stop[2]))
        rows("circuits",
             ["circuit_id", "slug", "name", "region_id", "days", "summary", "overview"],
             c_rows, out)
        rows("circuit_stops",
             ["circuit_id", "seq", "destination_id", "label", "note"], s_rows, out)

    with io.open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(out.getvalue())

    print(f"wrote {OUT}")
    print(f"  regions          {len(geo.REGIONS)}")
    print(f"  provinces/units  {len(geo.PROVINCES)}")
    print(f"  municipalities   {len(muncity_rows)}")
    print(f"  destinations     {len(ALL)}")
    print(f"  transit legs     {len(leg_rows)}")
    print(f"  etiquette rules  {len(rule_rows)}")
    print(f"  phrases          {len(phrase_rows)}")
    print(f"  guides           {len(guide_rows)}")

    # coverage report: which first-level units have nothing yet
    have = {d["province"] for d in ALL}
    missing = [p[0] for p in geo.PROVINCES if p[0] not in have]
    if missing:
        print(f"  NO DESTINATIONS YET in {len(missing)} units:")
        for slug in missing:
            print(f"    - {slug}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
