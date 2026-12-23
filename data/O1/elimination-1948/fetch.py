#!/usr/bin/env python3
"""The papers on elimination of 1948: get the page images from the Internet Archive and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the page images to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = {
    "p2050.jpg": "https://archive.org/download/sim_journal-of-the-chemical-society_1948-12/page/leaf63_w1100.jpg",
    "p2061.jpg": "https://archive.org/download/sim_journal-of-the-chemical-society_1948-12/page/leaf74_w1100.jpg",
    "p2067.jpg": "https://archive.org/download/sim_journal-of-the-chemical-society_1948-12/page/leaf80_w1100.jpg",
    "p2069.jpg": "https://archive.org/download/sim_journal-of-the-chemical-society_1948-12/page/leaf82_w1100.jpg",
    "p2104.jpg": "https://archive.org/download/sim_journal-of-the-chemical-society_1948-12/page/leaf117_w1100.jpg",
    "p2107.jpg": "https://archive.org/download/sim_journal-of-the-chemical-society_1948-12/page/leaf120_w1100.jpg",
    "p2108.jpg": "https://archive.org/download/sim_journal-of-the-chemical-society_1948-12/page/leaf121_w1100.jpg",
    "p2109.jpg": "https://archive.org/download/sim_journal-of-the-chemical-society_1948-12/page/leaf122_w1100.jpg",
    "p2118.jpg": "https://archive.org/download/sim_journal-of-the-chemical-society_1948-12/page/leaf131_w1100.jpg",
}
TABLES = (
    "arrhenius",
    "menthyl",
    "no-base",
    "primary",
    "secondary",
    "strong-base-55",
    "temperature",
    "tertiary",
    "two-alkenes",
)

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
    for name in TABLES:
        first, again = table("extract", name), table("typed-again", name)
        if len(first) != len(again):
            fault(f"{name}: {len(first)} rows and {len(again)} rows")
        for a, b in zip(first, again):
            if a != b:
                fault(f"{name}: {a} and {b}")
        print(f"{name}: {len(first) - 1} rows, typed two times")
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
            time.sleep(12)          # asked faster, the archive answers with an empty page
        if sha256(path) != sums()[name]:
            fault(f"{name} is not the image of 2026-12-23; compare the numbers by eye")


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
