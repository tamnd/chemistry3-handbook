#!/usr/bin/env python3
"""How much of six salts dissolves in water between 0 and 60 degrees Celsius, from a table of Wikipedia.

usage:
  python3 -I fetch.py DIR       get the page into DIR, compare the extract with it, then check the numbers of lab:brn-solvay-on-paper
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://en.wikipedia.org/wiki/Solubility_table"
MASS = {"NaCl": 58.44, "NH4Cl": 53.49, "NaHCO3": 84.01, "NH4HCO3": 79.06, "KCl": 74.55, "KHCO3": 100.12}      # g/mol
LIMITS = {"NaCl": 37.7, "NH4Cl": 48.4, "NaHCO3": 1.31, "NH4HCO3": 7.5, "KCl": 21.0, "KHCO3": 11.3}              # as printed, (mol/kg)^2 at 20 deg C
faults = []


def rows():
    with open(os.path.join(HERE, "extract", "solubility.csv"), encoding="utf-8") as f:
        return {r["formula"]: r for r in csv.DictReader(line for line in f if not line.startswith("#"))}


def look(folder):
    """Compare the extract with the rows of the page."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "solubility.html")
    if not os.path.exists(path):
        ask = urllib.request.Request(PAGE, headers={"User-Agent": "textbook-check/1.0"})
        with urllib.request.urlopen(ask, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    found = {}
    for row in re.findall(r"<tr.*?</tr>", text, flags=re.S):
        cells = [re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", x))) for x in re.findall(r"<t[dh].*?</t[dh]>", row, flags=re.S)]
        if len(cells) > 8 and cells[1] in MASS:
            found[cells[1]] = [x for x in cells[2:] if re.fullmatch(r"[\d.]+", x)]
    for name, r in rows().items():
        mine = [v for k, v in r.items() if k.startswith("g_") and v]
        if found.get(name, [])[:len(mine)] != mine:
            faults.append(f"{name}: the page has {found.get(name)} and the extract {mine}")


def check():
    fits = {name: 10 * float(r["g_20C"]) / MASS[name] for name, r in rows().items()}
    for name, limit in LIMITS.items():
        if abs(fits[name] ** 2 - limit) > 0.0105 * limit:
            faults.append(f"{name}: the limit is {fits[name] ** 2:.2f} and not {limit}")
    falls = 4 - fits["NaHCO3"]
    if round(falls, 2) != 2.86 or round(100 * falls / 4) != 71 or not 4 * (4 - falls) < LIMITS["NH4HCO3"] < 16:
        faults.append("the lab says 2.86 mol, 71 percent, and that the second salt stays")


if len(sys.argv) != 2:
    sys.exit(__doc__)
if sys.argv[1] != "--check":
    look(sys.argv[1])
check()
for line in faults:
    print("fault:", line)
print("faults:", len(faults))
sys.exit(bool(faults))
