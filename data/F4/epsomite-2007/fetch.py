#!/usr/bin/env python3
"""The mass of Epsom salt on heating: check the numbers that were read from the published curve.

Ruiz-Agudo, Martin-Ramos and Rodriguez-Navarro, J. Phys. Chem. B 111, 41-52 (2007), Figure 3a, thermogravimetry.

usage:
  python3 -I fetch.py DIR       download the paper to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request
from decimal import ROUND_HALF_UP, Decimal

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {"ruizagudo2007.pdf": "https://www.ugr.es/~grupo179/pdf/Ruiz%20agudo%2007b.pdf"}
LOSS, LOSS_ERROR = 51.4, 1.9            # percent, the whole loss, from the text of the paper
SIX, SIX_ERROR = 42.7, 1.5              # percent, the loss of the first step, from the text of the paper
READING = 0.4                           # percent, the largest difference between the two readings that we accept

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def check():
    with open(os.path.join(HERE, "extract", "curve.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if [int(r["temperature_c"]) for r in rows] != list(range(40, 380, 20)):
        fault("the temperatures are not 40 to 360 in steps of 20")
    last, worst = Decimal(100), Decimal(0)
    for r in rows:
        a, b, m = (Decimal(r[k]) for k in ("by_program_percent", "by_eye_percent", "mass_left_percent"))
        worst = max(worst, abs(a - b))
        if m != ((a + b) / 2).quantize(Decimal("0.1"), ROUND_HALF_UP):
            fault(f"{r['temperature_c']}: {m} is not the mean of the two readings")
        if m > last:
            fault(f"{r['temperature_c']}: the mass grows")
        last = m
    if worst > Decimal(str(READING)):
        fault(f"the two readings differ by {worst}")
    at = {int(r["temperature_c"]): float(r["mass_left_percent"]) for r in rows}
    if abs(100 - at[360] - LOSS) > LOSS_ERROR:
        fault("the whole loss does not fit the text of the paper")
    if abs(100 - at[220] - SIX) > SIX_ERROR:            # there the curve becomes flat for a short time
        fault("the loss of the first step does not fit the text of the paper")
    print(f"{len(rows)} rows: the two readings differ by at most {worst} percent; the whole loss is {100 - at[360]:.1f} percent")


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
                fault(f"{name} is not the file of 2026-12-22; compare the figure by eye")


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
