"""Fetch the page of the data set ocs-constants and check the numbers.

Five rotational constants of carbonyl sulfide from the tables of triatomic molecules of the National Institute of
Standards and Technology, https://physics.nist.gov/PhysRefData/MolSpec/Triatomic/Html/Tables/OCS.html.

usage:
  python3 -I fetch.py DIR       download the page to DIR and look for the five constants in it
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-25.
"""

import csv
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://physics.nist.gov/PhysRefData/MolSpec/Triatomic/Html/Tables/OCS.html"
FACTOR = 5.053790084e9  # h over 8 pi squared, in u pm squared MHz

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    """Three exchanges give the places of the three atoms, and the places must balance."""
    mass = {r["atom"]: float(r["mass_u"]) for r in table("masses.csv")}
    moment = {(r["oxygen"], r["carbon"], r["sulfur"]): FACTOR / float(r["b_mhz"]) for r in table("ocs-constants.csv")}
    if len(moment) != 5:
        fault(f"{len(moment)} constants and not 5")
    light = moment["16", "12", "32"]
    total = mass["O16"] + mass["C12"] + mass["S32"]
    place = {}
    for atom, heavy, old, new in (
        ("O", ("18", "12", "32"), "O16", "O18"),
        ("C", ("16", "13", "32"), "C12", "C13"),
        ("S", ("16", "12", "34"), "S32", "S34"),
    ):
        more = mass[new] - mass[old]
        place[atom] = math.sqrt((moment[heavy] - light) * (total + more) / (total * more))
    left = mass["O16"] * place["O"] + mass["C12"] * place["C"]
    right = mass["S32"] * place["S"]
    if abs(left / right - 1) > 0.002:
        fault(f"the balance is off: {left:.1f} against {right:.1f}")
    oc, cs = place["O"] - place["C"], place["C"] + place["S"]
    if abs(oc - 116.05) > 0.01 or abs(cs - 155.96) > 0.01:
        fault(f"the lengths are {oc:.3f} and {cs:.3f} pm")
    print(f"5 constants, O-C {oc:.2f} pm, C-S {cs:.2f} pm, balance {left:.1f} against {right:.1f}")


def compare(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "ocs.html")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as reply, open(path, "wb") as f:
            f.write(reply.read())
    with open(path, encoding="utf-8", errors="replace") as f:
        text = re.sub(r"<[^>]*>|&nbsp;|\s", "", f.read())
    for row in table("ocs-constants.csv"):
        if row["b_mhz"] not in text:
            fault(f"the page does not have {row['b_mhz']}")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args != ["--check"]:
        compare(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
