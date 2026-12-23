#!/usr/bin/env python3
"""The absorbance of acid potassium dichromate solutions (NBS Special Publication 260-54, 1977): check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the source to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "nbsspecialpublication260-54.pdf"
URL = "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication260-54.pdf"

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    for name in ("specific-absorbance", "transmittance-235", "shares"):
        if table("extract", name) != table("typed-again", name):
            fault(f"{name}: the two typings are not the same")
    # the printed absorbance is the logarithm of the printed transmittance
    for r in table("extract", "transmittance-235"):
        a = -math.log10(float(r["transmittance_percent"]) / 100)
        if abs(a - float(r["absorbance"])) > 0.0001:
            fault(f"position {r['position']}: {a:.5f} and not {r['absorbance']}")
    shares = {float(r["conc_mg_per_kg"]): float(r["cr_as_dichromate_percent"]) for r in table("extract", "shares")}
    for r in table("extract", "shares"):
        if abs(float(r["cr_as_hydrogenchromate_percent"]) + float(r["cr_as_dichromate_percent"]) - 100) > 1e-9:
            fault(f"{r['conc_mg_per_kg']} mg/kg: the shares do not add up to 100")
    # two forms: at each wavelength the specific absorbance is a straight line against the share of dichromate
    rows = table("extract", "specific-absorbance")
    for wave in dict.fromkeys(r["wavelength_nm"] for r in rows):
        part = [r for r in rows if r["wavelength_nm"] == wave]
        x = [shares[round(float(r["conc_mg_per_kg"]), -1)] / 100 for r in part]
        y = [float(r["specific_absorbance_kg_per_g_cm"]) for r in part]
        mx, my = sum(x) / 5, sum(y) / 5
        slope = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
        worst = max(abs(my + slope * (a - mx) - b) for a, b in zip(x, y))
        if worst > 0.015:
            fault(f"{wave} nm: a point is {worst:.3f} from the line")
        print(f"{wave} nm: from 20 to 100 mg/kg {100 * (y[-1] / y[0] - 1):+.2f} percent, no dichromate {my - slope * mx:.3f}, only dichromate {my + slope * (1 - mx):.2f}")



def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME]:
            fault(f"{NAME} is not the file of 2026-12-23; compare the numbers by eye")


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
