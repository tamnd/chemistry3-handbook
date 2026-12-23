#!/usr/bin/env python3
"""The measured curves of energy against turn angle of ethane and butane: read two pages of the NIST CCCBDB, and check them.

usage:
  python fetch.py --check   check the numbers, without the network
  python fetch.py FOLDER    get the pages into FOLDER (or read them, if they are there), write extract/curves.csv, and check
"""

import csv
import html
import math
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://cccbdb.nist.gov/exprotbar2x.asp?casno={}&ti=1"
PAGES = {"ethane": "74840", "butane": "106978"}
TERMS = {"ethane": {3: 1024}, "butane": {1: 242, 2: 43, 3: 1146, 4: 40, 5: -6, 6: -36}}    # cm⁻¹, as the pages print them
KJ = 0.01196266                                                                              # one cm⁻¹ in kJ/mol
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def height(name, degrees):
    """The curve of the terms in cm⁻¹. The angle is 0 when the two ends hide each other; the terms count from 180°."""
    a = math.radians(180 - degrees)
    return sum(t / 2 * (1 - math.cos(n * a)) for n, t in TERMS[name].items())


def check():
    with open(os.path.join(HERE, "extract", "curves.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for name in PAGES:
        mine = [(float(r["angle_deg"]), float(r["energy_kJ_mol"]), float(r["energy_per_cm"])) for r in rows if r["molecule"] == name]
        if len(mine) < 25 or mine[0][0] != 0 or mine[-1][0] != 360:
            fault(f"{name}: {len(mine)} points; a full turn has 25 or more")
        for angle, kj, cm in mine:
            if abs(height(name, angle) - cm) > 2.5:                  # the page rounds each of the six terms
                fault(f"{name} at {angle}°: the terms give {height(name, angle):.1f} per cm, and the page has {cm}")
            if abs(cm * KJ - kj) > 0.02:
                fault(f"{name} at {angle}°: {cm} per cm is {cm * KJ:.2f} kJ/mol, and the page has {kj}")
        print(f"{name}: {len(mine)} points, highest {max(e for _, e, _ in mine)} kJ/mol")


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    out = []
    for name, cas in PAGES.items():
        path = os.path.join(folder, f"eb{cas}.html")
        if not os.path.exists(path):
            request = urllib.request.Request(PAGE.format(cas), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(5)
        with open(path, encoding="utf-8", errors="replace") as f:
            plain = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", " ", f.read())))
        body = plain[plain.index("Energy (cm -1 )"):plain.index("Atoms in torsion")]
        for _, angle, kj, cm in re.findall(r"(1) (\d+(?:\.\d)?) (\d+\.\d\d) (\d+)(?= |$)", body):
            out.append((name, angle, kj, cm))
    with open(os.path.join(HERE, "extract", "curves.csv"), "w", newline="", encoding="utf-8") as f:
        csv.writer(f, lineterminator="\n").writerows([("molecule", "angle_deg", "energy_kJ_mol", "energy_per_cm"), *out])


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
