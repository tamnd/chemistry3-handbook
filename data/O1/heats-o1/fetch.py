#!/usr/bin/env python3
"""Heats of formation of small alkanes, alkenes and bromides from the NIST Chemistry WebBook, each with its first author.

usage:
  python3 -I fetch.py --check      check the numbers, without the network
  python3 -I fetch.py FOLDER       get the pages into FOLDER, and compare them with extract/heats.csv as well
"""

import csv
import html
import math
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://webbook.nist.gov/cgi/cbook.cgi?ID={}&Units=SI&Mask=1"
PAGES = {
    "ethane": "C74840", "propane": "C74986", "butane": "C106978", "2-methylpropane": "C75285", "2-methylbutane": "C78784",
    "2,3-dimethylbutane": "C79298", "cyclohexane": "C110827", "ethene": "C74851", "propene": "C115071", "but-1-ene": "C106989",
    "(Z)-but-2-ene": "C590181", "(E)-but-2-ene": "C624646", "2-methylpropene": "C115117", "3-methylbut-1-ene": "C563451",
    "2-methylbut-1-ene": "C563462", "2-methylbut-2-ene": "C513359", "2,3-dimethylbut-2-ene": "C563791", "cyclohexene": "C110838",
    "1-bromopropane": "C106945", "2-bromopropane": "C75263", "hydrogen bromide": "C10035106",
}
# The alkene, its alkane, the number of alkyl groups on the double bond, and the heat of hydrogenation as the chapter prints it.
HEATS = [
    ("ethene", "ethane", 0, -136.4), ("propene", "propane", 1, -125.1), ("but-1-ene", "butane", 1, -125.0),
    ("3-methylbut-1-ene", "2-methylbutane", 1, -128.2), ("(Z)-but-2-ene", "butane", 2, -117.9), ("(E)-but-2-ene", "butane", 2, -114.8),
    ("2-methylpropene", "2-methylpropane", 2, -116.3), ("2-methylbut-1-ene", "2-methylbutane", 2, -118.6),
    ("2-methylbut-2-ene", "2-methylbutane", 3, -112.2), ("2,3-dimethylbut-2-ene", "2,3-dimethylbutane", 4, -107.5),
    ("cyclohexene", "cyclohexane", 2, -118.8),
]
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows():
    with open(os.path.join(HERE, "extract", "heats.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    table = rows()
    used = {r["substance"]: r for r in table if r["used"] == "yes"}
    if set(used) != set(PAGES) or len([r for r in table if r["used"] == "yes"]) != len(PAGES):
        fault("each substance needs one value that is used")
    h = {n: float(r["heat_of_formation"]) for n, r in used.items()}
    groups = {}
    for alkene, alkane, branches, printed in HEATS:
        got = h[alkane] - h[alkene]
        if abs(got - printed) > 0.051:
            fault(f"{alkene}: {got:.2f} and not {printed}")
        if alkene != "cyclohexene":
            groups.setdefault(branches, []).append(-got)
    means = [sum(v) / len(v) for _, v in sorted(groups.items())]
    if means != sorted(means, reverse=True):
        fault("the means do not fall with the number of alkyl groups")
    print("means for 0 to 4 alkyl groups: " + ", ".join(f"{m:.1f}" for m in means) + " kJ/mol")
    start = h["propene"] + h["hydrogen bromide"]
    print(f"propene and hydrogen bromide: {h['2-bromopropane'] - start:.1f} and {h['1-bromopropane'] - start:.1f} kJ/mol")
    for a in {r["heat_of_formation"] for r in table if r["substance"] == "1-bromopropane"}:
        for b in {r["heat_of_formation"] for r in table if r["substance"] == "2-bromopropane"}:
            if float(b) >= float(a):
                fault("2-bromopropane is not the lower one for all pairs of authors")
    e = lambda n: float(used[n]["uncertainty"])
    print(f"error of the difference of (E)-but-2-ene and 2-methylpropene: "
          f"{math.hypot(e('butane'), e('(E)-but-2-ene'), e('2-methylpropane'), e('2-methylpropene')):.1f} kJ/mol")


def read(path):
    """The heats of formation of the gas on one page: value, uncertainty, method and authors."""
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    out = []
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", text, re.S):
        cells = [" ".join(html.unescape(re.sub("<[^>]+>", "", c)).split()) for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S)]
        if len(cells) > 4 and cells[0].replace(" ", "") == "ΔfH°gas" and cells[2] == "kJ/mol":
            value, _, error = cells[1].partition(" ± ")
            out.append((value.rstrip("."), error.rstrip("."), cells[3], cells[4]))
    return out


def fetch(out):
    os.makedirs(out, exist_ok=True)
    found = []
    for name, number in PAGES.items():
        path = os.path.join(out, number + ".html")
        if not os.path.exists(path):
            request = urllib.request.Request(URL.format(number), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(6)        # the robots file of the site asks for five seconds
        found += [(name, *r) for r in read(path)]
    kept = [(r["substance"], r["heat_of_formation"], r["uncertainty"], r["method"], r["authors"]) for r in rows()]
    for r in found:
        if r not in kept:
            fault(f"the page has {r}, and extract/heats.csv does not")
    for r in kept:
        if r not in found:
            fault(f"extract/heats.csv has {r}, and the page does not")
    print(f"{len(found)} values on {len(PAGES)} pages")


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
