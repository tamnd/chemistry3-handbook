#!/usr/bin/env python3
"""Places of a ring, from a review of 1968: get the paper and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the paper to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = "https://www.chimia.ch/chimia/article/download/1968_1/7716/26088"
NAMES = ("factors", "ortho-to-para", "charges")

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    """The names with "/" are files of this folder; the other one is the paper."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def near(what, got, printed, within):
    if abs(got - printed) > within * abs(printed):
        fault(f"{what}: {got:.5g} from the factors and {printed} in the table")


def check():
    for name in NAMES:
        first, again = table("extract", name), table("typed-again", name)
        if first != again:
            fault(f"{name}: the two typings differ")
        print(f"{name}: {len(first)} rows, typed two times")
    places = {}
    for r in table("extract", "factors"):
        places.setdefault(r["ring"], {})[r["place"]] = int(r["places_in_ring"]), float(r["factor"])
    for r in table("extract", "speeds-and-shares"):
        ring = places[r["ring"]]
        total = sum(count * factor for count, factor in ring.values())
        near(f"speed of {r['ring']}", total / 6, float(r["speed_benzene_1"]), 0.001)
        for place, (count, factor) in ring.items():
            near(f"{place} share of {r['ring']}", 100 * count * factor / total, float(r[place + "_percent"]), 0.001)
    # two tables of the review have the same reaction: half of the ortho product over the para product of toluene
    ortho, para = places["toluene"]["ortho"][1], places["toluene"]["para"][1]
    row = [r for r in table("extract", "ortho-to-para") if r["para_factor_of_toluene"] == "450"][0]
    near("ortho to para of toluene", ortho / para, float(row["toluene"]), 0.02)
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "taylor-1968.pdf")
    if not os.path.exists(path):
        request = urllib.request.Request(PAPER, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
            f.write(got.read())
    if sha256(path) != sums()["taylor-1968.pdf"]:
        fault("the paper is not the file of 2026-12-24. Compare the numbers by eye")
    print(f"the paper is in {out}")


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
