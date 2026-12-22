"""Fetch the source of the data set pachucki-2010 and check the numbers.

K. Pachucki, "Born-Oppenheimer potential for H2", Physical Review A 82, 032509 (2010), doi:10.1103/PhysRevA.82.032509,
arXiv:1007.0322.

usage:
  python3 -I fetch.py DIR           download the preprint to DIR, read Table IV with pdftotext, and compare
  python3 -I fetch.py --write DIR   the same, and write extract/h2-curve.csv from the table
  python3 -I fetch.py --check       check the numbers only, without the network

Date of the first download: 2026-12-22.

The checks compare the calculated curve with measured numbers that are not in it. Its lowest point must be at the bond
length of the hydrogen molecule from spectra, 74.144 pm. Its bend there must give the vibration, 4401.2 cm-1. Both
are constants of K. P. Huber and G. Herzberg in the NIST Chemistry WebBook.
"""

import csv
import hashlib
import math
import os
import re
import subprocess
import sys
import urllib.request

URL = "https://arxiv.org/pdf/1007.0322v2"
PDF = "1007.0322v2.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "h2-curve.csv")
BOHR, HARTREE = 52.9177210544, 2625.4996395               # pm, kJ/mol (CODATA 2022)
LENGTH, WAVE = 74.144, 4401.21                            # pm, 1/cm: H2, Huber and Herzberg
MASS = 1.00782503 / 2 * 1.66053907e-27                    # kg, the reduced mass of the pair
AVOGADRO, LIGHT = 6.02214076e23, 2.99792458e10            # 1/mol, cm/s

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        fault(f"{what}: {got:.6g}, want {want:.6g} within {tol:g}")


def read_table(path):
    """Table IV as the text of the extract: the distance in bohr up to 13, and the energy in hartree."""
    text = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True, check=True).stdout
    text = text[text.index("TABLE IV"):text.index("TABLE V:")]
    rows = {}
    for r, sign, whole, digits in re.findall(r"(?<![\d.])(\d{1,2}\.\d\d)\s+(\u2212?)(\d)\.((?:\d{1,4} ?)+)\(", text):
        rows[float(r)] = float(f"{'-' if sign else ''}{whole}.{digits.replace(' ', '')}")
    lines = ["r_bohr,E_hartree,d_pm,E_kJ_per_mol"]
    for r, e in sorted(rows.items()):
        lines.append(f"{r:.2f},{e:.9f},{r * BOHR:.3f},{(e + 1) * HARTREE:.3f}")
    return "\n".join(lines) + "\n"


def check():
    with open(OUT, encoding="utf-8") as f:
        rows = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]
    if len(rows) != 75:
        fault(f"{len(rows)} rows, want 75")
    for r in rows:
        near(f"{r['r_bohr']} bohr in pm", r["d_pm"], r["r_bohr"] * BOHR, 0.001)
        near(f"the energy at {r['r_bohr']} bohr in kJ/mol", r["E_kJ_per_mol"], (r["E_hartree"] + 1) * HARTREE, 0.001)
    low = min(rows, key=lambda r: r["E_hartree"])
    i = rows.index(low)
    if not all(a["E_hartree"] > b["E_hartree"] for a, b in zip(rows[:i], rows[1:i + 1])) or \
            not all(a["E_hartree"] < b["E_hartree"] for a, b in zip(rows[i:], rows[i + 1:])):
        fault("the curve does not fall to one lowest point and rise again")
    (x0, y0), (x1, y1), (x2, y2) = ((r["d_pm"], r["E_kJ_per_mol"]) for r in rows[i - 2:i + 3:2])
    s, t = (y1 - y0) / (x1 - x0), (y2 - y1) / (x2 - x1)
    bend = 2 * (t - s) / (x2 - x0)                          # kJ/mol for a square picometre
    floor = (x0 + x1) / 2 - s / bend
    wave = math.sqrt(bend * 1e27 / AVOGADRO / MASS) / (2 * math.pi * LIGHT)
    near("the lowest point in pm", floor, LENGTH, 0.1)
    near("the vibration in 1/cm", wave, WAVE, 0.01 * WAVE)
    print(f"{len(rows)} distances; the floor is at {floor:.2f} pm (measured {LENGTH}), and the bend there gives a "
          f"vibration of {wave:.0f} per cm (measured {WAVE:.0f})")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PDF)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    if write:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(read_table(path))
        return
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[PDF]:
            fault("the preprint is not the file that was read for this data set")
    with open(OUT, encoding="utf-8") as f:
        if f.read() != read_table(path):
            fault("extract/h2-curve.csv is not Table IV; run fetch.py --write DIR")


def main(args):
    write = args[:1] == ["--write"]
    if args != ["--check"]:
        if len(args) != 1 + write:
            print(__doc__)
            return 2
        fetch(args[-1], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
