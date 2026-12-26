#!/usr/bin/env python3
"""The molar masses in Standard Reference Material 1475, a linear polyethylene (National Bureau of Standards, 1972 and 1978): check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the two sources to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {
    "1475.pdf": "https://tsapps.nist.gov/srmext/certificates/archives/1475.pdf",
    "jresv76An2p163_A1b.pdf": "https://nvlpubs.nist.gov/nistpubs/jres/76A/jresv76An2p163_A1b.pdf",
}
TABLES = ("distribution", "runs", "fractions")

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def averages(rows, edge):
    """Both averages from strips; edge 0 takes the lower end of each strip, 0.5 the middle of log M, 1 the upper end."""
    parts = []
    for (a, below), (b, upto) in zip(rows, rows[1:]):
        parts.append(((upto - below) / 100, 10 ** (a + edge * (b - a))))
    mass = sum(w for w, _ in parts)
    return mass / sum(w / m for w, m in parts), sum(w * m for w, m in parts) / mass


def check():
    for name in TABLES:
        if table("extract", name) != table("typed-again", name):
            fault(f"{name}: the two typings are not the same")
    rows = [(float(r["log10_molar_mass"]), float(r["mass_percent_below"])) for r in table("extract", "distribution")]
    if len(rows) != 57 or any(b[0] <= a[0] or b[1] <= a[1] for a, b in zip(rows, rows[1:])):
        fault("distribution: both columns must rise in 57 rows")
    # one row is one millilitre of outflow: the calibration of 1972 gives back equal steps of 0.2 count
    count = [(0.106 + math.sqrt(0.106**2 + 4 * 0.0051 * (7.4 - m))) / (2 * 0.0051) for m, _ in rows]
    steps = [a - b for a, b in zip(count, count[1:])]
    if any(abs(s - 0.2) > 0.006 for s in steps[:-2]) or any(abs(s - 0.4) > 0.012 for s in steps[-2:]):
        fault("distribution: the rows are not equal steps of the volume")
    for edge, word in ((0, "lower edge"), (0.5, "middle"), (1, "upper edge")):
        print("56 strips, {}: Mn {:.0f}, Mw {:.0f} g/mol".format(word, *averages(rows, edge)))
    # the printed means and standard deviations of the twelve runs; the printed deviation of Mz does not come out, see CITATION.md
    runs = [r for r in table("extract", "runs") if "rerun" not in r["sample"]]
    for column, mean, sd in (("mn", 18310, 1250), ("mw", 53070, 2140), ("mz", 138000, None)):
        x = [float(r[column + "_g_per_mol"]) for r in runs]
        m = sum(x) / 12
        s = math.sqrt(sum((v - m) ** 2 for v in x) / 11)
        print(f"twelve runs, {column}: mean {m:.0f}, standard deviation {s:.0f} g/mol")
        if abs(m - mean) > 0.0005 * mean or (sd and abs(s - sd) > 0.01 * sd):
            fault(f"runs, {column}: the printed mean {mean} or the printed deviation {sd} does not come out")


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
                fault(f"{name} is not the file of 2026-12-24; compare the numbers by eye")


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
