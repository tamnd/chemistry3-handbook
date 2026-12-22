"""P2, Chapter 11, fig:ele-bower-extrapolation. The same readings against the root of m, and the thin end enlarged."""

import os

import numpy as np
from _p2_11_bates import E0, checked, line, squeezed

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VOLTS = pl.read_table(os.path.join(ROOT, "data", "P2", "bates-bower-1954", "extract", "table-2.csv"))
M, E = VOLTS["m"], VOLTS["E25"]
Y = checked(M, E)
ALL, FOUR, BENT = line(np.sqrt(M), Y), line(np.sqrt(M[:4]), Y[:4]), line(squeezed(M[:4]), Y[:4])


@figure("p2-11-bower-extrapolation", size=(FULL, 3.1), kind="graph",
        alt="The voltage without its logarithm against the root of the molality. Left: eight points from 0.224 to 0.234 volts "
            "rise and bend to the right; a straight line through the four thinnest acids leaves the others below it. Right: "
            "the four thinnest points enlarged, with three ways to the axis: a line through all eight points ends at 0.2236 "
            "volts, a line through these four at 0.2226, and the bent curve at 0.2224, beside the value of 1954.")
def bower_extrapolation(c):
    f = pl.Frame(c, (0, 0.34), (0.220, 0.240), box=(0, 0, 6.2, 4.4))
    f.axes(r"\sqrt{m}", r"E + 0.118\log m", "", "V", xticks=(0, 0.1, 0.2, 0.3), yticks=(0.220, 0.225, 0.230, 0.235, 0.240),
           yticklabels=("0.220", "0.225", "0.230", "0.235", "0.240"))
    f.curve(lambda x: FOUR[0] + FOUR[1] * x, 0, 0.33, color="muted", width=0.9)
    c.points(f.pts(np.sqrt(M), Y), r=2.6)
    c.path([f(0, 0.2215), f(0.108, 0.2215), f(0.108, 0.2282), f(0, 0.2282)], closed=True, color="muted", width=0.7, dash="dashed")
    g = pl.Frame(c, (0, 0.11), (0.222, 0.228), box=(8.9, 0, 15.2, 4.4))
    g.axes(r"\sqrt{m}", "", "", "", xticks=(0, 0.05, 0.1), yticks=(0.222, 0.224, 0.226, 0.228))
    c.text(g(0.055, 0.2282), "the thin end, enlarged", pos="center")
    g.curve(lambda x: ALL[0] + ALL[1] * x, 0, 0.105, color="muted", width=0.9, dash="dotted")
    g.curve(lambda x: FOUR[0] + FOUR[1] * x, 0, 0.105, color="muted", width=0.9)
    g.curve(lambda x: BENT[0] + BENT[1] * x / (1 + x), 0, 0.105, color="ink", width=1.3)
    c.points(g.pts(np.sqrt(M[:4]), Y[:4]), r=2.8)
    c.arrow(g(0.022, E0), g(0.001, E0), color="#A3322A", width=1.0)
    c.text(g(0.023, E0), "Bates and Bower, 0.2223 V", pos="right", color="#A3322A", gap=0)
    c.text(g(0.003, 0.22495), "all eight", pos="right", color="muted", gap=0)
    c.text(g(0.055, 0.2245), "these four, straight or bent", pos="right", gap=0)
