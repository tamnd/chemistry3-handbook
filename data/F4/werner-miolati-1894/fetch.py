#!/usr/bin/env python3
"""Tables of Werner and Miolati, 1894: get the images of the six pages and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the images of the six pages to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE = "https://archive.org/download/sim_zeitschrift_physikalische_chemie_1894_14/page/n{}_w1500.jpg"
SCAN = 9                                       # the image of page p has the number p + 9
NAMES = ("groups", "dilution", "first-hour")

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
    """The names with "/" are files of this folder; the others are the page images."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def check():
    for name in NAMES:
        first, again = table("extract", name), table("typed-again", name)
        if len(first) != len(again):
            fault(f"{name}: {len(first)} rows and {len(again)} rows")
        for a, b in zip(first, again):
            for column, value in b.items():
                if a[column] != value:
                    fault(f"{name}: {column} is '{a[column]}' and '{value}'")
        print(f"{name}: {len(first)} rows, typed two times")
    for r in table("extract", "dilution"):
        if r["mu1"] and r["mu2"] and abs((float(r["mu1"]) + float(r["mu2"])) / 2 - float(r["mean"])) > 0.051:
            fault(f"{r['name_in_the_paper']} at {r['litres']} L: the mean does not fit")
    mean = {(r["name_in_the_paper"], r["litres"]): r["mean"] for r in table("extract", "dilution") if r["celsius"] == "25" and not r["note"]}
    for r in table("extract", "groups"):
        other = mean.get((r["name_in_the_paper"], "1000"))
        if other and other != r["mu"]:
            fault(f"{r['name_in_the_paper']}: page {r['page']} and page 511 differ")
    names = {r["name_in_the_paper"] for r in table("extract", "groups")}
    for r in table("extract", "formulas"):
        if r["name_in_the_paper"] not in names:
            fault(f"{r['name_in_the_paper']} has a formula and no row in groups")
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    want = sums()
    pages = sorted({int(r["page"]) for name in NAMES for r in table("extract", name)})
    for page in pages:
        path = os.path.join(out, f"p{page}.jpg")
        if not os.path.exists(path):
            request = urllib.request.Request(IMAGE.format(page + SCAN), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
                f.write(got.read())
            time.sleep(3)
        if sha256(path) != want[f"p{page}.jpg"]:
            fault(f"p{page}.jpg is not the image of 2026-12-23; compare the numbers by eye")
    print(f"{len(pages)} page images in {out}")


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
