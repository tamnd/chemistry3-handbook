#!/usr/bin/env python3
"""Ten lines of a school notebook of 1886: check the list and our sorting.

usage:
  python3 -I fetch.py --check

There is nothing to download. The page is photos/student-page-1886.jpg of this book, and CITATION.md has the address of the museum.
"""

import csv
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FIELDS = ("date", "aim", "plan", "risk", "what I did", "what I saw", "numbers", "what I think")
COUNTS = {"date": 0, "aim": 1, "plan": 3, "risk": 0, "what I did": 0, "what I saw": 2, "numbers": 0, "what I think": 4}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    lines, sorting = table("lines"), table("our-sorting")
    for name, rows in (("lines", lines), ("our-sorting", sorting)):
        if [int(r["number"]) for r in rows] != list(range(1, 11)):
            fault(f"{name}: the numbers do not run from 1 to 10")
    if [r["column"] for r in lines] != ["experiment"] * 4 + ["observation"] * 3 + ["conclusion"] * 3:
        fault("lines: the columns are not 4, 3 and 3 lines long")
    count = {f: 0 for f in FIELDS}
    for r in sorting:
        count[r["field"]] += 1
    if count != COUNTS:
        fault(f"our-sorting: the counts are {count}")
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        for want, name in (row.split() for row in f):
            if "/" not in name:     # the large photograph, which is not kept here
                continue
            with open(os.path.join(HERE, name), "rb") as g:
                if hashlib.sha256(g.read()).hexdigest() != want:
                    fault(f"{name}: the checksum differs")
    print(", ".join(f"{f} {n}" for f, n in count.items()))
    print("empty fields:", sum(n == 0 for n in count.values()), "of", len(FIELDS))


def main(args):
    if args != ["--check"]:
        print(__doc__)
        return 2
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
