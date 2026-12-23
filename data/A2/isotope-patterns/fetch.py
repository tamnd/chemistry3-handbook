#!/usr/bin/env python3
"""The shares of the stable isotopes of nine elements, and the patterns of chlorine and bromine that follow from them.

usage:
  python3 -I fetch.py --check   compute the patterns again and compare, without the network
  python3 -I fetch.py DIR       get the table of NIST into DIR, compare each share and mass with it, then check the patterns
  python3 -I fetch.py --write   write extract/patterns.csv again from extract/isotopes.csv
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=&ascii=ascii2&isotype=some"
MOST = 4  # atoms of one halogen
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def pattern(chlorine, bromine, shares):
    """The shares of the ions with 0, 1, 2 ... heavy halogen atoms, one atom after the other."""
    now = [1.0]
    for heavy in [shares["Cl"]] * chlorine + [shares["Br"]] * bromine:
        now = [a * (1 - heavy) + b * heavy for a, b in zip([*now, 0.0], [0.0, *now], strict=True)]
    return now


def rows():
    shares = {r["element"]: float(r["share"]) for r in table("isotopes.csv") if r["isotope"] in ("37", "81")}
    for chlorine in range(MOST + 1):
        for bromine in range(MOST + 1):
            if 0 < chlorine + bromine <= 6:
                p = pattern(chlorine, bromine, shares)
                for k, x in enumerate(p):
                    yield [str(chlorine), str(bromine), str(2 * k), f"{x:.4f}", f"{100 * x / max(p):.1f}"]


def check():
    total = {}
    for r in table("isotopes.csv"):
        total[r["element"]] = total.get(r["element"], 0.0) + float(r["share"])
    for element, x in total.items():
        if abs(x - 1) > 2e-4:
            fault(f"{element}: the shares add to {x}")
    want, have = list(rows()), [list(r.values()) for r in table("patterns.csv")]
    if want != have:
        fault("patterns.csv does not follow from isotopes.csv")
    print(f"{len(total)} elements, {len({(r[0], r[1]) for r in have})} patterns, {len(have)} peaks")


def compare(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "nist.html")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8", errors="replace") as f:
        text = html.unescape(re.sub(r"<[^>]+>", "", f.read()))
    found = {}
    for symbol, number, mass, share in re.findall(
            r"Atomic Symbol = (\w+)\s+Mass Number = (\d+)\s+Relative Atomic Mass = ([\d.]+)\S*\s+Isotopic Composition = ([\d.]*)", text):
        found["H" if symbol == "D" else symbol, number] = (mass, share)
    for r in table("isotopes.csv"):
        mass, share = found.get((r["element"], r["isotope"]), ("", ""))
        if not share or float(share) != float(r["share"]) or abs(float(mass) - float(r["mass_u"])) > 6e-7:
            fault(f"{r['element']}-{r['isotope']}: the page has {mass} and {share}")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] == "--write":
        with open(os.path.join(HERE, "extract", "patterns.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["chlorine", "bromine", "units_above_lightest", "share", "percent_of_tallest"])
            w.writerows(rows())
    elif args[0] != "--check":
        compare(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
