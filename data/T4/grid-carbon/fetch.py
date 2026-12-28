"""Fetch the source of the data set grid-carbon, compare the table, and check the numbers of the chapter "Industry as an Ecosystem".

Grams of carbon dioxide for a kilowatt hour of electricity, by country and year, a chart of Our World in Data.

usage:
  python3 -I fetch.py DIR          download the tables to DIR and compare them with extract/
  python3 -I fetch.py DIR --write  the same, and write extract/ again
  python3 -I fetch.py --check      check the numbers of the chapter only, without the network
  python3 -I fetch.py --show       print the numbers too

The source grows each year, so a new download can differ from the tables of 2026-12-28.
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {"carbon-intensity.csv": "https://ourworldindata.org/grapher/carbon-intensity-electricity.csv"}
PLACES = ("Brazil", "China", "Denmark", "France", "Germany", "Iceland", "India", "Norway", "Poland", "South Africa", "Sweden", "United States", "Vietnam", "World")

faults = []


def tables(out):
    """The table of extract/: thirteen countries and the world, from 2000 on."""
    with open(os.path.join(out, "carbon-intensity.csv"), encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["Entity"] in PLACES and int(r["Year"]) >= 2000]
    rows.sort(key=lambda r: (r["Entity"], int(r["Year"])))
    return {"grid.csv": [["place", "year", "g_co2e_per_kwh"]] + [[r["Entity"], r["Year"], r["Carbon intensity"]] for r in rows]}


# One tonne of ammonia: hydrogen from water with 50 kWh for a kilogram, or 28 GJ of methane (figs/T4/_t4_13.py)
HYDROGEN = 3 * 2.016 / (2 * 17.031)                     # tonnes
CURRENT = 50 * HYDROGEN                                 # MWh
GAS_ROUTE = 28 / 802.3 * 44.009                         # tonnes of carbon dioxide


def numbers():
    """Every number of the chapter that comes from the table, by name."""
    grid = {(r["place"], int(r["year"])): float(r["g_co2e_per_kwh"]) for r in csv.DictReader(io.StringIO(ours("grid.csv")))}
    out = {"even, g/kWh": 1000 * GAS_ROUTE / CURRENT, "current, MWh": CURRENT, "gas route, t": GAS_ROUTE}
    for p in PLACES:
        y = 2025 if (p, 2025) in grid else 2024
        out[f"{p} {y}"] = grid[p, y]
        out[f"ammonia {p}, t"] = CURRENT * grid[p, y] / 1000
    for y in (2000, 2010, 2022, 2023):
        out[f"Denmark {y}"] = grid["Denmark", y]
    out["World 2000"] = grid["World", 2000]
    return out


PRINTED = {"even, g/kWh": "173", "current, MWh": "8.88", "gas route, t": "1.54", "World 2025": "458", "Norway 2025": "28", "France 2025": "41", "Germany 2025": "330", "Vietnam 2025": "461",
           "India 2025": "670", "Denmark 2025": "114", "Denmark 2000": "628", "Denmark 2022": "204", "Denmark 2023": "152", "World 2000": "527", "ammonia World, t": "4.07", "ammonia Norway, t": "0.25",
           "ammonia France, t": "0.37", "ammonia Germany, t": "2.93", "ammonia Vietnam, t": "4.09", "ammonia India, t": "5.95", "ammonia Denmark, t": "1.02"}


def text(name, table):
    """One table as the text of a CSV file."""
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerows(table)
    return out.getvalue()


def ours(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return f.read()


def check(show=False):
    got = numbers()
    for name, value in got.items():
        if show:
            print(f"{name:44} {value:12.4f}")
    for name, words in PRINTED.items():
        digits = len(words.partition(".")[2])
        if name not in got or abs(got[name] - float(words)) > 0.5001 * 10 ** -digits:
            faults.append(name)
            print(f"fault: {name} is {got.get(name)}, the chapter prints {words}")
    print(f"{len(got)} numbers were computed, {len(PRINTED)} of them compared with the chapter")


def fetch(out, write=False):
    os.makedirs(out, exist_ok=True)
    for name, url in FILES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3 data check"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            print(name, hashlib.sha256(f.read()).hexdigest())
    for name, table in tables(out).items():
        new = text(name, table)
        if write:
            with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
                f.write(new)
        elif new != ours(name):
            faults.append(name)
            print("the source has changed:", name)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1], write=sys.argv[-1] == "--write")
    check(show=sys.argv[1] == "--show")
    sys.exit(1 if faults else 0)
