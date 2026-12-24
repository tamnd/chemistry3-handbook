#!/usr/bin/env python3
"""Heats of formation of gases at 298 K for Chapter 2 of volume O3: read the pages of the NIST Chemistry WebBook, and check.

usage:
  python fetch.py --check   check the numbers, without the network
  python fetch.py FOLDER    get the pages into FOLDER (or read them, if they are there), write the files of extract/ from
                            them, and check the numbers. Five seconds between two pages.
"""

import csv
import html
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://webbook.nist.gov/cgi/cbook.cgi?ID=C{}&Units=SI&Mask={}"
CHAINS = {"ethane": 74840, "propane": 74986, "butane": 106978, "pentane": 109660, "hexane": 110543, "heptane": 142825,
          "octane": 111659, "decane": 124185}
BRANCHED = {"2-methylpropane": 75285, "2-methylbutane": 78784, "2-methylpentane": 107835, "2-methylhexane": 591764,
            "2-2-dimethylpropane": 463821, "2-2-dimethylbutane": 75832, "2-2-dimethylpentane": 590352,
            "2-2-dimethylhexane": 590738, "2-3-dimethylbutane": 79298, "2-2-3-3-tetramethylbutane": 594821}
RINGS = {"cyclopropane": 75194, "cyclopentane": 287923, "cyclohexane": 110827, "cyclooctane": 292648}
CAGES = {"bicyclo-1-1-0-butane": 157335, "bicyclo-2-1-0-pentane": 185944, "bicyclo-3-1-0-hexane": 285585,
         "bicyclo-4-1-0-heptane": 286088, "spiropentane": 157404, "bicyclo-2-2-1-heptane": 279232, "trans-decalin": 493027}
RADICALS = {"methyl": 2229074, "methylene": 2465567, "methylidyne": 3315375, "ethyl": 2025561, "isopropyl": 2025550,
            "tert-butyl": 1605738, "benzyl": 2154565, "phenyl": 2396012, "methane": 74828, "benzene": 71432, "toluene": 108883}
WATER = {"water": 7732185, "hydroxyl": 3352576, "oxygen-atom": 17778802}
GASES = {**CHAINS, **BRANCHED, **RINGS, **CAGES, **RADICALS, **WATER}
LIQUIDS = {"cyclobutane": 287230, "cycloheptane": 291645, "cyclononane": 293550}   # gas from the liquid and the vaporization
HEAD = ("molecule", "quantity", "value_kJ_mol", "error_kJ_mol", "method", "reference")
STEP = -20.7                      # one more CH2 in an open chain, kJ/mol
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    gases, liquids = rows("gases.csv"), rows("liquids.csv")
    if {r["molecule"] for r in gases} != set(GASES) or {r["molecule"] for r in liquids} != set(LIQUIDS):
        fault("a molecule is missing, or there is one too many")
    first = {}
    for name in GASES:
        values = [float(r["value_kJ_mol"]) for r in gases if r["molecule"] == name]
        first[name] = values[0]
        print(f"{name}: {len(values)} values, from {min(values):.1f} to {max(values):.1f} kJ/mol")
    n = [0, 1, 2, 3, 4, 5, 6, 8]
    y = [first[m] for m in CHAINS]
    mx, my = sum(n) / 8, sum(y) / 8
    step = sum((a - mx) * (b - my) for a, b in zip(n, y)) / sum((a - mx) ** 2 for a in n)
    print(f"one more CH2 in an open chain: {step:.2f} kJ/mol")
    if abs(step - STEP) > 0.05:
        fault("the step of the chain is not the step of the book")
    six = [float(r["value_kJ_mol"]) for r in gases if r["molecule"] == "cyclohexane"]
    three = [float(r["value_kJ_mol"]) for r in gases if r["molecule"] == "cyclopropane"]
    if not 110 < max(three) - 3 * STEP < 120 or not -3 < min(six) - 6 * STEP < 3:
        fault("the strain of the ring of three or of six is far from the book")
    for name in LIQUIDS:
        got = {q: [float(r["value_kJ_mol"]) for r in liquids if r["molecule"] == name and r["quantity"] == q]
               for q in ("formation of the liquid", "vaporization")}
        if not all(got.values()):
            fault(f"{name}: the liquid or the vaporization is missing")
            continue
        low, high = (f(got["formation of the liquid"]) + f(got["vaporization"]) for f in (min, max))
        print(f"{name}: the gas from the liquid, from {low:.1f} to {high:.1f} kJ/mol")


def page(folder, name, cas, mask):
    path = os.path.join(folder, f"{name}-{mask}.html" if mask != 1 else f"{name}.html")
    if not os.path.exists(path):
        request = urllib.request.Request(PAGE.format(cas, mask), headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
        time.sleep(5)
    with open(path, encoding="utf-8") as f:
        return f.read()


def name_of(source):
    """The first author and the year. The page writes one name without its last letter."""
    return source.replace("Heikkil,", "Heikkilä,")


def table(text, quantity):
    """The rows of one quantity: value, error, method and reference."""
    for row in re.findall(r'<tr[^>]*>(.*?)</tr>', text, re.S):
        cells = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", "", c))).strip()
                 for c in re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)]
        if len(cells) > 4 and cells[0] == quantity and cells[2] == "kJ/mol":
            value, _, error = cells[1].partition("±")
            who = cells[5].split(";")[0] if cells[4] == "N/A" else cells[4]
            yield value.strip().rstrip("."), error.strip().rstrip("."), cells[3], name_of(who)


def burnt(text):
    """The heat of formation that the WebBook computes from a heat of combustion of the liquid."""
    for row in re.findall(r'<tr class="exp">(.*?)</tr>', text, re.S):
        plain = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", " ", row)))
        if "Δ c H° liquid" in plain and (found := re.search(r"Δ f Hº liquid = (-?[\d.]+) kJ/mol", plain)):
            source = re.search(r"</td><td[^>]*><a href=\"#ref[^>]*>(.*?)</a>", row)[1]
            yield found[1].rstrip("."), "", "from the combustion", name_of(html.unescape(source))


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    gases = [(name, "formation of the gas", *row) for name, cas in GASES.items()
             for row in table(page(folder, name, cas, 1), "ΔfH°gas")]
    liquids = []
    for name, cas in LIQUIDS.items():
        liquids += [(name, "formation of the liquid", *row) for row in table(page(folder, name, cas, 2), "ΔfH°liquid")]
        liquids += [(name, "formation of the liquid", *row) for row in burnt(page(folder, name, cas, 2))]
        liquids += [(name, "vaporization", *row) for row in table(page(folder, name, cas, 4), "ΔvapH°")]
    for name, body in (("gases.csv", gases), ("liquids.csv", liquids)):
        with open(os.path.join(HERE, "extract", name), "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows([HEAD, *body])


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
