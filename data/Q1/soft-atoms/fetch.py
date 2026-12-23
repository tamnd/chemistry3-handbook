"""Fetch the two tables of the data set soft-atoms and check the numbers.

The polarizability of ten atoms is from the page "List of experimental polarizabilities" of the Computational Chemistry
Comparison and Benchmark Database (CCCBDB), NIST Standard Reference Database 101, https://cccbdb.nist.gov/pollistx.asp.
The first ionization energies are from the form "ionization energies" of the NIST Atomic Spectra Database,
https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html. No script reads them: --check compares the main results.

usage:
  python3 -I fetch.py DIR       download the page of the CCCBDB to DIR, compare the ten values, and write the ten rows
                                to DIR/rows.txt
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-23.
"""

import csv
import html
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://cccbdb.nist.gov/pollistx.asp"

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows():
    with open(os.path.join(HERE, "extract", "atoms.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    table = rows()
    if len(table) != 10 or len({r["atom"] for r in table}) != 10:
        fault(f"{len(table)} rows, want 10 different atoms")
    x = [math.log(float(r["ionization_energy_eV"])) for r in table]
    y = [math.log(float(r["polarizability_A3"])) for r in table]
    mx, my = sum(x) / len(x), sum(y) / len(y)
    slope = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    if abs(slope + 2.94) > 0.01:
        fault(f"slope {slope:.3f}, want -2.94")
    hydrogen = float(next(r["polarizability_A3"] for r in table if r["atom"] == "H"))
    theory = 4.5 * 0.529177211**3
    if abs(hydrogen - theory) > 0.0005:
        fault(f"hydrogen {hydrogen}, the theory gives {theory:.4f}")
    hard = [r["atom"] for r in sorted(table, key=lambda r: float(r["polarizability_A3"]))]
    loose = [r["atom"] for r in sorted(table, key=lambda r: -float(r["ionization_energy_eV"]))]
    print(f"10 atoms, slope {slope:.2f}; hard to soft {' '.join(hard)}; by the ionization energy {' '.join(loose)}")


def compare(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "polarizabilities.html")
    if not os.path.exists(path):
        request = urllib.request.Request(PAGE, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as reply, open(path, "wb") as f:
            f.write(reply.read())
    with open(path, encoding="latin-1") as f:
        text = f.read()
    found = {}
    for row in re.findall(r"(?is)<tr[^>]*>(.*?)</tr>", text):
        cells = [" ".join(html.unescape(re.sub("<[^>]+>", " ", c)).split()) for c in re.findall(r"(?is)<t[dh][^>]*>(.*?)(?=<t[dh]|$)", row)]
        if len(cells) > 5 and cells[1].endswith(" atom"):
            found[cells[0]] = (cells[4], cells[5])
    lines = []
    for r in rows():
        value, label = found.get(r["atom"], ("0", ""))
        if float(value) != float(r["polarizability_A3"]) or label != r["label_of_source"]:
            fault(f"{r['atom']}: the page has {value} {label}, the table {r['polarizability_A3']} {r['label_of_source']}")
        lines.append(f"{r['atom']} {value} {label}\n")
    with open(os.path.join(out, "rows.txt"), "w", encoding="utf-8") as f:
        f.write("".join(lines))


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
