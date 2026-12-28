#!/usr/bin/env python3
"""Six invented lamps, and what one can compute from their labels. Nothing here is measured or bought.

usage:
  python3 -I fetch.py --check    compute the tables again and compare them with extract/
  python3 -I fetch.py --write    write extract/

The program acts as if all light of a lamp had its main wavelength. A mole of photons of the wavelength w then has the energy N_A h c / w.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NA, H, C = 6.02214076e23, 6.62607015e-34, 299792458.0          # exact numbers of the SI
#        W from the socket, share that is light, main wavelength in nm
LAMPS = {"A": (10, 0.30, 450), "B": (10, 0.28, 660), "C": (6, 0.35, 520), "D": (8, 0.30, 620), "E": (12, 0.15, 590), "F": (5, 0.40, 400)}


def tables():
    lamps = [["lamp", "socket_W", "share_light", "wavelength_nm"]]
    work = [["lamp", "light_W", "kJ_per_mol_photons", "photons_umol_per_s", "hours_per_mol"]]
    for name, (power, share, nm) in LAMPS.items():
        lamps.append([name, power, f"{share:.2f}", nm])
        light, mole = power * share, NA * H * C / (nm * 1e-9)
        work.append([name, f"{light:.1f}", f"{mole / 1000:.1f}", f"{light / mole * 1e6:.2f}", f"{mole / light / 3600:.1f}"])
    return {"lamps.csv": lamps, "worked.csv": work}


def main(args):
    if args not in (["--check"], ["--write"]):
        print(__doc__)
        return 2
    for name, rows in tables().items():
        path = os.path.join(HERE, "extract", name)
        if args == ["--write"]:
            with open(path, "w", newline="", encoding="utf-8") as f:
                csv.writer(f, lineterminator="\n").writerows(rows)
        with open(path, newline="", encoding="utf-8") as f:
            if [list(map(str, r)) for r in rows] != list(csv.reader(f)):
                print("fault:", name, "is not what the program computes")
                return 1
    print("both tables come out again")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
