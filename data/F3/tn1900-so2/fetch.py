#!/usr/bin/env python3
"""Sulfur dioxide in nitrogen: five standards and one cylinder, from example E18 of NIST Technical Note 1900.

Exhibits 28 and 29, page 60.

usage:
  python3 -I fetch.py DIR       download the source to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request
from statistics import mean, stdev

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {
    "NIST.TN.1900.pdf": "https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1900.pdf",
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def same(what, value, printed, digits):
    """The value, rounded as the source prints it, has to be the printed one."""
    if abs(value - printed) > 0.501 * 10 ** -digits:
        fault(f"{what}: {value:.{digits + 2}f}, and the source prints {printed:.{digits}f}")
    else:
        print(f"{what}: {value:.{digits + 2}f}, printed {printed:.{digits}f}")


def check():
    standards, ratios = table("standards"), table("ratios")
    x, y = [], []
    for r in standards:
        runs = [float(q["ratio"]) for q in ratios if q["standard"] == r["standard"]]
        if len(runs) != 10:
            fault(f"{r['standard']}: {len(runs)} ratios and not 10")
        if stdev(runs) > 0.003 * mean(runs):
            fault(f"{r['standard']}: one of the ratios is far from the others")
        x.append(mean(runs))
        y.append(float(r["fraction_umol_per_mol"]))
    cylinder = sorted(float(r["ratio"]) for r in table("cylinder-c05"))
    if len(cylinder) != 21:
        fault(f"C05: {len(cylinder)} ratios and not 21")
    # The source fits a line with a finer method and leaves out two ratios of C05. A line of least squares gives the same.
    mx, my = mean(x), mean(y)
    slope = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    same("C05, amount fraction in umol/mol from a straight line", my + slope * (mean(cylinder) - mx), 49.52, 2)


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file of 2026-12-22; compare the numbers by eye")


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
