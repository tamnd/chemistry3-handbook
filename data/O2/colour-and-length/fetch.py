#!/usr/bin/env python3
"""Colour and length: get the handbook on carotenoids and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the handbook to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = "https://assets.publishing.service.gov.uk/media/57a08cbae5274a31e00013d4/tech02.pdf"

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return {next(iter(r.values())): r for r in csv.DictReader(f)}


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    """The names with "/" are files of this folder; the other one is the handbook."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def check():
    first, again = table("extract", "bands"), table("extract", "bands-from-the-bottom")
    if {k: r["bands_nm"] for k, r in first.items()} != {k: r["bands_nm"] for k, r in again.items()}:
        fault("the two typings differ")
    print(f"bands: {len(first)} rows, typed two times")
    for name, r in first.items():
        bands = r["bands_nm"].split(";")
        if bands[len(bands) // 2] != r["middle_or_only_band_nm"]:
            fault(f"{name}: the middle band is not the middle one")
    for r in table("extract", "steps").values():
        a, b = first[r["from"]], first[r["to"]]
        light = int(b["middle_or_only_band_nm"]) - int(a["middle_or_only_band_nm"])
        length = int(b["double_bonds"]) - int(a["double_bonds"])
        if light / length != float(r["nm_per_double_bond"]):
            fault(f"{r['from']} to {r['to']}: {light / length} nm for one double bond")
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "tech02.pdf")
    if not os.path.exists(path):
        request = urllib.request.Request(PAPER, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
            f.write(got.read())
    if sha256(path) != sums()["tech02.pdf"]:
        fault("the handbook is not the file of 2026-12-23. Compare the numbers by eye")
    print(f"the handbook is in {out}")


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
