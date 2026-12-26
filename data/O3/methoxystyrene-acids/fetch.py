#!/usr/bin/env python3
"""Rate constants of three alpha-methoxystyrenes with five acids for Chapter 12 of volume O3.

usage:
  python fetch.py --check   check the two typed copies and compute the slopes again, without the network
  python fetch.py PAGE      the same, and compare each number with Table 1 of the page of the author manuscript (PMC2615229),
                            which you saved as a file

The table was typed by hand, twice. The page itself is not kept here.
"""

import csv
import html
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
COLUMNS = {"k_methoxy_L_per_mol_s": (0.67, 0.04), "k_plain_L_per_mol_s": (0.74, 0.03), "k_nitro_L_per_mol_s": (0.78, 0.03)}
PRINTED = {"ethanoic": "CH3CO2H", "methoxyethanoic": "CH3OCH2CO2H", "chloroethanoic": "ClCH2CO2H", "cyanoethanoic": "NCCH2CO2H",
           "dichloroethanoic": "Cl2CHCO2H", "oxonium": "H3O+"}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(*name):
    with open(os.path.join(HERE, *name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def line(x, y):
    """The least-squares line: slope, start, and the standard error of the slope."""
    n, mx, my = len(x), sum(x) / len(x), sum(y) / len(y)
    sxx = sum((a - mx) ** 2 for a in x)
    b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sxx
    a0 = my - b * mx
    return b, a0, math.sqrt(sum((c - a0 - b * a) ** 2 for a, c in zip(x, y)) / (n - 2) / sxx)


def check():
    table = rows("extract", "rates.csv")
    if table != rows("typed-again", "rates.csv"):
        fault("the two typed copies are not the same")
    if [r["acid"] for r in table] != list(PRINTED):
        fault("an acid is missing, or there is one too many")
    for name, (alpha, error) in COLUMNS.items():
        used = [r for r in table if r["pKa"]]
        b, start, se = line([float(r["pKa"]) for r in used], [math.log10(float(r[name])) for r in used])
        print(f"{name}: alpha {-b:.3f} +- {se:.3f}, start {start:.3f}, {len(used)} acids; the paper has {alpha} +- {error}")
        if abs(-b - alpha) > 0.01:
            fault(f"{name}: the slope {-b:.3f} is not the one of the paper")
    return table


def numbers(cell):
    cell = cell.replace("×10", " × 10").replace("−", "-")
    m = re.match(r"\s*([\d.]+)(?:\s*±\s*[\d.]+)?(?:\s*×\s*10\s*(-\d+))?", cell)
    return float(m.group(1)) * 10 ** int(m.group(2) or 0)


def compare(path, table):
    with open(path, encoding="utf-8", errors="replace") as f:
        page = f.read()
    seen = {}
    for tr in re.findall(r"<tr.*?</tr>", page, flags=re.S):
        cells = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", "", td))).strip() for td in re.findall(r"<t[dh].*?</t[dh]>", tr, flags=re.S)]
        for name, printed in PRINTED.items():
            if len(cells) == 5 and cells[0].replace(" ", "").startswith(printed):
                seen[name] = [numbers(c) for c in cells[1:4]]
    for r in table:
        typed = [float(r[k]) for k in COLUMNS]
        if r["acid"] not in seen or any(abs(a - b) > 1e-9 * b for a, b in zip(typed, seen[r["acid"]])):
            fault(f"{r['acid']}: typed {typed}, page {seen.get(r['acid'])}")
    print(f"{len(seen)} rows of the page read")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    typed = check()
    if sys.argv[1] != "--check":
        compare(sys.argv[1], typed)
    sys.exit(1 if faults else 0)
