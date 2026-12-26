#!/usr/bin/env python3
"""The friction of water, air and oil in smooth pipes, from the tables of Stanton and Pannell 1914.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the text of the scan into FOLDER as well, so that a person can compare it

The text of the scan was made by a machine and has faults. The file of extract/ was typed from the pictures of the pages.
"""

import csv
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://archive.org/download/philtrans06099318/06099318_djvu.txt"
PIPES = {("water", 1.255): 14, ("water", 0.7125): 12, ("water", 0.361): 4, ("air", 12.62): 6, ("air", 2.855): 5, ("air", 1.255): 7,
         ("air", 0.7125): 9, ("air", 0.361): 8, ("oil", 10.13): 9}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table():
    with open(os.path.join(HERE, "extract", "friction.csv"), newline="", encoding="utf-8") as f:
        return [{k: v if k == "fluid" else float(v) for k, v in r.items()} for r in csv.DictReader(f)]


def check():
    rows = table()
    for (fluid, wide), n in PIPES.items():
        mine = [r for r in rows if (r["fluid"], r["diameter_cm"]) == (fluid, wide)]
        if len(mine) != n:
            fault(f"{fluid} in the pipe of {wide} cm has {len(mine)} rows and not {n}")
        for r in mine:
            ratio = 100 * r["wall_friction_dyn_cm2"] / r["density_g_cm3"] / r["mean_speed_cm_s"] ** 2
            if abs(ratio / r["ratio_times_100"] - 1) > 0.03:
                fault(f"{fluid}, {wide} cm, {r['mean_speed_cm_s']} cm/s: the ratio is {ratio:.4f}, and the paper has {r['ratio_times_100']}")
            nu = r["mean_speed_cm_s"] * wide / r["reynolds"]
            low, high = {"water": (0.0085, 0.014), "air": (0.140, 0.152), "oil": (3.7, 5.7)}[fluid]
            if not low < nu < high:
                fault(f"{fluid}, {wide} cm, {r['mean_speed_cm_s']} cm/s: the kinematic viscosity is {nu:.4f} cm^2/s")
    print(f"{len(rows)} rows in {len(PIPES)} sets")
    if len(rows) != sum(PIPES.values()):
        fault("a row belongs to no pipe")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "paper.txt")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8", errors="replace") as f:
        if "SURFACE FRICTION" not in f.read():
            fault("the file is not the paper")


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
