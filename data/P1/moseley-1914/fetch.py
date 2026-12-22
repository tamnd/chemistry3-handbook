#!/usr/bin/env python3
"""Moseley's X-ray lines of 1913 and 1914: get the pictures of the pages, and check the typed numbers.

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
ITEM = "https://archive.org/download/londonedinburg62"
PAGES = {
    "volume-26-page-1028.jpg": ITEM + "61913lond/page/n1105.jpg",
    "volume-27-page-708.jpg": ITEM + "71914lond/page/n739.jpg",
    "volume-27-page-710.jpg": ITEM + "71914lond/page/n741.jpg",
}
LIGHT = 299792458.0             # m/s
RYDBERG = 3.2898419603e15       # Hz, CODATA 2022
# He took Q for the root of the frequency over 3/4 (K) or 5/36 (L) of the Rydberg frequency.
CLOSE = {"k": 0.03, "l": 0.07}  # his last digits, and the constants of 1914
MISFIT_Q = {"Molybdenum"}       # K line: the printed wavelength asks for 41.05, and 41.2 is printed
MISPRINT_BETA = {"Manganese": (1.818, 1.918)}   # 1914, and what the table of 1913 has
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return {r["element"]: r for r in csv.DictReader(f)}


def q(wave, part):
    return math.sqrt(LIGHT / (float(wave.strip("()")) * 1e-10) / (part * RYDBERG))


def check():
    k, l_, old = table("k-lines.csv"), table("l-lines.csv"), table("weights-1913.csv")
    if (len(k), len(l_), len(old)) != (21, 24, 11):
        fault(f"rows: {len(k)}, {len(l_)}, {len(old)}, and the pages have 21, 24 and 11")
    for name, row in k.items():
        off = q(row["alpha_1e-8cm"], 3 / 4) - float(row["Q_K"])
        limit = CLOSE["k"] if "." in row["Q_K"] and len(row["Q_K"].split(".")[1]) == 2 else CLOSE["l"]
        if (abs(off) > limit) != (name in MISFIT_Q):
            fault(f"K line of {name}: Q is {off:.3f} away from the printed one")
    for name, row in l_.items():
        off = q(row["alpha_1e-8cm"], 5 / 36) - float(row["Q_L"])
        if abs(off) > CLOSE["l"]:
            fault(f"L line of {name}: Q is {off:.3f} away from the printed one")
        waves = [float(row[c].strip("()")) for c in list(row)[2:] if c != "Q_L" and row[c]]
        if waves != sorted(waves, reverse=True):
            fault(f"L lines of {name} are not in order")
    for name, row in old.items():
        if name == "Scandium":
            continue
        if abs(float(row["alpha_1e-8cm"]) / float(row["beta_1e-8cm"]) - float(row["ratio"])) > 0.0012:
            fault(f"1913, {name}: the ratio does not fit")
        if row["alpha_1e-8cm"] != k[name]["alpha_1e-8cm"] or row["Q"] != k[name]["Q_K"] or row["N"] != k[name]["N"]:
            fault(f"{name}: the tables of 1913 and 1914 differ")
        pair = (float(k[name]["beta_1e-8cm"]), float(row["beta_1e-8cm"]))
        if pair != MISPRINT_BETA.get(name, (pair[1], pair[1])):
            fault(f"{name}: the second line is {pair[0]} in 1914 and {pair[1]} in 1913")
    print(f"{len(k)} K lines, {len(l_)} L lines, {len(old) - 1} metals of 1913; {len(faults)} faults")
    print("known misfits: the Q of the K line of molybdenum, and the second line of manganese in 1914")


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
