"""Read the source page of the data set lipid-ladder again and check the table.

The table has ten of the substances that Anne Walter and John Gutknecht measured in 1986. BioNumbers shows their Table 1 as a picture (BNID 110816),
so the numbers were typed by hand and no program can read them from the page. The check computes the molar masses from the formulas, the quotients P/K
and the two counts of swaps that the chapter prints.

usage:
  python3 -I fetch.py DIR       download the page to DIR, look for the title of the paper in it, then check
  python3 -I fetch.py --check   check the table only, without the network
"""

import csv
import hashlib
import itertools
import os
import re
import sys
import urllib.request

URL = "https://bionumbers.hms.harvard.edu/bionumber.aspx?id=110816"
HERE = os.path.dirname(os.path.abspath(__file__))
MASS = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999}
TITLE = "Permeability of small nonelectrolytes through lipid bilayer membranes"

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def mass(formula):
    return sum(MASS[el] * int(n or 1) for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula))


def swaps(rows, key):
    """How many swaps of neighbours bring the order by `key` into the order by permeability, the largest first."""
    order = [r["p"] for r in sorted(rows, key=key)]
    return sum(1 for a, b in itertools.combinations(order, 2) if a < b)


def check():
    with open(os.path.join(HERE, "extract", "permeability.csv"), encoding="utf-8") as f:
        raw = list(csv.DictReader(f))
    rows = [{"name": r["substance"], "m": float(r["molar_mass_g_per_mol"]), "p": float(r["permeability_cm_per_s"]),
             "k": float(r["partition_hexadecane_water"]), "formula": r["formula"]} for r in raw]
    if len(rows) != 10 or len({r["name"] for r in rows}) != 10:
        fault("the table does not have ten substances")
    for r in rows:
        if abs(mass(r["formula"]) - r["m"]) > 0.02:
            fault(f"{r['name']}: the molar mass is {mass(r['formula']):.2f} and not {r['m']}")
    if [r["m"] for r in rows] != sorted(r["m"] for r in rows):
        fault("the rows are not in the order of the mass")
    size, oil = swaps(rows, lambda r: r["m"]), swaps(rows, lambda r: -r["k"])
    if (size, oil) != (27, 3):
        fault(f"the swaps are {size} by size and {oil} by oil, and not 27 and 3")
    quotient = {r["name"]: r["p"] / r["k"] for r in rows}
    others = [q for name, q in quotient.items() if name not in ("water", "ammonia")]
    if (round(quotient["water"]), round(quotient["ammonia"])) != (81, 59) or not (2.5 < min(others) and max(others) < 15.5):
        fault("the quotients P/K are not those of the chapter")
    print(f"10 substances, {size} swaps by size, {oil} by oil, P/K from {min(others):.1f} to {max(others):.1f}, water {quotient['water']:.0f}, "
          f"ammonia {quotient['ammonia']:.0f}: " + ("good" if not faults else "not good"))


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    path = os.path.join(out, "bnid-110816.html")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        text = f.read()
    if hashlib.sha256(text).hexdigest() != want.get("bnid-110816.html"):
        print("note: the page is not the page of 2026-12-24")
    if TITLE not in text.decode("utf-8", "replace"):
        fault("the page does not name the paper")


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
