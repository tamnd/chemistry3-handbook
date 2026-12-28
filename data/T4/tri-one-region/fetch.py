"""Fetch the source of the data set tri-one-region, add it up again by parish and check the numbers of the chapter "Living Beside a Plant".

The source is the Toxics Release Inventory of the U.S. Environmental Protection Agency, the basic file of Louisiana for 2024. The file has one row
for each substance of each plant. The table here has one row for each parish, and it names no firm and no address.

usage:
  python3 -I fetch.py DIR      download the file to DIR, add it up again, compare it with the table, check the numbers
  python3 -I fetch.py --check  check the numbers only, without the network
  python3 -I fetch.py --show   print the numbers too

Date of the first download: 2026-12-28.
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "2024-la.csv"
URL = "https://data.epa.gov/efservice/downloads/tri/mv_tri_basic_download/2024_LA/csv"
TONNES = {"Pounds": 0.45359237e-3, "Grams": 1e-6}
FIELDS = ("parish", "plants", "substances", "air_t", "water_t", "on_site_t")

faults = []


def clean(name):
    """ST CHARLES PARISH becomes St. Charles."""
    name = name.removesuffix(" PARISH").title().replace(" The ", " the ")
    return "St. " + name[3:] if name.startswith("St ") else name


def table(path):
    """The rows of the table, added up from the file of the agency."""
    with open(path, encoding="utf-8") as f:
        rows = list(csv.reader(f))
    head = [h.partition(". ")[2] for h in rows[0]]
    at = {name: head.index(name) for name in ("TRIFD", "COUNTY", "CHEMICAL", "UNIT OF MEASURE", "5.1 - FUGITIVE AIR", "5.2 - STACK AIR", "5.3 - WATER", "ON-SITE RELEASE TOTAL")}
    parishes = {}
    for row in rows[1:]:
        p = parishes.setdefault(row[at["COUNTY"]].strip().upper(), {"plants": set(), "substances": set(), "air": 0.0, "water": 0.0, "all": 0.0})
        unit = TONNES[row[at["UNIT OF MEASURE"]].strip()]
        value = [unit * float(row[at[n]] or 0) for n in ("5.1 - FUGITIVE AIR", "5.2 - STACK AIR", "5.3 - WATER", "ON-SITE RELEASE TOTAL")]
        p["plants"].add(row[at["TRIFD"]])
        p["substances"].add(row[at["CHEMICAL"]])
        p["air"] += value[0] + value[1]
        p["water"] += value[2]
        p["all"] += value[3]
    return [(clean(name), len(p["plants"]), len(p["substances"]), round(p["air"], 1), round(p["water"], 1), round(p["all"], 1)) for name, p in sorted(parishes.items())]


def read():
    with open(os.path.join(HERE, "extract", "parishes-2024.csv"), encoding="utf-8") as f:
        return [(r["parish"], int(r["plants"]), int(r["substances"]), float(r["air_t"]), float(r["water_t"]), float(r["on_site_t"])) for r in csv.DictReader(f)]


def numbers():
    """Every number of the chapter that comes from the table, by name."""
    rows = read()
    out = {"parishes": len(rows), "plants": sum(r[1] for r in rows), "to air, t": sum(r[3] for r in rows), "to water, t": sum(r[4] for r in rows), "on site, t": sum(r[5] for r in rows)}
    for name, k in (("plants", 1), ("air", 3), ("on site", 5)):
        order = sorted(rows, key=lambda r, k=k: -r[k])
        for i in range(3):
            out[f"{name} {i + 1}, {order[i][0]}"] = order[i][k]
    big = sorted(rows, key=lambda r: -r[5])
    out["share of the first six, percent"] = 100 * sum(r[5] for r in big[:6]) / out["on site, t"]
    return out


PRINTED = {"parishes": "56", "plants": "396", "to air, t": "23969", "to water, t": "5058", "on site, t": "54161", "plants 1, Calcasieu": "31", "air 1, Ascension": "5640", "on site 1, St. Charles": "11836"}


def check(show=False):
    got = numbers()
    for name, value in got.items():
        if show:
            print(f"{name:34} {value:10.2f}")
    for name, words in PRINTED.items():
        digits = len(words.partition(".")[2])
        if name not in got or abs(got[name] - float(words)) > 0.5001 * 10 ** -digits:
            faults.append(name)
            print(f"fault: {name} is {got.get(name)}, the chapter prints {words}")
    print(f"{len(got)} numbers were computed, {len(PRINTED)} of them compared with the chapter")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3 data check"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        print(NAME, hashlib.sha256(f.read()).hexdigest(), "(plants may correct a report later, so this sum may change)")
    there, ours = {r[0]: r for r in table(path)}, {r[0]: r for r in read()}
    for name in sorted(set(there) | set(ours)):
        if there.get(name) != ours.get(name):
            faults.append(name)
            print(f"fault: {name}: the file has {there.get(name)}, the table {ours.get(name)}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1])
    check(show=sys.argv[1] == "--show")
    sys.exit(1 if faults else 0)
