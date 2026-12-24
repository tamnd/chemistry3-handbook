#!/usr/bin/env python3
"""Two weather balloons of one moment, 1 July 2026 at 00 h UTC: pressure, height and temperature over Hilo in Hawaii and
over Utqiagvik in Alaska, from the Integrated Global Radiosonde Archive (IGRA) 2.2.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the two files into DIR, compare the two ascents with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Source: https://www.ncei.noaa.gov/products/weather-balloon/integrated-global-radiosonde-archive, work of the government of the
United States. Date of the first download: 2026-12-24. The archive adds new ascents to the same file each day, so the sum of
the whole file changes, and only the lines of this one moment are compared.
"""

import csv
import io
import itertools
import math
import os
import sys
import urllib.request
import zipfile

BASE = "https://www.ncei.noaa.gov/pub/data/igra/data/data-y2d/"
STATIONS = {"hilo": "USM00091285", "utqiagvik": "USM00070026"}
MOMENT = "2026 07 01 00"
HERE = os.path.dirname(os.path.abspath(__file__))
KINDS = {"10": "standard", "12": "tropopause", "20": "other", "21": "ground", "22": "tropopause"}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def ascent(text, station):
    """The levels of one ascent as lines of a table: kind, pressure in hPa, height in m, temperature in degrees Celsius."""
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["kind", "pressure_hPa", "height_m", "temperature_C"])
    inside = False
    for line in text.split("\n"):
        if line.startswith("#"):
            inside = line.startswith(f"#{station} {MOMENT}")
        elif inside and line:
            p, z, t = int(line[9:15]), int(line[16:21]), int(line[22:27])       # Pa, m, tenths of a degree
            if p > 0 and t > -8000 and (z > -8000 or line[1] in "12"):
                w.writerow([KINDS[line[:2]], f"{p / 100:.2f}", z if z > -8000 else "nan", f"{t / 10:.1f}"])
    return out.getvalue()


def read(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return [(r["kind"], float(r["pressure_hPa"]), float(r["height_m"]), float(r["temperature_C"])) for r in csv.DictReader(f)]


def check():
    """The height of each standard level again from the pressures and the temperatures, slice by slice: dz = (R T/(M g)) d ln p."""
    for name in STATIONS:
        rows = read(name)
        high = [r for r in rows if not math.isnan(r[2])]
        if any(a[1] < b[1] for a, b in itertools.pairwise(high)):
            fault(name + ": the pressure rises somewhere")
        z = high[0][2]
        worst = 0.0
        for a, b in itertools.pairwise(high):
            z += 29.27 * ((a[3] + b[3]) / 2 + 273.15) * math.log(a[1] / b[1])   # R/(M g) = 29.27 m/K for dry air
            worst = max(worst, abs(z / b[2] - 1) if b[2] > 1000 else 0)
        print(f"{name}: {len(rows)} levels, up to {high[-1][2]:.0f} m; heights computed again differ by at most {100 * worst:.1f} percent")
        if worst > 0.02:
            fault(name + ": heights and pressures do not fit together")
    cold = min(read("hilo"), key=lambda r: r[3])
    print(f"hilo: coldest at {cold[2]:.0f} m, {cold[1]} hPa, {cold[3]} C")
    if not 15000 < cold[2] < 18000:
        fault("the coldest place over Hilo is not near 16 km")


def fetch(out, write):
    for name, station in STATIONS.items():
        os.makedirs(out, exist_ok=True)
        path = os.path.join(out, station + "-data-beg2026.txt.zip")
        if not os.path.exists(path):
            request = urllib.request.Request(BASE + os.path.basename(path), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with zipfile.ZipFile(path) as z:
            text = ascent(z.read(station + "-data.txt").decode("ascii", "replace"), station)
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
