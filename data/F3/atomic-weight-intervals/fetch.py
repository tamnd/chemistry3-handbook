"""Compare the intervals of the atomic weights with the table of elements of this book.

The numbers are those of `elements.yaml` at the root of the repository. A program read them there from the page of the
CIAAW, Standard Atomic Weights 2024, on 2026-12-22.

usage:
  python3 -I fetch.py --check   compare extract/intervals.csv with elements.yaml, and check SHA256SUMS (no network)
  python3 -I fetch.py --write   write extract/intervals.csv from elements.yaml
"""

import csv
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TABLE = HERE / "extract" / "intervals.csv"
FIELDS = ("number", "symbol", "name", "low", "high")


def from_the_book():
    """The elements whose standard atomic weight is an interval."""
    rows = []
    for block in (HERE.parents[2] / "elements.yaml").read_text(encoding="utf-8").split("\n- ")[1:]:
        number = re.search(r"number: (\d+)", block)
        found = re.search(r'interval: \["([\d.]+)", "([\d.]+)"\]', block)
        if found:
            rows.append((number[1], re.search(r'symbol: "?(\w+)', block)[1], re.search(r"name_en: (\w+)", block)[1], *found.groups()))
    return rows


def main(args):
    if args not in (["--check"], ["--write"]):
        print(__doc__)
        return 2
    want = from_the_book()
    if args == ["--write"]:
        with TABLE.open("w", encoding="utf-8", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows([FIELDS, *want])
        return 0
    with TABLE.open(encoding="utf-8") as f:
        have = [tuple(r) for r in csv.reader(f)][1:]
    bad = [r for r in have if not float(r[3]) < float(r[4])]
    digest = hashlib.sha256(TABLE.read_bytes()).hexdigest()
    same = f"{digest}  extract/intervals.csv" in (HERE / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    print(f"{len(have)} elements; the same as in elements.yaml: {have == want}; SHA256SUMS: {same}")
    return 0 if have == want and same and not bad else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
