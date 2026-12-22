#!/usr/bin/env python3
"""Three tables of W. J. Youden, "Experimentation and Measurement": check the typed numbers.

NBS Special Publication 672 (1984): Table 2 (page 31), Table 6 (page 42) and Table 16 (page 94).

usage:
  python3 -I fetch.py DIR       download the source to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request
from statistics import mean, stdev

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {
    "nbsspecialpublication672.pdf": "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication672.pdf",
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def same(what, value, printed, digits):
    """The value, rounded as the source prints it, has to be the printed one."""
    if abs(value - printed) > 0.501 * 10 ** -digits:
        fault(f"{what}: {value:.{digits + 2}f}, and the source prints {printed:.{digits}f}")
    else:
        print(f"{what}: {value:.{digits + 2}f}, printed {printed:.{digits}f}")


def check():
    rows = {r.pop("student"): [float(x) for x in r.values()] for r in table("paper")}
    if len(rows) != 24:
        fault(f"paper: {len(rows)} students and not 24")
    kept = [x for v in rows.values() for x in v if x != 0.0466]     # Youden leaves this one out, as a mistake
    if len(kept) != 95:
        fault(f"paper: {len(kept)} readings and not 95")
    same("paper, total of 95 readings in mm", sum(kept), 7.3239, 4)
    same("paper, mean", mean(kept), 0.07709, 5)
    same("paper, mean of 23 ranges", mean(max(v) - min(v) for k, v in rows.items() if k != "U"), 0.00483, 5)
    same("paper, smallest reading", min(kept), 0.0655, 4)
    same("paper, largest reading", max(kept), 0.0864, 4)

    rod = table("rod")
    first, second = [float(r["first_percent"]) for r in rod], [float(r["second_percent"]) for r in rod]
    if [(r["bar"], r["position"]) for r in rod] != [(b, str(p)) for b in ("1", "5", "20", "50", "85") for p in range(1, 11)]:
        fault("rod: the spots are not 1 to 10 on the bars 1, 5, 20, 50 and 85")
    same("rod, smallest result in percent", min(first + second), 0.062, 3)
    same("rod, largest result", max(first + second), 0.082, 3)
    gaps = [round(1000 * (a - b)) for a, b in zip(first, second)]
    plus, minus, zero = sum(g > 0 for g in gaps), sum(g < 0 for g in gaps), gaps.count(0)
    if (plus + zero / 2, minus + zero / 2) != (40, 10):              # Youden halves the pairs with no difference
        fault(f"rod: {plus} plus, {minus} minus and {zero} equal do not give 40 and 10")
    print(f"rod: {plus} plus, {minus} minus, {zero} equal; means {mean(first):.5f} and {mean(second):.5f} percent;"
          f" all 100: mean {mean(first + second):.5f}, s {stdev(first + second):.5f}")

    sun = table("sun")
    if [int(r["number"]) for r in sun] != list(range(1, 16)):
        fault("sun: the rows are not 1 to 15")
    for r in sun:
        v, low, high = (float(r[k + "_million_miles"]) for k in ("value", "low", "high"))
        if not low < v < high or abs((low + high) / 2 - v) > 0.006:
            fault(f"sun, row {r['number']}: the value is not in the middle of its limits")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file of 2026-12-22; compare the numbers by eye")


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
