"""F4, Chapter 5, fig:ske-under-the-line. Hydrogens against carbons for the 36 organic substances of data/F4/f4-names."""

import csv
import re

from _f4_skel import COUNT, MARK

from chb.figlib import FULL, figure

WORDS = {27: ("2,2,4-trimethylpentane", "left"), 36: ("stearic acid", "right"), 59: ("vitamin A", "right"), 50: ("ibuprofen", "right"),
         55: ("sugar", "right"), 45: ("naphthalene", "right"), 51: ("caffeine", "right"), 60: ("urea", "left"), 32: ("menthol", "right")}


def count(formula):
    """How many atoms of each element are in a formula without brackets."""
    return {s: int(n or 1) for s, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula)}


with open("data/F4/f4-names/extract/substances.csv", newline="", encoding="utf-8") as f:
    ROWS = [(int(r["no"]), count(r["formula"])) for r in csv.DictReader(f) if int(r["no"]) >= 25]
POINTS = {(n["C"], n["H"]) for _, n in ROWS}
OTHER = {(n["C"], n["H"]) for _, n in ROWS if "N" in n or "Na" in n}
assert (len(ROWS), len(POINTS)) == (36, 28) and all(h <= 2 * c + 2 for c, h in POINTS)


@figure("f4-05-hydrogens-under-the-line", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="A graph with the carbons of a molecule from 0 to 20 across and its hydrogens from 0 to 42 up. A line for 2C plus 2 rises from 2 to 42, and "
            "no point lies over it. On the line are urea at 1 carbon, some small molecules and 2,2,4-trimethylpentane at 8 carbons and 18 hydrogens. "
            "Stearic acid, 18 and 36, lies a little under it. Vitamin A, 20 and 30, and ibuprofen, 13 and 18, lie far under it, and naphthalene, 10 "
            "and 8, the farthest. Points with nitrogen or sodium have a second colour.")
def hydrogens_under_the_line(c):
    c.view(-2.2, 21.8, -6.2, 44.5)
    for y in range(0, 41, 10):
        c.segment((0, y), (20.6, y), color="light", width=0.6)
        c.text((-0.25, y), str(y), pos="left", gap=0, size="footnotesize", tick=True)
    for x in range(0, 21, 5):
        c.segment((x, 0), (x, -0.6), color="ink", width=0.8)
        c.text((x, -2.0), str(x), size="footnotesize", tick=True)
    c.segment((0, 0), (20.6, 0), color="ink", width=1.0)
    c.text((10.3, -4.9), r"\strut carbon atoms in the molecule")
    c.text((0.25, 43.2), r"\strut hydrogen atoms", pos="right", gap=0)
    c.segment((0, 2), (20, 42), color=MARK, width=1.0)
    c.label((15.1, 33.9), r"H = 2C + 2", pos="left", color=MARK)
    for p in sorted(POINTS):
        c.point(p, color=COUNT if p in OTHER else MARK, r=2.1)
    for no, n in ROWS:
        if no in WORDS:
            words, side = WORDS[no]
            d = 0.35 if side == "right" else -0.35
            c.text((n["C"] + d, n["H"] + (1.0 if no == 51 else -1.2 if side == "right" else 0.6)), rf"\strut {words}", pos=side, gap=0,
                   color=COUNT if (n["C"], n["H"]) in OTHER else "ink")
    c.point((14.3, 5.4), color=COUNT, r=2.1)
    c.text((14.65, 5.4), r"\strut with nitrogen or sodium", pos="right", gap=0, color=COUNT)
