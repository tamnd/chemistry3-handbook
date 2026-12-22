"""F2, Chapter 9, fig:tlc-heavy-ones-first. The retention factors of 23 amino acids in butanol on paper, 1944, against the molar mass."""

import csv
import os
import re

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "F2", "paper-1944", "extract")
MASS = {"C": 12.011, "H": 1.008, "N": 14.007, "O": 15.999, "S": 32.06}


def read(name):
    with open(os.path.join(FOLDER, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


M = {r["amino_acid"]: sum(MASS[a] * int(n or 1) for a, n in re.findall(r"([A-Z])(\d*)", r["formula"])) for r in read("formulas.csv")}
RF = {r["amino_acid"]: float(r["butanol_cupron"]) for r in read("rf.csv")}
assert len(RF) == 23 and min(M, key=M.get) == "Glycine" and max(M, key=M.get) == "Cystine"
assert (RF["Glycine"], RF["Leucine"], RF["Tryptophan"], RF["Cystine"]) == (0.05, 0.38, 0.35, 0.01)
assert round(M["Glycine"]) == 75 and round(M["Leucine"]) == 131 and 2.6 < M["Tryptophan"] / M["Glycine"] < 2.8


@figure("f2-09-heavy-ones-first", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="A graph with 23 dots. The molar mass goes from 75 to 240 grams per mole, and the share of the way of the front from 0 to 0.5. The dots are spread over the whole field with no slope. "
            "Glycine, the lightest, is at 0.05, leucine at 0.38, tryptophan at 0.35, and cystine, the heaviest, at 0.01.")
def heavy_ones_first(c):
    f = ph.Frame(c, (60, 260), (0, 0.6))
    f.axes("", "", xticks=[100, 150, 200, 250], yticks=[0, 0.2, 0.4, 0.6], over=(5, 0.02))
    for name, m in M.items():
        f.point(m, RF[name], color="accent" if name in ("Glycine", "Leucine", "Tryptophan", "Cystine") else "muted", r=2.4)
    for name, dx, dy, pos in (("Glycine", 0, 0.045, "center"), ("Leucine", -4, 0.0, "left"), ("Tryptophan", 4, 0.0, "right"), ("Cystine", 0, 0.05, "center")):
        c.text(f(M[name] + dx, RF[name] + dy), name.lower(), pos=pos, gap=0, size="footnotesize")
    c.text(f(160, -0.105), "molar mass (g/mol)", gap=0)
    c.text(f(61, 0.65), "way of the spot / way of the front", pos="right", gap=0)
