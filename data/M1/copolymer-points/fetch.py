#!/usr/bin/env python3
"""Seven mixtures of two monomers and the chains that came from them: Table 2 of Peltekoff and others, Polymers 2020, 12, 1231.

usage:
  python3 -I fetch.py DIR       download the page of the paper to DIR and compare its Table 2 with the file, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://www.mdpi.com/2073-4360/12/6/1231"
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder):
    with open(os.path.join(HERE, folder, "points.csv"), newline="", encoding="utf-8") as f:
        return [(r["mixture"], r["chain"]) for r in csv.DictReader(f)]


def chain(f, r1, r2):
    """The share of monomer 1 in the chain from a mixture with the share f, by the equation of Mayo and Lewis."""
    g = 1 - f
    return (r1 * f * f + f * g) / (r1 * f * f + 2 * f * g + r2 * g * g)


def misses(points, r1, r2):
    """The sum of the squares of the misses."""
    return sum((chain(f, r1, r2) - share) ** 2 for f, share in points)


def check():
    rows = table("extract")
    if len(rows) != 7:
        fault(f"{len(rows)} rows and not 7")
    if rows != table("typed-again"):
        fault("the two typings differ")
    points = [(float(a), float(b)) for a, b in rows]
    least, r1, r2 = min((misses(points, a / 100, b / 100), a / 100, b / 100) for a in range(100, 1000, 2) for b in range(0, 200))
    print(f"best pair {r1:.2f} and {r2:.2f}, sum of squares {least:.4f}; printed pair 3.50 and 0.20, sum of squares {misses(points, 3.5, 0.2):.4f}")
    if (round(r1, 1), round(r2, 1)) != (3.6, 0.8):
        fault("the best pair is not the one of the book")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "polym12061231.html")
    if not os.path.exists(path):
        request = urllib.request.Request(PAGE, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    found = []
    for row in re.findall(r"(?s)<tr.*?</tr>", text):
        cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"(?s)<td.*?</td>", row)]
        if len(cells) == 6 and re.fullmatch(r"PFS/MMA-\d\d/\d\d", cells[0]) and re.fullmatch(r"0\.\d\d", cells[2]):
            found.append((cells[1], cells[2]))
    if found[:7] != table("extract"):
        fault("Table 2 of the page has other numbers; compare them by eye")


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
