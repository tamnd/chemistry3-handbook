#!/usr/bin/env python3
"""Melting points of the metals from potassium to zinc, and of five metals of the row below, from Bulletin 2131.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the report into FOLDER, and check it and the numbers
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://pubs.usgs.gov/bul/2131/report.pdf"
ROWS = {"4": "K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn".split(), "5": "Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd".split()}
EMPTY = {"Sc", "Rb", "Y", "Nb", "Tc", "Ru", "Rh", "Pd"}          # the report has no page for them
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(folder):
    with open(os.path.join(HERE, folder, "melting-row.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("extract")
    if rows != table("typed-again"):
        fault("the two typings differ")
    for row, names in ROWS.items():
        got = [(r["symbol"], r["electrons"]) for r in rows if r["row"] == row]
        if got != [(s, str(i)) for i, s in enumerate(names, 1)]:
            fault(f"row {row}: the symbols or the counts of electrons are wrong")
    if {r["symbol"] for r in rows if not r["melting_K"]} != EMPTY:
        fault("the empty places changed")
    point = {r["symbol"]: float(r["melting_K"]) for r in rows if r["melting_K"]}
    if any(not 300 < x < 3000 for x in point.values()):
        fault("a melting point out of the range of these metals")
    first = {s: point[s] for s in ROWS["4"] if s in point}
    if max(first, key=first.get) != "V" or min(first, key=first.get) != "K":
        fault("the highest and the lowest point of the first row are not vanadium and potassium")
    if not (point["Mn"] < point["Cr"] and point["Mn"] < point["Fe"]):
        fault("no dent at manganese")
    print(f"{len(point)} melting points, {len(EMPTY)} empty places; the typings are the same")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    path = os.path.join(out, "report.pdf")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=600) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want["report.pdf"]:
            fault("report.pdf is not the file that was read for this data set; compare the pages by eye")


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
