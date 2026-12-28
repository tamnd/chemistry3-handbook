#!/usr/bin/env python3
"""Half-lives and shares of the five clocks of E4 Chapter 7, from the Live Chart data service (IAEA).

usage:
  python3 -I fetch.py --get FOLDER     download the rows into FOLDER, one request every three seconds
  python3 -I fetch.py --write FOLDER   make extract/clocks.csv from these rows
  python3 -I fetch.py --check          check the numbers of the extract, without the network

The columns keep the text of the service, and nothing is rounded.
"""

import csv
import math
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "clocks.csv")
URL = "https://www-nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides="
NUCLIDES = (("87rb", "rubidium-87"), ("238u", "uranium-238"), ("235u", "uranium-235"), ("40k", "potassium-40"), ("14c", "carbon-14"))
KEEP = ("z", "n", "half_life", "unc_hl", "decay_1", "decay_1_%", "decay_2", "decay_2_%", "abundance", "unc_a", "Extraction_date")
HEAD = ["nuclide", "z", "n", "half_life_years", "unc", "way_1", "percent_1", "way_2", "percent_2", "percent_in_nature", "unc_in_nature", "read_on"]


def get(folder):
    os.makedirs(folder, exist_ok=True)
    for code, _ in NUCLIDES:
        subprocess.run(["curl", "-sS", "--fail", "--max-time", "60", "-A", "handbook-reader/1.0", "-o", os.path.join(folder, code + ".csv"), URL + code], check=True)
        time.sleep(3)


def write(folder):
    with open(OUT, "w", newline="", encoding="utf-8") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(HEAD)
        for code, name in NUCLIDES:
            with open(os.path.join(folder, code + ".csv"), encoding="utf-8") as f:
                r = next(csv.DictReader(f))
            if r["unit_hl"] != "Y":
                sys.exit(f"{name}: the half-life is not in years")
            w.writerow([name] + [r[k] for k in KEEP])


def check():
    with open(OUT, encoding="utf-8") as f:
        t = {r["nuclide"]: r for r in csv.DictReader(f)}
    if list(t) != [name for _, name in NUCLIDES]:
        sys.exit("the five nuclides are not all there")
    for r in t.values():
        lam = math.log(2) / float(r["half_life_years"])
        if not 1e-12 < lam < 1e-3 or not 99 < float(r["percent_1"]) + float(r["percent_2"] or 0) < 101:
            sys.exit(f"{r['nuclide']}: a number is not possible")
    print("good: five clocks, and their shares of decay add up")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--get":
        get(sys.argv[2])
    elif len(sys.argv) == 3 and sys.argv[1] == "--write":
        write(sys.argv[2])
    elif sys.argv[1:] == ["--check"]:
        check()
    else:
        sys.exit(__doc__)
