#!/usr/bin/env python3
"""Jean Perrin's counts of grains and of displacements: get the pictures of the pages, and check the typed numbers.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the pictures of six pages of Les Atomes (1913) into FOLDER, and check them and the numbers
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BOOK = "https://archive.org/download/perrin-jean-les-atomes-ed.-librairie-felix-alcan-paris-1913/page/n{}.jpg"
PAGES = {page: BOOK.format(page + 22) for page in (147, 148, 165, 168, 170, 289)}   # printed page: leaf of the scan
R = 8.314462618        # J/(mol K)
SQUARE = 50 / 16       # um: sixteen squares of the grid on page 165 are 50 um
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def slope(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    return sum((a - mx) * (b - my) for a, b in zip(x, y, strict=True)) / sum((a - mx) ** 2 for a in x)


def levels():
    rows = table("levels.csv")
    for name in ("gamboge-1", "gamboge-2", "mastic"):
        mine = [r for r in rows if r["series"] == name]
        y, n = [float(r["level_um"]) for r in mine], [float(r["grains"]) for r in mine]
        b = slope(y, [math.log(v) for v in n])
        c = [float(r["calculated"]) for r in mine]
        steps = [p / q for p, q in zip(c, c[1:])]
        if max(steps) / min(steps) > 1.025:
            fault(f"{name}: the calculated numbers do not fall by equal shares")
        if any(abs(p / q - 1) > 0.1 for p, q in zip(n, c, strict=True)):
            fault(f"{name}: a found number is more than ten percent from the calculated one")
        print(f"{name}: the number of grains halves in {-math.log(2) / b:.1f} um")
        if name == "gamboge-2":
            mass = 4 / 3 * math.pi * 0.212e-6 ** 3 * 206.7      # kg, less the water
            print(f"  molecules in one mole from it, at 20 degrees C: {-b * 1e6 * R * 293.15 / (mass * 9.81):.3g}")


def looks():
    rows = table("fifty-looks.csv")
    low, up = [int(r["lower"]) for r in rows], [int(r["upper"]) for r in rows]
    if (len(rows), sum(low), sum(up)) != (50, 106, 46):
        fault("the fifty looks do not have the sums 106 and 46")
    print(f"fifty looks: {sum(low)} and {sum(up)} grains, ratio {sum(up) / sum(low):.2f}")


def rings():
    rows = table("rings.csv")
    for r in rows:
        a, b = float(r["from_quarters_of_e"]) / 4, float(r["to_quarters_of_e"] or 1000) / 4
        law = math.exp(-a * a) - math.exp(-b * b)
        if abs(law - float(r["probability"])) > 0.012 or abs(float(r["probability"]) * 500 - float(r["calculated"])) > 1:
            fault(f"ring {r['ring']}: the law of chance gives {law:.3f}")
    print(f"rings: {sum(int(r['found']) for r in rows)} displacements found, and the text says 500")


def others():
    rows = table("projections.csv")
    print("projections: sums", [sum(int(r[k]) for r in rows) for k in ("found_1", "calculated_1", "found_2", "calculated_2")])
    dots = [(float(r["x_squares"]), float(r["y_squares"])) for r in table("track.csv")]
    square = sum(math.dist(p, q) ** 2 for p, q in zip(dots, dots[1:])) / (len(dots) - 1)
    print(f"track: {len(dots)} dots, root of the mean square step {square ** 0.5 * SQUARE:.2f} um")
    ways = [float(r["N_1e22"]) for r in table("thirteen.csv")]
    if len(ways) != 13:
        fault("the table on page 289 has thirteen values")
    print(f"thirteen ways: from {min(ways)} to {max(ways)}, mean {sum(ways) / len(ways):.1f}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for page, url in PAGES.items():
        name = f"page-{page}.jpg"
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file that was read for this data set; compare the table by eye")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    levels()
    looks()
    rings()
    others()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
