"""Fetch the source of the data set tonnes-over-time, compare each cell, and check the numbers of the chapter "Feedstocks and the Product Tree".

World production of six materials: U.S. Geological Survey, Data Series 140, from an open copy of its tables.

usage:
  python3 -I fetch.py DIR      download the table to DIR, compare it with extract/world.csv, check the numbers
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
FILES = {"mineral-statistics.csv": "https://raw.githubusercontent.com/datasets/us-mineral-statistics/main/data/mineral-statistics.csv"}
LIVING = {"mineral-statistics.csv"}                     # this file grows, so its sum may change and its rows are compared
NAMES = {"ammonia_t_N": "Nitrogen", "phosphate_rock_t": "Phosphate rock", "potash_t_K2O": "Potash", "salt_t": "Salt", "soda_ash_t": "Soda ash", "sulfur_t_S": "Sulfur"}

faults = []


def world():
    """{column: {year: million tonnes}}"""
    out = {k: {} for k in NAMES}
    with open(os.path.join(HERE, "extract", "world.csv"), encoding="utf-8") as f:
        for row in csv.DictReader(f):
            for k in NAMES:
                if row[k]:
                    out[k][int(row["year"])] = float(row[k]) / 1e6
    return out


def numbers():
    """Every number of the chapter that comes from the table, by name."""
    w = world()
    out = {f"{k} {y}": w[k][y] for k in ("ammonia_t_N", "phosphate_rock_t", "salt_t", "sulfur_t_S") for y in (1970, 2020)}
    for k in ("ammonia_t_N", "phosphate_rock_t", "salt_t", "sulfur_t_S"):
        out[f"growth of {k}"] = w[k][2020] / w[k][1970]
    out["ammonia as a gas in 2020"] = w["ammonia_t_N"][2020] * 17.031 / 14.007
    return out


PRINTED = {"ammonia_t_N 1970": "39", "ammonia_t_N 2020": "150", "phosphate_rock_t 1970": "95", "phosphate_rock_t 2020": "221", "salt_t 1970": "146", "salt_t 2020": "282",
           "sulfur_t_S 1970": "42", "sulfur_t_S 2020": "80", "growth of ammonia_t_N": "3.9", "growth of phosphate_rock_t": "2.3", "growth of salt_t": "1.9",
           "growth of sulfur_t_S": "1.9", "ammonia as a gas in 2020": "182"}


def check(show=False):
    got = numbers()
    for name, value in got.items():
        if show:
            print(f"{name:34} {value:10.3f}")
    for name, words in PRINTED.items():
        digits = len(words.partition(".")[2])
        if name not in got or abs(got[name] - float(words)) > 0.5001 * 10 ** -digits:
            faults.append(name)
            print(f"fault: {name} is {got.get(name)}, the chapter prints {words}")
    print(f"{len(got)} numbers were computed, {len(PRINTED)} of them compared with the chapter")


def compare(path):
    """The rows of the open copy against ours."""
    with open(path, encoding="utf-8") as f:
        there = {(r["commodity"], int(r["year"])): float(r["value"]) for r in csv.DictReader(f) if r["measure"] == "World production" and r["value"]}
    for k, table in world().items():
        for year, value in table.items():
            if abs(there.get((NAMES[k], year), 0) - value * 1e6) > 1:
                faults.append(year)
                print(f"fault: {k} {year}: the source has {there.get((NAMES[k], year))}, the table {value * 1e6}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in FILES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3 data check"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            got = hashlib.sha256(f.read()).hexdigest()
        if name not in LIVING and got != want[name]:
            faults.append(name)
            print("fault:", name, "has another sum than on the first day")
        print(name, got)
    compare(os.path.join(out, "mineral-statistics.csv"))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1])
    check(show=sys.argv[1] == "--show")
    sys.exit(1 if faults else 0)
