#!/usr/bin/env python3
"""The places of the 30 heavy atoms of one molecule in a crystal of hexacyclinol, and the distances between its oxygen atoms.

usage:
  python3 -I fetch.py --check   compute the places in angstrom and the 21 distances again and compare, without the network
  python3 -I fetch.py DIR       get the page of the paper into DIR, compare each number of atoms.csv with it, then check
  python3 -I fetch.py --write DIR   write the three tables again from the page in DIR
"""

import csv
import html
import itertools
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC2979687/"
CELL = (10.8270, 20.0530, 28.0247)  # angstrom, three right angles
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.reader(f))


def number(text):
    """0.3484 (2) gives 0.3484 and the uncertainty 0.0002."""
    m = re.fullmatch(r"([-\d.]+)\s*(?:\((\d+)\))?", text.replace("\u2212", "-").strip())
    digits = len(m[1].split(".")[1])
    return m[1], f"{int(m[2]) * 10.0 ** -digits:.{digits}f}" if m[2] else ""


def page(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "hexpmc.html")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    places, shapes = {}, {}
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", text, re.S):
        cells = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S)]
        if not cells or not re.fullmatch(r"[CO]\d\d?", cells[0]):
            continue
        if len(cells) >= 5 and re.match(r"-?0\.\d", cells[1]) and cells[0] not in places:
            places[cells[0]] = cells[1:5]
        elif len(cells) >= 7 and cells[0] not in shapes:
            shapes[cells[0]] = cells[1:7]
    rows = []
    for name, (x, y, z, u) in places.items():
        rows.append([name, name[0], *itertools.chain(*map(number, (x, y, z))), number(u)[0], *(number(v)[0] for v in shapes[name])])
    return rows


HEAD = ["atom", "element", "x", "x_error", "y", "y_error", "z", "z_error", "Ueq", "U11", "U22", "U33", "U12", "U13", "U23"]


def places():
    """Each atom in angstrom, counted from the corner of the cell."""
    return {r[0]: [float(r[2 + 2 * k]) * CELL[k] for k in range(3)] for r in table("atoms.csv")[1:]}


def angstrom():
    return [["atom", "x_A", "y_A", "z_A"]] + [[a, *(f"{v:.2f}" for v in p)] for a, p in places().items()]


def distances():
    p = {a: v for a, v in places().items() if a[0] == "O"}
    rows = [[a, b, f"{math.dist(p[a], p[b]):.2f}"] for a, b in itertools.combinations(p, 2)]
    return [["first", "second", "distance_A"], *sorted(rows, key=lambda r: float(r[2]))]


def write(name, rows):
    with open(os.path.join(HERE, "extract", name), "w", newline="", encoding="utf-8") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)


def main(args):
    if len(args) == 2 and args[0] == "--write":
        write("atoms.csv", [HEAD, *page(args[1])])
        write("places.csv", angstrom())
        write("oxygen-distances.csv", distances())
    elif len(args) != 1:
        print(__doc__)
        return 2
    elif args[0] != "--check" and page(args[0]) != table("atoms.csv")[1:]:
        fault("atoms.csv is not what the page has")
    if len(table("atoms.csv")) != 31:
        fault("atoms.csv must have 30 atoms")
    if table("places.csv") != angstrom():
        fault("places.csv does not follow from atoms.csv")
    if table("oxygen-distances.csv") != distances():
        fault("oxygen-distances.csv does not follow from atoms.csv")
    print(f"{len(places())} atoms, {len(distances()) - 1} distances, the shortest {distances()[1]}")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
