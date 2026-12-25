"""Fetch the two archives of the data set growing-spectrum, take one cell out and check the numbers.

Y. Zhang, Q. Tang, Y. Zhang, J. Wang, U. Stimming and A. A. Lee, Identifying degradation patterns of lithium ion batteries from impedance
spectroscopy using machine learning, Zenodo (2020), doi:10.5281/zenodo.3633835, licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR       download the archives to DIR (119 MB), compare the checksums, write extract/ again, then check (needs numpy)
  python3 -I fetch.py --check   check the numbers only, without the network and without other packages

Date of the first download: 2026-12-24.

The checks:
  * four spectra of the cell 35C01, charged and rested, with 60 frequencies each from 20,000 Hz down;
  * the left end moves from 0.29 to 0.31 ohm, and the arc grows from 0.42 to 0.98 ohm;
  * the charge that the cell gives falls from 40.1 to 14.4 mAh.
"""

import csv
import hashlib
import os
import sys
import urllib.parse
import urllib.request
import zipfile

URL = "https://zenodo.org/records/3633835/files/{}?download=1"
HERE = os.path.dirname(os.path.abspath(__file__))
CELL, CYCLES = "35C01", (1, 110, 219, 327)
SPECTRA = ["cycle", "frequency_Hz", "z_real_ohm", "z_imag_ohm"]
CHARGE = ["cycle", "charge_in_mAh", "charge_out_mAh"]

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


def ends(z):
    """The left end on the axis, and the lowest point of the valley after the arc; z has (frequency, Z', -Z'')."""
    k = next(i for i in range(len(z) - 1) if z[i][2] < 0 <= z[i + 1][2])
    (_, a, u), (_, b, v) = z[k], z[k + 1]
    top = max((i for i in range(k, len(z)) if z[i][0] > 1), key=lambda i: z[i][2])
    low = min(range(top, len(z)), key=lambda i: z[i][2])
    return a - u * (b - a) / (v - u), z[low][1], z[top]


def check():
    rows, charge = table("spectra-35C01.csv"), table("charge-35C01.csv")
    if rows[0] != SPECTRA or charge[0] != CHARGE:
        fault("a header is not the one of this program")
    out = {int(c): float(o) for c, _i, o in charge[1:] if o}
    print("cycle, left end, arc, top at, charge")
    want = {1: (0.29, 0.42, 40.1), 110: (0.29, 0.53, 32.1), 219: (0.30, 0.61, 28.1), 327: (0.31, 0.98, 14.4)}
    for n in CYCLES:
        z = [(float(f), float(a), -float(b)) for c, f, a, b in rows[1:] if int(c) == n]
        if len(z) != 60 or not 19_000 < z[0][0] < 21_000 or z[-1][0] > 0.03 or any(p[0] <= q[0] for p, q in zip(z, z[1:])):
            fault(f"cycle {n}: the frequencies are not right")
        left, valley, top = ends(z)
        q = out.get(n)
        print(f"{n}, {left:.3f}, {valley - left:.3f}, {top[0]:.1f} Hz, {q}")
        a, b, c = want[n]
        if abs(left - a) > 0.006 or abs(valley - left - b) > 0.006 or q is None or abs(q - c) > 0.06:
            fault(f"cycle {n}: a number is not the one of the text")


def fetch(out):
    import numpy as np

    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = dict(reversed(row.rstrip("\n").split("  ", 1)) for row in f)

    def get(name):
        path = os.path.join(out, name.replace(" ", "-"))
        if not os.path.exists(path):
            request = urllib.request.Request(URL.format(urllib.parse.quote(name)), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=900) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want.get(name.replace(" ", "-")):
                fault(f"{name} is not the file of the first download")
        return zipfile.ZipFile(path)

    # State V of the paper: after a full charge and 15 minutes of rest. Columns: time, cycle, frequency, Z', -Z'', size, angle.
    lines = get("EIS data.zip").read(f"EIS data/EIS_state_V_{CELL}.txt").decode("latin1").splitlines()
    rows = [r.split() for r in lines if r.strip()]
    spectra = [SPECTRA]
    for n in CYCLES:
        spectra += [[n, f"{float(r[2]):.5g}", r[3], f"{-float(r[4]):.5f}"] for r in rows if float(r[1]) == n]
    write("spectra-35C01.csv", spectra)

    # Columns: time, cycle, 1 for in and 0 for out, charge in mAh since the start of this half.
    # This file counts its 327 cycles from 0, the file of the spectra from 1. We write both from 1.
    lines = get("Capacity data.zip").read(f"Capacity data/Data_Capacity_{CELL}.txt").decode("latin1").splitlines()[1:]
    a = np.array([[float(x) for x in r.split()] for r in lines if len(r.split()) == 4])
    charge = [CHARGE]
    for n in np.unique(a[:, 1]):
        half = []
        for sign in (1, 0):
            m = (a[:, 1] == n) & (a[:, 2] == sign)
            half.append(f"{a[m, 3].max():.4f}" if m.any() else "")
        charge.append([int(n) + 1, *half])
    write("charge-35C01.csv", charge)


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
