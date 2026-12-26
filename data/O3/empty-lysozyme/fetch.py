#!/usr/bin/env python3
"""Lysozyme with an empty pocket (Protein Data Bank, entry 193L) for Chapter 12 of volume O3.

usage:
  python fetch.py --check       check the numbers of the chapter, without the network
  python fetch.py DIR           download the entry to DIR (or read it there), and compare its atoms with extract/
  python fetch.py --write DIR   the same, and write extract/
"""

import csv
import io
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://files.rcsb.org/download/193L.pdb"
HEAD = ("unit", "place", "atom", "element", "x", "y", "z")
SIDE = (35, 52)
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def tables(path):
    rows = []
    with open(path, encoding="ascii") as f:
        for line in f:
            if line[:6] == "ATOM  " and line[16] in " A":
                rows.append(dict(zip(HEAD, (line[17:20].strip().capitalize(), int(line[22:26]), line[12:16].strip(), line[76:78].strip(),
                                            line[30:38].strip(), line[38:46].strip(), line[46:54].strip()))))
    out = {}
    for name, part in (("chain.csv", [r for r in rows if r["atom"] == "CA"]), ("pocket.csv", [r for r in rows if r["place"] in SIDE])):
        text = io.StringIO()
        w = csv.DictWriter(text, HEAD, lineterminator="\n")
        w.writeheader()
        w.writerows(part)
        out[name] = text.getvalue()
    return out


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return f.read()


def gap(a, b):
    return math.dist([float(a[k]) for k in "xyz"], [float(b[k]) for k in "xyz"])


def check():
    chain = list(csv.DictReader(io.StringIO(read("chain.csv"))))
    if [int(r["place"]) for r in chain] != list(range(1, 130)):
        fault("the chain does not have the places 1 to 129")
    steps = [gap(a, b) for a, b in zip(chain, chain[1:])]
    if not 3.6 < min(steps) < max(steps) < 4.0:
        fault("two neighbours of the chain stand at a wrong distance")
    pocket = list(csv.DictReader(io.StringIO(read("pocket.csv"))))
    left = [r for r in pocket if r["place"] == "35" and r["atom"] in ("OE1", "OE2")]
    right = [r for r in pocket if r["place"] == "52" and r["atom"] in ("OD1", "OD2")]
    near = min((gap(a, b), a["atom"], b["atom"]) for a in left for b in right)
    print(f"nearest oxygen atoms of Glu 35 and Asp 52: {near[0]:.2f} angstroms ({near[1]}, {near[2]})")
    if len(left) != 2 or len(right) != 2 or round(near[0], 1) != 5.5:
        fault("the pocket is not the one of the chapter")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a not in ("--check", "--write")]
    if "--check" not in sys.argv:
        if len(args) != 1:
            sys.exit(__doc__)
        path = os.path.join(args[0], "193L.pdb")
        if not os.path.exists(path):
            urllib.request.urlretrieve(URL, path)
        for name, text in tables(path).items():
            if "--write" in sys.argv:
                with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
                    f.write(text)
            elif read(name) != text:
                fault(name + " is not the one of the entry")
    check()
    sys.exit(1 if faults else 0)
