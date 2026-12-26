#!/usr/bin/env python3
"""The temperature of the ground in Potsdam at five depths: the hours of one summer day, and the means of twelve months.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the archive into FOLDER, and compare it with extract/ as well
"""

import csv
import io
import math
import os
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/soil_temperature/recent/stundenwerte_EB_03987_akt.zip"
DAY = "20260803"
MONTHS = ["202512"] + [f"2026{m:02d}" for m in range(1, 12)]
DEPTHS = [5, 10, 20, 50, 100]
COLUMNS = [f"V_TE{d:03d}" for d in DEPTHS]
HEADS = {"day": ["hour_utc"], "months": ["month", "hours"]}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        lines = list(csv.reader(line for line in f if not line.startswith("#")))
    if lines[0] != HEADS[name] + [f"T_{d}cm_C" for d in DEPTHS]:
        fault(f"{name}: the columns are not as asked")
    return lines[1:]


def swing(xs):
    return (max(xs) - min(xs)) / 2


def slope(xs, ys):
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)


def check():
    day, months = rows("day"), rows("months")
    if [int(r[0]) for r in day] != list(range(24)):
        fault("the day does not have the hours 0 to 23")
    if [r[0] for r in months] != [m[:4] + "-" + m[4:] for m in MONTHS]:
        fault("the twelve months are not as asked")
    for name, table, first, period, most in (("day", day, 1, 86400.0, 4), ("months", months, 2, 365.25 * 86400, 5)):
        sizes = [swing([float(r[first + k]) for r in table]) for k in range(5)]
        for a, b in zip(sizes, sizes[1:]):
            if b >= a:
                fault(f"{name}: the swing does not get smaller with the depth")
        away = -1 / slope([d / 100 for d in DEPTHS[:most]], [math.log(s) for s in sizes[:most]])
        print(f"{name}: swings {[round(s, 2) for s in sizes]} K, smaller by a factor e for each {100 * away:.0f} cm, "
              f"a = {math.pi * away**2 / period:.2g} m^2/s")
        if not 0.1 < away < 5:
            fault(f"{name}: a depth that cannot be right")
    for r in day + months:
        if any(not -30 < float(x) < 60 for x in r[-5:]):
            fault(f"{r[0]}: a temperature that cannot be right")


def make(path):
    """The rows of extract/ from an archive."""
    with zipfile.ZipFile(path) as z:
        inside = next(n for n in z.namelist() if n.startswith("produkt"))
        text = z.read(inside).decode("latin-1")
    day, sums = [], {m: [0] + [0.0] * 5 for m in MONTHS}
    for r in csv.DictReader(io.StringIO(text), delimiter=";", skipinitialspace=True):
        when, values = r["MESS_DATUM"].strip(), [float(r[c]) for c in COLUMNS]
        if min(values) < -90:
            continue                                                  # -999: a reading is missing
        if when[:8] == DAY:
            day.append([str(int(when[8:]))] + [f"{v:.1f}" for v in values])
        if when[:6] in sums:
            s = sums[when[:6]]
            s[0] += 1
            for k, v in enumerate(values):
                s[k + 1] += v
    return day, [[m[:4] + "-" + m[4:], str(s[0])] + [f"{x / s[0]:.1f}" for x in s[1:]] for m, s in sums.items() if s[0]]


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "03987.zip")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    for name, new in zip(("day", "months"), make(path)):
        old = rows(name)
        if len(new) < len(old):
            fault(f"{name}: some rows are not in this archive any more; look in the folder historical/ beside recent/")
        for a, b in zip(new, old):
            if a != b:
                fault(f"{name}: now {a}, and in extract/ {b}")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
