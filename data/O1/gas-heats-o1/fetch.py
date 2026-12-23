#!/usr/bin/env python3
"""Heats of formation of gases at 298 K for volume O1: read the pages of the NIST Chemistry WebBook, and check the numbers.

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
GASES = {
    "ethane": 74840, "propane": 74986, "butane": 106978, "2-methylpropane": 75285, "pentane": 109660, "hexane": 110543,
    "ethene": 74851, "propene": 115071, "but-1-ene": 106989, "cis-but-2-ene": 590181, "trans-but-2-ene": 624646,
    "2-methylpropene": 115117, "buta-1-3-diene": 106990, "penta-1-4-diene": 591935, "ethyne": 74862,
    "cyclopropane": 75194, "cyclopentane": 287923, "cyclohexane": 110827, "cyclooctane": 292648, "oxirane": 75218,
    "oxolane": 109999, "methoxymethane": 115106, "ethoxyethane": 60297, "ethanol": 64175, "1-bromopropane": 106945,
    "2-bromopropane": 75263, "hydrogen-bromide": 10035106}
LIQUIDS = {"cyclobutane": 287230, "cycloheptane": 291645}      # no measured value for the gas: liquid + vaporization
HEAD = ("molecule", "quantity", "value_kJ_mol", "error_kJ_mol", "method", "reference")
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
    for name in GASES:
        values = [float(r["value_kJ_mol"]) for r in gases if r["molecule"] == name]
        print(f"{name}: {len(values)} values, from {min(values):.1f} to {max(values):.1f} kJ/mol")
    line = [next(float(r["value_kJ_mol"]) for r in gases if r["molecule"] == m) for m in ("ethane", "propane", "butane", "pentane")]
    for a, b in zip(line, line[1:]):
        if not 20.5 < a - b < 21.5:
            fault(f"one more CH2 in an open chain changes the heat by {b - a:.1f} kJ/mol")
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
