#!/usr/bin/env python3
"""What moves the critical micelle concentration: temperature, salt and a head without a charge, from NSRDS-NBS 36.

usage:
  python3 -I fetch.py DIR       download the source to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {"nbsnsrds36.pdf": "https://nvlpubs.nist.gov/nistpubs/Legacy/NSRDS/nbsnsrds36.pdf"}
PURE = 0.0082                                 # mol/L, sodium dodecyl sulfate at 25 °C, from data/E1/sds-cmc
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def line(pts):
    """The slope and the height at 0 of the straight line of least squares."""
    n = len(pts)
    mx, my = sum(x for x, _ in pts) / n, sum(y for _, y in pts) / n
    b = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, _ in pts)
    return b, my - b * mx


def check():
    warm = [(float(r["t_C"]), float(r["cmc_mol_per_L"])) for r in table("temperature")]
    low = min(warm, key=lambda p: p[1])
    print(f"{len(warm)} temperatures; the lowest value is {1000 * low[1]:.2f} mmol/L at {low[0]:.0f} C")
    if len(warm) != 12 or low[0] != 25:
        fault("the row of temperatures has no valley at 25 C")
    for (_, a), (t, b) in zip(warm, warm[1:]):
        if (b > a) != (t > 25):
            fault(f"the row turns at {t:.0f} C")
    salt = [(float(r["salt_mol_per_L"]), float(r["cmc_mol_per_L"]), r["method"]) for r in table("salt")]
    pts = [(math.log10(s + c), math.log10(c)) for s, c, m in salt if m == "current" and s < 0.25]
    b, a = line([(math.log10(PURE), math.log10(PURE)), *pts])
    print(f"salt: log10(cmc) = {a:.3f} {b:+.3f} log10(cmc + salt)")
    if not -0.72 < b < -0.62:
        fault("the slope of the salt row has moved")
    for s, c, m in salt:
        far = math.log10(c) - a - b * math.log10(s + c)
        if abs(far) > 0.08:
            fault(f"{s} mol/L, {m}: {far:+.3f} from the line")
    for head in ("glucoside", "ether"):
        pts = [(int(r["carbons"]), math.log10(float(r["cmc_mol_per_L"]))) for r in table("no-charge") if r["head"] == head]
        b, a = line(pts)
        print(f"{head}: one more carbon divides the value by {10 ** -b:.2f}")
        if len(pts) != 3 or not 3.1 < 10 ** -b < 3.5:
            fault(f"{head}: the row is not even")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file of 2026-12-23; compare the numbers by eye")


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
