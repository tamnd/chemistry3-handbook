#!/usr/bin/env python3
"""Sunlight on the ground in bands of 10 nm from 280 to 1200 nm: its power and its photons.

usage:
  python3 -I fetch.py DIR       get the spectrum into DIR and compare the table with it
  python3 -I fetch.py --check   check the table only, without the network
  python3 -I fetch.py --make DIR   write the table again from the file in DIR
"""

import csv
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, "extract", "bands.csv")
SOURCE = "https://raw.githubusercontent.com/pvlib/pvlib-python/2d0ed71e1308293b3081979404f8e90f2f2dde1e/pvlib/data/ASTMG173.csv"
MOLE = 0.119626566  # joules times metres for a mole of photons: Avogadro constant x Planck constant x speed of light


def spectrum(folder):
    out = []
    with open(os.path.join(folder, "ASTMG173.csv"), newline="", encoding="utf-8") as f:
        for r in csv.reader(f):
            try:
                out.append((float(r[0]), float(r[2])))
            except (ValueError, IndexError):
                continue
    return out


def bands(points):
    """Add up the spectrum between its points with straight lines, and put each piece into its band."""
    power, photons = {}, {}
    for (a, ga), (b, gb) in zip(points, points[1:]):
        k = int((a + b) / 2 // 10) * 10
        power[k] = power.get(k, 0.0) + (ga + gb) / 2 * (b - a)
        photons[k] = photons.get(k, 0.0) + (ga * a + gb * b) / 2 * (b - a) * 1e-9 / MOLE * 1e3
    return [(k, k + 10, f"{power[k]:.3f}", f"{photons[k]:.5f}") for k in range(280, 1200, 10)]


def rows():
    with open(TABLE, newline="", encoding="utf-8") as f:
        return [(int(r["from_nm"]), int(r["to_nm"]), r["power_W_m2"], r["photons_mmol_m2_s"]) for r in csv.DictReader(f)]


def check():
    faults, t = [], rows()
    if [r[0] for r in t] != list(range(280, 1200, 10)):
        faults.append("the table does not go from 280 to 1200 nm in steps of 10 nm")
    for a, b, p, n in t:
        mean = MOLE * float(n) * 1e-3 / float(p) * 1e9 if float(p) > 0.01 else (a + b) / 2  # nm
        if not a - 0.5 <= mean <= b + 0.5 and float(p) > 0.01:
            faults.append(f"{a} nm: the power and the photons do not belong together")
    seen = sum(float(r[3]) for r in t if 400 <= r[0] < 700)
    if abs(seen - 1.98) > 0.01:
        faults.append(f"the visible photons add up to {seen:.3f} mmol")
    for x in faults:
        print("fault:", x)
    print(f"{len(t)} bands")
    return 1 if faults else 0


def get(folder):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "ASTMG173.csv")
    if not os.path.exists(path):
        request = urllib.request.Request(SOURCE, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    return bands(spectrum(folder))


def main(args):
    if args == ["--check"]:
        return check()
    if len(args) == 2 and args[0] == "--make":
        with open(TABLE, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["from_nm", "to_nm", "power_W_m2", "photons_mmol_m2_s"])
            w.writerows(get(args[1]))
        return check()
    if len(args) == 1 and not args[0].startswith("--"):
        same = get(args[0]) == rows()
        print("the table and the source agree" if same else "fault: the table and the source differ")
        return check() or (0 if same else 1)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
