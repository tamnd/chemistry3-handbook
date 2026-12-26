#!/usr/bin/env python3
"""Ten weighings of magnesium and of its oxide by Burton and Vorce (1890): read them out of two printed books and compare.

usage:
  python3 -I fetch.py DIR       download the text of both books to DIR, compare the checksums, read the ten rows from both, and check
  python3 -I fetch.py --check   check the numbers of extract/magnesium.csv only, without the network
"""

import csv
import hashlib
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FROM = "https://archive.org/download/{0}/{0}_djvu.txt"
PAPER = "per_american-chemical-journal_american-chemical-journal_1890-04_12_4"
CLARKE = "recalculationofa00clarrich"
MG, O = 24.31, 16.00                               # g/mol, the numbers on the tiles of the book

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table():
    with open(os.path.join(HERE, "extract", "magnesium.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = [(float(r["magnesium_g"]), float(r["oxide_g"]), float(r["clarke_percent"])) for r in table()]
    if len(rows) != 10:
        fault("there are not ten rows")
    for k, (m, x, p) in enumerate(rows, 1):
        share = 100 * m / x
        if abs(share - p) > (0.0011 if k < 10 else 0.016):   # the last percentage of Clarke does not follow from his two masses
            fault(f"row {k}: {share:.3f} percent, and Clarke has {p:.3f}")
        if not 1.000 < (x - m) / O / (m / MG) < 1.002:
            fault(f"row {k}: the ratio of the moles is {(x - m) / O / (m / MG):.4f}")
    slope = sum(m * x for m, x, _ in rows) / sum(m * m for m, _, _ in rows)
    print(f"the line through zero rises by {slope:.4f} g of oxide for each gram of metal; one to one gives {(MG + O) / MG:.4f}")
    if round(slope, 4) != 1.6588:
        fault("the slope is not 1.6588")


def read_paper(text):
    """The rows of the table on page 224: the number of the run is on another line, and a sign stands for the point."""
    part = text[text.index(".54766") - 12:]
    found = re.findall(r"^\W*0?(\d{5})\s+\W*(\d{5})\s+24\.\d{3}\D", part, re.M)
    return found[:10]


def read_clarke(text):
    """The rows of his table. The text layer reads one figure 1 as a caret."""
    part = text[text.index(".54766") - 12:]
    found = re.findall(r"^\s*\.(\d{5})\s+\.([\d^]{5})\s+60\.\d{3}", part, re.M)
    return [(a, b.replace("^", "1")) for a, b in found[:10]]


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    rows = [(r["magnesium_g"].split(".")[1], r["oxide_g"].split(".")[1]) for r in table()]
    for name, reader in ((PAPER, read_paper), (CLARKE, read_clarke)):
        path = os.path.join(out, name + "_djvu.txt")
        if not os.path.exists(path):
            request = urllib.request.Request(FROM.format(name), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=180) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            data = f.read()
        if hashlib.sha256(data).hexdigest() != want[name + "_djvu.txt"]:
            fault(f"{name}_djvu.txt is not the file of 2026-12-23; compare the numbers by eye")
        found = reader(data.decode("utf-8", "replace"))
        same = found == rows
        print(f"{name}: {len(found)} rows, {'the same as' if same else 'not the same as'} extract/magnesium.csv")
        if not same:
            fault("a row differs")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    print("faults:", len(faults))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
