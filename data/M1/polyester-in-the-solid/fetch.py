#!/usr/bin/env python3
"""A polyester that grows in the solid: Table 1 of Kasmi and others, Polymers 2017, 9, 607.

usage:
  python3 -I fetch.py DIR       download the page of the paper to DIR and compare its Table 1 with the file, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://www.mdpi.com/2073-4360/9/11/607"
# One repeat unit of PEF, C8H6O5, from the atomic weights, in g/mol.
REPEAT = 8 * 12.011 + 6 * 1.008 + 5 * 15.999
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder):
    with open(os.path.join(HERE, folder, "molar-mass.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("extract")
    if len(rows) != 39:
        fault(f"{len(rows)} rows and not 39")
    if rows != table("typed-again"):
        fault("the two typings differ")
    for r in rows:
        mass, name = int(r["Mn_g_per_mol"]), " ".join((r["catalyst"], r["t_C"], r["time_h"]))
        # The printed numbers of repeat units are the mass divided by 183 with the decimals cut off.
        if mass // 183 != int(r["repeat_units_printed"]):
            fault(f"{name}: {mass / 183:.2f} repeat units, and the table prints {r['repeat_units_printed']}")
        # Each mass is the formula of the paper for a viscosity with two decimals.
        eta = round((mass / 3.29e4) ** (1 / 1.54), 2)
        if abs(3.29e4 * eta**1.54 - mass) > 1:
            fault(f"{name}: no viscosity with two decimals gives {mass}")
    ends = {(r["catalyst"], r["t_C"]): int(r["Mn_g_per_mol"]) / REPEAT * 2 for r in rows if r["time_h"] in ("0", "5")}
    print(f"TIS: {ends['TIS', '']:.1f} units at the start and {ends['TIS', '205']:.1f} after five hours at 205 C")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "polym9110607.html")
    if not os.path.exists(path):
        request = urllib.request.Request(PAGE, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    start = text.index("<table")
    words = html.unescape(re.sub(r"<[^>]+>", " ", text[start : text.index("</table>", start)]))
    found = [(int(m.replace(",", "")), int(n)) for m, n in re.findall(r"([\d,]+) \((\d+)\)", words)]
    if found != [(int(r["Mn_g_per_mol"]), int(r["repeat_units_printed"])) for r in table("extract")]:
        fault("the first table of the page has other numbers; compare them by eye")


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
