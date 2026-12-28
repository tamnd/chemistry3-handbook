#!/usr/bin/env python3
"""Gibbs energies of hydration of 74 molecules of six kinds, measured and from a stored calculation. For Chapter 12 of volume Q2.

usage:
  python fetch.py --check         check the table and the numbers that the chapter prints. No network
  python fetch.py --take FILE     make extract/hydration.csv again from a copy of the source, the file database.txt of FreeSolv 0.52:
                                  https://raw.githubusercontent.com/MobleyLab/FreeSolv/master/database.txt (28 December 2026)

The rule of the choice: the molecule has only carbon, hydrogen and oxygen, one kind of group, no ring besides one benzene ring, and no branch in a chain.
"""

import csv
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, "extract", "hydration.csv")
HEAD = ["kind", "name", "formula", "measured_kcal_per_mol", "computed_kcal_per_mol"]
CHAIN = ["", "meth", "eth", "prop", "but", "pent", "hex", "hept", "oct", "non", "dec", "undec"]
NAMES = {
    "alkane": "methane, ethane, propane, n-butane, n-pentane, hexane, heptane, octane, nonane, decane",
    "alkene": "ethylene, prop-1-ene, but-1-ene, pent-1-ene, pent-2-ene, hex-1-ene, hept-1-ene, hept-2-ene, oct-1-ene, non-1-ene",
    "benzene with a chain": "benzene, toluene, ethylbenzene, propylbenzene, butylbenzene, pentylbenzene, hexylbenzene",
    "alcohol": "methanol, ethanol, propan-1-ol, propan-2-ol, butan-1-ol, butan-2-ol, pentan-1-ol, pentan-2-ol, pentan-3-ol, hexan-1-ol, hexan-3-ol, "
    "heptan-1-ol, octan-1-ol, nonan-1-ol, decan-1-ol",
    "ketone": "acetone, pentan-2-one, pentan-3-one, hexan-2-one, heptan-2-one, heptan-4-one, octan-2-one, nonan-2-one, nonan-5-one, decan-2-one, undecan-2-one",
    "ester": "methyl formate, ethyl formate, propyl formate, methyl acetate, ethyl acetate, propyl acetate, butyl acetate, pentyl acetate, hexyl acetate, "
    "methyl propanoate, ethyl propanoate, propyl propanoate, pentyl propanoate, methyl butanoate, ethyl butanoate, propyl butanoate, methyl pentanoate, "
    "ethyl pentanoate, methyl hexanoate, ethyl hexanoate, methyl octanoate",
}
# What the chapter prints for each kind: molecules, mean error, spread, and the molecule with the largest error, in kJ/mol
PRINTED = {
    "alkane": (10, "1.5", "0.7", "ethane", "2.6"),
    "alkene": (10, "4.2", "0.3", "hept-1-ene", "4.6"),
    "benzene with a chain": (7, "0.4", "0.4", "ethylbenzene", "0.8"),
    "alcohol": (15, "6.0", "0.5", "ethanol", "6.7"),
    "ketone": (11, "0.6", "0.8", "pentan-3-one", "1.5"),
    "ester": (21, "-2.8", "1.6", "ethyl formate", "-5.5"),
}


def carbons(kind, name):
    """The number of carbon atoms from the name, as a check that does not use the source."""
    short = {"ethylene": 2, "benzene": 6, "toluene": 7, "acetone": 3}
    if name in short:
        return short[name]
    size = lambda word: max((i for i, c in enumerate(CHAIN) if c and word.startswith(c)), default=0)
    if kind == "benzene with a chain":
        return 6 + size(name)
    if kind == "ester":
        chain, acid = name.split()
        return size(chain) + {"formate": 1, "acetate": 2}.get(acid, size(acid))
    return size(name.removeprefix("n-"))


def formula(kind, n):
    h = {"alkane": 2 * n + 2, "alkene": 2 * n, "benzene with a chain": 2 * n - 6, "alcohol": 2 * n + 2, "ketone": 2 * n, "ester": 2 * n}[kind]
    return "C%sH%d%s" % (n if n > 1 else "", h, {"alcohol": "O", "ketone": "O", "ester": "O2"}.get(kind, ""))


def take(path):
    found = {}
    for line in open(path, encoding="utf-8", errors="replace"):
        cell = [c.strip() for c in line.split(";")]
        if line[0] != "#" and len(cell) > 5:
            found[cell[2]] = cell
    with open(TABLE, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(HEAD)
        for kind, names in NAMES.items():
            for name in names.split(", "):
                cell = found[name]
                n = len(re.findall(r"[Cc]", cell[1]))
                assert n == carbons(kind, name), name
                w.writerow([kind, name, formula(kind, n), cell[3], cell[5]])


def check():
    with open(TABLE, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert [(r["kind"], r["name"]) for r in rows] == [(k, n) for k, names in NAMES.items() for n in names.split(", ")] and len(rows) == 74
    for r in rows:
        assert r["formula"] == formula(r["kind"], carbons(r["kind"], r["name"])), r
    for kind in NAMES:
        d = [(4.184 * (float(r["computed_kcal_per_mol"]) - float(r["measured_kcal_per_mol"])), r["name"]) for r in rows if r["kind"] == kind]
        mean = sum(x for x, _ in d) / len(d)
        spread = math.sqrt(sum((x - mean) ** 2 for x, _ in d) / (len(d) - 1))
        worst = max(d, key=lambda p: abs(p[0]))
        now = (len(d), "%.1f" % mean, "%.1f" % spread, worst[1], "%.1f" % worst[0])
        assert PRINTED[kind] == now, (kind, now)
        print("%-22s %2d molecules, mean error %5s kJ/mol, spread %4s, largest %s %s" % ((kind,) + now))


if __name__ == "__main__":
    if "--take" in sys.argv:
        take(sys.argv[sys.argv.index("--take") + 1])
    check()
