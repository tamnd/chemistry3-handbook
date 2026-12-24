#!/usr/bin/env python3
"""Shares of five peptides at the end of their synthesis: get the manuscript and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the manuscript to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SCAN = "944322.pdf"
URL = "https://www.osti.gov/servlets/purl/944322"
MEAN = {"A": 0.514, "B": 0.886, "C": 0.867, "D": 0.953, "E": 0.986}      # the yield of one link, as the chapter prints it

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder):
    with open(os.path.join(HERE, folder, "accounts.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    """The names with "/" are files of this folder; the other one is the manuscript."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def check():
    first = table("extract")
    if first != table("typed-again"):
        fault("the two typings differ")
    for r in first:
        share, links = float(r["share_percent"]) / 100, int(r["units"]) - 1
        mean = share ** (1 / links)
        if abs(mean - MEAN[r["account"]]) > 0.0006:
            fault(f"{r['account']}: {mean:.4f} for one link, and the chapter has {MEAN[r['account']]}")
        print(f"{r['account']}: {links} links, {share:.0%} at the end, {mean:.3f} for one link")
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, SCAN)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as got, open(path, "wb") as f:
            f.write(got.read())
    if sha256(path) != sums()[SCAN]:
        fault(f"{SCAN} is not the file of 2026-12-24; compare the numbers by eye")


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
