#!/usr/bin/env python3
"""The weights of molecules and the shares of the elements from pages 7, 9 and 20 of the pamphlet of Stanislao Cannizzaro of 1858.

usage:
  python fetch.py --check     add the shares again, find the largest common part of each element and compare the pages, without the network
  python fetch.py FOLDER      get the scanned text of the English print of 1911 into FOLDER, and look for the names of page 9 in it

The numbers were copied by hand from pictures of the pages, and this program does not read them from the scan.
"""

import csv
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://archive.org/download/sketchofcourseof00cannrich/sketchofcourseof00cannrich_djvu.txt"
# the largest common part of the shares in the compounds of page 9, and the weight of the free molecule
COMMON = {"hydrogen": 1, "oxygen": 16, "carbon": 12, "chlorine": 35.5}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def common(shares):
    """The largest number of which all shares are whole multiples; the shares are whole or half numbers."""
    return math.gcd(*(round(2 * s) for s in shares)) / 2


def check():
    weight = {r["name_today"]: float(r["weight_of_the_molecule"]) for r in rows("molecules-page-9")}
    if len(weight) != 34:
        fault(f"{len(weight)} molecules and not 34")
    parts, shares = {}, {}
    for r in rows("shares-page-9"):
        s = float(r["share"])
        parts[r["name_today"]] = parts.get(r["name_today"], 0) + s
        shares.setdefault(r["element"], []).append(s)
    for name, w in weight.items():
        if parts.get(name) != w:
            fault(f"page 9, {name}: the shares make {parts.get(name)}, and the weight is {w}")
    for element, value in COMMON.items():
        if common(shares[element]) != value:
            fault(f"{element}: the largest common part is {common(shares[element])}")
    for r in rows("densities-page-7"):
        one, two = float(r["density_if_hydrogen_is_1"]), float(r["density_if_hydrogen_is_2"])
        if two != 2 * one:
            fault(f"page 7, {r['name_today']}: {two} is not twice {one}")
        if weight[r["name_today"]] != two:
            fault(f"{r['name_today']}: page 7 has {two}, and page 9 has {weight[r['name_today']]}")
    chlorine = []
    for r in rows("chlorides-page-20"):
        rest = sum(float(x) for x in re.findall(r"\d+\.?\d*", r["rest"])) + float(r["share_of_the_last_element"] or 0)
        w, cl = float(r["weight_of_the_molecule"]), float(r["share_of_chlorine"])
        chlorine.append(cl)
        if abs(cl + rest - w) > 0.001:
            fault(f"page 20, {r['name_today']}: the parts make {cl + rest}, and the weight is {w}")
        if weight.get(r["name_today"], w) != w:
            fault(f"{r['name_today']}: page 20 and page 9 differ")
    if common(chlorine) != 35.5:
        fault(f"page 20: the largest common part of chlorine is {common(chlorine)}")
    print(f"{len(weight)} molecules, {sum(map(len, shares.values()))} shares, {len(chlorine)} substances with chlorine")


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    ask = urllib.request.Request(PAGE, headers={"User-Agent": "chemistry3-handbook-fetch"})
    data = urllib.request.urlopen(ask, timeout=120).read()
    with open(os.path.join(folder, "sketch.txt"), "wb") as f:
        f.write(data)
    text = re.sub(r"[^a-z]+", " ", data.decode("utf-8", "replace").lower())
    for r in rows("molecules-page-9"):
        first = re.sub(r"[^a-z]+", " ", r["name_on_the_page"].lower()).split()[0]
        if first not in text:
            fault(f"the scanned text does not have: {first}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check()
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    sys.exit(1 if faults else 0)
