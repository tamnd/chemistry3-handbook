#!/usr/bin/env python3
"""The forty points of the load cell from the e-Handbook of Statistical Methods: make the table, and check its line and its curve.

usage:
  python3 -I fetch.py DIR       download the page to DIR, compare its forty points with extract/points.csv, then check
  python3 -I fetch.py --check   check the table only, without the network
"""

import csv
import html
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://www.itl.nist.gov/div898/handbook/pmd/section6/pmd611.htm"
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table():
    with open(os.path.join(HERE, "extract", "points.csv"), newline="", encoding="utf-8") as f:
        return [(int(r["set"]), int(r["load"]), r["deflection"]) for r in csv.DictReader(f)]


def fit(x, y, powers):
    """Least squares with the powers of x, by the normal equations. Gives the numbers and the standard deviation of the residuals."""
    n = len(powers)
    a = [[sum(u ** (p + q) for u in x) for q in powers] + [sum(v * u ** p for u, v in zip(x, y))] for p in powers]
    for i in range(n):
        k = max(range(i, n), key=lambda r: abs(a[r][i]))
        a[i], a[k] = a[k], a[i]
        a[i] = [v / a[i][i] for v in a[i]]
        for r in range(n):
            if r != i:
                a[r] = [v - a[r][i] * w for v, w in zip(a[r], a[i])]
    b = [row[n] for row in a]
    left = sum((v - sum(c * u ** p for c, p in zip(b, powers))) ** 2 for u, v in zip(x, y))
    return b, math.sqrt(left / (len(x) - n))


def check():
    rows = table()
    if [s for s, _, _ in rows] != [1] * 20 + [2] * 20 or [w for _, w, _ in rows] != [150000 * k for k in range(1, 21)] * 2:
        fault("the table has not twenty loads in two sets")
    x, y = [w / 1e6 for _, w, _ in rows], [float(d) for _, _, d in rows]
    # The numbers of the e-Handbook, Sections 4.6.1.3 and 4.6.1.7, with the load in units.
    for name, powers, want, scatter in (("line", (0, 1), (0.614969e-2, 0.722103e-6), 0.0021712694),
                                        ("curve", (0, 1, 2), (0.673618e-3, 0.732059e-6, -0.316081e-14), 0.0002051768)):
        b, s = fit(x, y, powers)
        b = [v / 1e6 ** p for v, p in zip(b, powers)]
        print(name, *(f"{v:.6g}" for v in b), f"scatter {s:.7g}")
        if any(abs(v / w - 1) > 1e-4 for v, w in zip(b, want)) or abs(s / scatter - 1) > 1e-4:
            fault(f"the {name} is not the one of the e-Handbook")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "pmd611.htm")
    if not os.path.exists(path):
        request = urllib.request.Request(PAGE, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8", errors="replace") as f:
        text = html.unescape(re.sub(r"<[^>]+>", " ", f.read()))
    points = [(int(w), d) for d, w in re.findall(r"^\s*(\d\.\d{5})\s+(\d+)\s*$", text, re.MULTILINE)]
    if points != [(w, d) for _, w, d in table()]:
        fault("the points of the page are not the points of the table")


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
