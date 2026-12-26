#!/usr/bin/env python3
"""Sunlight above the air, how much of it oxygen and ozone take, a mean ozone layer, and six rate constants.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the three reports into DIR, compare their checksums, then check

The tables were read from the text of the reports and compared with pictures of the pages; the profile was typed twice.
Sources: three reports on https://ntrs.nasa.gov, work of the government of the United States. Date of the download: 2026-12-24.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request
from itertools import pairwise

NTRS = "https://ntrs.nasa.gov/api/citations/{0}/downloads/{0}.pdf"
REPORTS = ("19870001179", "19770009539", "19970037557")
HERE = os.path.dirname(os.path.abspath(__file__))
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check_light():
    rows = read("light")
    if [int(r["interval"]) for r in rows] != list(range(1, 159)):
        fault("light: the intervals are not 1 to 158")
    for a, b in pairwise(rows):
        if abs(float(a["to_nm"]) - float(b["from_nm"])) > 0.02:
            fault(f"light: a gap after interval {a['interval']}")
    watt = hard = 0.0
    for r in rows:
        nm = (float(r["from_nm"]) + float(r["to_nm"])) / 2
        n = float(r["sun_photons_per_cm2_s"])
        watt += n * 1e4 * 6.62607015e-34 * 2.99792458e8 / (nm * 1e-9)
        hard += n if nm < 242 else 0
    print(f"light: {watt:.0f} W/m2 from 175 to 852 nm; {hard:.2e} photons per cm2 and second below 242 nm")
    if not 790 < watt < 870:                  # a body of 5772 K sends 62 percent of its light below 852 nm; 1361 W/m2 in all
        fault("light: the energy is not about 60 percent of the whole sunlight")


def check_profile():
    rows = [(float(r["height_km"]), float(r["ozone_per_m3"])) for r in read("profile")]
    total = 2e3 * rows[0][1]                  # below 2 km the value of 2 km
    for (z1, n1), (z2, n2) in pairwise(rows):
        total += (n1 + n2) / 2 * (z2 - z1) * 1e3
    du = total / 2.6867e20
    top = max(rows, key=lambda r: r[1])
    print(f"profile: {du:.0f} DU in all, most at {top[0]:.0f} km")
    if abs(du - 345) > 4 or top[0] != 22:     # the table says 0.345 atm-cm
        fault("profile: the column is not the 345 DU of the table")


def check_rates():
    for r in read("rates"):
        if not r["E_over_R_K"]:
            continue
        k = float(r["A"]) * math.exp(-float(r["E_over_R_K"]) / 298)
        print(f"rates: {r['reaction']}: {k:.2e} at 298 K, the table says {r['at_298_K']}")
        if abs(k / float(r["at_298_K"]) - 1) > 0.06:
            fault("rates: " + r["reaction"])


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = dict(reversed(line.split()) for line in f)
    for n in REPORTS:
        path = os.path.join(out, n + ".pdf")
        if not os.path.exists(path):
            request = urllib.request.Request(NTRS.format(n), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want.get(n + ".pdf"):
                fault(n + ".pdf is another file than on 2026-12-24")


def main(args):
    if len(args) != 1 or (args[0].startswith("-") and args[0] != "--check"):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check_light()
    check_profile()
    check_rates()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
