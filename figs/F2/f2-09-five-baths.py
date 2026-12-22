"""F2, Chapter 9, fig:tlc-five-baths. Four amino acids, each run five times in phenol with five different additions, 1944."""

import csv
import os

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "F2", "paper-1944", "extract", "rf.csv")
with open(FILE, encoding="utf-8") as f:
    ROWS = {r["amino_acid"]: [float(r[k]) for k in r if k.startswith("phenol")] for r in csv.DictReader(f) if r["amino_acid"] in ("Valine", "Alanine", "Serine", "Lysine")}
NAMES = ("Valine", "Alanine", "Serine", "Lysine")
assert (min(ROWS["Valine"]), max(ROWS["Valine"])) == (0.76, 0.78) and (min(ROWS["Alanine"]), max(ROWS["Alanine"])) == (0.54, 0.59)
assert (min(ROWS["Lysine"]), max(ROWS["Lysine"])) == (0.46, 0.82) and all(len(v) == 5 for v in ROWS.values())


@figure("f2-09-five-baths", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="A graph with one line for each of four amino acids and five dots on each line. The dots of valine lie between 0.76 and 0.78, those of alanine between 0.54 and 0.59, those of serine between 0.33 and 0.36. "
            "The dots of lysine are spread from 0.46 to 0.82.")
def five_baths(c):
    f = ph.Frame(c, (0, 1), (0.3, 4.6))
    f.axes("", "", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1], yticks=[], over=(0.02, 0.1), grid=False)
    for i, name in enumerate(NAMES):
        y = 4 - i
        v = ROWS[name]
        c.segment(f(0, y), f(1, y), color="light", width=0.7)
        c.segment(f(min(v), y), f(max(v), y), color="accent" if name == "Lysine" else "muted", width=2.6)
        for j, u in enumerate(v):
            f.point(u, y + 0.12 * ((j % 3) - 1), color="accent" if name == "Lysine" else "ink", r=2.0)
        c.text(f(-0.02, y), name.lower(), pos="left", gap=0)
    c.text(f(0.5, -0.65), r"$R_\mathrm{f}$", gap=0)
