#!/usr/bin/env python3
"""Tables 1 and 2 of Doussin and Monod, 2013: get the article and check the numbers.

usage:
  python3 -I fetch.py DIR       download the article to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "acp-13-11625-2013.pdf"
URL = "https://acp.copernicus.org/articles/13/11625/2013/acp-13-11625-2013.pdf"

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
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def check():
    for name in ("constants", "rates"):
        first, again = table("extract", name), table("typed-again", name)
        if len(first) != len(again):
            fault(f"{name}: {len(first)} rows and {len(again)} rows")
        for a, b in zip(first, again):
            if a != b:
                fault(f"{name}: {a} and {b}")
        print(f"{name}: {len(first) - 1} rows, read two times")
    # a rate with the mark of the table was made from the other rate and the preferred constant, so the ratio gives this constant back
    preferred = {r[0]: float(r[1]) for r in table("extract", "constants")[1:] if r[4] == "preferred"}
    for r in table("extract", "rates")[1:]:
        ratio, want = float(r[3]) / float(r[5]), preferred[r[0]]
        if "1" in (r[4], r[6]) and abs(ratio / want - 1) > 0.1:
            fault(f"rates: {r} gives {ratio:.3g}, and the preferred constant is {want}")
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, SOURCE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
            f.write(got.read())
    if sha256(path) != sums()[SOURCE]:
        fault(f"{SOURCE} is not the file of 2026-12-24; compare the numbers by eye")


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
