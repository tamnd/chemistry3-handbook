#!/usr/bin/env python3
"""Optical constants of five liquids from refractiveindex.info: get them, cut them, and check the cut.

usage:
  python3 -I fetch.py DIR       download the files to DIR, compare their checksums, and compare the cut with them
  python3 -I fetch.py --check   check the numbers of extract/ only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
COMMIT = "e6d15e364f70de1cad8a96a20f75689f2fba8b21"
URL = "https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/" + COMMIT + "/database/data/organic/"
GRID = list(range(4000, 398, -2))

# liquid, folder of the database, thickness of the film in micrometres, valleys of the book per centimetre
LIQUIDS = {
    "ethanol": ("C2H6O - ethanol", 8, [2974, 1091, 1050, 881]),
    "propan-2-ol": ("C3H8O - propanol", 8, [2971, 1379, 1162, 1130, 1111, 953, 817]),
    "octane": ("C8H18 - octane", 10, [2958, 2925, 1468, 1378, 722]),
    "acetonitrile": ("C2H3N - acetonitrile", 20, [2253]),
    "styrene": ("C8H8 - styrene", 8, [1629, 1495, 990, 908, 776, 696]),
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def wanted():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: value for value, name in (row.split() for row in f)}


def column(name):
    return "k_" + name.replace("-", "_")


def cut(path):
    """k at each second whole wavenumber: the point of the source that lies nearest."""
    points = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            cells = line.split()
            if len(cells) == 3 and cells[0][-4:-2] in ("E+", "E-"):
                points.append((1e4 / float(cells[0]), float(cells[2])))
    out, i = [], 0
    for v in GRID:
        while i + 1 < len(points) and abs(points[i + 1][0] - v) <= abs(points[i][0] - v):
            i += 1
        if abs(points[i][0] - v) > 1.01:
            fault(f"{path}: no point near {v}")
        out.append(f"{points[i][1]:.3e}")
    return out


def table():
    with open(os.path.join(HERE, "extract", "films.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return [int(r["wavenumber_per_cm"]) for r in rows], {n: [r[column(n)] for r in rows] for n in LIQUIDS}


def check():
    x, k = table()
    if x != GRID:
        fault("the wavenumbers are not those from 4000 to 400")
    count = 0
    for name, (_, film, valleys) in LIQUIDS.items():
        t = [math.exp(-4 * math.pi * float(q) * film * 1e-4 * v) for v, q in zip(x, k[name])]
        for band in valleys:
            count += 1
            if not any(abs(x[i] - band) <= 4 and t[i] == min(t[i - 2:i + 3]) for i in range(2, len(x) - 2)):
                fault(f"{name}: no valley at {band}")
    print(f"{len(LIQUIDS)} liquids, {len(x)} wavenumbers, {count} valleys")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for liquid, (folder, _, _) in LIQUIDS.items():
        name = liquid + ".yml"
        path = os.path.join(out, name)
        if not os.path.exists(path):
            url = URL + urllib.parse.quote(folder) + "/nk/Myers.yml"
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != wanted().get(name):
                fault(f"{path} is not the file of 2026-12-23")
    return {liquid: cut(os.path.join(out, liquid + ".yml")) for liquid in LIQUIDS}


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check" and fetch(args[0]) != table()[1]:
        fault("the cut in extract/ is not that of the source")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
