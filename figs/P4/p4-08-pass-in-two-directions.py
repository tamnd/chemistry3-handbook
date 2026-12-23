"""P4, Chapter 8, fig:pas-pass-in-two-directions. Two cuts through the pass of three hydrogen atoms, from the finer computation."""

import csv
import os

from _p4_08 import FULL, INK, PASS, ROOT, SMALL, WAY, dots, frame, np, page, text

from chb.figlib import figure

H = 2.75
with open(os.path.join(ROOT, "data", "P4", "three-hydrogens", "extract", "near-the-pass.csv"), newline="") as table:
    T = [(r["what"], float(r["a_pm"]), float(r["b_pm"] or 0), float(r["energy_kJ_per_mol"])) for r in csv.DictReader(table)]
BOTH = [(a, e) for what, a, _, e in T if what == "both"]
ONE = [((a - b) / 2, e) for what, a, b, e in T if what == "one-longer"]
S, R0 = [r for r, _ in BOTH], 93.0
LOW = dict(BOTH)[93.0]
ALONG = [(-d, e) for d, e in ONE[::-1]] + [(0.0, LOW)] + ONE
assert len(BOTH) == 7 and len(ONE) == 6 and round(LOW, 1) == 40.6
UP = np.polyfit([r - R0 for r, _ in BOTH], [e for _, e in BOTH], 4)
DOWN = np.polyfit([d * d for d, _ in ALONG], [e for _, e in ALONG], 3)


@figure("p4-08-pass-in-two-directions", size=(FULL, H), kind="graph",
        alt="Two curves through the same point at 40.6 kilojoules per mole. Left, along the way: one distance grows by up to 12 picometres and the other shrinks as much, and the energy falls to "
            "38.3 on both sides. Right, across the way: both distances from 89 to 97 picometres, and the energy rises to 43.2 on both sides.")
def cuts(c):
    page(c, FULL, H)
    f = frame(c, (-14, 14), (37.5, 44), (0.95, 1.2, 5.0, 5.95))
    f.axes("", r"E", "", r"\mathrm{kJ/mol}", xticks=(-10, -5, 0, 5, 10), yticks=(38, 40, 42, 44), over=0.2)
    f.curve(lambda d: float(np.polyval(DOWN, d * d)), -12.6, 12.6, color=WAY, width=1.6)
    dots(c, f, [d for d, _ in ALONG], [e for _, e in ALONG], INK, 1.7)
    text(c, 2.98, 0.3, r"$a$ longer and $b$ shorter by (pm)", INK, "center", size=SMALL)
    text(c, 2.98, 5.45, "along the way: a top", WAY)
    g = frame(c, (88, 98), (37.5, 44), (7.85, 1.2, 11.9, 5.95))
    g.axes("", r"E", "", r"\mathrm{kJ/mol}", xticks=(89, 91, 93, 95, 97), yticks=(38, 40, 42, 44), over=0.2)
    g.curve(lambda r: float(np.polyval(UP, r - R0)), 88.8, 97.2, color=INK, width=1.6)
    dots(c, g, S, [e for _, e in BOTH], INK, 1.7)
    text(c, 9.88, 0.3, r"$a = b$ (pm)", INK, "center", size=SMALL)
    text(c, 9.88, 2.25, "across the way:", INK)
    text(c, 9.88, 1.8, "a bottom", INK)
    for h, x in ((f, 0.0), (g, R0)):
        c.circle(h(x, LOW), 0.13, n=30, color=PASS, fill="white", width=1.5)
