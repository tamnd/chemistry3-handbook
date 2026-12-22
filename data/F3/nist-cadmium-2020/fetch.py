#!/usr/bin/env python3
"""Cadmium in chocolate and in peanut butter, measured by many laboratories: check the typed numbers.

NIST Interagency Report 8308 (2020), Table 2-2, page 36.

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
    "NIST.IR.8308.pdf": "https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8308.pdf",
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


COUNTS = {"chocolate": 21, "peanut-butter": 22}
# D019 gave more digits than the report prints: its first value stands there as 0.00.
# For D047 the printed values give 0.00125, and the report prints 0.0013.
MISFITS = {("chocolate", "D019", "mean"), ("chocolate", "D019", "s"), ("chocolate", "D047", "s")}


def spread(cells):
    values = [float(c) for c in cells if c != "nan"]
    return mean(values), stdev(values) if len(values) > 1 else None


def digits(s):
    return len(s.split(".")[1]) if "." in s else 0


def check():
    rows = table("cadmium")
    for name, count in COUNTS.items():
        found = [r for r in rows if r["sample"] == name]
        if len(found) != count:
            fault(f"{name}: {len(found)} laboratories and not {count}")
    for r in rows:
        key, cells = (r["sample"], r["laboratory"]), [r[k + "_mg_per_kg"] for k in "abc"]
        if any(c.startswith("<") for c in cells):
            continue                                  # below what the method can see
        m, s = spread(cells)
        for what, value, text in (("mean", m, r["mean_mg_per_kg"]), ("s", s, r["sd_mg_per_kg"])):
            if value is None:
                if text != "nan":
                    fault(f"{key}: a standard deviation of one value")
            elif abs(value - float(text)) > 0.51 * 10 ** -digits(text) and (*key, what) not in MISFITS:
                fault(f"{key}, {what}: {value:.4f}, and the report prints {text}")
    print(f"{len(rows)} rows: the means and the standard deviations are the printed ones, except {len(MISFITS)}")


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
