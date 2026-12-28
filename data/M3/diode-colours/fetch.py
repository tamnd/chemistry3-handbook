#!/usr/bin/env python3
"""Wavelength and voltage of the first glow of four diodes with clear caps, cited from a page of Science in School.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the page into FOLDER, and compare its four rows with ours
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://scienceinschool.org/article/2014/planck/"
PLANCK, CHARGE, LIGHT = 6.62607015e-34, 1.602176634e-19, 299792458
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(folder):
    with open(os.path.join(HERE, folder, "diode-colours.csv"), newline="", encoding="utf-8") as f:
        return [(r["colour"], int(r["wavelength_nm"]), float(r["first_glow_V"])) for r in csv.DictReader(f)]


def slope(rows):
    """Planck's constant from the best straight line of the voltage against the frequency."""
    x = [LIGHT / (nm * 1e-9) for _, nm, _ in rows]
    y = [v for _, _, v in rows]
    mx, my = sum(x) / len(x), sum(y) / len(y)
    return CHARGE * sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)


def check():
    rows = table("extract")
    if rows != table("typed-again"):
        fault("the two typings differ")
    if [c for c, _, _ in rows] != ["red", "orange", "green", "blue"]:
        fault("the colours are not red, orange, green, blue")
    for colour, nm, volt in rows:
        short = PLANCK * LIGHT / (nm * 1e-9 * CHARGE) - volt
        if not 0.15 < short < 0.25:
            fault(f"{colour}: the voltage lies {short:.2f} V below the photon energy, and for all four it is near 0.2")
    h = slope(rows)
    if abs(h / PLANCK - 1.007) > 0.001:
        fault(f"the line gives h = {h:.3e} J s, and the page has 6.6704e-34")
    print(f"{len(rows)} diodes; the line gives h = {h:.4e} J s")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "planck.html")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=600) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8") as f:
        text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", f.read())))
    for colour, nm, volt in table("extract"):
        if f"{colour.capitalize()} {nm} {volt:.2f}" not in text:
            fault(f"the page has no row {colour}, {nm}, {volt:.2f}; compare it by eye")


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
