#!/usr/bin/env python3
"""Pressures and volumes of one mixture of ammonia, nitrogen and hydrogen, measured in 1940.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the image of the page into FOLDER, to compare the table by eye

The numbers are typed from the page image. The site makes the image when somebody asks for it. The checksum is that of 2026-12-23, and a new image can differ.

The checks:
  * the two typings are the same;
  * the pressure grows with the temperature and falls with the volume;
  * at one volume the pressure lies on a straight line against the temperature within 1.5 atm or 0.4 percent, as page 10 says.
"""

import csv
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://archive.org/download/DTIC_AD0843492/page/n13_w1200.jpg"      # page 9 of the report
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(folder):
    with open(os.path.join(HERE, folder, "table-5.csv"), newline="", encoding="utf-8") as f:
        return [[float(q) for q in row] for row in list(csv.reader(f))[1:]]


def check():
    rows = table("extract")
    if rows != table("typed-again"):
        fault("the two typings differ")
    if len(rows) != 6:
        fault(f"{len(rows)} rows and not 6")
    worst = 0
    for v, *p in rows:
        if not p[0] < p[1] < p[2] < p[3]:
            fault(f"at {v} cm3/mol the pressure does not grow with the temperature")
        for i in (0, 1):
            bend = abs(p[i] - 2 * p[i + 1] + p[i + 2])
            worst = max(worst, bend)
            if bend > max(1.5, 0.004 * p[i]):
                fault(f"at {v} cm3/mol the pressures do not lie on a line")
    for a, b in zip(rows, rows[1:]):
        if not a[0] > b[0] or any(x >= y for x, y in zip(a[1:], b[1:])):
            fault(f"the row at {b[0]} cm3/mol is out of order")
    print(f"{len(rows)} volumes at 4 temperatures; largest bend of a line {worst:.1f} atm")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
    with urllib.request.urlopen(request, timeout=120) as r, open(os.path.join(out, "page-9.jpg"), "wb") as f:
        f.write(r.read())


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
