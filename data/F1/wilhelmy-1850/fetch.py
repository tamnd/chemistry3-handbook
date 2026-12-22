#!/usr/bin/env python3
"""Wilhelmy's table of 1850 on sugar and nitric acid: get the page, and check the numbers.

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
URL = "https://web.lemoyne.edu/~giunta/wilhelmy.html"
PAGE = "wilhelmy.html"
Z0 = 46.75                             # degrees, the reading before the acid came in
M_START, M_WARM, M_END = 0.3966, 0.3846, 0.404   # the turn to the left at the end, for one degree of Z0
# The first eight values of M in the paper, one for each quarter of an hour: they come from the first nine readings.
QUARTERS = [0.0204467, 0.0197215, 0.0204460, 0.0195529, 0.0204748, 0.0214880, 0.0226069, 0.0213903]
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table():
    with open(os.path.join(HERE, "extract", "run.csv"), newline="", encoding="utf-8") as f:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def left(rotation, m):
    """log10(Z0/Z), where Z is the turn of the sugar that is left (the formula of the paper)."""
    return math.log10(Z0 / (Z0 - (Z0 - rotation) / (1 + m)))


def check():
    rows = table()
    if len(rows) != 20:
        fault(f"{len(rows)} rows, and the table has 20")
    for a, b in zip(rows, rows[1:]):
        if b["t_min"] <= a["t_min"] or b["rotation_deg"] >= a["rotation_deg"]:
            fault(f"the reading at {b['t_min']} min does not go on")
    logs = [left(r["rotation_deg"], M_START) for r in rows]
    for i, want in enumerate(QUARTERS):
        if abs(logs[i + 1] - logs[i] - want) > 3e-4:
            fault(f"interval {i + 1}: {logs[i + 1] - logs[i]:.5f}, and the paper has {want}")
    seen = 0
    for r in rows:
        if math.isnan(r["printed_log"]):
            continue
        seen += 1
        low, high = left(r["rotation_deg"], M_END), left(r["rotation_deg"], M_WARM)
        if not low - 1e-3 < r["printed_log"] < high + 1e-3:
            fault(f"{r['t_min']:.0f} min: the printed logarithm {r['printed_log']} is not between {low:.4f} and {high:.4f}")
    print(f"{len(rows)} readings, {len(QUARTERS)} intervals and {seen} printed logarithms fit; "
          f"the end of the turn is {-M_START * Z0:.2f} degrees")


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
    words = html.unescape(re.sub(r"<[^>]+>", " ", data.decode("latin-1")))
    words = re.sub(r"\s+", " ", words.replace("\N{MINUS SIGN}", "-"))
    part = words[words.index("before mixing"):words.index("As can be seen")]
    # a reading is a signed number behind the time; the decimals stand behind a comma
    found = [float(s.replace(" ", "").replace("°", "").replace(",", ".")) for s in
             re.findall(r"(?<= )[+\-] ?\d+ ?°?(?:, ?\d+)?", part)]
    mine = [r["rotation_deg"] for r in table()][1:]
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
