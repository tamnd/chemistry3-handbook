#!/usr/bin/env python3
"""A cheap sensor of fine particles beside a public station: 12,246 pairs of daily means for 49 sensors in the United States, 2017 to 2020.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the archive into DIR (about 4 MB), compare it with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Source: https://doi.org/10.23719/1522388, data of the U.S. Environmental Protection Agency for the paper of Barkjohn, Gantt and
Clements, https://doi.org/10.5194/amt-14-4617-2021. Date of the first download: 2026-12-24.
"""

import csv
import io
import math
import os
import sys
import urllib.request
import zipfile

URL = "https://pasteur.epa.gov/uploads/10.23719/1522388/Data_DevelopmentUSPAcorrection_210408.zip"
TABLE = "Data_DevelopmentUSPAcorrection_210408/Full24hrdataset.csv"
COLUMNS = (("station_ug_m3", "PM25FM", 2), ("sensor_ug_m3", "PM25cf1", 2), ("humidity_percent", "RH", 1), ("temperature_C", "TempC", 1))
HERE = os.path.dirname(os.path.abspath(__file__))
KEPT = os.path.join(HERE, "extract", "days.csv")
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(folder):
    """Each pair with all four numbers."""
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["day", "place", *(c[0] for c in COLUMNS)])
    with zipfile.ZipFile(os.path.join(folder, os.path.basename(URL))) as z, z.open(TABLE) as f:
        rows = []
        for r in csv.DictReader(io.TextIOWrapper(f, "utf-8", "replace")):
            try:
                rows.append((r["Date"], r["ID"], *(f"{float(r[name]):.{n}f}" for _, name, n in COLUMNS)))
            except ValueError:
                continue
    w.writerows(sorted(rows))
    return out.getvalue()


def corrected(sensor, humidity):
    """The correction of the paper, in µg/m³."""
    return 0.524 * sensor - 0.0862 * humidity + 5.75


def check():
    """The mean error of the sensor, before and after the correction."""
    with open(KEPT, newline="", encoding="utf-8") as f:
        rows = [(r["place"], *(float(r[c[0]]) for c in COLUMNS)) for r in csv.DictReader(f)]
    n = len(rows)
    raw = [s - t for _, t, s, _, _ in rows]
    mended = [corrected(s, h) - t for _, t, s, h, _ in rows]
    for name, e in (("as sold", raw), ("corrected", mended)):
        print(f"{name}: mean error {sum(e) / n:+.2f}, root of the mean square {math.sqrt(sum(x * x for x in e) / n):.2f} µg/m³")
    print(f"{n} pairs at {len({r[0] for r in rows})} sensors")
    if n != 12246 or not 4.8 < sum(raw) / n < 4.9 or abs(sum(mended) / n) > 0.05:
        fault("the numbers are not as they should be")


def fetch(folder, write):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, os.path.basename(URL))
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    new = table(folder)
    if write:
        with open(KEPT, "w", encoding="utf-8") as f:
            f.write(new)
    with open(KEPT, encoding="utf-8") as f:
        if f.read() != new:
            fault("the extract does not come from this archive")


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
