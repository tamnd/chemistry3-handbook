"""P8, Chapter 11, fig:dlv-latex-corner. The stability ratio of the plastic balls against the salt"""

import math

from _p8_11 import BLUE, ORANGE, VIOLET, Paper, arrow, dot, page, ratio, rows, words

from chb.figlib import figure


@figure("p8-11-latex-corner", size=(5.3, 3.0), kind="graph", aspect="auto",
     alt="A graph with steps of ten on both axes. The points fall steeply from 21,500 at 0.05 moles per litre to about 1 at 0.2 and then stay near 1 up to 1 mole per litre. A steep line and a level line meet at 0.20 moles per litre.")
def latex_corner(c):
    page(c, 5.3, 3.0)
    P = [(float(q["concentration"]), float(q["value"])) for q in rows("P8/latex-stability/extract/amidine.csv") if q["quantity"] == "stability ratio" and q["salt"] == "NaCl"]
    S = [(math.log10(a), math.log10(b)) for a, b in P if a <= 0.18]
    mx, my = sum(a for a, _ in S) / len(S), sum(b for _, b in S) / len(S)
    slope = sum((a - mx) * (b - my) for a, b in S) / sum((a - mx) ** 2 for a, _ in S)
    corner = 10 ** (mx - my / slope)
    assert round(corner, 2) == 0.20 and round(slope, 1) == -7.4, (corner, slope)
    p = Paper(c, (1.9, 13.0), (1.25, 6.8), (0.04, 1.3), (0.4, 1e5), True, True)
    p.bottom([0.05, 0.1, 0.2, 0.5, 1], "table salt in mol/L", grid=True)
    p.left([1, 10, 100, 1000, 10000, 1e5], "stability ratio $W$", ["1", "10", "100", "1000", "10,000", "100,000"], grid=True)
    p.curve(lambda x: (x / corner) ** slope, 0.0435, 0.225, color=ORANGE, width=1.6)
    p.curve(lambda x: 1.0, 0.16, 1.3, color=BLUE, width=1.6)
    for a, b in P:
        dot(c, p.at(a, b), "dot", "ink", 0.11)
    q = p.at(corner, 1)
    arrow(c, (q[0] + 0.95, q[1] + 1.35), (q[0] + 0.12, q[1] + 0.17), VIOLET)
    words(c, q[0] + 1.0, q[1] + 1.55, "the corner: 0.20 mol/L", colour=VIOLET, pos="right")
    words(c, 5.3, 5.6, "a tenth more salt, half the ratio", colour=ORANGE, pos="right", size="small")
    words(c, 12.9, q[1] + 0.35, "every touch holds", colour=BLUE, pos="left", size="small")
