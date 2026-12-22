#!/usr/bin/env python3
"""Rutherford's table of 1900 on the decay of the thorium emanation: get the page, and check the numbers.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the page into FOLDER, and compare its table with extract/run.csv as well
"""

import csv
import hashlib
import html
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.chemteam.info/Chem-History/Rutherford-half-life.html"
PAGE = "rutherford-half-life.html"
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table():
    with open(os.path.join(HERE, "extract", "run.csv"), newline="", encoding="utf-8") as f:
        return [(float(row["t_s"]), float(row["current"])) for row in csv.DictReader(f)]


def check():
    rows = table()
    if len(rows) != 8:
        fault(f"{len(rows)} rows, and the table has 8")
    for (t, a), (u, b) in zip(rows, rows[1:]):
        if u <= t or b >= a:
            fault(f"the reading at {u:.0f} s does not go on")
    n = len(rows)
    mean_t, mean_y = sum(t for t, _ in rows) / n, sum(math.log(c) for _, c in rows) / n
    wide = sum((t - mean_t) ** 2 for t, _ in rows)
    slope = sum((t - mean_t) * (math.log(c) - mean_y) for t, c in rows) / wide
    rest = sum((math.log(c) - mean_y - slope * (t - mean_t)) ** 2 for t, c in rows)
    error = math.sqrt(rest / (n - 2) / wide)
    half = math.log(2) / -slope
    if round(half, 1) != 60.6:
        fault(f"the half-life of the fit is {half:.2f} s, and the text has 60.6 s")
    if not 45 < half < 75:
        fault("the fit does not agree with the 'about one minute' of the paper")
    print(f"{n} readings; half-life {half:.1f} s with an uncertainty of {half * error / -slope:.1f} s from the scatter")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    path = os.path.join(out, PAGE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        data = f.read()
    if hashlib.sha256(data).hexdigest() != want[PAGE]:
        fault(f"{PAGE} is not the file that was read for this data set")
    words = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", data.decode("latin-1"))))
    part = words[words.index("Current 0 1 ") + len("Current "):words.index("Fig. 2, curve A")]
    found = [float(s) for s in part.split()]
    mine = [x for row in table() for x in row]
    if found != mine:
        fault(f"the page has {found}, and run.csv has {mine}")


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
