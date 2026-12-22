"""Fetch the pages of the data set bond-lengths-18 and check the numbers.

Eighteen measured bond lengths of small molecules in the gas. Seventeen are single values from the pages "experimental
geometry" of the Computational Chemistry Comparison and Benchmark Database (CCCBDB), NIST Standard Reference Database 101,
https://cccbdb.nist.gov/, one page for each molecule. The one of hydrogen peroxide is from D. Herberth, T. F. Giesen and
K. M. T. Yamada, arXiv:2105.09186, Table 5, and no script reads it.

usage:
  python3 -I fetch.py DIR       download the pages to DIR, 5 seconds between two requests, compare all
                                values, and write the parts with the numbers to DIR/pages.txt
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-22.
"""

import csv
import html
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://cccbdb.nist.gov/expgeom2x.asp?casno={}&charge=0"
OUTER = {"H": 1, "C": 4, "N": 5, "O": 6}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows():
    with open(os.path.join(HERE, "extract", "lengths.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def atoms(formula):
    """The atoms of a formula, also when it names one element twice: NH2OH gives H 3, N 1, O 1."""
    count = {}
    for s, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        count[s] = count.get(s, 0) + int(n or 1)
    return count


def shared_pairs(formula):
    """(places - electrons) / 2, the count of the chapter."""
    return sum(n * ((2 if s == "H" else 8) - OUTER[s]) for s, n in atoms(formula).items()) / 2


def check():
    table = rows()
    if len(table) != 18 or len({(r["formula"], r["bond"]) for r in table}) != 18:
        fault(f"{len(table)} rows, want 18 different bonds")
    couples = {}
    for r in table:
        couples.setdefault(r["bond"], []).append((float(r["pairs"]), float(r["length_pm"]), r["formula"]))
        if not 105 < float(r["length_pm"]) < 160:
            fault(f"{r['formula']}: {r['length_pm']} pm")
        # all shared pairs of the molecule: those between the heavy atoms and one for each H
        hydrogens = sum(int(n or 1) for n in re.findall(r"H(\d*)", r["formula"]))
        heavy = shared_pairs(r["formula"]) - hydrogens
        here = sum(float(x["pairs"]) * int(x["times"]) for x in table if x["formula"] == r["formula"])
        if r["formula"] != "NO2" and abs(here - heavy) > 1e-9:
            fault(f"{r['formula']}: {here} pairs in the table, {heavy} by the count")
    # The main results of the lab.
    off = {}
    for bond, items in couples.items():
        items.sort()
        single = [d for n, d, _ in items if n == 1]
        if len(single) != 1:
            fault(f"{bond}: {len(single)} single bonds")
        if bond != "NO":
            for (n1, d1, f1), (n2, d2, f2) in zip(items, items[1:]):
                if n2 > n1 and d2 >= d1:
                    fault(f"{bond}: {f2} has more pairs than {f1} and is not shorter")
        for n, d, _ in items:
            if n > 1:
                off.setdefault((bond == "NO", n), []).append(round(single[0] - d, 1))
    mean = {k: round(sum(v) / len(v), 1) for k, v in off.items()}
    want = {(False, 1.5): 15.7, (False, 2.0): 23.2, (False, 2.5): 31.8, (False, 3.0): 32.7, (True, 1.5): 26.4, (True, 2.0): 24.4}
    for k, v in want.items():
        if abs(mean.get(k, 0) - v) > 0.11:
            fault(f"mean shortening {k}: {mean.get(k)}, want {v}")
    print(f"{len(table)} bonds of {len(couples)} couples; shortening in pm:", {f"{'N-O ' if k[0] else ''}{k[1]}": off[k] for k in sorted(off)})


def compare(out):
    os.makedirs(out, exist_ok=True)
    parts = []
    for r in rows():
        if r["source"] != "nistgeometry2022":
            continue
        path = os.path.join(out, f"{r['formula']}.html")
        if not os.path.exists(path):
            request = urllib.request.Request(PAGE.format(r["cas"].replace("-", "")), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as reply, open(path, "wb") as f:
                f.write(reply.read())
            time.sleep(5)
        with open(path, encoding="utf-8", errors="replace") as f:
            text = " ".join(html.unescape(re.sub("<[^>]*>", " ", f.read())).split())
        found = [round(100 * float(x), 1) for x in re.findall(rf"\br{r['bond']} (\d\.\d+)", text)]
        if float(r["length_pm"]) not in found:
            fault(f"{r['formula']}: the page has {found} for {r['bond']}, the table {r['length_pm']}")
        # An unknown CAS number gives the page of another molecule, so the formula on the page must be the right one.
        name = re.search(r"Calculated geometries for ([A-Za-z0-9 ]+)\(", text)
        if not name or atoms(name.group(1).replace(" ", "")) != atoms(r["formula"]):
            fault(f"{r['formula']}: the page is the one of {name and name.group(1)}")
        part = f"{r['formula']}: {text[text.index('Internal coordinates') : text.index('Calculated geometries for')]}\n"
        if part not in parts:
            parts.append(part)
    # A page changes a little with each download, in the lines round the numbers. The part with the numbers stays, and SHA256SUMS holds its checksum.
    with open(os.path.join(out, "pages.txt"), "w", encoding="utf-8") as f:
        f.write("".join(parts))


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args != ["--check"]:
        compare(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
