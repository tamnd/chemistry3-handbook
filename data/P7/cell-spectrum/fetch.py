"""Fetch the 54 tables of the data set cell-spectrum, join them and check the numbers.

M. Moertelmaier, M. Kasper and S. Clark, EIS data of 54 21700 cells, Zenodo (2025), doi:10.5281/zenodo.15422339, licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR       download the tables to DIR, compare the checksums, write extract/ again, then check
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-24.

The checks:
  * 54 cells with the same 44 frequencies, from 10,000 Hz down to 0.05 Hz;
  * the first cell alone is the same as the first cell in the table of all;
  * each curve crosses the level axis once, between 1000 and 2500 Hz, at 13.2 to 14.4 thousandths of an ohm;
  * each arc is lower than half of its width, and each tail climbs at 44 to 52 degrees.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

URL = "https://zenodo.org/records/15422339/files/{}?download=1"
HERE = os.path.dirname(os.path.abspath(__file__))
CELLS = [f"ID{i:02d}" for i in range(1, 55)]
HEAD = ["frequency_Hz", "z_real_ohm", "z_imag_ohm"]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.reader(f))


def write(name, rows):
    with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)


def crossing(z):
    """The place and the frequency where a curve crosses the level axis; z has (frequency, Z', -Z'')."""
    out = []
    for (f1, a1, b1), (f2, a2, b2) in zip(z, z[1:]):
        if b1 < 0 <= b2:
            t = -b1 / (b2 - b1)
            out.append((a1 + t * (a2 - a1), math.exp(math.log(f1) + t * math.log(f2 / f1))))
    return out


def check():
    every, first = table("all-cells.csv"), table("first-cell.csv")
    if every[0] != ["cell"] + HEAD or first[0] != HEAD:
        fault("a header is not the one of this program")
    rows = {c: [r[1:] for r in every[1:] if r[0] == c] for c in CELLS}
    if sum(map(len, rows.values())) != len(every) - 1:
        fault("a row belongs to no cell")
    if rows["ID01"] != first[1:]:
        fault("the first cell alone is not the first cell of all")
    places, heights = [], []
    for c, r in rows.items():
        z = [(float(f), 1000 * float(a), -1000 * float(b)) for f, a, b in r]
        if [x[0] for x in r] != [x[0] for x in first[1:]] or len(z) != 44 or z[0][0] != 10000 or abs(z[-1][0] - 0.05) > 1e-3:
            fault(f"{c}: the frequencies are not the 44 of the set")
        cut = crossing(z)
        if len(cut) != 1 or not (13.2 < cut[0][0] < 14.4 and 1000 < cut[0][1] < 2500):
            fault(f"{c}: the curve crosses the axis at {cut}")
            continue
        arc = [p for p in z if 5 < p[0] < 1000]
        top, low = max(arc, key=lambda p: p[2]), min((p for p in z if p[0] < 50), key=lambda p: p[2])
        if top[2] > 0.45 * (low[1] - cut[0][0]):
            fault(f"{c}: the arc is not flat")
        near = min(z, key=lambda p: abs(p[0] - 0.158))
        angle = math.degrees(math.atan2(z[-1][2] - near[2], z[-1][1] - near[1]))
        if not 44 < angle < 52:
            fault(f"{c}: the tail has {angle:.1f} degrees")
        places.append(cut[0][0])
        heights.append(top[2])
    print(f"{len(places)} cells: crossing {min(places):.2f} to {max(places):.2f} mohm, height {min(heights):.2f} to {max(heights):.2f} mohm")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    every = [["cell"] + HEAD]
    for c in CELLS:
        path = os.path.join(out, c + ".csv")
        if not os.path.exists(path):
            request = urllib.request.Request(URL.format(c + ".csv"), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            data = f.read()
        if hashlib.sha256(data).hexdigest() != want.get(c + ".csv"):
            fault(f"{c}.csv is not the file of the first download")
        rows = list(csv.reader(data.decode("utf-8").splitlines()))
        if rows[0] != ["Frequency_Hz", "Real_Ohm", "Imag_Ohm"]:
            fault(f"{c}.csv has another header")
        if c == "ID01":
            write("first-cell.csv", [HEAD] + rows[1:])
        every += [[c] + r for r in rows[1:]]
    write("all-cells.csv", every)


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
