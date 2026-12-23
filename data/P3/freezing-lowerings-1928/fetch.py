"""Fetch the source of the data set freezing-lowerings-1928 and check the numbers.

International Critical Tables of Numerical Data, Physics, Chemistry and Technology, volume IV (1928), page 235 and
pages 257, 258, 262 and 263: "Freezing-point lowerings of aqueous solutions" by R. E. Hall and M. S. Sherrill.

usage:
  python3 -I fetch.py DIR       download the images of the five pages to DIR, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The numbers are typed from the page images. The text layer of this scan is too bad for a program. The images are there
for a person who wants to compare. Date of the first download: 2026-12-23.

The checks:
  * in each table the strength rises, and the lowering itself (the product of the two columns) rises too;
  * sodium chloride: the lowering follows from the osmotic coefficient of Pitzer, Peiper and Busey (1984) at 0 C and
    from the heat of melting of ice, within 1 percent up to 0.7 mol/kg. A stronger brine is much colder than 0 C, and
    there the measured lowering is up to 7 percent smaller;
  * the thinnest solutions of the substances without ions lower the freezing point by 1.83 to 1.88 K for 1 mol/kg;
  * the solubility of salt rises with the temperature, and its first row is the last row of the lowerings.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

ITEM = "https://archive.org/download/international-critical-tables_1928_4/page/"
PAGES = {235: "n248", 257: "n270", 258: "n271", 262: "n275", 263: "n276"}
HERE = os.path.dirname(os.path.abspath(__file__))
R, T0, M = 8.314462618, 273.15, 0.018015268
MELT, DCP = 6008.0, 38.07                # J/mol and J/(mol K): ice and water at 0 C
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def salt_lowering(m):
    """The lowering of the freezing point by m mol of NaCl in 1 kg of water, from the osmotic coefficient at 0 C."""
    s = math.sqrt(m)
    phi = 1 - 0.3767 * s / (1 + 1.2 * s) + m * (0.0493 + 0.2462 * math.exp(-2 * s)) + 2 * m * m * 2.58e-3
    want, lo, hi = -2 * m * phi * M, 200.0, T0
    for _ in range(60):
        t = (lo + hi) / 2
        got = (MELT - DCP * T0) / R * (1 / T0 - 1 / t) + DCP / R * math.log(t / T0)
        lo, hi = (t, hi) if got < want else (lo, t)
    return T0 - lo


def check():
    rows = table("lowerings")
    for solute in dict.fromkeys(r["solute"] for r in rows):
        run = [(float(r["molality"]), float(r["lowering_per_mole"])) for r in rows if r["solute"] == solute]
        for a, b in zip(run, run[1:]):
            if b[0] <= a[0] or b[0] * b[1] <= a[0] * a[1]:
                fault(f"{solute}, {b[0]}: the strength or the lowering does not rise")
        if solute not in ("NaCl", "CaCl2", "MgCl2", "MgSO4") and not 1.83 <= run[0][1] <= 1.88:
            fault(f"{solute}: the thinnest solution does not give 1.83 to 1.88")
        if solute == "NaCl":
            for m, each in run:
                off = m * each / salt_lowering(m) - 1
                if not (-0.01 if m <= 0.7 else -0.07) <= off <= 0.01:
                    fault(f"NaCl, {m}: {100 * off:.1f} percent from the osmotic coefficient")
            last = run[-1]
    sol = table("salt-solubility")
    points = [(float(r["t_C"]), float(r["molality"])) for r in sol if r["t_C"] != "0"]
    if any(b[0] <= a[0] or b[1] < a[1] for a, b in zip(points, points[1:])):
        fault("the solubility of salt does not rise")
    if points[0][1] != last[0] or abs(points[0][0] + last[0] * last[1]) > 0.05:
        fault("the two tables do not have the same lowest point")
    m = points[0][1]
    print(f"{len(rows)} lowerings and {len(sol)} solubilities; ice and salt end at {points[0][0]} C with "
          f"{100 * m * 58.443 / (1000 + m * 58.443):.1f} percent of salt")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for leaf in PAGES.values():
        name = leaf + "_w2400.jpg"
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(ITEM + name, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                print(f"note: {name} is not the image that was read for this data set; compare the table by eye")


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
