#!/usr/bin/env python3
"""Ten invented tubs of ice cream, and what one can compute from their labels. Nothing here is measured or bought.

usage:
  python3 -I fetch.py --check    compute the tables again and compare them with extract/
  python3 -I fetch.py --write    write extract/

A label gives the volume of the tub and the mass of the ice cream. With the density of the mix before the air came in, MIX, the volume
of the mix follows from the mass. The rest of the tub is air.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MIX = 1.10                                     # g/mL, one round value for all ten mixes
#        volume mL, mass g, fat g per 100 g, price in coins
TUBS = {
    "T1": (1000, 550, 10, 3.30),
    "T2": (500, 440, 14, 3.96),
    "T3": (900, 540, 3, 3.78),
    "T4": (2000, 960, 5, 4.80),
    "T5": (750, 600, 8, 5.10),
    "T6": (480, 576, 12, 6.34),
    "T7": (1000, 730, 10, 4.02),
    "T8": (1500, 1200, 4, 7.20),
    "T9": (900, 432, 7, 2.59),
    "T10": (120, 90, 16, 1.35),
}


def tables():
    tubs = [["tub", "volume_mL", "mass_g", "fat_percent", "price_coins"]]
    work = [["tub", "density_g_per_mL", "overrun_percent", "air_percent", "coins_per_litre", "coins_per_kg", "fat_g_per_100_mL"]]
    for name, (volume, mass, fat, price) in TUBS.items():
        tubs.append([name, volume, mass, fat, f"{price:.2f}"])
        mix = mass / MIX
        work.append([name, f"{mass / volume:.2f}", f"{(volume - mix) / mix * 100:.0f}", f"{(volume - mix) / volume * 100:.0f}",
                     f"{price / volume * 1000:.2f}", f"{price / mass * 1000:.2f}", f"{fat * mass / volume:.1f}"])
    return {"tubs.csv": tubs, "worked.csv": work}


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
