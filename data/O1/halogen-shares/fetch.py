#!/usr/bin/env python3
"""The shares of the halides of three alkanes, for O1, Chapter 12.

usage:
  python3 -I fetch.py DIR       write the list of the pages to DIR, then check. The pages are read in a browser
  python3 -I fetch.py --check   check the numbers of extract/shares.csv, without the network
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ATOMS = {"propane": {"primary": 6, "secondary": 2}, "butane": {"primary": 6, "secondary": 4}, "2-methylpropane": {"primary": 9, "tertiary": 1}}
WRONG = {"reusch2023", "clark2024", "morsch2019", "potsdamradicals2026"}      # 2-methylpropane and chlorine, printed the wrong way round
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def pairs():
    out = {}
    with open(os.path.join(HERE, "extract", "shares.csv"), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out.setdefault((r["alkane"], r["halogen"], r["reference"]), []).append((r["place"], int(r["hydrogens"]), float(r["percent"])))
    return out


def check():
    for (alkane, halogen, page), rows in pairs().items():
        if {p: n for p, n, _ in rows} != ATOMS[alkane]:
            fault(f"{alkane}, {page}: the hydrogen atoms are not {ATOMS[alkane]}")
        if sum(s for _, _, s in rows) != 100:
            fault(f"{alkane}, {page}: the shares do not add up to 100")
        (_, n, s), (place, m, t) = rows
        factor = (t / m) / (s / n)
        odd = alkane == "2-methylpropane" and halogen == "chlorine" and page in WRONG
        low, high = {("chlorine", "secondary"): (3.4, 4.0), ("chlorine", "tertiary"): (4.5, 5.5), ("bromine", "secondary"): (80, 110), ("bromine", "tertiary"): (800, 1700)}[halogen, place]
        if (low <= factor <= high) == odd:
            fault(f"{alkane}, {halogen}, {page}: the factor for one {place} hydrogen atom is {factor:.1f}")
        print(f"{alkane:16} {halogen:9} {place:9} {factor:7.1f}  {page}{'  (as printed)' if odd else ''}")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        os.makedirs(args[0], exist_ok=True)
        with open(os.path.join(args[0], "pages.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(sorted({k[2] for k in pairs()})) + "\n")
        print("the addresses are in refs/<name>.yaml for each name of pages.txt")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
