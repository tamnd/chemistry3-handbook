#!/usr/bin/env python3
"""What was seen in infrared light and what in Raman light, for nine molecules, from an old table of NIST.

usage:
  python3 -I fetch.py --check     compare the list with the rules of Chapter 9 of Volume F7, without the network
  python3 -I fetch.py FOLDER      get the book as a PDF into FOLDER and look for each number (needs pdftotext)
"""

import csv
import os
import re
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://nvlpubs.nist.gov/nistpubs/Legacy/NSRDS/nbsnsrds39.pdf"
NUMBER = {"H2O": 4, "PF3": 19, "SF6": 50, "CO2": 58, "CH4": 71, "C2H4": 124, "trans-C2H2Cl2": 132, "cis-C2H2Cl2": 135, "C6H6": 218}
COUNT = {"H2O": 3, "PF3": 4, "SF6": 6, "CO2": 3, "CH4": 4, "C2H4": 12, "trans-C2H2Cl2": 12, "cis-C2H2Cl2": 12, "C6H6": 20}
# the rows of x, y, z and of the six squares and products; for D2h, C2h and the straight molecule the letters u and g decide
INFRARED = {"C2v": {"A1", "B1", "B2"}, "C3v": {"A1", "E"}, "Td": {"T2"}, "Oh": {"T1u"}, "D6h": {"A2u", "E1u"}, "D2h": {"B1u", "B2u", "B3u"}, "C2h": {"Au", "Bu"}, "Dooh": {"Su+", "Pu"}}
RAMAN = {"C2v": {"A1", "A2", "B1", "B2"}, "C3v": {"A1", "E"}, "Td": {"A1", "E", "T2"}, "Oh": {"A1g", "Eg", "T2g"}, "D6h": {"A1g", "E1g", "E2g"},
         "D2h": {"Ag", "B1g", "B2g", "B3g"}, "C2h": {"Ag", "Bg"}, "Dooh": {"Sg+", "Pg", "Dg"}}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def lines():
    with open(os.path.join(HERE, "extract", "lines.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    for m, n in COUNT.items():
        mine = [r for r in lines() if r["molecule"] == m]
        if len(mine) != n:
            fault(f"{m} has {len(mine)} lines and not {n}")
        out = []
        for name, allowed in (("infrared", INFRARED), ("raman", RAMAN)):
            may = [r for r in mine if r["row"] in allowed[r["group"]]]
            seen = [r for r in mine if r[name] not in ("", "ia")]
            against = [r for r in seen if r not in may]
            for r in against:
                if not r["note"]:
                    fault(f"{m} {r['row']} {r[name]}: forbidden, seen, and no note")
            for r in may:
                if r[name] == "ia":
                    fault(f"{m} {r['row']}: allowed, and the table says inactive")
            out.append(f"{name} allowed {len(may)}, of them seen {len(seen) - len(against)}, seen and forbidden {len(against)}")
        print(f"{m:14} " + "; ".join(out))


def table(text, n):
    start = [k.start() for k in re.finditer(rf"No\. ?{n} *\n", text)]
    block = next((text[s:s + 7000] for s in start if "Symmetry" in text[s:s + 200]), "")
    return block.split("\nMolecule")[0]


def look(folder):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "nsrds39.pdf")
    if not os.path.exists(path):
        ask = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(ask, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    text = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, check=True, timeout=120).stdout.decode("utf-8", "replace")
    for n, column in ((58, "carbon-12"), (59, "carbon-13")):
        block = table(text, n)
        with open(os.path.join(HERE, "extract", "heavy-carbon.csv"), newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if not re.search(rf"\b{r[column]} [A-E]\b", block):
                    fault(f"heavy carbon: {r[column]} is not a selected value of table {n}")
    for m, n in NUMBER.items():
        flat = re.sub(r"\s*\.\s*", ".", table(text, n))
        for r in lines():
            if r["molecule"] == m:
                for name in ("infrared", "raman"):
                    for v in r[name].split():
                        if v != "ia" and v not in flat:
                            fault(f"{m} {r['row']} {name} {v} is not in the text of table {n}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    check()
    if sys.argv[1] != "--check":
        look(sys.argv[1])
    print(f"{len(faults)} faults")
    raise SystemExit(1 if faults else 0)
