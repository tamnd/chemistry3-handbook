#!/usr/bin/env python3
"""The weighings of a globe without and with air by Lord Rayleigh, 1892: get the pages, and check the typed numbers.

Scientific Papers, volume 4 (Cambridge 1903), pages 46 and 47.

usage:
  python3 -I fetch.py DIR       download the source to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request
from statistics import mean

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {
    "page-046.jpg": "https://archive.org/download/scientificpapers04rayliala/page/n65_s2.jpg",
    "page-047.jpg": "https://archive.org/download/scientificpapers04rayliala/page/n66_s2.jpg",
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# The day of a filling, and the mass of the air in g that Rayleigh prints for it.
PRINTED = [("1892-09-27", 2.37686), ("1892-09-29", 2.37651), ("1892-10-03", 2.37653), ("1892-10-08", 2.37646),
           ("1892-10-11", 2.37668), ("1892-10-13", 2.37679), ("1892-10-15", 2.37647)]
MEAN = 2.37661


def check():
    rows = table("globe")
    if len(rows) != 15:
        fault(f"{len(rows)} weighings and not 15")
    empty = [(r["date"], float(r["corrected_g"])) for r in rows if r["state"] == "empty"]
    full = [(r["date"], float(r["corrected_g"])) for r in rows if r["state"] == "full"]
    masses = []
    for (day, weight), (printed_day, printed) in zip(full, PRINTED, strict=True):
        if day != printed_day:
            fault(f"{day} stands where {printed_day} should be")
        near = [w for d, w in empty if d < day][-1:] + [w for d, w in empty if d > day][:1]
        masses.append(mean(near) - weight)
        if abs(masses[-1] - printed) > 0.0000101:
            fault(f"{day}: {masses[-1]:.6f} g, and the source prints {printed:.5f}")
        else:
            print(f"{day}: {masses[-1]:.6f} g, printed {printed:.5f}")
    if abs(mean(masses) - MEAN) > 0.0000051:
        fault(f"the mean is {mean(masses):.6f} g, and the source prints {MEAN:.5f}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file of 2026-12-23; compare the numbers by eye")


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
