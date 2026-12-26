#!/usr/bin/env python3
"""How long a ligand stays: check the numbers of extract/ against the two open papers.

usage:
  python3 -I fetch.py DIR       download the two papers to DIR (or use those that are there) and look for the numbers; needs pdftotext
  python3 -I fetch.py --check   check the files only, without the network
"""

import csv
import hashlib
import math
import os
import re
import subprocess
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAPERS = {"mejiarodriguez2023": "https://arxiv.org/pdf/2304.03381", "helmmerbach2019": "https://www.chimia.ch/chimia/article/download/2019_179/532/11187"}
STAYS = {"V2+": (0.011, "V2+ (11 ms)"), "Al3+": (1.0, "is about 1 s"), "Rh3+": (15 * 31557600.0, "15 and 300 years"), "Ir3+": (300 * 31557600.0, "15 and 300 years")}


def rows(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    faults = []
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        for want, name in (line.split() for line in f):
            if "/" not in name:  # a paper: look() compares it after the download
                continue
            with open(os.path.join(HERE, name), "rb") as g:
                if hashlib.sha256(g.read()).hexdigest() != want:
                    faults.append(f"{name}: the checksum differs")
    water = rows("water.csv")
    if len(water) != 13 or len({r["ion"] for r in water}) != 13:
        faults.append("water.csv: not thirteen ions")
    for r in water:
        k = float(r["constant_per_s"])
        if r["ion"] in STAYS and abs(math.log(k * STAYS[r["ion"]][0])) > 0.06:
            faults.append(f"{r['ion']}: the constant is not one over the mean stay")
    other = {r["complex"]: float(r["value"]) for r in rows("other.csv")}
    for name, front, energy in (("[Cr(NCS)(NH3)5]2+", 1.17e13, 24900), ("[Co(NCS)(NH3)5]2+", 0.85e13, 26800)):
        days = math.log(2) / (front * math.exp(-energy / (1.987 * 298.15))) / 1440
        if abs(days / other[name] - 1) > 0.01:
            faults.append(f"{name}: {days:.0f} days from the printed line")
    print(f"{len(water)} ions, {len(other)} other values")
    return faults


def look(out):
    faults = []
    for key, url in PAPERS.items():
        path = os.path.join(out, key + ".pdf")
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
                f.write(got.read())
            time.sleep(5)
        with open(path, "rb") as f, open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as g:
            if f"{hashlib.sha256(f.read()).hexdigest()}  {key}.pdf" not in g.read().split("\n"):
                print(f"note: {key}.pdf is not the file of SHA256SUMS; perhaps the site has a new version")
        text = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
        for r in rows("water.csv"):
            if r["source"] != key:
                continue
            if r["ion"] in STAYS:
                found = STAYS[r["ion"]][1] in text
            else:
                digits, power = r["constant_per_s"].split("e")
                found = re.search(re.escape(r["ion"]) + r"\s+d\s?\d\s.*" + re.escape(digits) + " × 10" + power.replace("-", "−"), text)
            if not found:
                faults.append(f"{r['ion']}: not found in {key}")
    return faults


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    faults = check()
    if args[0] != "--check":
        os.makedirs(args[0], exist_ok=True)
        faults += look(args[0])
    for f in faults:
        print("fault:", f)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
