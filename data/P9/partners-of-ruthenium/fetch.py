#!/usr/bin/env python3
"""The excited complex of ruthenium and eight partners: compare the two typings and go round the square.

usage:
  python3 -I fetch.py --check

The program loads nothing from the net. The address of the paper is in CITATION.md.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LOAN = 210  # the energy of the excited state in hundredths of a volt, as the paper gives it

# The same numbers in hundredths of a volt; rate constants in units of 1e5 L/(mol s).
SQUARE = [129, -81, 77, -133]
PARTNERS = {52: 92000, 69: 86000, 81: 31000, 90: 16000, 95: 6600, 102: 490, 106: 80, 115: 2.2}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


def check():
    got = [round(100 * float(r["volts"])) for r in table("potentials.csv")]
    if got != SQUARE:
        fault("the four potentials differ")
    if got[0] - LOAN != got[1] or got[3] + LOAN != got[2]:
        fault("the square does not close")
    print("square closes with", LOAN / 100, "V")
    rows = table("eight-partners.csv")
    if len(rows) != len(PARTNERS):
        fault("another number of partners")
    for r in rows:
        v = round(-100 * float(r["volts"]))
        if abs(float(r["kq"]) / 1e5 - PARTNERS[v]) > 1e-6 * PARTNERS[v]:
            fault(f"partner at -{v / 100} V: the rate constant differs")
        print(f"partner {-v / 100:6.2f} V   jump {(81 - v) / 100:+.2f} V   way back {(129 + v) / 100:.2f} V   kq {float(r['kq']):.1e}")


def main(args):
    if args != ["--check"]:
        print(__doc__)
        return 2
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
