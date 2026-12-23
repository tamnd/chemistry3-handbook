#!/usr/bin/env python3
"""What the upright place costs a group on a ring of six carbon atoms: two tables of A values, read and checked.

usage:
  python3 -I fetch.py --check   check the numbers, without the network
  python3 -I fetch.py FOLDER    read A_value.txt and handout.txt in FOLDER, write extract/a-values.csv from them, and check.
                                A_value.txt is the raw text of the page "A value" of Wikipedia, and the program gets it when
                                it is missing. handout.txt is made by hand: pdftotext -layout handout.pdf handout.txt
"""

import csv
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://en.wikipedia.org/w/index.php?title=A_value&action=raw"
HEAD = ("group", "table", "value_kcal_mol")
NAMES = {"CH(CH3)2": "CH(CH3)2", "i-C3H7": "CH(CH3)2", "t-C4H9": "C(CH3)3", "CH2CH3": "C2H5", "OMe": "OCH3", "CO2H": "COOH"}
KEEP = ("F", "Cl", "Br", "I", "CN", "OCH3", "OH", "SH", "NH2", "COOH", "CH3", "C2H5", "CH(CH3)2", "C(CH3)3")
# What the chapter and its figures print, in kJ/mol, and the table that the number is from
PRINTED = {"F": (0.6, "w"), "Br": (1.6, "w"), "Cl": (1.8, "w"), "OCH3": (2.5, "w"), "OH": (3.6, "w"), "NH2": (6.7, "w"),
           "CH3": (7.1, "w"), "C2H5": (7.3, "w"), "CH(CH3)2": (9.2, "h"), "C(CH3)3": (20.5, "w")}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows():
    with open(os.path.join(HERE, "extract", "a-values.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    table = {(r["group"], r["table"][0]): r["value_kcal_mol"] for r in rows()}
    for name, (printed, which) in PRINTED.items():
        text = table.get((name, which), "")
        if not re.fullmatch(r"[\d.]+", text):
            fault(f"{name}: no single number in the table")
        elif round(4.184 * float(text) + 1e-9, 1) != printed:
            fault(f"{name}: {4.184 * float(text):.2f} kJ/mol and not {printed}")
    for name in KEEP:
        both = [table.get((name, w), "-") for w in "wh"]
        print(f"{name}: {both[0]} and {both[1]} kcal/mol")
    measured, error, t = 7.30, 0.25, 172.0            # Booth and Everett 1976, from the abstract
    low, middle, high = (math.exp(1000 * e / (8.314462618 * t)) for e in (measured - error, measured, measured + error))
    if not low < 164 < high:
        fault("the ratio of 1976 does not fit its own energy")
    print(f"methyl group, 1976: a ratio from {low:.0f} to {high:.0f} at 172 K, with {middle:.0f} in the middle")


def wikipedia(path):
    if not os.path.exists(path):
        request = urllib.request.Request(PAGE, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8") as f:
        text = f.read()
    body = re.sub(r"<ref.*?</ref>", "", text[text.index("== Table of A-values =="):text.index("== Applications ==")], flags=re.S)
    found = {}
    for line in body.splitlines():
        cells = [re.sub(r"</?sub>", "", c).strip() for c in line.lstrip("|").split("||")]
        for name, value in zip(cells[::2], cells[1::2]):
            found[NAMES.get(name, name)] = value
    exact = re.search(r"''tert''-butyl group \(A-value=([\d.]+)\)", text)
    found["C(CH3)3"] = exact[1]                       # the table has "> 4", and the text of the page has the number
    return found


def handout(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    found = {}
    for line in text.splitlines():
        for name, value in re.findall(r"(\S+)\s{2,}(>? ?\d\.\d+(?:-\d\.\d)?(?: \(\d\.\d\*\))?)", line):
            found[NAMES.get(name, name)] = value
    return found


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        first, second = wikipedia(os.path.join(args[0], "A_value.txt")), handout(os.path.join(args[0], "handout.txt"))
        out = [(n, name, table[n]) for name, table in (("wikipedia", first), ("handout", second)) for n in KEEP if n in table]
        with open(os.path.join(HERE, "extract", "a-values.csv"), "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows([HEAD, *out])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
