#!/usr/bin/env python3
"""Deaths, sulfur dioxide, smoke and temperature in Greater London on 1 to 15 December 1952, read from a chart of 1953.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the picture of the chart into DIR, compare its checksum, then check

Source: a chart of the Interim Report of the Committee on Air Pollution, United Kingdom, December 1953, on Wikimedia Commons:
https://commons.wikimedia.org/wiki/File:1952_Great_London_Smog_mortality.png, read on 2026-12-24. The chart has no table
beside it, so the numbers are read from the centres of its circles.
"""

import csv
import hashlib
import os
import sys
import urllib.request

URL = "https://upload.wikimedia.org/wikipedia/commons/5/52/1952_Great_London_Smog_mortality.png"
HERE = os.path.dirname(os.path.abspath(__file__))
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    """The deaths above the mean of the four days before the fog, and the peak of the air."""
    deaths = [int(r["deaths"]) for r in read("days")]
    air = read("air")
    before = sum(deaths[:4]) / 4
    more = sum(d - before for d in deaths[4:])
    print(f"{before:.0f} deaths a day before the fog; {more:.0f} more than that on 5 to 15 December")
    top = max(air, key=lambda r: float(r["SO2_ppm"]))
    print(f"sulfur dioxide: at most {top['SO2_ppm']} ppm, {top['days_after_1_december_0h']} days after the beginning of 1 December")
    if len(deaths) != 15 or len(air) != 16 or not 3000 < more < 3600 or top["SO2_ppm"] != "0.70":
        fault("the numbers do not look like the chart")


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "chart.png")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f, open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as g:
        if hashlib.sha256(f.read()).hexdigest() not in g.read():
            fault("the picture is not the one that we read")


def main(args):
    if len(args) != 1 or (args[0].startswith("-") and args[0] != "--check"):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
