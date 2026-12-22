"""Shared by two figures of P1, Chapter 8, Section 8.6: the first ionization potentials of 1958, from data/P1/moore-1958."""

import csv
import os

TABLE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "P1", "moore-1958", "extract", "table-34.csv")
with open(TABLE, encoding="utf-8") as _f:
    FIRST58 = {r["symbol"]: float(r["I"]) if r["I"] else None for r in csv.DictReader(_f)}
GROUPS = (1, 2, 13, 14, 15, 16, 17, 18)
ROWS = {2: "Li Be B C N O F Ne", 3: "Na Mg Al Si P S Cl Ar", 4: "K Ca Ga Ge As Se Br Kr", 5: "Rb Sr In Sn Sb Te I Xe",
        6: "Cs Ba Tl Pb Bi Po At Rn"}
ROWS = {n: s.split() for n, s in ROWS.items()}
# measured after 1958: NIST Atomic Spectra Database, version 5.12, read on 2026-12-22, in eV
AT, FR = 9.31751, 4.072741
