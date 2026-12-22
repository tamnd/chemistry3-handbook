#!/usr/bin/env python3
"""The weighings of nitrogen by Lord Rayleigh, 1892 to 1894: get the pictures of the pages, and check the typed numbers.

Scientific Papers, volume 4 (Cambridge 1903), pages 49 and 106 to 108.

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
    "page-049.jpg": "https://archive.org/download/scientificpapers04rayliala/page/n68_s2.jpg",
    "page-106.jpg": "https://archive.org/download/scientificpapers04rayliala/page/n125_s2.jpg",
    "page-107.jpg": "https://archive.org/download/scientificpapers04rayliala/page/n126_s2.jpg",
    "page-108.jpg": "https://archive.org/download/scientificpapers04rayliala/page/n127_s2.jpg",
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# source, way, electrified, hydrogen: the mean that Rayleigh prints; "" stands for both
MEANS = [
    ("air", "hot copper", "no", "no", 2.31028),
    ("air", "hot copper", "no", "yes", 2.31020),
    ("nitric oxide", "hot iron", "no", "", 2.30008),
    ("ammonium nitrite", "hot iron", "no", "", 2.29869),
    ("air", "hot iron", "no", "", 2.31003),
    ("air", "ferrous hydrate", "no", "", 2.31020),
    ("air", "hot iron", "yes", "", 2.31059),
    ("nitrous oxide", "hot iron", "yes", "", 2.30064),
]


def near(what, value, printed):
    """Rayleigh rounds some of his means and cuts the last digits of others."""
    if abs(value - printed) >= 0.00001:
        fault(f"{what}: {value:.7f} g, and the source prints {printed:.5f}")
    else:
        print(f"{what}: {value:.7f} g, printed {printed:.5f}")


def check():
    rows = table("weighings")
    if len(rows) != 24:
        fault(f"{len(rows)} weighings and not 24")
    seen = 0
    for gas, way, electrified, hydrogen, printed in MEANS:
        found = [float(r["mass_g"]) for r in rows
                 if (r["from"], r["way"], r["electrified"]) == (gas, way, electrified) and hydrogen in ("", r["hydrogen_added"])]
        seen += len(found)
        near(f"{gas}, {way}, electrified {electrified}, {len(found)} weighings", mean(found), printed)
    found = [float(r["mass_g"]) for r in rows if r["from"] == "nitrous oxide" and r["electrified"] == "no"]
    near(f"nitrous oxide, hot iron, electrified no, {len(found)} weighings", mean(found), 2.29904)
    if seen + len(found) != len(rows):
        fault("a weighing belongs to no mean")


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
                fault(f"{name} is not the file of 2026-12-22; compare the numbers by eye")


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
