#!/usr/bin/env python3
"""The covalent radii of 2008 (Cordero and co-authors) for 50 elements: get the element pages of PubChem, and check the numbers.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the 50 pages into FOLDER, one each five seconds, and check the numbers with them
"""

import csv
import json
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://pubchem.ncbi.nlm.nih.gov/rest/pug_view/data/element/%d/JSON"
ELEMENTS = [*range(1, 39), *range(49, 57), *range(85, 89)]
NO_DEVIATION = {"He", "Ne", "At", "Rn", "Fr"}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(folder):
    with open(os.path.join(HERE, folder, "radii.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("extract")
    if rows != table("typed-again"):
        fault("the two readings differ")
    if [int(r["Z"]) for r in rows] != ELEMENTS:
        fault("the elements are not 1 to 38, 49 to 56 and 85 to 88")
    if {r["symbol"] for r in rows if r["deviation_pm"] == "nan"} != NO_DEVIATION:
        fault("the elements without a deviation are not those of CITATION.md")
    radius = {r["symbol"]: int(r["radius_pm"]) for r in rows}
    for column in (("Li", "Na", "K", "Rb", "Cs", "Fr"), ("Be", "Mg", "Ca", "Sr", "Ba", "Ra"), ("F", "Cl", "Br", "I")):
        if any(radius[a] >= radius[b] for a, b in zip(column, column[1:])):
            fault("no growth down the column of " + column[0])
    print(f"{len(rows)} elements, two readings the same; sodium {radius['Na']} pm, chlorine {radius['Cl']} pm")


def covalent(section):
    """The line of the covalent radius anywhere in a page."""
    for i in section.get("Information", []):
        if i.get("Name") == "Covalent Atomic Radius":
            return i["Value"]["StringWithMarkup"][0]["String"]
    for s in section.get("Section", []):
        line = covalent(s)
        if line:
            return line
    return None


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for r in table("extract"):
        path = os.path.join(out, f"element-{r['Z']}.json")
        if not os.path.exists(path):
            request = urllib.request.Request(URL % int(r["Z"]), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as page, open(path, "wb") as f:
                f.write(page.read())
            time.sleep(5)
        with open(path, encoding="utf-8") as f:
            line = covalent(json.load(f)["Record"]) or ""
        m = re.match(r"(\d+)(?:\((\d+)\))?", line)
        if not m or (m[1], m[2] or "nan") != (r["radius_pm"], r["deviation_pm"]):
            fault(f"{r['symbol']}: the page says {line!r}, and the table has {r['radius_pm']}({r['deviation_pm']})")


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
