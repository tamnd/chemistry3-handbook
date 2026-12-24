#!/usr/bin/env python3
"""Esters and amides in water, Tables 5.6 and 5.8 of Mabey and Mill, 1978: get the scan and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the scan to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SCAN = "jpcrd114.pdf"
URL = "https://srd.nist.gov/JPCRD/jpcrd114.pdf"
YEAR = 365.25 * 86400
SECONDS = {"yr": YEAR, "d": 86400.0, "h": 3600.0, "min": 60.0}
MISPRINT = "pentanamide"        # the printed numbers of this row do not fit together, see CITATION.md

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    """The names with "/" are files of this folder; the other one is the scan."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def near(what, a, b, part):
    if abs(a / b - 1) > part:
        fault(f"{what}: {a:.4g} and {b:.4g}")


def check():
    for name in ("esters", "amides"):
        first, again = table("extract", name), table("typed-again", name)
        if first != again:
            fault(f"{name}: the two typings differ")
        print(f"{name}: {len(first)} rows, typed two times")
    for r in table("extract", "esters"):
        what = f"{r['acid_part']} {r['alcohol_part']}"
        parts = sum(float(r[k] or 0) for k in ("ka_h_per_s", "kn_per_s", "kb_oh_per_s"))
        near(what + ", sum", parts, float(r["kh_per_s"]), 0.06)
        near(what + ", half-life", math.log(2) / float(r["kh_per_s"]) / SECONDS[r["unit"]], float(r["half_life"]), 0.04)
    for r in table("extract", "amides"):
        parts = 1e-7 * (float(r["ka_l_per_mol_s"]) + float(r["kb_l_per_mol_s"]))
        if r["amide"] == MISPRINT:
            print(f"{MISPRINT}: the parts give {parts:.3g}, and {r['kh_per_s']} is printed")
        else:
            near(r["amide"] + ", sum", parts, float(r["kh_per_s"]), 0.035)
        near(r["amide"] + ", half-life", math.log(2) / float(r["kh_per_s"]) / YEAR, float(r["half_life_yr"]), 0.02)
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, SCAN)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as got, open(path, "wb") as f:
            f.write(got.read())
    if sha256(path) != sums()[SCAN]:
        fault(f"{SCAN} is not the scan of 2026-12-24; compare the numbers by eye")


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
