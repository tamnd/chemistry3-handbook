#!/usr/bin/env python3
"""Two Diels-Alder reactions under pressure, Tables II and V of Kiselev, 2013: get the author's copy and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the source to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {
    "kiselev2013.pdf": "https://kpfu.ru/staff_files/F19484939/High_pressure_influence_on_the_rate_of_Diels_Alder_Cycloaddition_reaction_.pdf",
}
TABLES = ("pressure", "temperature")

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.reader(f))


def sha256(path):
    total = hashlib.sha256()
    with open(path, "rb") as f:
        for part in iter(lambda: f.read(1 << 20), b""):
            total.update(part)
    return total.hexdigest()


def sums():
    """The names with "/" are files of this folder; the others are sources."""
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
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=600) as got, open(path, "wb") as f:
                while part := got.read(1 << 20):
                    f.write(part)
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
