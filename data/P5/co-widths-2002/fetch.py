#!/usr/bin/env python3
"""The width that each kilopascal gives to 14 lines of carbon monoxide (Swann and Gilbert, 2002): check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the publication to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "nistspecialpublication260-146.pdf"
URL = "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/" + NAME
LIGHT = 299792458.0       # m/s
TORR = 0.1333224          # kPa

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder):
    with open(os.path.join(HERE, folder, "widths.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("extract")
    if rows != table("typed-again"):
        fault("the two typings are not the same")
    if len(rows) != 14:
        fault("there must be 14 lines")
    wave = [float(r["wavelength_nm"]) for r in rows]
    if any(b <= a for a, b in zip(wave, wave[1:])):
        fault("the wavelengths must rise")
    # each width and each shift is printed in two units, and the two must agree
    for r, nm in zip(rows, wave):
        mhz = LIGHT / (nm * 1e-9) ** 2 * 1e-12 * TORR / 1e6            # MHz per Torr for one pm per kPa
        for a, b, sign, step in (("width_pm_per_kpa", "width_mhz_per_torr", 1, 0.009), ("shift_pm_per_kpa", "shift_mhz_per_torr", -1, 0.0021)):
            if abs(sign * float(r[a]) * mhz - float(r[b])) > step:
                fault(f"{r['line']}: {a} and {b} do not agree")
        cm = float(r["width_pm_per_kpa"]) * 1e-3 / nm * 1e7 / nm * 101.325
        print(f"{r['line']:4} {1e7 / nm:9.3f} 1/cm   width {cm:.4f} 1/cm at 101.325 kPa")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME]:
            fault(f"{NAME} is not the file of 2026-12-25; compare the numbers by eye")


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
