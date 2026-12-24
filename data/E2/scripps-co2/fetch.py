#!/usr/bin/env python3
"""Carbon dioxide in the air: the months at Mauna Loa and at the South Pole, and the years from ice and air together.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the three files into DIR, compare them with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Source: the Scripps CO2 Program, https://scrippsco2.ucsd.edu, licence CC BY 4.0. The rows grow each month, so a later
download differs. Date of the first download: 2026-12-24.
"""

import csv
import io
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://keelinglabsites.ucsd.edu/websitedataco2/"
MONTHLY = {"mauna-loa.csv": "monthly_in_situ_co2_mlo.csv", "south-pole.csv": "monthly_flask_co2_spo.csv"}
ICE = "merged_ice_core_yearly.csv"
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def numbers(path):
    """The lines of a file of the source that are data, each a list of texts."""
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = [[x.strip() for x in line.split(",")] for line in f if line.strip() and not line.startswith('"')]
    return [r for r in lines if r[0].replace(".", "").isdigit()]


def monthly(path):
    """Year, month, the value, and the value with the gaps filled by the curve of the source. A gap is an empty cell."""
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["year", "month", "co2_ppm", "filled_ppm", "station"])
    blank = lambda s: "" if s in ("-99.99", "NaN") else s
    for r in numbers(path):
        row = [r[0], str(int(r[1])), blank(r[4]), blank(r[8]), r[10] if len(r) > 10 else "SPO"]
        if row[2] or row[3]:
            w.writerow(row)
    return out.getvalue()


def ice(path):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["year", "co2_ppm"])
    w.writerows([r[0], f"{float(r[1]):.2f}"] for r in sorted(numbers(path), key=lambda r: float(r[0])))
    return out.getvalue()


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def year_means(name):
    """{year: the mean of its twelve months, with the gaps filled}"""
    years = {}
    for r in read(name):
        years.setdefault(int(r["year"]), []).append(float(r["filled_ppm"]))
    return {y: sum(v) / 12 for y, v in years.items() if len(v) == 12}


def check():
    means = year_means("mauna-loa.csv")
    if any(y not in means for y in range(1959, 2026)):
        fault("a year between 1959 and 2025 is missing at Mauna Loa")
    fell = [y for y in range(1960, 2026) if means[y] <= means[y - 1]]
    if fell:
        fault("the mean of a year is not above the year before: " + ", ".join(map(str, fell)))
    pole = year_means("south-pole.csv")
    if not all(0 < means[y] - pole[y] < 6 for y in range(1990, 2026)):
        fault("the South Pole is not a little below Mauna Loa")
    rows = [(float(r["year"]), float(r["co2_ppm"])) for r in read("ice-and-air.csv")]
    if [y for y, _ in rows] != sorted(y for y, _ in rows):
        fault("the years of the ice are not in order")
    old = [v for y, v in rows if y < 1750]
    print(f"Mauna Loa: {means[1959]:.1f} ppm in 1959, {means[2025]:.1f} ppm in 2025, no year without a rise; ice before 1750: {min(old):.1f} to {max(old):.1f} ppm")
    if min(old) < 270 or max(old) > 285:
        fault("the ice before 1750 is outside 270 to 285 ppm")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    for name in [*MONTHLY.values(), ICE]:
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(BASE + name, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
    new = {name: monthly(os.path.join(out, source)) for name, source in MONTHLY.items()}
    new["ice-and-air.csv"] = ice(os.path.join(out, ICE))
    for name, text in new.items():
        here = os.path.join(HERE, "extract", name)
        if write:
            os.makedirs(os.path.dirname(here), exist_ok=True)
            with open(here, "w", encoding="utf-8", newline="") as f:
                f.write(text)
        with open(here, encoding="utf-8", newline="") as f:
            old = f.read().splitlines()
        changed = [line for line in old if line not in set(text.splitlines())]
        print(f"{name}: {len(changed)} of {len(old)} lines are not in the source as it is now")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or len(args) > 2 or (len(args) == 2 and args[0] != "--write"):
        sys.exit(__doc__)
    if args[0] != "--check":
        fetch(args[-1], args[0] == "--write")
    check()
    sys.exit(1 if faults else 0)
