#!/usr/bin/env python3
"""A film of soap water gets thin: get the source and check the numbers.

usage:
  python fetch.py           get the file of the source, check its sum and compare it with extract/
  python fetch.py --check   check extract/ without the network

The file comes from one version of a Zenodo record, so it cannot change. Its sum stands in SHA256SUMS.
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "h_r_t_csv.csv"
URL = "https://zenodo.org/records/17583548/files/" + NAME
# place, column of the time, column of the thickness
PLACES = (("edge", 12, 13), ("border", 14, 15))


def table():
    path = os.path.join(HERE, "extract", "thickness.csv")
    with open(path, newline="", encoding="utf-8") as f:
        return [
            (r["place"], float(r["time_s"]), float(r["thickness_um"]))
            for r in csv.DictReader(f)
        ]


def rows(text):
    lines = list(csv.reader(io.StringIO(text)))[2:]
    out = []
    for place, it, ih in PLACES:
        for line in lines:
            try:
                out.append((place, float(line[it]), float(line[ih])))
            except (ValueError, IndexError):
                continue
    return out


def fetch():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        sums = {
            line.split("  ", 1)[1].strip(): line.split("  ", 1)[0]
            for line in f
            if line.strip()
        }
    with urllib.request.urlopen(URL, timeout=60) as answer:
        data = answer.read()
    if hashlib.sha256(data).hexdigest() != sums[NAME]:
        print("fault: another sum than in SHA256SUMS:", NAME)
        return 1
    same = rows(data.decode("utf-8-sig", "replace")) == table()
    print(
        "same numbers as in extract"
        if same
        else "fault: other numbers than in extract"
    )
    return 0 if same else 1


def check():
    faults = 0
    for place, *_ in PLACES:
        points = [(t, h) for p, t, h in table() if p == place]
        falls = all(a[1] >= b[1] for a, b in zip(points, points[1:]))
        if len(points) < 20 or points != sorted(points) or not falls:
            faults += 1
            print("fault: too few points, a wrong order or a film that grows:", place)
            continue
        print(
            f"{place}: {len(points)} points from {points[0][0]:g} to {points[-1][0]:g} s, "
            f"from {points[0][1]:g} to {points[-1][1]:g} micrometres"
        )
    return faults


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--check"]):
        print(__doc__)
        sys.exit(2)
    sys.exit(1 if (check() if sys.argv[1:] else check() + fetch()) else 0)
