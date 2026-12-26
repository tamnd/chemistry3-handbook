#!/usr/bin/env python3
"""Oxygen, warmth and chlorophyll of the River Stour at Bures Mill, 31 August to 20 September 2018, each half hour.

usage:
  python3 -I fetch.py --check       check the extract, without the network
  python3 -I fetch.py DIR           get the four files into DIR, compare them with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Source: Environment Agency, hydrology data service, station E02254A, Open Government Licence v3.0. Date of the first download:
2026-12-24.
"""

import csv
import io
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "extract", "three-weeks.csv")
URL = "https://environment.data.gov.uk/hydrology/id/measures/E02254A-{}/readings.csv?mineq-date=2018-08-31&maxeq-date=2018-09-20&_limit=100000"
COLUMNS = [("oxygen_mg_per_L", "do-i-subdaily-mgL"), ("oxygen_percent_of_saturation", "do-i-subdaily-pct"),
           ("temperature_C", "temp-i-subdaily-C"), ("chlorophyll_ug_per_L", "cphyll-i-subdaily-ugpL")]
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def join(folder):
    table = {}
    for k, (_, measure) in enumerate(COLUMNS):
        with open(os.path.join(folder, f"stour-{measure}.csv"), newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                table.setdefault(row["dateTime"][:16], [""] * len(COLUMNS))[k] = row["value"]
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["time"] + [name for name, _ in COLUMNS])
    for time in sorted(table):
        w.writerow([time] + table[time])
    return out.getvalue()


def check():
    """21 days of 48 values, and the share of the saturation fits the oxygen and the temperature."""
    with open(EXTRACT, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 21 * 48 or any("" in r.values() for r in rows):
        fault(f"{len(rows)} rows, or a row with a gap")
    # room for oxygen in water at 760 mmHg, table 6.2-2 of the USGS (data/A1/oxygen-in-water)
    room = {10: 11.29, 15: 10.08, 18: 9.47, 20: 9.09}
    worst = 0
    for r in rows:
        t = float(r["temperature_C"])
        low = max(k for k in room if k <= t)
        high = min(k for k in room if k > t)
        full = room[low] + (t - low) / (high - low) * (room[high] - room[low])
        worst = max(worst, abs(100 * float(r["oxygen_mg_per_L"]) / full - float(r["oxygen_percent_of_saturation"])))
    print(f"{len(rows)} rows, the share differs from our own by at most {worst:.1f} percent of the saturation")
    if worst > 5:
        fault("the share of the saturation does not fit")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    for _, measure in COLUMNS:
        path = os.path.join(out, f"stour-{measure}.csv")
        if not os.path.exists(path):
            request = urllib.request.Request(URL.format(measure), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
    text = join(out)
    if write:
        with open(EXTRACT, "w", encoding="utf-8") as f:
            f.write(text)
    with open(EXTRACT, encoding="utf-8") as f:
        if f.read() != text:
            fault("the extract does not come from these files")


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
