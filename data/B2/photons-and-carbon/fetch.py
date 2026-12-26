#!/usr/bin/env python3
"""Lettuce under four lamps (Zhen and Bugbee 2020): check the typed numbers.

usage:
  python3 -I fetch.py --check   check the numbers, without the network

There is no download: the numbers stand in one table and in the text of an open page.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
YIELD, STAY = 0.057, 0.61  # mol CO2 for each mol of photons taken up, share of the carbon that stays
CARBON = 30.0  # g of dry mass for one mole of carbon


def table(folder):
    with open(os.path.join(HERE, folder, "lamps.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows, faults = table("extract"), []
    if rows != table("typed-again"):
        faults.append("the two typings are not the same")
    if len(rows) != 4:
        faults.append(f"{len(rows)} rows and not 4")
    for r in rows:
        shoot, area = float(r["shoot_dry_g"]), float(r["leaf_area_cm2"])
        dry = shoot + float(r["root_dry_g"])
        carbon = dry / CARBON
        caught = carbon / STAY
        print("{}: dry {:.2f} g, carbon {:.3f} mol, caught {:.3f} mol, photons {:.1f} mol".format(
            r["lamp"], dry, carbon, caught, caught / YIELD))
        density = shoot / area * 10000
        if abs(density / float(r["leaf_mass_per_area_g_m2"]) - 1) > 0.02:
            faults.append(f"{r['lamp']}: the mass for each area is {density:.1f}")
    print(f"photons for one CO2: {1 / YIELD:.1f}, share of the best case: {8 * YIELD:.2f}")
    for f in faults:
        print("fault:", f)
    return faults


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    sys.exit(1 if check() else 0)
