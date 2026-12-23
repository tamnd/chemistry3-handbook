#!/usr/bin/env python3
"""Joule's rubber of 1859: the length of a piece of vulcanized rubber under a fixed pull at four temperatures, and how much
warmer it gets when it is stretched. For P3, Chapter 6.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the pictures of the pages 434 and 436 into FOLDER, to read them again
"""

import csv
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://archive.org/download/scientificpapers01joul/page/n{}.jpg"
PAGES = {434: 471, 436: 473}
# The last column of the table: the part of the length at 0 °C that goes for one degree, as 1/n.
PRINTED = {14: 2854, 7: 3536, 21: 2124, 28: 1001, 35: 687, 42: 628}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def check():
    rows = table("lengths.csv")
    if len(rows) != 24 or {r["pull_lb"] for r in rows} != set(PRINTED):
        fault("the table has six pulls with four rows each")
    for r in rows:
        if not math.isnan(r["t_down_C"]):
            for a, b, m, off in (("t_up_C", "t_down_C", "t_mean_C", 0.006), ("length_up_in", "length_down_in", "length_mean_in", 0.0021)):
                if abs((r[a] + r[b]) / 2 - r[m]) > off:
                    fault(f"{r['pull_lb']:.0f} lb, {r['t_mean_C']} °C: the mean of {r[a]} and {r[b]} is not {r[m]}")
    for pull, n in PRINTED.items():
        mine = [(r["t_mean_C"], r["length_mean_in"]) for r in rows if r["pull_lb"] == pull]
        if any(b[1] >= a[1] for a, b in zip(mine, mine[1:])):
            fault(f"{pull} lb: a warmer piece is not shorter")
        (t0, l0), (t1, l1) = mine[0], mine[-1]
        slope = (l0 - l1) / (t1 - t0)
        found = (l0 + slope * t0) / slope
        print(f"{pull} lb: shorter by 1/{found:.0f} of the length at 0 °C for each degree, and the table prints 1/{n}")
        if abs(found / n - 1) > 0.02:
            fault(f"{pull} lb: the first and the last row do not give 1/{n}")
    warm = table("warming.csv")
    if len(warm) != 10 or any(b["length_in"] <= a["length_in"] for a, b in zip(warm, warm[1:])):
        fault("the ten lengths of the second table do not grow")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for number, leaf in PAGES.items():
        request = urllib.request.Request(URL.format(leaf), headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(os.path.join(out, f"page-{number}.jpg"), "wb") as f:
            f.write(r.read())
        print(f"page-{number}.jpg: compare it with extract/ by eye")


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
