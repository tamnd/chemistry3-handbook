#!/usr/bin/env python3
"""The crust of the continents and the CI chondrite, element by element.

usage:
  python3 -I fetch.py --download DIR   get both PDF files into DIR, after a look at the robots.txt of each host
  python3 -I fetch.py --check [DIR]    check the typed numbers; with DIR also against the text of both files,
                                       made with: pdftotext -layout crust.pdf crust.txt (and the same for chondrite.pdf)

Without DIR the check needs no network. It asks whether the shares add up, and whether the ppm of the chondrite and its
logarithms, which stand in different columns of the source, say the same.
"""

import csv
import math
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = (("crust.pdf", "https://pubs.usgs.gov/pp/0440d/report.pdf"),
         ("chondrite.pdf", "https://ntrs.nasa.gov/api/citations/20250008646/downloads/AbundancesLodders.pdf"))
MASS = {"H": 1.008, "He": 4.0026, "Li": 6.94, "C": 12.011, "N": 14.007, "O": 15.999, "Ne": 20.180, "Na": 22.990, "Mg": 24.305, "Al": 26.982,
        "Si": 28.085, "P": 30.974, "S": 32.06, "Cl": 35.45, "Ar": 36.3, "K": 39.098, "Ca": 40.078, "Ti": 47.867, "Cr": 51.996, "Mn": 54.938,
        "Fe": 55.845, "Co": 58.933, "Ni": 58.693, "Cu": 63.546, "Zn": 65.38, "Rb": 85.468, "Sr": 87.62, "Ag": 107.87, "Sn": 118.71,
        "Ba": 137.327, "W": 183.84, "Au": 196.967, "Pb": 207.2, "U": 238.03}
# Argon is the old argon of the chondrite (36 and 38), without the argon 40 that potassium makes.
PERCENT = ("O", "Na", "Mg", "Al", "Si", "K", "Ca", "Ti", "Fe", "Mn")


def download(folder):
    for name, url in FILES:
        host = urllib.parse.urlsplit(url)
        robots = urllib.robotparser.RobotFileParser(f"{host.scheme}://{host.netloc}/robots.txt")
        robots.read()
        if not robots.can_fetch("*", url):
            sys.exit(f"robots.txt does not allow {url}")
        with urllib.request.urlopen(url, timeout=120) as r, open(os.path.join(folder, name), "wb") as f:
            f.write(r.read())
        time.sleep(3)


def rows():
    with open(os.path.join(HERE, "extract", "crust-and-chondrite.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def inside(table):
    """The checks that need no source."""
    bad = []
    crust = sum(float(r["crust_ppm"]) for r in table if r["crust_ppm"]) / 1e4
    if not 99 < crust < 100.5:
        bad.append(f"the crust adds up to {crust:.2f} percent")
    stone = sum(float(r["chondrite_ppm"]) for r in table) / 1e4
    if not 99 < stone < 101:
        bad.append(f"the chondrite adds up to {stone:.2f} percent")
    si = next(r for r in table if r["symbol"] == "Si")
    shift = float(si["a_chondrite"]) - math.log10(float(si["chondrite_ppm"]) / MASS["Si"])
    for r in table:
        if r["a_chondrite"] and r["symbol"] in MASS:
            a = math.log10(float(r["chondrite_ppm"]) / MASS[r["symbol"]]) + shift
            if abs(a - float(r["a_chondrite"])) > 0.02:
                bad.append(f"{r['symbol']}: {r['chondrite_ppm']} ppm would be {a:.2f} and not {r['a_chondrite']}")
    return bad


def outside(table, folder):
    """Each number once more in the text of the source."""
    bad = []
    with open(os.path.join(folder, "crust.txt"), encoding="utf-8") as f:
        crust = f.read()
    with open(os.path.join(folder, "chondrite.txt"), encoding="utf-8") as f:
        stone = f.read()
    for r in table:
        s = r["symbol"]
        if r["crust_ppm"]:
            v = float(r["crust_ppm"])
            v = f"{v / 1e4:g}" if s in PERCENT else f"{v:g}"
            v = v[1:] if v.startswith("0.") else v
            if not re.search(rf"(?<!\d){r['z']} [^\n]*?(?<![\d.])0?{re.escape(v)}0*(?![\d])", crust):
                bad.append(f"{s}: {v} is not in the text of the crust")
        v = r["chondrite_ppm"] if float(r["chondrite_ppm"]) > 0.02 else f"{float(r['chondrite_ppm']):.2E}".replace("E-0", "E-")
        if not re.search(rf"\s{re.escape(v)}\s", stone):
            bad.append(f"{s}: {v} is not in the text of the chondrite")
        if r["a_sun"] and not re.search(rf"\s{re.escape(r['a_chondrite'])}\s+[\d.]+\s+{re.escape(r['a_sun'])}\s", stone):
            bad.append(f"{s}: {r['a_chondrite']} and {r['a_sun']} do not stand in one row")
    return bad


def main():
    way, folder = (sys.argv[1:] + ["", ""])[:2]
    if way == "--download" and folder:
        download(folder)
    elif way == "--check":
        bad = inside(rows()) + (outside(rows(), folder) if folder else [])
        print("\n".join(bad) or "the numbers fit together")
        sys.exit(1 if bad else 0)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
