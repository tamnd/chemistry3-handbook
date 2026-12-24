#!/usr/bin/env python3
"""Figure 8 of Liu and others, 2018: get the picture from PubMed Central and check the two readings of its bars.

usage:
  python3 -I fetch.py DIR       download the picture to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = {
    "figure-8.jpg": "https://cdn.ncbi.nlm.nih.gov/pmc/blobs/eb1e/6337542/7d80394d55cd/molecules-24-00056-g008.jpg",
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.reader(f))


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    """The names with "/" are files of this folder; the others are page images."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def check():
    first, again = table("extract", "browning")[1:], table("extract", "browning-second-reading")[1:]
    if [row[0] for row in first] != [row[0] for row in again]:
        fault("the two readings have not the same values of the pH")
    for a, b in zip(first, again):
        if abs(float(a[1]) - float(b[1])) > 0.004:
            fault(f"pH {a[0]}: {a[1]} and {b[1]}")
    print(f"browning: {len(first)} bars, measured two times")
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for name, url in PAGES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
                f.write(got.read())
        if sha256(path) != sums()[name]:
            fault(f"{name} is not the picture of 2026-12-23; measure the bars again")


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
