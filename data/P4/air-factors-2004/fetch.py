"""Fetch the paper of the data set air-factors-2004 and check the numbers.

R. Atkinson and others, "Evaluated kinetic and photochemical data for atmospheric chemistry: Volume I", Atmospheric Chemistry
and Physics 4, 1461-1738 (2004), doi:10.5194/acp-4-1461-2004.

usage:
  python3 -I fetch.py DIR       download the paper to DIR, compare its sum, find each row in Table 1, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

To find the rows the program needs `pdftotext`. Date of the first download: 2026-12-23.

The checks:
  * A exp(-B/298 K) is the constant at 298 K of the same row;
  * the range of temperatures holds 298 K;
  * the steric factors of the table of the chapter, with one cross section of 0.35 nm2.
"""

import csv
import hashlib
import math
import os
import re
import shutil
import subprocess
import sys
import urllib.request

URL = "https://acp.copernicus.org/articles/4/1461/2004/acp-4-1461-2004.pdf"
NAME = "acp-4-1461-2004.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
R, NA = 8.314462618, 6.02214076e23
SIGMA = 0.35e-14                                   # cm2, the choice of the chapter
FACTORS = {"O + O3": 0.019, "O + H2O2": 0.0032, "HO + H2": 0.0072, "HO + NH3": 0.0070, "HO + O3": 0.0042, "NO + O3": 0.0041,
           "NO2 + O3": 0.00047}
MINUS = str.maketrans({0x2212: "-", 0x2013: "-", 0x00D7: "x"})

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    for row in table("seven-pairs"):
        a, b, k = float(row["A_cm3_per_s"]), float(row["B_K"]), float(row["k298_cm3_per_s"])
        m = 1 / (1 / float(row["M1_g_per_mol"]) + 1 / float(row["M2_g_per_mol"])) / 1000
        speed = 100 * math.sqrt(8 * R * 298.15 / (math.pi * m))          # cm/s
        p = a / (math.sqrt(math.e) * SIGMA * speed)
        look(row["pair"], a, b, k, row)
        if abs(p / FACTORS[row["pair"]] - 1) > 0.02:
            fault(f"{row['pair']}: the steric factor is {p:.3g}, and the chapter has {FACTORS[row['pair']]}")
        print(f"{row['pair']:9} {speed / 100:5.0f} m/s   P = {p:.2g}")
    for row in table("two-more"):
        look(row["pair"], float(row["A"]), float(row["B_K"]), float(row["k298"]), row)


def look(pair, a, b, k, row):
    if abs(a * math.exp(-b / 298) / k - 1) > 0.05:
        fault(f"{pair}: A exp(-B/298 K) is {a * math.exp(-b / 298):.3g}, and k at 298 K is {k:.3g}")
    if not float(row["T_low_K"]) <= 298 <= float(row["T_high_K"]):
        fault(f"{pair}: 298 K is outside the range")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME]:
            print(f"{NAME} is not the file that was read for this data set")
    if not shutil.which("pdftotext"):
        print("no pdftotext here; the rows were not looked for in the paper")
        return
    text = subprocess.run(["pdftotext", "-f", "2", "-l", "5", "-layout", path, "-"], capture_output=True, text=True, check=True).stdout
    lines = [re.sub(r"[ ]+", "", x.translate(MINUS)) for x in text.splitlines()]
    for row in table("seven-pairs") + table("two-more"):
        find(row, lines)


def find(row, lines):
    """The row of Table 1: the pair, exp(-B/T), the range and the two uncertainties stand on one line."""
    pair, b = row["pair"].replace(" ", ""), -int(row["B_K"])
    parts = (pair, f"exp({b}/T)", f"{row['T_low_K']}-{row['T_high_K']}", row["dB_K"], row["dlog10k_298"])
    if not any(all(p in x for p in parts) for x in lines):
        fault(f"{row['pair']}: no line of Table 1 has {', '.join(parts)}")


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
