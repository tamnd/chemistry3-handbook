#!/usr/bin/env python3
"""Tables 26-4 and 26-5 of Roberts and Caserio, 1977, and rows of Table 212.442 of NBS Circular 510: get the book and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the book to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BOOKS = {
    "BPOCchapter26.pdf": "https://authors.library.caltech.edu/records/z1ms9-63w28/files/BPOCchapter26.pdf?download=1",
    "circularofbureau510nati.pdf": "https://archive.org/download/circularofbureau510nati/circularofbureau510nati.pdf",
}
TABLES = ("acids", "esters", "other-media",)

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
    """The names with "/" are files of this folder; the others are books."""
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
        print(f"{name}: {len(first) - 1} rows, read two times")
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for name, url in BOOKS.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=600) as got, open(path, "wb") as f:
                f.write(got.read())
            time.sleep(5)
        if sha256(path) != sums()[name]:
            fault(f"{name} is not the file of 2026-12-24; compare the numbers by eye")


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
