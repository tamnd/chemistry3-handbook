#!/usr/bin/env python3
"""Two tables of Rutherford's book of 1905 on the active deposit of thorium: get the text of the scan, and check the numbers.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the text into FOLDER, and compare its tables with extract/ as well
"""

import csv
import hashlib
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "radioactivity00ruth_djvu.txt"
URL = "https://archive.org/download/radioactivity00ruth/" + PAGE
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))[1:]
    return [(float(a), float(b)) for a, b in rows]


def share(t, first, second):
    """The activity of B at the time t as a share of its top, for the two half-lives."""
    p, q = math.log(2) / first, math.log(2) / second
    top = math.log(q / p) / (q - p)
    return (math.exp(-p * t) - math.exp(-q * t)) / (math.exp(-p * top) - math.exp(-q * top))


def misfit(first, second):
    rows = table("short")
    return math.sqrt(sum((y - share(t, first, second)) ** 2 for t, y in rows) / len(rows))


def check():
    long, short = table("long"), table("short")
    if (len(long), len(short)) != (9, 6):
        fault(f"{len(long)} and {len(short)} rows, and the tables have 9 and 6")
    if any(u <= t or b >= a for (t, a), (u, b) in zip(long, long[1:])):
        fault("the long table does not fall")
    if max(short, key=lambda r: r[1])[0] != 220:
        fault("the top of the short table is not at 220 min")
    n = len(long)
    mean_t, mean_y = sum(t for t, _ in long) / n, sum(math.log(c) for _, c in long) / n
    slope = sum((t - mean_t) * (math.log(c) - mean_y) for t, c in long) / sum((t - mean_t) ** 2 for t, _ in long)
    half = math.log(2) / -slope
    if round(half, 1) != 10.5:
        fault(f"the half-life of the line is {half:.2f} h, and the text has 10.5 h")
    # the column "theoretical value" of page 353, for 11 h and 55 min, not more than 0.01 away
    book = {15: 0.22, 30: 0.38, 60: 0.64, 120: 0.90, 220: 1.00, 305: 0.97}
    for t, y in book.items():
        if abs(share(t, 660, 55) - y) > 0.01:
            fault(f"at {t} min the formula gives {share(t, 660, 55):.3f}, and the book computes {y}")
    if abs(misfit(660, 55) - misfit(55, 660)) > 1e-12:
        fault("the exchange of the half-lives changes the fit")
    print(f"9 and 6 readings; half-life after the long exposure {half:.1f} h; misfit of 11 h and 55 min {misfit(660, 55):.4f}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    path = os.path.join(out, PAGE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        data = f.read()
    if hashlib.sha256(data).hexdigest() != want[PAGE]:
        fault(f"{PAGE} is not the file that was read for this data set")
    # the machine read a point in the middle of a line as a hyphen or as a small ring
    words = re.sub(r"\s+", " ", data.decode("utf-8", "replace"))
    part = words[words.index("rod. Time in hours ") + 19:words.index("The results are shown graphically in Fig. 64")]
    found = [float(s.replace("-", ".")) for s in part.replace("Current", "").split()]
    if found != [t for t, _ in table("long")] + [c for _, c in table("long")]:
        fault(f"the scan has {found}, and long.csv has other numbers")
    begin = words.index("Observed value of Itllr") + 23
    rows = [s.translate({0x2022: ".", 0x5E: "."}) for s in words[begin:words.index("After 5 hours the activity decreased")].split()]
    if [float(s) for s in rows[0::3]] != [t for t, _ in table("short")] or [float(s) for s in rows[2::3]] != [y for _, y in table("short")]:
        fault(f"the scan has {rows}, and short.csv has other numbers")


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
