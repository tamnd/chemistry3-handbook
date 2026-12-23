"""A2, Chapter 6, fig:cnm-heights. The heights in the lists of 1,4-dimethylbenzene (record 834) against the number of atoms, and the ten heights of linalool
(record 1138), one atom each."""

from _a2 import CARBON, page
from _a2_06 import LINALOOL, Graph, rows, words

from chb.figlib import FULL, figure

H = 2.75
XYLENE = [round(float(q["height"]) / 1e6) for q in rows("bmrb-carbons/extract/lines.csv") if q["record"] == "bmse000834"]
ATOMS = (2, 4, 2)
assert XYLENE == [196, 1037, 347]
NAMES = ("C", "CH", "CH$_2$", "CH$_3$")


@figure("a2-06-heights-lie", size=(FULL, H), aspect="auto", kind="graph",
        alt="Left, a graph of height against atoms: the points 2 and 196, 2 and 347, 4 and 1037, and a dashed line from zero to the last one that misses the other two. "
            "Right, ten bars of linalool from 2.0 to 5.0, each for one atom, with C, CH, CH2 or CH3 below.")
def heights(c):
    page(c, FULL, H)
    g = Graph(c, (1.2, 5.6, 1.15, 5.7), (0, 5), (0, 1200), (0, 1, 2, 3, 4, 5), (0, 400, 800, 1200), "atoms in the kind", "height, record 834")
    c.segment(g.at(0, 0), g.at(4, 1037), color="muted", width=0.8, dash="dashed")
    for n, h, at, side in zip(ATOMS, XYLENE, ("134.70", "128.92", "20.98"), ("right", "right", "right"), strict=True):
        c.circle(g.at(n, h), 0.1, color=CARBON, fill=CARBON)
        words(c, g.x(n) + (0.15 if side == "right" else -0.15), g.y(h) + (0 if side == "right" else 0.1), at, "mutedtext", pos=side, gap=0)
    r = Graph(c, (7.1, 13.2, 1.15, 5.7), (0, 10), (0, 6), (), (0, 1, 2, 3, 4, 5, 6), "", "height, record 1138")
    for k, (_, h, n) in enumerate(LINALOOL):
        c.segment(r.at(k + 0.5, 0), r.at(k + 0.5, h), color=CARBON, width=5.0)
        words(c, r.x(k + 0.5), 0.85, NAMES[n])
    words(c, 10.15, 0.2, "linalool: one atom for each line")
