#!/usr/bin/env python3
"""The diffusion coefficient of water from the page of Olaf Dietrich, and the viscosity of water from equation 7 of IAPWS SR6-08(2011).

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the page into FOLDER, and compare its Tables 2 and 6 with extract/water.csv as well
"""

import csv
import html
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://dtrx.de/od/diff/"
PAGE = "page.html"
SETS = {"easteal1989": "tab2", "gillen1972": "tab6"}
KB = 1.380649e-23
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table():
    with open(os.path.join(HERE, "extract", "water.csv"), newline="", encoding="utf-8") as f:
        return [(r["set"], float(r["T_K"]), float(r["D_um2_per_ms"]), float(r["viscosity_mPa_s"])) for r in csv.DictReader(f)]


def viscosity(kelvin):
    """Equation 7 of the release, in mPa s, at 0.1 MPa. It holds from 253.15 to 383.15 K."""
    x = kelvin / 300
    return 1e-3 * sum(a * x ** b for a, b in ((280.68, -1.9), (511.45, -7.7), (61.131, -19.6), (0.45903, -40.0)))


def length(kelvin, d, eta):
    """k_B T / (viscosity D) in nm."""
    return KB * kelvin / (eta * 1e-3 * d * 1e-9) * 1e9


def check():
    rows = table()
    if round(1000 * viscosity(298.15), 2) != 890.00:
        fault("the viscosity at 298.15 K is not that of Table 8 of the release")
    for name, kelvin, d, eta in rows:
        if round(viscosity(kelvin), 4) != eta:
            fault(f"{name}, {kelvin} K: the equation gives {viscosity(kelvin):.4f} mPa s, and the file has {eta}")
    for name in SETS:
        found = [length(*r[1:]) for r in rows if r[0] == name]
        print(f"{name}: {len(found)} rows, the length goes from {min(found):.3f} to {max(found):.3f} nm")
        if not all(1.85 < v < 2.13 for v in found):
            fault("a length is outside 1.85 to 2.13 nm")


def page_rows(text, name):
    """The rows (T in K, D) of one table of the page."""
    part = re.search(rf'<table[^>]*id="{name}".*?</table>', text, re.S).group(0)
    out = []
    for row in re.findall(r"<tr><td>.*?</tr>", part, re.S):
        cells = [re.sub(r"[^0-9.]", "", html.unescape(re.sub(r"<[^>]*>", "", c))) for c in re.findall(r"<td>(.*?)</td>", row, re.S)]
        out.append((float(cells[1]), float(cells[2])))
    return out


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PAGE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8") as f:
        text = f.read()
    for name, place in SETS.items():
        found = [r for r in page_rows(text, place) if r[0] > 253.15]
        ours = [r[1:3] for r in table() if r[0] == name]
        if len(found) != len(ours) or any(not math.isclose(a, b) for p, q in zip(found, ours) for a, b in zip(p, q)):
            fault(f"{name}: the page has {found}")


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
