#!/usr/bin/env python3
"""Eight long and five short samples of cellulose acetate from the Nobel Lecture of Hermann Staudinger, 1953: check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the lecture to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {"staudinger-lecture.pdf": "https://www.nobelprize.org/uploads/2018/06/staudinger-lecture.pdf"}
UNIT = 288.25  # g/mol, one unit of cellulose triacetate, C12H16O8

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]


def check():
    for name in ("table5", "table6"):
        if table("extract", name) != table("typed-again", name):
            fault(f"{name}: the two typings are not the same")
    five, six = table("extract", "table5"), table("extract", "table6")
    if (len(five), len(six)) != (5, 8):
        fault("Table 5 has five rows and Table 6 has eight")
    for r in five:
        for way in ("osmotic", "ends"):
            m, n = r[way + "_molar_mass_g_per_mol"], r[way + "_units"]
            if abs(m / UNIT - n) > 0.6 + 50 / UNIT:
                fault(f"Table 5: {m:.0f} g/mol are not {n:.0f} units")
        # the heading says 10^3, the numbers ask for 10^2
        k = r["viscosity_number_as_headed_times_1000"] / 100 / r["mean_units"] * 1e4
        if abs(k - r["km_times_10000"]) > 0.11:
            fault(f"Table 5: the constant of the sample with {r['mean_units']:.0f} units")
    odd = []
    for r in six:
        if abs(r["osmotic_molar_mass_g_per_mol"] / UNIT / r["units"] - 1) > 0.02:
            fault(f"Table 6: {r['units']:.0f} units do not fit their molar mass")
        k = r["viscosity_number_times_100"] / 100 / r["units"] * 1e4
        print(f"{r['units']:.0f} units: constant {k:.2f}, printed {r['km_times_10000']}")
        if abs(k - r["km_times_10000"]) > 0.11:
            odd.append(r["units"])
    if odd != [145]:
        fault(f"Table 6: the constant should fail for the sample with 145 units only, see CITATION.md, but it fails for {odd}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file of 2026-12-25; compare the numbers by eye")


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
