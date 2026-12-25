#!/usr/bin/env python3
"""Two weather balloons over Salt Lake City, at five in the morning of 6 and of 10 December 2024: pressure, height and
temperature, from the Integrated Global Radiosonde Archive (IGRA) 2.2.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the file into DIR (93 MB), compare the two ascents with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Source: https://www.ncei.noaa.gov/products/weather-balloon/integrated-global-radiosonde-archive, work of the government of the
United States. Date of the first download: 2026-12-24. The archive adds new ascents to the same file each day, so the sum of
the whole file changes, and only the lines of the two ascents are compared.
"""

import csv
import io
import itertools
import math
import os
import sys
import urllib.request
import zipfile

BASE = "https://www.ncei.noaa.gov/pub/data/igra/data/data-por/"
STATION = "USM00072572"
MOMENTS = {"with-a-lid": "2024 12 06 12", "without-a-lid": "2024 12 10 12"}     # UTC; the clocks of the city are seven hours behind
HERE = os.path.dirname(os.path.abspath(__file__))
KINDS = {"10": "standard", "12": "tropopause", "20": "other", "21": "ground", "22": "tropopause"}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def ascent(text, moment):
    """The levels of one ascent as lines of a table: kind, pressure in hPa, height in m, temperature in degrees Celsius."""
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["kind", "pressure_hPa", "height_m", "temperature_C"])
    inside = False
    for line in text.split("\n"):
        if line.startswith("#"):
            inside = line.startswith(f"#{STATION} {moment}")
        elif inside and line:
            p, z, t = int(line[9:15]), int(line[16:21]), int(line[22:27])       # Pa, m, tenths of a degree
            if p > 0 and t > -8000 and (z > -8000 or line[1] in "12"):
                w.writerow([KINDS[line[:2]], f"{p / 100:.2f}", z if z > -8000 else "nan", f"{t / 10:.1f}"])
    return out.getvalue()


def read(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return [(r["kind"], float(r["pressure_hPa"]), float(r["height_m"]), float(r["temperature_C"])) for r in csv.DictReader(f)]


def check():
    """The warmest place of the lowest 1500 m: on the ground without a lid, and far above it with one."""
    for name in MOMENTS:
        rows = [r for r in read(name) if not math.isnan(r[2])]
        if any(a[1] < b[1] for a, b in itertools.pairwise(rows)):
            fault(name + ": the pressure rises somewhere")
        ground = rows[0][2]
        low = [r for r in rows if r[2] <= ground + 1500]
        warm = max(low, key=lambda r: r[3])
        print(f"{name}: {rows[0][3]} C at the ground, {ground:.0f} m above the sea; warmest {warm[2] - ground:.0f} m above the ground with {warm[3]} C")
        if (name == "with-a-lid") != (warm[2] > ground + 100 and warm[3] > rows[0][3] + 5):
            fault(name + ": the ascent is not what its name says")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, STATION + "-data.txt.zip")
    if not os.path.exists(path):
        request = urllib.request.Request(BASE + os.path.basename(path), headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            while part := r.read(1 << 20):
                f.write(part)
    with zipfile.ZipFile(path) as z:
        whole = z.read(STATION + "-data.txt").decode("ascii", "replace")
    for name, moment in MOMENTS.items():
        text = ascent(whole, moment)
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
