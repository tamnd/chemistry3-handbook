#!/usr/bin/env python3
"""Barriers of a turn and the shapes behind them for Chapter 3 of volume O3: read the pages of the NIST CCCBDB, and check.

usage:
  python fetch.py --check   check the numbers, without the network
  python fetch.py FOLDER    get the pages into FOLDER (or read them, if they are there), write extract/barriers.csv and
                            extract/distances.csv from them, and check the numbers. Five seconds between two pages.

extract/reported.csv was typed from two tables of a report. computed/ comes from compute.py and is not made again here.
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
SITE = "https://cccbdb.nist.gov/"
BARRIER, SHAPE = SITE + "exprotbar2x.asp?casno={}&ti=1", SITE + "expgeom2x.asp?casno={}"
# name -> (registry number, pairs of bonds that stand in line when the two ends hide each other)
MOLECULES = {"methanol": (67561, 1), "methylamine": (74895, 2), "ethane": (74840, 3), "1-1-1-trifluoroethane": (420462, 3),
             "hexafluoroethane": (76164, 3), "1-1-1-trichloroethane": (71556, 3)}
SHAPED = [name for name in MOLECULES if name != "methylamine"]     # the page of methylamine has bonds and angles, but no places
KJ, CAL = 0.01196266, 4.184                                       # one per cm in kJ/mol, one kcal in kJ
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(*name):
    with open(os.path.join(HERE, *name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    barriers = {r["molecule"]: r for r in rows("extract", "barriers.csv")}
    shapes = {r["molecule"]: r for r in rows("extract", "distances.csv")}
    if set(barriers) != set(MOLECULES) or set(shapes) != set(SHAPED):
        fault("a molecule is missing, or there is one too many")
    for name, (_, pairs) in MOLECULES.items():
        kj, cm = float(barriers[name]["barrier_kJ_mol"]), float(barriers[name]["barrier_per_cm"])
        if abs(cm * KJ - kj) > 0.02:
            fault(f"{name}: {cm} per cm is {cm * KJ:.2f} kJ/mol, and the page has {kj}")
        print(f"{name}: barrier {kj} kJ/mol, {kj / pairs:.1f} for a pair")
    for name in SHAPED:
        gap, top = float(shapes[name]["nearest_in_the_gap_form_angstrom"]), float(shapes[name]["nearest_on_top_angstrom"])
        if not 1.8 < top < gap < 3.1:
            fault(f"{name}: the distances {gap} and {top} have the wrong order or size")
        print(f"{name}: nearest ends {gap} and {top} angstroms")
    first, second = rows("extract", "reported.csv"), rows("extract", "reported-second.csv")
    if [{k: r[k] for k in second[0]} for r in first] != second:
        fault("the two typed copies of the reported barriers are not the same")
    for name in ("ethane", "propane"):
        got = [float(r["barrier_kcal_mol"]) * CAL for r in first if r["molecule"] == name and not r["sign"]]
        print(f"{name}: {len(got)} reported barriers, from {min(got):.1f} to {max(got):.1f} kJ/mol")
    turn, corners = rows("computed", "turn.csv"), rows("computed", "corners.csv")
    for method in ("HF", "B3LYP"):
        top = [r for r in turn if r["method"] == method and r["turn_deg"] == "0"][0]
        own = [r for r in corners if r["method"] == method]
        if len(own) != 4 or not 11 < float(top["above_gap_form_kj_mol"]) < 14:
            fault(f"{method}: four corners and a barrier near 12 kJ/mol are missing")
        for r in own:
            total, parts = float(r["total_hartree"]), [float(r[k]) for k in r if k.endswith("hartree") and k != "total_hartree"]
            if len(parts) != 4 or abs(total - sum(parts)) > 1e-6:
                fault(f"{method}: the four parts do not give the total")
        print(f"{method}: computed barrier {float(top['above_gap_form_kj_mol']):.2f} kJ/mol")


def page(folder, name, address):
    path = os.path.join(folder, name)
    if not os.path.exists(path):
        request = urllib.request.Request(address, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
        time.sleep(5)
    with open(path, encoding="utf-8", errors="replace") as f:
        return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", " ", f.read())))


def turned(p, a, b, degrees):
    """The point p after a turn round the line from a to b."""
    u = [y - x for x, y in zip(a, b)]
    size = math.dist(a, b)
    u, q, t = [x / size for x in u], [y - x for x, y in zip(a, p)], math.radians(degrees)
    along = sum(x * y for x, y in zip(u, q))
    cross = (u[1] * q[2] - u[2] * q[1], u[2] * q[0] - u[0] * q[2], u[0] * q[1] - u[1] * q[0])
    return [o + math.cos(t) * x + math.sin(t) * c + (1 - math.cos(t)) * along * w for o, x, c, w in zip(a, q, cross, u)]


def nearest(text):
    """The length of the middle bond and the nearest atoms of the two ends, as measured and at the closest point of a stiff turn."""
    text = text[text.index("Bond Type"):text.index("Atom - Atom Distances")]
    atoms = [(m[1], [float(v) for v in m.groups()[1:]])
             for m in re.finditer(r"\b(H|C|N|O|F|Cl)\d+ (-?\d+\.\d+) (-?\d+\.\d+) (-?\d+\.\d+)", text)]
    first = next(p for e, p in atoms if e == "C")
    other = next(p for e, p in atoms if e in ("C", "N", "O") and p != first)
    here = [(e, p) for e, p in atoms if p not in (first, other) and math.dist(p, first) < math.dist(p, other)]
    there = [(e, p) for e, p in atoms if p not in (first, other) and math.dist(p, first) > math.dist(p, other)]

    def least(degrees):
        return min(math.dist(p, turned(q, first, other, degrees)) for _, p in here for _, q in there)

    return math.dist(first, other), least(0), min(least(d / 2) for d in range(720)), here[0][0], there[0][0]


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    barriers, shapes = [], []
    for name, (cas, _) in MOLECULES.items():
        text = page(folder, f"{cas}-1.html", BARRIER.format(cas))
        body = text[text.index("Energy (cm -1 )") + 15:]
        points = [(float(kj), kj, cm) for kj, cm in re.findall(r"(?<= )(\d+\.\d\d) (\d+)(?= )", body)]
        _, kj, cm = max(points)
        source = text[text.index("Data from:") + 10:text.index("torsion index")].strip() if "Data from:" in text else "the page names none"
        barriers.append((name, MOLECULES[name][1], kj, cm, source))
        if name not in SHAPED:
            continue
        cc, gap, top, one, two = nearest(page(folder, f"geo-{cas}.html", SHAPE.format(cas)))
        shapes.append((name, one, two, f"{cc:.3f}", f"{gap:.3f}", f"{top:.3f}"))
    for file, head, body in (
            ("barriers.csv", ("molecule", "pairs_in_line", "barrier_kJ_mol", "barrier_per_cm", "source_on_the_page"), barriers),
            ("distances.csv", ("molecule", "end_1", "end_2", "middle_bond_angstrom", "nearest_in_the_gap_form_angstrom",
                               "nearest_on_top_angstrom"), shapes)):
        with open(os.path.join(HERE, "extract", file), "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows([head, *body])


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
