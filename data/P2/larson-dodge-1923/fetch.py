"""Fetch the source of the data set larson-dodge-1923 and check the numbers.

A. T. Larson and R. L. Dodge, "The ammonia equilibrium", Journal of the American Chemical Society 45, 2918-2930 (1923),
doi:10.1021/ja01665a017.

usage:
  python3 -I fetch.py DIR       download the pictures of the two pages to DIR and check them, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The numbers are typed from the page images, so the program cannot read them from the scan. The pictures are there for a person
who wants to compare. Date of the first download: 2026-12-23.

The checks:
  * the two typings are the same, and each place of Table I has its constant in Table II;
  * each constant of Table II follows from the percentage of Table I and the gas of page 2924 within 0.7 percent;
  * the percentage falls with the temperature and rises with the pressure.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

SCAN = "https://archive.org/download/dli.ernet.229538/page/n%d_w1200.jpg"   # volume 45 at the Internet Archive
PAGES = {"page-2925.jpg": 2925 - 1580, "page-2926.jpg": 2926 - 1580}
HERE = os.path.dirname(os.path.abspath(__file__))
H2, N2, AR = 0.762, 0.235, 0.003                   # the parts of the gas before the catalyst, page 2924

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), encoding="utf-8") as f:
        rows = csv.reader(f)
        next(rows)
        return {(int(t), int(p)): float(v) for t, p, v in rows}


def root_k(percent, p):
    """p(NH3) / (p(N2)^(1/2) p(H2)^(3/2)) in 1/atm for a gas that began with the parts H2, N2 and AR."""
    y = percent / 100
    x = y / (2 * (1 + y))                          # nitrogen that has reacted, for one mole of gas at the start
    n2, h2 = (N2 - x) / (1 - 2 * x), (H2 - 3 * x) / (1 - 2 * x)
    if abs(y + n2 + h2 + AR / (1 - 2 * x) - 1) > 1e-12:
        fault("the parts of the gas do not make 1")
    return y / (math.sqrt(n2) * h2 ** 1.5 * p)


def check():
    percent, root = table("extract", "table-1"), table("extract", "table-2")
    for name, first in (("table-1", percent), ("table-2", root)):
        if table("typed-again", name) != first:
            fault(name + ": the two typings differ")
    if set(percent) != set(root) or len(percent) != 28:
        fault("the two tables do not have the same 28 places")
    off = {at: root_k(v, at[1]) / root[at] - 1 for at, v in percent.items()}
    for (t, p), d in off.items():
        if abs(d) > 0.007:
            fault(f"{t} C, {p} atm: the constant is off by {100 * d:.1f} percent")
    for t, p in percent:
        if percent.get((t + 25, p), 0) >= percent[t, p]:
            fault(f"{p} atm: the percentage does not fall from {t} C")
        if any(percent[t, q] <= percent[t, p] for q in (30, 50, 100) if q > p and (t, q) in percent):
            fault(f"{t} C: the percentage does not rise from {p} atm")
    print(f"{len(off)} constants; computed again they differ by {100 * min(off.values()):+.1f} to {100 * max(off.values()):+.1f} percent")


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, n in PAGES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(SCAN % n, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        if sha256(path) != want[name]:
            print(f"note: {name} is not the picture that was read for this data set; the archive draws it anew. Compare by eye.")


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
