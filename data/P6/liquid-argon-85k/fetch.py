#!/usr/bin/env python3
"""The distances of the atoms in liquid argon at 85 K, from neutrons, with an error for each number, by Sullivan and others.

usage:
  python fetch.py --check          check the numbers, without the network
  python fetch.py FOLDER           get the file of the source into FOLDER, and compare it with extract/ as well
  python fetch.py --write FOLDER   write extract/ again from the file in FOLDER
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request
from math import pi, sin

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "Sullivan_PhysGP_Ar_results.txt"
URL = "https://raw.githubusercontent.com/hoepfnergroup/LiquidStructureGP-Sullivan/3a5df648a457a016bb07a954fef95c1b2d5feb1f/Results/" + NAME
SHA = "35b941008219ed64b7db29517ebc070cab0e111cad14f1406d902bb5ccbf9521"
RHO = 21.25                                                # atoms in 1 nm3, as in the paper
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def tables(folder):
    """The files of extract/ as text. Lengths are in nm, and S(Q) is one larger than the number in the source."""
    path = os.path.join(folder, NAME)
    if not os.path.exists(path):
        os.makedirs(folder, exist_ok=True)
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        data = f.read()
    if hashlib.sha256(data).hexdigest() != SHA:
        fault(f"{NAME} is not the file that we read")
    rows = [[float(v) for v in x.split()] for x in data.decode().splitlines() if x[:1] != "#"]
    out = {}
    for name, head, lines in (
            ("g", ("r_nm", "g", "two_standard_deviations"), [(f"{r[0] / 10:.5f}", f"{r[1]:.5f}", f"{r[2]:.5f}") for r in rows]),
            ("s", ("Q_per_nm", "S", "two_standard_deviations"), [(f"{r[3] * 10:.4f}", f"{r[4] + 1:.5f}", f"{r[5]:.5f}") for r in rows])):
        f = io.StringIO()
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(lines)
        out[name + ".csv"] = f.getvalue()
    return out


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return [[float(v) for v in r] for r in list(csv.reader(f))[1:]]


def check():
    g, s = table("g"), table("s")
    if len(g) != 1000 or len(s) != 1000:
        fault("a row is missing")
    dr, dq = (g[-1][0] - g[0][0]) / 999, (s[-1][0] - s[0][0]) / 999
    if any(abs(b[0] - a[0] - dr) > 2e-5 for a, b in zip(g, g[1:])) or any(abs(b[0] - a[0] - dq) > 2e-4 for a, b in zip(s, s[1:])):
        fault("the steps are not equal")
    worst = 0
    for i in range(25, 100):                               # the way from S(Q) to g(r) by our own sum
        r = 0.01 * i
        ours = 1 + sum(q * (v - 1) * sin(q * r) for q, v, _ in s) * dq / (2 * pi**2 * RHO * r)
        near = min(g, key=lambda p: abs(p[0] - r))
        k = g.index(near)
        a, b = (g[k], g[k + 1]) if near[0] <= r else (g[k - 1], g[k])
        worst = max(worst, abs(ours - a[1] - (b[1] - a[1]) * (r - a[0]) / (b[0] - a[0])))
    if worst > 0.18:
        fault(f"our own sum over S(Q) misses g(r) by {worst:.3f}")
    near = sum(4 * pi * RHO * r * r * v * dr for r, v, _ in g if r <= 0.519)
    if abs(near - 12.1) > 0.1:
        fault(f"{near:.2f} neighbours up to the first valley")
    print(f"{len(g)} distances, {len(s)} values of Q, {near:.2f} neighbours up to 0.519 nm, own sum within {worst:.3f}")


def main(args):
    if len(args) == 2 and args[0] == "--write":
        for name, text in tables(args[1]).items():
            with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
                f.write(text)
        check()
        return 1 if faults else 0
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        for name, text in tables(args[0]).items():
            with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
                if f.read() != text:
                    fault(f"{name} is not what the source gives now")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
