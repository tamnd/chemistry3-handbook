#!/usr/bin/env python3
"""Heats of ions in the gas and in water, and of ten chlorides, from NBS Technical Note 270: get the four parts and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the four parts to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The numbers are heats of formation at 298.15 K in kcal/mol, as they are printed. The program computes from them, in kJ/mol, the heat of the
change M2+(g) to M2+(aq) on the scale where H+ in water has zero, the lattice enthalpy of the solid MCl2, and for both the distance of each
metal from a line that goes through calcium, manganese and zinc.
"""

import csv
import hashlib
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-{}.pdf"
CAL = 4.184
COUNT = {"Ca": 0, "Ti": 2, "V": 3, "Cr": 4, "Mn": 5, "Fe": 6, "Co": 7, "Ni": 8, "Cu": 9, "Zn": 10}      # d electrons
LATER = {"Cr": 113, "Fe": 59, "Co": 84, "Ni": 127, "Cu": 92}      # the same distances with the heats of the edition of 1982, whose tables we do not copy

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder):
    with open(os.path.join(HERE, folder, "heats.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    """The names with "/" are files of this folder; the others are the four parts of the source."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def off(values):
    """How far each metal lies away from the two lines from calcium to manganese and from manganese to zinc."""
    out = {}
    for metal, value in values.items():
        a, b = ("Ca", "Mn") if COUNT[metal] <= 5 else ("Mn", "Zn")
        share = (COUNT[metal] - COUNT[a]) / (COUNT[b] - COUNT[a])
        out[metal] = value - values[a] - share * (values[b] - values[a])
    return out


def check():
    rows, again = table("extract"), table("typed-again")
    if rows != again:
        fault("the two typings differ")
    print(f"heats: {len(rows)} rows, typed two times")
    kcal = {r["species"]: float(r["dfH_kcal"]) for r in rows}
    water = {m: CAL * (kcal[f"{m}^2+(aq)"] - kcal[f"{m}^2+(g)"]) for m in COUNT if f"{m}^2+(aq)" in kcal}
    solid = {m: CAL * (kcal[f"{m}^2+(g)"] + 2 * kcal["Cl-(g)"] - kcal[f"{m}Cl2(cr)"]) for m in COUNT}
    humps, more = off(water), off(solid)
    for m in COUNT:
        print(f"{m}: into water {water[m]:.1f}, off the line {humps[m]:.1f};" if m in water else f"{m}: no heat in water;", f"lattice {solid[m]:.1f}, off the line {more[m]:.1f}")
    for m, value in LATER.items():
        if abs(-humps[m] - value) > 3.5:
            fault(f"{m}: {-humps[m]:.1f}, and {value} with the edition of 1982")
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    want = sums()
    for part in sorted({r["part"] for r in table("extract")}):
        name = f"nbstechnicalnote270-{part}.pdf"
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(URL.format(part), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as got, open(path, "wb") as f:
                f.write(got.read())
            time.sleep(5)
        if sha256(path) != want[name]:
            fault(f"{name} is not the file of 2026-12-24; compare the numbers by eye")
    print(f"the four parts are in {out}")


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
