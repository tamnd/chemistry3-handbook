"""Fetch the two sources of the data set melting-of-minerals and check the numbers.

R. A. Robie and B. S. Hemingway, U.S. Geological Survey Bulletin 2131 (1995): two minerals with their heats of fusion.
G. W. Morey, U.S. Geological Survey Professional Paper 440-L (1964): measured melting points and the curves of plagioclase.

usage:
  python3 -I fetch.py DIR       download both reports (22 MB and 4 MB) to DIR, check that they are the files that were read, then check
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the download: 2026-12-28.

The checks:
  * the two readings are the same;
  * both curves of plagioclase rise from end to end, meet at the ends, and the upper one is never below the lower one;
  * the ideal lowest point of diopside and anorthite, as Chapter 4 of Volume E4 computes it, lies above the measured one.
"""

import csv
import hashlib
import itertools
import math
import os
import sys
import time
import urllib.request

SOURCES = {
    "bulletin-2131.pdf": "https://pubs.usgs.gov/bul/2131/report.pdf",
    "professional-paper-440-l.pdf": "https://pubs.usgs.gov/pp/0440l/report.pdf",
}
HERE = os.path.dirname(os.path.abspath(__file__))
R = 8.314462618                           # J/(mol K)
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def share(mineral, kelvin):
    """The mole fraction of a mineral in an ideal melt that is in balance with its crystals."""
    heat, end = 1000 * float(mineral["heat_of_fusion_kJ_per_mol"]), float(mineral["melting_K"])
    return math.exp(-heat / R * (1 / kelvin - 1 / end))


def lowest(a, b):
    """The temperature at which the two shares add up to one."""
    low, high = 1300.0, min(float(a["melting_K"]), float(b["melting_K"]))
    for _ in range(100):
        middle = (low + high) / 2
        if share(a, middle) + share(b, middle) > 1:
            high = middle
        else:
            low = middle
    return (low + high) / 2


def check():
    for name in ("two-minerals.csv", "points.csv", "plagioclase.csv"):
        if table("extract/" + name) != table("typed-again/" + name):
            fault(f"{name}: the two readings are not the same")
    loop = [(float(r["first_crystals_C"]), float(r["last_melt_C"])) for r in table("extract/plagioclase.csv")]
    if any(b[0] <= a[0] or b[1] <= a[1] for a, b in itertools.pairwise(loop)):
        fault("a curve of plagioclase does not rise")
    if any(up < down for up, down in loop) or loop[0][0] != loop[0][1] or loop[-1][0] != loop[-1][1]:
        fault("the two curves of plagioclase do not close")
    di, an = table("extract/two-minerals.csv")
    kelvin = lowest(di, an)
    x = share(an, kelvin)
    grams = 100 * x * float(an["molar_mass_g"]) / (x * float(an["molar_mass_g"]) + (1 - x) * float(di["molar_mass_g"]))
    real = next(r for r in table("extract/points.csv") if r["what"].startswith("lowest"))
    print(f"ideal lowest point {kelvin - 273.15:.1f} C with {grams:.1f} percent of anorthite by mass; measured {real['temperature_C']} C with {real['anorthite_mass_percent']}")
    if kelvin - 273.15 <= float(real["temperature_C"]):
        fault("the ideal lowest point is not above the measured one")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for number, (name, url) in enumerate(SOURCES.items()):
        path = os.path.join(out, name)
        if not os.path.exists(path):
            if number:
                time.sleep(5)
            request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; reader)"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file that was read for this data set; compare the tables by eye")


def main(args):
    if len(args) != 1 or (args[0].startswith("-") and args[0] != "--check"):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
