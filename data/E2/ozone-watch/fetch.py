#!/usr/bin/env python3
"""Ozone over the earth from NASA Ozone Watch: the ozone hole of each year from 1979 to 2025, the mean ozone of each belt of
the earth, and one year of ozone and of temperature over the poles.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the five files into DIR, compare them with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Source: https://ozonewatch.gsfc.nasa.gov, work of the government of the United States. Date of the first download:
2026-12-24. NASA computes old years again when the instruments are compared anew, so a later file can differ a little.
"""

import csv
import io
import os
import sys
import urllib.request

BASE = "https://ozonewatch.gsfc.nasa.gov/meteorology/"
PAGES = {
    "annual": BASE + "annual_data.txt",
    "belts": BASE + "figures/ozone/to3latbnds_annual_toms+omi+omps.txt",
    "ozone-south": BASE + "figures/ozone/to3mins_2024_toms+omi+omps.txt",
    "cold-south": BASE + "figures/merra2/temperature/tmins_50_2024_merra2.txt",
    "cold-north": BASE + "figures/merra2/temperature/tminn_50_2024_merra2.txt",
}
BELTS = ["global", "90S-60S", "60S-30S", "30S-10S", "10S-10N", "10N-30N", "30N-60N", "60N-90N"]
HERE = os.path.dirname(os.path.abspath(__file__))
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def numbers(text, first):
    """The rows of a page that begin with a date or a year: the first word, then numbers, with None for a missing one."""
    for line in text.split("\n"):
        w = line.split()
        if w and len(w[0]) == first and w[0][:4].isdigit():
            yield w[0], [None if float(v) < -900 else float(v) for v in w[1:]]


def table(head, rows):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(head)
    w.writerows([["" if v is None else v for v in r] for r in rows])
    return out.getvalue()


def extract(t):
    """The four tables of the extract from the texts of the five pages."""
    out = {"hole-by-year": table(["year", "area_million_km2", "minimum_DU"], [[y, *v] for y, v in numbers(t["annual"], 4)]),
           "belts-by-year": table(["year", *(b + "_DU" for b in BELTS)], [[y, *v] for y, v in numbers(t["belts"], 4) if v[0] is not None])}
    cold = dict(numbers(t["cold-south"], 10))
    out["south-2024"] = table(
        ["date", "ozone_minimum_DU", "ozone_mean_1979_2025_DU", "coldest_50hPa_K", "coldest_mean_1979_2025_K"],
        [[d, v[0], v[4], cold[d][0], cold[d][4]] for d, v in numbers(t["ozone-south"], 10)])
    out["north-2024-2025"] = table(["date", "coldest_50hPa_K", "coldest_mean_K"], [[d, v[0], v[4]] for d, v in numbers(t["cold-north"], 10)])
    return out


def read(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return [{k: v if k == "date" else float(v) if v else None for k, v in r.items()} for r in csv.DictReader(f)]


def check():
    hole = {int(r["year"]): r for r in read("hole-by-year")}
    if len(hole) != 46 or 1995 in hole or min(hole) != 1979 or max(hole) != 2025:
        fault("the years are not 1979 to 2025 without 1995")
    low = min(hole, key=lambda y: hole[y]["minimum_DU"])
    wide = max(hole, key=lambda y: hole[y]["area_million_km2"])
    print(f"lowest minimum {hole[low]['minimum_DU']} DU in {low}, largest area {hole[wide]['area_million_km2']} million km2 in {wide}")
    if (low, wide) != (1994, 2006):
        fault("the lowest or the largest year is another one")
    weight = [0.0670, 0.1830, 0.1632, 0.1736, 0.1632, 0.1830, 0.0670]       # share of each belt: half the difference of the sines
    worst = 0.0
    for r in read("belts-by-year"):
        mean = sum(w * r[b + "_DU"] for w, b in zip(weight, BELTS[1:], strict=True))
        worst = max(worst, abs(mean / r["global_DU"] - 1))
    print(f"the mean of the seven belts by area is within {100 * worst:.1f} percent of the global mean of NASA")
    if worst > 0.02:
        fault("the belts do not add up to the mean of the earth")
    south, north = read("south-2024"), read("north-2024-2025")
    for name, rows, n in (("south", south, 365), ("north", north, 365)):
        cold = sum(1 for r in rows if r["coldest_50hPa_K"] and r["coldest_50hPa_K"] < 195)
        print(f"{name}: {len(rows)} days, {cold} of them with a place below 195 K at 50 hPa")
        if len(rows) != n:
            fault(name + ": days are missing")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    texts = {}
    for name, url in PAGES.items():
        path = os.path.join(out, name + ".txt")
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, encoding="utf-8") as f:
            texts[name] = f.read()
    for name, text in extract(texts).items():
        kept = os.path.join(HERE, "extract", name + ".csv")
        if write:
            with open(kept, "w", encoding="utf-8") as f:
                f.write(text)
        with open(kept, encoding="utf-8") as f:
            if f.read() != text:
                fault(name + ": the extract does not come from this file")


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
