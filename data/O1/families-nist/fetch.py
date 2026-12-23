#!/usr/bin/env python3
"""Boiling and melting temperatures of 38 substances from the NIST Chemistry WebBook: get the pages, and check the numbers.

usage:
  python fetch.py --check   check the numbers, without the network
  python fetch.py FOLDER    get the pages into FOLDER (or read those that are there; six seconds between two pages), write
                            the files of extract/ from them, and check the numbers
"""

import csv
import html
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://webbook.nist.gov/cgi/cbook.cgi?ID=C{}&Units=SI&Mask=4"
HEAD = ("family", "carbons", "name", "cas", "kelvin", "plus_minus", "from")
ALKANES = ("methane 74828", "ethane 74840", "propane 74986", "butane 106978", "pentane 109660", "hexane 110543", "heptane 142825",
           "octane 111659", "nonane 111842", "decane 124185", "undecane 1120214", "dodecane 112403")
ALCOHOLS = ("methanol 67561", "ethanol 64175", "propan-1-ol 71238", "butan-1-ol 71363", "pentan-1-ol 71410", "hexan-1-ol 111273",
            "heptan-1-ol 111706", "octan-1-ol 111875", "nonan-1-ol 143088", "decan-1-ol 112301")
ACIDS = ("methanoic acid 64186", "ethanoic acid 64197", "propanoic acid 79094", "butanoic acid 107926", "pentanoic acid 109524",
         "hexanoic acid 142621")
OTHERS = ("propanal 123386 3", "propan-2-one 67641 3", "methoxyethane 540670 3", "methoxymethane 115106 2")
LONG = ("octadecanoic acid 57114 0", "(Z)-octadec-9-enoic acid 112801 1", "(E)-octadec-9-enoic acid 112798 1",
        "(9Z,12Z)-octadeca-9,12-dienoic acid 60333 2")
# where the WebBook has no mean of its own, the row of one author that we take
ONE = {("Tboil", "methoxyethane"): "Ipatieff", ("Tboil", "methoxymethane"): "Majer", ("Tfus", "propane"): "Ttriple",
       ("Tfus", "(Z)-octadec-9-enoic acid"): "Mod, Magne, et al., 1960", ("Tfus", "(E)-octadec-9-enoic acid"): "Mod",
       ("Tfus", "(9Z,12Z)-octadeca-9,12-dienoic acid"): "Brown"}


def rows(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    faults = 0
    boiling, melting = rows("boiling.csv"), rows("melting.csv")
    for name, table, n in (("boiling.csv", boiling, 32), ("melting.csv", melting, 12)):
        if len(table) != n:
            faults += 1
            print(f"fault: {name} has {len(table)} rows, and it must have {n}")
    for family in ("alkane", "alcohol", "acid"):
        line = [float(r["kelvin"]) for r in boiling if r["family"] == family]
        if any(b <= a for a, b in zip(line, line[1:], strict=False)):
            faults += 1
            print(f"fault: the boiling temperatures of the {family}s do not rise")
        print(family, " ".join(f"{k - 273.15:.1f}" for k in line))
    acids = [float(r["kelvin"]) for r in melting if r["family"] == "chain of 18"]
    if not acids[0] > acids[2] > acids[1] > acids[3]:
        faults += 1
        print("fault: the order of melting is not stearic, elaidic, oleic, linoleic")
    return faults


def cells(page):
    page = re.sub(r"<(script|style).*?</\1>", "", page, flags=re.S)
    for row in re.findall(r"<tr.*?</tr>", page, flags=re.S):
        yield [html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<t[dh].*?</t[dh]>", row, flags=re.S)]


def value(page, kind, name):
    """The mean of the WebBook, or the row of one author that ONE names."""
    want = ONE.get((kind, name))
    for c in cells(page):
        if want is None and c[:1] == [kind] and "AVG" in c:
            k, pm = c[1].split("±")
            return k.strip().rstrip("."), pm.strip().rstrip("."), "mean of the WebBook, " + c[5].split(";")[0].replace("Average of ", "")
        if want == "Ttriple" and c[:1] == ["Ttriple"] or want and c[:1] == [kind] and c[4].startswith(want):
            pm = re.search(r"TRC =\s*([\d.]+)", c[5])
            return c[1].rstrip("."), pm[1].rstrip(".") if pm else "", c[4] + (", triple point" if want == "Ttriple" else "")
    raise ValueError(f"no {kind} for {name}")


def fetch(folder):
    os.makedirs(folder, exist_ok=True)

    def page(cas):
        path = os.path.join(folder, cas + ".html")
        if not os.path.exists(path):
            request = urllib.request.Request(URL.format(cas), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(6)
        with open(path, encoding="utf-8", errors="replace") as f:
            return f.read()

    boiling, melting = [], []
    for family, names in (("alkane", ALKANES), ("alcohol", ALCOHOLS), ("acid", ACIDS)):
        for n, line in enumerate(names, 1):
            name, cas = line.rsplit(" ", 1)
            boiling.append((family, n, name, cas, *value(page(cas), "Tboil", name)))
            if family == "alkane" and n >= 5:
                melting.append((family, n, name, cas, *value(page(cas), "Tfus", name)))
    for line in OTHERS:
        name, cas, n = line.rsplit(" ", 2)
        boiling.append(("other", n, name, cas, *value(page(cas), "Tboil", name)))
    for line in LONG:
        name, cas, n = line.rsplit(" ", 2)
        melting.append(("chain of 18", 18, name, cas, *value(page(cas), "Tfus", name)))
    for name, body in (("boiling.csv", boiling), ("melting.csv", melting)):
        with open(os.path.join(HERE, "extract", name), "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows([HEAD, *body])


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    return 1 if check() else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
