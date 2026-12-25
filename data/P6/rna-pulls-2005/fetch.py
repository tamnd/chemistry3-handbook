#!/usr/bin/env python3
"""Fetch the source of the data set rna-pulls-2005 and check the numbers.

D. Collin and others, "Verification of the Crooks fluctuation theorem and recovery of RNA folding free energies",
Nature 437, 231-234 (2005), doi:10.1038/nature04061. Version of the authors: arXiv cond-mat/0512266, Table 1, page 11.

usage:
  python3 -I fetch.py DIR       download the file of arXiv to DIR and check it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The table is typed from a picture of the page. Date of the download: 2026-12-24.

The checks:
  * the two typings are the same;
  * opening costs more work in the mean than closing gives back, in each line;
  * for a bell curve of work the free energy is the mean less half the square of the spread (opening), or plus it
    (closing). For the hairpin at the two faster speeds this gives 110.2 to 110.6 kT;
  * the junction at opening is no bell curve: the same rule gives 127.5 kT there and misses the crossing by 27 kT.
"""

import csv
import hashlib
import os
import sys
import urllib.request

PDF = "cond-mat-0512266.pdf"
URL = "https://arxiv.org/pdf/cond-mat/0512266"
HERE = os.path.dirname(os.path.abspath(__file__))
faults = []


def near(what, got, want, tol, quiet=True):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.6g}, want {want:.6g} within {tol:g}")
    elif not quiet:
        print(f"{what}: {got:.6g}")


def read(folder):
    with open(os.path.join(HERE, folder, "table-1.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return [{k: v if k == "molecule" else float(v or "nan") for k, v in r.items()} for r in rows]


def bell(row):
    """The free energy from opening and from closing, if the work has the shape of a bell."""
    return (row["mean_open_kT"] - row["spread_open_kT"] ** 2 / 2,
            row["mean_close_kT"] + row["spread_close_kT"] ** 2 / 2)


def check():
    rows = read("extract")
    if str(rows) != str(read("typed-again")):
        faults.append("typing")
        print("fault: the two typings are not the same")
    near("the number of lines", len(rows), 6, 0)
    for r in rows:
        if not r["mean_open_kT"] > r["crossing_kT"] > r["mean_close_kT"]:
            faults.append(r["molecule"])
            print(f"fault: {r['molecule']}: the crossing does not lie between the two means")
    for r, want in zip(rows[:3], ((108.1, 111.1), (110.3, 110.6), (110.6, 110.2))):
        for way, got, w in zip(("open", "close"), bell(r), want):
            near(f"hairpin at {r['speed_pN_per_s']:g} pN/s, {way}, in kT", got, w, 0.06, False)
    near("mean of the six in kT", sum(sum(bell(r)) for r in rows[:3]) / 6, 110.2, 0.06, False)
    near("junction, open, in kT", bell(rows[3])[0], 127.5, 0.06, False)


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PDF)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[PDF]:
            faults.append("sum")
            print("fault: this is not the file that was read for this data set; compare the table by eye")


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
