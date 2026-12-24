#!/usr/bin/env python3
"""The numbers of William Crookes on bread, 1898, and the exports of saltpetre from Chile, 1830 to 1916.

usage:
  python fetch.py --check     compute the sums of the tables again, without the network
  python fetch.py FOLDER      get the machine-read text of the book of 1899 into FOLDER, and look for the numbers in it

Table XXI and Table XXII stand on page 63 of the book of 1917. Its numbers were taken from the picture of the page, and this program does not read it.
"""

import csv
import hashlib
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "wheat-problem-1899.txt"
ADDRESS = "https://archive.org/download/wheatproblembase00croorich/wheatproblembase00croorich_djvu.txt"
WORDS = ("present time they number 516,500,000", "746,100,000", "3,357,000,000", "an addition of some 100,000,000 acres",
         "163,000,000 acres. These do not include some 40,000,000 acres", "years was 36.4 bushels per acre",
         "bread-eaters till the year 1931")
YIELD = 12.7  # bushels from an acre
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    eaters = rows("bread-eaters")
    for r in eaters:
        need = float(r["bread_eaters_million"]) * float(r["bushels_each"])
        if abs(need - float(r["bushels_million"])) > 1.1:
            fault(f"{r['year']}: people times bushels is {need:.0f}, and the table has {r['bushels_million']}")
        acres = float(r["bushels_million"]) / YIELD
        if abs(acres - float(r["acres_million"])) > 1.0:
            fault(f"{r['year']}: the need takes {acres:.1f} million acres, and the table has {r['acres_million']}")
    people = {int(r["year"]): float(r["bread_eaters_million"]) for r in eaters}
    growth = (people[1931] / people[1898]) ** (1 / 33) - 1
    four = {r["what"]: float(r["value"]) for r in rows("four-numbers")}
    if f"{100 * growth:.2f}" != f"{four['growth of the bread-eaters in a year']:.2f}":
        fault(f"the growth is {100 * growth:.3f} percent")
    land = four["land under wheat in 1897 to 1898"] + four["new land that could still take wheat"]
    full = land * YIELD / four["wheat for one bread-eater in a year"]
    years = math.log(full / people[1898]) / math.log(1 + growth)
    if round(1898 + years, 1) != 1930.5:
        fault(f"the land is used up in {1898 + years:.1f}, and not in 1930.5")
    exports = rows("exports")
    if [int(r["year"]) for r in exports] != sorted(int(r["year"]) for r in exports):
        fault("the years of the exports do not stand in order")
    print(f"{len(eaters)} years of bread, {len(exports)} years of exports, the land is used up in {1898 + years:.1f}")


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        sums = {name: value for value, name in (line.split() for line in f)}
    ask = urllib.request.Request(ADDRESS, headers={"User-Agent": "chemistry3-handbook-fetch"})
    data = urllib.request.urlopen(ask, timeout=60).read()
    with open(os.path.join(folder, NAME), "wb") as f:
        f.write(data)
    if hashlib.sha256(data).hexdigest() != sums[NAME]:
        print(f"{NAME}: not the text of 2026-12-24")
    text = re.sub(r"\s+", " ", data.decode("utf-8", "replace"))
    for words in WORDS:
        if words not in text:
            fault(f"{NAME} does not have the words: {words}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check()
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    sys.exit(1 if faults else 0)
