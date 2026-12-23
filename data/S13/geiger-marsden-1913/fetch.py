#!/usr/bin/env python3
"""The counts of Geiger and Marsden, 1913: get the pictures of the pages, and check the typed numbers.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the pictures of the three pages into FOLDER, and check them and the numbers
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ITEM = "https://archive.org/download/londonedinburg6251913lond/page/"
PAGES = {"page-610.jpg": ITEM + "n627.jpg", "page-615.jpg": ITEM + "n632.jpg", "page-619.jpg": ITEM + "n636.jpg"}
WEIGHT = {"Gold": 197.2, "Platinum": 195.2, "Tin": 119.0, "Silver": 107.88, "Copper": 63.57, "Aluminium": 27.1,
          "Carbon": 12.0}        # atomic weights in use in 1913
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def near(name, found, printed, share):
    off = abs(found / printed - 1)
    if off > share:
        fault(f"{name}: {found:.4g} computed and {printed:g} printed")
    return off


def check():
    angles, foils, metals = table("angles.csv"), table("gold-foils.csv"), table("metals.csv")
    if (len(angles), len(foils), len(metals)) != (17, 5, 7):
        fault(f"rows: {len(angles)}, {len(foils)}, {len(metals)}, and the pages have 17, 5 and 7")
    worst = 0
    for row in angles:
        angle, inverse = float(row["angle_deg"]), float(row["inverse_sin4"])
        worst = max(worst, near(f"angle {angle:g}", math.sin(math.radians(angle / 2)) ** -4, inverse, 0.01))
        for metal in ("silver", "gold"):
            if row[metal + "_N"]:
                found = float(row[metal + "_N"]) / inverse
                worst = max(worst, near(f"{metal} at {angle:g}", found, float(row[metal + "_ratio"]), 0.05))
    for row in foils:
        near(f"{row['foils']} foils", float(row["flashes_per_minute"]) / float(row["air_equivalent_cm"]),
             float(row["ratio"]), 0.01)
    for row in metals:
        name, power = row["substance"], float(row["A_to_3_2"])
        near(f"{name}, weight", WEIGHT[name] ** 1.5, power, 0.025)
        near(f"{name}, ratio", float(row["N_same_air_equivalent"]) / power, float(row["ratio"]), 0.02)
    print(f"{len(angles)} angles, {len(foils)} foils, {len(metals)} substances; {len(faults)} faults")
    print(f"largest difference of a printed value from the value computed again in Table II: {100 * worst:.1f} percent")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in PAGES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file that was read for this data set; compare the table by eye")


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
