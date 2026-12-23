"""Fetch the paper of the data set fall-off-2004 and check the numbers.

R. Atkinson and others, "Evaluated kinetic and photochemical data for atmospheric chemistry: Volume I", Atmospheric Chemistry
and Physics 4, 1461-1738 (2004), doi:10.5194/acp-4-1461-2004.

usage:
  python3 -I fetch.py DIR       download the paper to DIR, compare its sum, find the limits on their pages, then check
  python3 -I fetch.py --check   check the numbers only, without the network

To find the limits the program needs `pdftotext`. Date of the first download: 2026-12-23. The runs of 1930 were read from the
scanned page 11 of doi:10.1073/pnas.16.1.6, and no program looks for them there.

The checks:
  * the limits of the opening at 298.15 K and at 313.47 K are the numbers of the lab;
  * the opening and the joining of N2O5 have the same centre within 40 percent;
  * the centres of the joining steps are the numbers of the table of the chapter;
  * the shares of 1930 are the constants divided by one constant of the dense gas at each temperature.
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
LAB = {("k0", 298.15): 75.9, ("kinf", 298.15): 0.0703, ("k0", 313.47): 386, ("kinf", 313.47): 0.434}
CENTRES = {"H + O2": 58, "O + NO": 12, "O + NO2": 7.3, "HO + NO": 1.8, "HO + HO": 1.6, "HO + NO2": 0.51, "NO2 + NO2": 30,
           "NO2 + NO3": 0.022}                     # bar, at 300 K
DENSE = {"40.32": 2.64e-4, "40.04": 2.55e-4}       # per second
SIGNS = str.maketrans({0x2212: "-", 0x2013: "-", 0x00D7: "x", 0x221E: "inf"})

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def close(what, got, want, part):
    print(f"{what:34} {got:10.4g}   chapter {want:g}")
    if abs(got / want - 1) > part:
        fault(f"{what}: {got:.4g} and not {want:g}")


def check():
    rows = {row["quantity"]: row for row in table("opening")}
    centre = {}
    for (name, t), want in LAB.items():
        a, n, b = (float(rows[name][x]) for x in ("A", "n", "B_K"))
        k = a * (t / 300) ** n * math.exp(-b / t) * (NA / 1000 if name == "k0" else 1)
        close(f"{name} of the opening at {t} K", k, want, 0.005)
    for name in ("k0", "kinf"):
        a, b = float(rows[name]["A"]), float(rows[name]["B_K"])
        centre[name] = a * math.exp(-b / 300)
    opening = centre["kinf"] / centre["k0"] * R / NA * 300 * 1e6 / 1e5
    for row in table("joining"):
        c = float(row["kinf_300_cm3_per_s"]) / float(row["k0_300_cm6_per_s"]) * R / NA * 300 * 1e6 / 1e5
        close(f"centre of {row['step']}, bar", c, CENTRES[row["step"]], 0.04)
        if row["product"] == "N2O5" and abs(math.log(c / opening)) > 0.34:
            fault(f"the opening has its centre at {opening:.3g} bar and the joining at {c:.3g} bar")
    for row in table("runs-1930"):
        close(f"1930, run {row['run']}, share", float(row["k_per_s"]) / DENSE[row["t_degC"]], float(row["share_of_high"]), 0.01)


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
        print("no pdftotext here; the limits were not looked for in the paper")
        return
    for row in table("opening"):
        find(path, row["page"], row["A"], row["quantity"])
    for row in table("joining"):
        find(path, row["page_k0"], row["k0_300_cm6_per_s"], row["step"])
        find(path, row["page_kinf"], row["kinf_300_cm3_per_s"], row["step"])


def find(path, page, number, what):
    """The number as the paper prints it, 1.3e-3 as 1.3x10-3, on its page of the journal. The first page is 1461."""
    n = str(int(page) - 1460)
    text = subprocess.run(["pdftotext", "-f", n, "-l", n, path, "-"], capture_output=True, text=True, check=True).stdout
    text = re.sub(r"\s+", "", text.translate(SIGNS))
    if number.replace("e", "x10") not in text:
        fault(f"{what}: {number} was not found on page {page}")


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
