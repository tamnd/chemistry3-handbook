#!/usr/bin/env python3
"""Ten syntheses of silver chloride by Theodore Richards and Roger Wells, 1905: check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the text of the book to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "revisionofatomic00richuoft_djvu.txt"
SOURCES = {NAME: "https://archive.org/download/revisionofatomic00richuoft/" + NAME}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("extract", "ratios")
    if rows != table("typed-again", "ratios"):
        fault("ratios: the two typings are not the same")
    if len(rows) != 10 or [r["way"] for r in rows].count("dish") != 3:
        fault("ratios: not ten experiments, three of them in the dish")
    parts = []
    for r in rows:
        x = 100 * float(r["chloride_g"]) / float(r["silver_g"])
        parts.append(x)
        if abs(x - float(r["parts_from_100"])) > 0.0011:
            fault(f"experiment {r['exp']}: the two masses give {x:.4f} and not {r['parts_from_100']}")
    silver, chloride = (sum(float(r[k]) for r in rows) for k in ("silver_g", "chloride_g"))
    if round(silver, 5) != 82.66887 or round(chloride, 5) != 109.83951:
        fault("ratios: the sums are not the printed totals 82.66887 and 109.83951")
    mean = sum(parts) / 10
    s = (sum((x - mean) ** 2 for x in parts) / 9) ** 0.5
    if round(mean, 3) != 132.867:
        fault("ratios: the mean is not the printed 132.867")
    print(f"mean {mean:.4f} g of silver chloride from 100 g of silver, standard deviation of one experiment {s:.4f}")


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
                fault(f"{name} is not the file of 2026-12-23; compare the numbers by eye")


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
