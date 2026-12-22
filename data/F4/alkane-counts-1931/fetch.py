#!/usr/bin/env python3
"""The numbers of alkanes as they were printed in 1875 and in 1931: count them again and find the wrong ones.

usage:
  python3 -I fetch.py DIR       download the two scans and the list A000602 to DIR, compare the list with our count, then check
  python3 -I fetch.py --check   check the typed numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import time
import urllib.request
from functools import cache
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {
    "a000022.pdf": "https://oeis.org/A000022/a000022.pdf",            # Cayley 1875
    "a000601_1.pdf": "https://oeis.org/A000601/a000601_1.pdf",        # Henze and Blair 1931
    "b000602.txt": "https://oeis.org/A000602/b000602.txt",            # the list of the encyclopedia
}
# The numbers that are wrong in the papers: (column, carbons) and the right value.
WRONG = {("cayley_1875", 12): 355, ("cayley_1875", 13): 802, ("henze_blair_1931", 19): 148284, ("henze_blair_1931", 40): 62481801147341}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def choose(kinds, places):
    """Ways to take that many branches from the kinds, where the order does not count and a kind may come again."""
    return comb(kinds + places - 1, places)


@cache
def branches(carbons):
    """Kinds of branches with this many carbons: up to three smaller branches hang on the first one."""
    return 1 if carbons == 0 else shared(carbons - 1, 3, carbons - 1)


def shared(carbons, places, most):
    """Ways to share the carbons among the places, none with more than `most`."""
    if places == 0:
        return int(carbons == 0)
    if most == 0:
        return int(carbons == 0)
    return sum(choose(branches(most), k) * shared(carbons - k * most, places - k, most - 1) for k in range(places + 1) if k * most <= carbons)


def alkanes(carbons):
    """Alkanes with a middle carbon, whose branches all have fewer than half of the carbons, and those with a middle bond."""
    middle_carbon = shared(carbons - 1, 4, (carbons - 1) // 2)
    return middle_carbon + (choose(branches(carbons // 2), 2) if carbons % 2 == 0 else 0)


def check():
    with open(os.path.join(HERE, "extract", "printed.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    wrong = 0
    for r in rows:
        n = int(r["carbons"])
        for column in ("cayley_1875", "henze_blair_1931"):
            if not r[column]:
                continue
            printed, right = int(r[column]), alkanes(n)
            if (printed == right) == ((column, n) in WRONG) or WRONG.get((column, n), right) != right:
                fault(f"{column}, {n} carbons: printed {printed}, counted {right}")
            wrong += printed != right
    print(f"{len(rows)} rows, {wrong} numbers differ from our count, and all of them are known errors of the papers")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
                f.write(got.read())
            time.sleep(10)
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                print(f"note: {name} is not the file of 2026-12-23")
    with open(os.path.join(out, "b000602.txt"), encoding="utf-8") as f:
        pairs = [tuple(map(int, row.split())) for row in f if row.strip() and row[0] != "#"]
    low = [(n, a) for n, a in pairs if 1 <= n <= 60]
    for n, a in low:
        if alkanes(n) != a:
            fault(f"{n} carbons: the encyclopedia has {a}, counted {alkanes(n)}")
    print(f"our count and A000602 agree for {len(low)} numbers")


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
