#!/usr/bin/env python3
"""Boiling points of alcohols, ethers and alkanes, and three heats of formation, from the NIST Chemistry WebBook.

usage:
  python3 -I fetch.py --check      check the numbers, without the network
  python3 -I fetch.py FOLDER       get the pages into FOLDER, and compare them with the files of extract/ as well
"""

import csv
import html
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://webbook.nist.gov/cgi/cbook.cgi?ID={}&Units=SI&Mask={}"
# The row of the table of the lab: an alcohol, the alkane beside it, and the difference in kelvin as the chapter prints it.
PAIRS = [
    ("methanol", "ethane", 153), ("ethanol", "propane", 120), ("propan-1-ol", "butane", 97), ("butan-1-ol", "pentane", 81),
    ("pentan-1-ol", "hexane", 69), ("hexan-1-ol", "heptane", 59), ("octan-1-ol", "nonane", 44), ("decan-1-ol", "undecane", 37),
]
ETHERS = [("methoxymethane", "propane", 17.1), ("ethoxyethane", "pentane", -1.5), ("1-propoxypropane", "heptane", -8.5), ("1-butoxybutane", "nonane", -8.8)]
STRAIN = 115.6
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    t = {r["substance"]: float(r["kelvin"]) for r in table("boiling.csv")}
    gaps = []
    for alcohol, alkane, printed in PAIRS:
        gap = t[alcohol] - t[alkane]
        gaps.append(gap)
        if abs(gap - printed) > 0.51:
            fault(f"{alcohol} and {alkane}: {gap:.1f} and not {printed}")
    if gaps != sorted(gaps, reverse=True):
        fault("the gap does not fall all the way")
    for ether, alkane, printed in ETHERS:
        if abs(t[ether] - t[alkane] - printed) > 0.051:
            fault(f"{ether} and {alkane}: {t[ether] - t[alkane]:.1f} and not {printed}")
    h = {r["substance"]: float(r["heat_of_formation"]) for r in table("heats.csv")}
    strain = h["oxirane"] + h["ethane"] - h["ethoxyethane"]
    if abs(strain - STRAIN) > 0.051:
        fault(f"the strain is {strain:.1f} and not {STRAIN}")
    print("gaps: " + ", ".join(f"{g:.1f}" for g in gaps) + f" K; strain of oxirane {strain:.1f} kJ/mol")


def cells(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", text, re.S):
        yield [" ".join(html.unescape(re.sub("<[^>]+>", "", c)).split()) for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S)]


def values(path, name, unit):
    """The values on one page with their uncertainty and the word of the WebBook for where they come from."""
    out = []
    for c in cells(path):
        if len(c) > 4 and c[0].replace(" ", "") == name and c[2] == unit:
            value, _, error = c[1].partition(" ± ")
            out.append((value.rstrip("."), error.rstrip("."), c[3], c[4]))
    return out


def page(folder, number, mask):
    path = os.path.join(folder, number + ".html")
    if not os.path.exists(path):
        request = urllib.request.Request(URL.format("C" + number, mask), headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
        time.sleep(6)        # the robots file of the site asks for five seconds
    return path


def compare(folder):
    os.makedirs(folder, exist_ok=True)
    for name, column, quantity, unit in (("boiling.csv", "kelvin", "Tboil", "K"), ("heats.csv", "heat_of_formation", "ΔfH°gas", "kJ/mol")):
        for r in table(name):
            found = values(page(folder, r["page"], 5), quantity, unit)
            if (r[column], r["uncertainty"], r["method"], r["authors"]) not in found:
                fault(f"{r['substance']}: the page has {found}, and extract/{name} has {r[column]}")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        compare(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
