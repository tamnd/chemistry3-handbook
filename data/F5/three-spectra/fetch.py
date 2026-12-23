"""Fetch the three records of the data set three-spectra and check them.

MassBank, records MSBNK-Eawag-EA030303, EA030305 and EA030307, by M. Stravs, E. Schymanski and H. Singer, Eawag, licence CC BY.

usage:
  python3 -I fetch.py DIR       download the three records to DIR, compare them with extract/ byte for byte, then check
  python3 -I fetch.py --check   check the numbers only, without the network

The address has the name of one state of the repository, so that the same bytes come each time. Date of the first download:
2026-12-23. Needs nothing but Python.

The checks: the licence line, the number of peaks, the largest peak as 999, and the mass of the ion computed from the formula.
"""

import os
import sys
import urllib.request

STATE = "a35b0885ace0b48a497650695c31893d10a3b032"
URL = f"https://raw.githubusercontent.com/MassBank/MassBank-data/{STATE}/Eawag/"
HERE = os.path.dirname(os.path.abspath(__file__))
WANT = {"MSBNK-Eawag-EA030303": (30, 2, 195.0879), "MSBNK-Eawag-EA030305": (60, 10, 138.0662), "MSBNK-Eawag-EA030307": (90, 13, 138.066)}
# the masses of the lightest isotope of C, H, N and O in u, and of the electron, from the tables of the masses of nuclides
ION = 8 * 12 + 11 * 1.00782503 + 4 * 14.00307401 + 2 * 15.99491462 - 0.00054858


def path(name):
    return os.path.join(HERE, "extract", name + ".txt")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    faults = 0
    for name in WANT:
        ask = urllib.request.Request(URL + name + ".txt", headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(ask, timeout=60) as r:
            body = r.read()
        with open(os.path.join(out, name + ".txt"), "wb") as f:
            f.write(body)
        with open(path(name), "rb") as f:
            same = f.read() == body
        faults += not same
        print(f"{name}: extract/ and the repository are", "the same" if same else "NOT the same")
    return faults


def check():
    faults = 0
    for name, (energy, count, base) in WANT.items():
        with open(path(name), encoding="utf-8") as f:
            lines = f.read().split("\n")
        head = [line for line in lines if not line.startswith("  ")]
        peaks = [tuple(map(float, line.split())) for line in lines[lines.index("PK$PEAK: m/z int. rel.int.") + 1:] if line.startswith("  ")]
        ok = ("LICENSE: CC BY" in head and f"AC$MASS_SPECTROMETRY: COLLISION_ENERGY {energy} % (nominal)" in head and len(peaks) == count
              and max(peaks, key=lambda p: p[1])[0] == base and max(p[2] for p in peaks) == 999
              and "MS$FOCUSED_ION: PRECURSOR_M/Z 195.0877" in head and abs(ION - 195.0877) < 1e-4)
        faults += not ok
        print(f"{name}: {energy} %, {len(peaks)} peaks, the largest at {base}:", "good" if ok else "fault")
    return faults


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    faults = 0 if args[0] == "--check" else fetch(args[0])
    return 1 if faults + check() else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
