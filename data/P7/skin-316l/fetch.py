"""Fetch the source of the data set skin-316l and check the numbers.

T. Amand, M. Olivier, L. Bertolucci Coelho, polarisation curves of 316L in NaCl, Zenodo 2025, doi 10.5281/zenodo.15284154.

usage:
  python3 -I fetch.py DIR       download the archive to DIR, read the 84 curves again and compare, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import os
import statistics
import sys
import urllib.request
import zipfile

SOURCE = "Potentiodynamic_polarisation_curves_pitting_descriptors_316LSS.zip"
URL = "https://zenodo.org/records/15284154/files/" + SOURCE
HERE = os.path.dirname(os.path.abspath(__file__))
WATERS = {"0.005": ("0.005M NaCl", "c"), "0.01": ("0.01M NaCl", "a"), "0.05": ("0.05M NaCl", "b")}
SHE = 0.197                          # V, silver chloride in saturated KCl
LIMIT = 10                           # uA/cm2
REST = 3602                          # s, the hour of rest is over

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows, curve = table("breaks"), [tuple(float(v) for v in r.values()) for r in table("curve-c14")]
    for salt, want in (("0.005", 0.939), ("0.01", 0.923), ("0.05", 0.839)):
        part = [r for r in rows if r["salt_mol_L"] == salt]
        breaks = [float(r["E_break_V_vs_AgAgCl"]) + SHE for r in part if r["E_break_V_vs_AgAgCl"]]
        middle = statistics.median(breaks)
        flat = statistics.median(float(r["j_at_0.5_V_SHE_uA_cm2"]) for r in part)
        if len(part) != 28 or len(breaks) < 27 or abs(middle - want) > 0.0011 or not 0.01 < flat < 0.03:
            fault(f"{salt} mol/L: {len(part)} pieces, middle {middle:.3f} V, flat part {flat:.3f}")
        print(f"{salt} mol/L: {len(breaks)} of {len(part)} pieces broke, the middle is {middle:.3f} V against SHE, and the flat part has {flat:.3f} uA/cm2")
    if any(b[0] <= a[0] for a, b in zip(curve, curve[1:])):
        fault("the potential of the curve c14 does not rise all the way")


def read(archive, salt, piece):
    out = []
    with archive.open(f"{WATERS[salt][0]}/{piece}.txt") as f:
        for line in f.read().decode("latin-1").splitlines():
            cells = line.strip().replace(",", ".").split("\t")
            try:
                t, volts, current = (float(x) for x in cells[:3])
            except ValueError:
                continue
            if t > REST:
                out.append((volts, 1000 * current))
    return out


def compare(path):
    with zipfile.ZipFile(path) as archive:
        for r in table("breaks"):
            s = read(archive, r["salt_mol_L"], r["piece"])
            last = max(j for j, (_, i) in enumerate(s) if i < LIMIT)
            volts = f"{s[last][0]:.3f}" if last < len(s) - 1 else ""
            near = [i for e, i in s if abs(e + SHE - 0.5) < 0.005]
            if (volts, f"{sum(near) / len(near):.4f}") != (r["E_break_V_vs_AgAgCl"], r["j_at_0.5_V_SHE_uA_cm2"]):
                fault(f"{r['piece']}: the archive gives {volts} V")
        s = read(archive, "0.005", "c14")
        again = [(f"{sum(e for e, _ in s[k:k + 10]) / 10:.4f}", f"{sum(i for _, i in s[k:k + 10]) / 10:.5f}") for k in range(0, len(s) - 9, 10)]
        if again != [tuple(r.values()) for r in table("curve-c14")]:
            fault("the curve c14 is not that of the archive")
    print("the 84 curves of the archive were read again")


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, SOURCE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if sha256(path) != want[SOURCE]:
        fault("the archive is not the file of the first download")
        return
    compare(path)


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
