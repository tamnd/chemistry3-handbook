#!/usr/bin/env python3
"""Start values of the model of a human liver by König, Bulik and Holzhütter (2012): make extract/concentrations.csv and check the two sums of the text.

usage:
  python3 -I fetch.py DIR           download the model file to DIR, make the table again and compare it with that of extract/
  python3 -I fetch.py --write DIR   the same, and write the table
  python3 -I fetch.py --check       check the sums only, without the network
"""

import csv
import io
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://journals.plos.org/ploscompbiol/article/file?type=supplementary&id=info:doi/10.1371/journal.pcbi.1002577.s002"
NAMES = {"glc": "glucose", "glc6p": "glucose 6-phosphate", "fru6p": "fructose 6-phosphate", "fru16bp": "fructose 1,6-bisphosphate",
         "dhap": "dihydroxyacetone phosphate", "grap": "glyceraldehyde 3-phosphate", "bpg13": "1,3-bisphosphoglycerate", "pg3": "3-phosphoglycerate",
         "pg2": "2-phosphoglycerate", "pep": "phosphoenolpyruvate", "pyr": "pyruvate", "oaa": "oxaloacetate", "atp": "ATP", "adp": "ADP", "amp": "AMP",
         "gtp": "GTP", "gdp": "GDP", "p": "phosphate", "nad": "NAD+", "nadh": "NADH"}
RT = 8.314462618e-3 * 310.15
# standard values in kJ/mol at pH 7: the ten steps of glycolysis from data/B2/red-cell-steps, and ATP or GTP split, -30.5
SPLIT = -30.5
faults = []


def table(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    found = {}
    for tag in re.findall(r"<species [^>]*>", text):
        a = dict(re.findall(r'(\w+)="([^"]*)"', tag))
        if a.get("compartment") == "cyto":
            found[a["id"]] = a["initialConcentration"]
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(("substance", "mmol_per_L"))
    w.writerows((name, found[key]) for key, name in NAMES.items())
    return out.getvalue()


def check():
    with open(os.path.join(HERE, "extract", "concentrations.csv"), newline="", encoding="utf-8") as f:
        c = {r["substance"]: float(r["mmol_per_L"]) / 1000 for r in csv.DictReader(f)}

    def real(standard, out, into):
        return standard + RT * math.log(math.prod(c[x] for x in out) / math.prod(c[x] for x in into))

    splits = {x: real(SPLIT, (y, "phosphate"), (x,)) for x, y in (("ATP", "ADP"), ("GTP", "GDP"))}
    # one glucose to two pyruvate, with 2 ATP and 2 NADH made
    down = real(-74.0, ("pyruvate",) * 2 + ("ATP",) * 2 + ("NADH",) * 2, ("glucose",) + ("ADP",) * 2 + ("phosphate",) * 2 + ("NAD+",) * 2)
    # the way up takes 4 ATP, 2 GTP and 2 NADH: glycolysis backwards takes 2 of the ATP and the 2 NADH, and four more splits push
    up = -down + 2 * splits["ATP"] + 2 * splits["GTP"]
    for text, got, want in (("the way down", down, -113.7), ("the way up", up, -74.9), ("ATP split", splits["ATP"], -47.4), ("GTP split", splits["GTP"], -46.9)):
        print(f"{text}: {got:.1f} kJ/mol")
        if abs(got - want) > 0.06:
            faults.append(text)


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "Koenig2012.xml")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    text, mine = table(path), os.path.join(HERE, "extract", "concentrations.csv")
    if write:
        with open(mine, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    with open(mine, encoding="utf-8", newline="") as f:
        if f.read() != text:
            faults.append("the table is not what the model file gives")


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1 or args[0].startswith("--") and args[0] != "--check":
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    for f in faults:
        print("fault:", f)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
