#!/usr/bin/env python3
"""The hours of sleep of ten patients in the paper of Student, 1908: check the typed numbers.

"The Probable Error of a Mean", Biometrika 6, 1 (1908), Illustration I, read in the copy of the University of York, page 20.

usage:
  python3 -I fetch.py DIR       download the source to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request
from statistics import mean, pstdev

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {
    "student.pdf": "https://www.york.ac.uk/depts/maths/histstat/student.pdf",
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
    rows = table("sleep")
    if [r["patient"] for r in rows] != [str(i) for i in range(1, 11)]:
        fault("the patients are not 1 to 10")
    for r in rows:
        if abs(float(r["laevo_h"]) - float(r["dextro_h"]) - float(r["difference_h"])) > 1e-9:
            fault(f"patient {r['patient']}: the difference does not fit the two numbers beside it")
    # Student divides by N and not by N - 1.
    for name, m, s in (("dextro_h", 0.75, 1.70), ("laevo_h", 2.33, 1.90), ("difference_h", 1.58, 1.17)):
        column = [float(r[name]) for r in rows]
        same(f"{name}, mean", mean(column), m, 2)
        same(f"{name}, s.d. with N", pstdev(column), s, 2)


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
