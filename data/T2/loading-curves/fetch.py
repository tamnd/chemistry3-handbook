"""Fetch the source of the data set loading-curves and check the numbers.

D. Büchner and R. Pini, "Unary and Binary Dynamic Column Breakthrough Experiments with Carbon Dioxide and Nitrogen Imaged by X-ray
Computed Tomography", Langmuir 42 (21), 14716-14732 (2026), doi:10.1021/acs.langmuir.6c00250, licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR           download the article to DIR, read its table of parameters, compare it with the extract, then check
  python3 -I fetch.py --check       check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write the file in extract/ from the table

The address is the article in PubMed Central, PMC13235649. Date of the first download: 2026-12-26.

The checks: there are four pairs of a solid and a gas, each has two sites, and with the parameters a kilogram of zeolite 13X holds
4.2 to 4.3 mol of carbon dioxide at 294.15 K and 1 bar, as the article says.
"""

import csv
import html
import math
import os
import re
import sys
import urllib.request

URL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC13235649/"
PAGE = "PMC13235649.html"
HERE = os.path.dirname(os.path.abspath(__file__))
CURVES = os.path.join(HERE, "extract", "curves.csv")
HEAD = "solid,gas,site,q_mol_per_kg,b0_m3_per_mol,dU_J_per_mol"
R = 8.314462618

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def number(text):
    """A number of the table as the text of a CSV file: '3.588 × 10-7', where the paper has a long dash, gives 3.588e-7."""
    text = text.replace("\xa0", " ").replace("\u2013", "-").replace("−", "-")
    text = re.sub(r"\s*×\s*10\s*", "e", text)
    return text.replace(" ", "")


def read_article(path):
    """The extract as text."""
    with open(path, encoding="utf-8") as f:
        page = f.read()
    for table in re.findall(r"<table.*?</table>", page, re.S):
        rows = [
            [html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", row, re.S)]
            for row in re.findall(r"<tr[^>]*>(.*?)</tr>", table, re.S)
        ]
        if len(rows) == 13 and rows[0][:2] == ["adsorbent", "parameter"]:
            break
    else:
        raise SystemExit("the table of parameters is not on the page")
    out = [HEAD]
    for first in (1, 7):
        solid, block = rows[first][0], rows[first : first + 6]
        for column, gas in ((2, "CO2"), (3, "N2")):
            v = [number(r[column]) for r in block]
            for site in (1, 2):
                out.append(",".join((solid, gas, str(site), v[site - 1], v[site + 1], v[site + 3])))
    return "\n".join(out) + "\n"


def holds(rows, kelvin, bar):
    """The amount on one kilogram in mol, from the two sites."""
    c = bar * 1e5 / (R * kelvin)
    total = 0.0
    for r in rows:
        b = float(r["b0_m3_per_mol"]) * math.exp(-float(r["dU_J_per_mol"]) / (R * kelvin))
        total += float(r["q_mol_per_kg"]) * b * c / (1 + b * c)
    return total


def check():
    with open(CURVES, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    pairs = {(r["solid"], r["gas"]) for r in rows}
    if len(rows) != 8 or len(pairs) != 4:
        fault(f"{len(rows)} rows and {len(pairs)} pairs, want 8 and 4")
    q = holds([r for r in rows if (r["solid"], r["gas"]) == ("zeolite 13X", "CO2")], 294.15, 0.99)
    if not 4.2 < q < 4.3:
        fault(f"zeolite 13X holds {q:.2f} mol/kg of carbon dioxide at 0.99 bar, and the article has 4.27")
    print(f"8 rows for 4 pairs; zeolite 13X holds {q:.2f} mol of carbon dioxide in a kilogram at 0.99 bar")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PAGE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (compatible; data-fetch/1.0)"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    text = read_article(path)
    if write:
        with open(CURVES, "w", encoding="utf-8") as f:
            f.write(text)
    with open(CURVES, encoding="utf-8") as f:
        if f.read() != text:
            fault("curves.csv is not what the article has")


def main(args):
    write = args[:1] == ["--write"]
    if write:
        args = args[1:]
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
