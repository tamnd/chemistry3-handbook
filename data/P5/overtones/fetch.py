"""Fetch the line lists behind the data set overtones and make the sums again.

The lists are on the site of ExoMol, https://www.exomol.com. They stay in the folder DIR of the reader and never come
into the repository.

usage:
  python3 -I fetch.py DIR       download the lists to DIR and compare the places and the areas
  python3 -I fetch.py --check   check the table only, without the network

Date of the first download: 2026-12-25.
"""

import bz2
import csv
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.exomol.com/db/"
WARM = 298.0
LIGHT = 299792458.0  # m/s
SECOND = 1.438776877  # hc/k in K cm
LISTS = {
    ("CO", "dipole"): ("CO/12C-16O/Li2015/12C-16O__Li2015", "12C-16O__Li2015.trans.bz2"),
    ("CO", "quadrupole"): ("CO/12C-16O/Li2015/12C-16O__Li2015", "12C-16O__Li2015__E2.trans.bz2"),
    ("HCl", "dipole"): ("HCl/1H-35Cl/HITRAN-HCl/1H-35Cl__HITRAN-HCl", "1H-35Cl__HITRAN-HCl.trans.bz2"),
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table():
    with open(os.path.join(HERE, "extract", "overtones.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    """Each step is smaller than the one before, and each area is much smaller."""
    rows = table()
    for kind in LISTS:
        band = [r for r in rows if (r["molecule"], r["kind"]) == kind]
        if [int(r["steps"]) for r in band] != list(range(1, len(band) + 1)):
            fault(f"{kind}: the steps are not 1, 2, 3 ...")
        place = [0.0] + [float(r["origin_cm"]) for r in band]
        gap = [b - a for a, b in zip(place, place[1:])]
        if any(b >= a for a, b in zip(gap, gap[1:])):
            fault(f"{kind}: a step is not smaller than the one before")
        falls = [float(a["area_cm"]) / float(b["area_cm"]) for a, b in zip(band, band[1:])]
        if not all(30 < x < 2000 for x in falls):
            fault(f"{kind}: the areas fall by {falls}")
        print(*kind, "falls by", *(f"{x:.0f}" for x in falls))


def load(out, path):
    name = os.path.join(out, os.path.basename(path))
    if not os.path.exists(name):
        request = urllib.request.Request(SITE + path, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as reply, open(name, "wb") as f:
            f.write(reply.read())
    with bz2.open(name, "rt") if name.endswith(".bz2") else open(name, encoding="utf-8") as f:
        return [line.split() for line in f]


def compare(out):
    os.makedirs(out, exist_ok=True)
    for kind, (base, lines) in LISTS.items():
        states = load(out, base + ".states.bz2")
        energy = {s[0]: float(s[1]) for s in states}
        weight = {s[0]: float(s[2]) for s in states}
        crowd = {float(t): float(q) for t, q in load(out, base + ".pf")}[WARM]
        lowest = sorted(states, key=lambda s: float(s[1]))[:5]
        # the column of the shaking number: zero in the five lowest states, and three somewhere
        column = next(i for i in range(4, len(states[0])) if all(s[i] == "0" for s in lowest) and any(s[i] == "3" for s in states))
        shake = {s[0]: s[column] for s in states}
        place = {s[column]: float(s[1]) for s in states if float(s[3]) == 0}
        area = {}
        for up, low, rate, *_ in load(out, os.path.dirname(base) + "/" + lines):
            nu = energy[up] - energy[low]
            if shake[low] == "0" and nu > 0:
                part = weight[up] * float(rate) * math.exp(-SECOND * energy[low] / WARM) * (1 - math.exp(-SECOND * nu / WARM))
                area[shake[up]] = area.get(shake[up], 0.0) + part / (8 * math.pi * 100 * LIGHT * nu * nu * crowd)
        for row in table():
            if (row["molecule"], row["kind"]) == kind:
                n = row["steps"]
                print(*kind, n, f"{place[n]:.3f}", f"{area[n]:.3e}")
                if abs(place[n] - float(row["origin_cm"])) > 0.001 or abs(area[n] / float(row["area_cm"]) - 1) > 0.005:
                    fault(f"{kind}, {n} steps: the table does not agree")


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
