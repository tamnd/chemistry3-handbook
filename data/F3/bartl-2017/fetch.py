#!/usr/bin/env python3
"""Two spheres of silicon-28 and the Avogadro constant: get the page of the paper, and check the numbers.

G. Bartl and co-authors, "A new 28Si single crystal: counting the atoms for the new kilogram definition", Metrologia 54, 693 (2017).

The page of the journal is another file each time, because it has things in it that change, so the program compares the numbers and not
the checksum. The journal sometimes answers a program with a question for a person. Then save the page with a browser as
aa7820.html in DIR and start the program again.

usage:
  python3 -I fetch.py DIR       get the page into DIR and look for each number in its tables, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import html
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {
    "aa7820.html": "https://iopscience.iop.org/article/10.1088/1681-7575/aa7820",
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def page_cells(path):
    """All cells of the tables of the page, without spaces."""
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    cells = re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", text, re.S)
    return {re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", c))) for c in cells}


def short(value, uncertainty):
    """The short form of the paper, 6.022140513(138)."""
    digits = len(value.split(".")[1])
    return f"{value}({round(float(uncertainty) * 10 ** digits)})"


def printed():
    out = [short(r["value"], r["standard_uncertainty"]) for r in table("spheres")]
    out += [short(r["value_1e23_per_mol"], r["standard_uncertainty_1e23_per_mol"]) for r in table("avogadro")]
    out += [v for r in table("budget") for k, v in r.items() if k != "part"]
    return out


def check():
    found = {}
    for r in table("spheres"):
        found.setdefault((r["sphere"], r["laboratory"]), {})[r["quantity"]] = (float(r["value"]), float(r["standard_uncertainty"]))
    budget = {r["part"]: r for r in table("budget")}
    for (sphere, lab), q in found.items():
        density = 1000 * q["mass"][0] / q["volume"][0]                              # kg/m^3
        if abs(density - q["density"][0]) > 0.000004:
            fault(f"{sphere}, {lab}: mass by volume is {density:.6f} and not {q['density'][0]}")
        # eight atoms in a cell: N_A = 8 M / (a^3 rho), in 10^23 per mol
        edge = q["cell_edge"][0] * 1e-12
        avogadro = 8 * q["molar_mass"][0] * 1e-3 / (edge ** 3 * q["density"][0]) / 1e23
        if abs(avogadro - q["avogadro_constant"][0]) > 0.00000003:
            fault(f"{sphere}, {lab}: the four numbers give {avogadro:.9f} and not {q['avogadro_constant'][0]}")
        column = f"{sphere}_{lab}_ppb"
        total = math.sqrt(sum(float(r[column]) ** 2 for part, r in budget.items() if part != "total"))
        if abs(total - float(budget["total"][column])) > 0.3:       # the paper adds with more digits than it prints
            fault(f"{column}: the parts add as squares to {total:.2f} and not {budget['total'][column]}")
        relative = q["avogadro_constant"][1] / q["avogadro_constant"][0] * 1e9
        if abs(relative - float(budget["total"][column])) > 0.1:
            fault(f"{column}: the uncertainty of the constant is {relative:.1f}")
        print(f"{sphere}, {lab}: N_A {avogadro:.9f}, printed {q['avogadro_constant'][0]}; total {total:.1f}, printed {budget['total'][column]}")
    for r in table("avogadro"):
        relative = 1e9 * float(r["standard_uncertainty_1e23_per_mol"]) / float(r["value_1e23_per_mol"])
        if abs(relative - float(r["relative_uncertainty_ppb"])) > 1.2:
            fault(f"{r['name']}: the relative uncertainty is {relative:.1f} and not {r['relative_uncertainty_ppb']}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        cells = page_cells(path)
        for number in printed():
            if number not in cells:
                fault(f"{number} is in no table of {name}")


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
