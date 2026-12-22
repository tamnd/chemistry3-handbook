"""P2, Chapter 11, fig:ele-bower-emf. The readings of 1954 against log m, and what is left without the logarithm."""

import os

import numpy as np
from _p2_11_bates import checked, line

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VOLTS = pl.read_table(os.path.join(ROOT, "data", "P2", "bates-bower-1954", "extract", "table-2.csv"))
M, E = VOLTS["m"], VOLTS["E25"]
Y = checked(M, E)


@figure("p2-11-bower-emf", size=(FULL, 2.9), kind="graph",
        alt="Two graphs of the readings at 25 degrees Celsius. Left: the voltage of eight cells against the logarithm of the "
            "molality from minus 3 to minus 1 falls on a line from 0.58 to 0.35 volts, and the dashed line goes on to 0.238 "
            "volts at 1 mol per kilogram. Right: the voltage without the logarithm against the molality rises from 0.224 to "
            "0.234 volts; the curve is steepest beside the axis, where it has no point.")
def bower_emf(c):
    f = pl.Frame(c, (-3.2, 0.2), (0.2, 0.6), box=(0, 0, 6.2, 4.3))
    f.axes(r"\log m", "E", "", "V", xticks=(-3, -2, -1, 0), yticks=(0.2, 0.3, 0.4, 0.5, 0.6))
    a, b, _ = line(np.log10(M), E)
    c.segment(f(-3, a - 3 * b), f(-1, a - b), color="muted", width=0.9)
    c.segment(f(-1, a - b), f(0, a), color="muted", width=0.9, dash="dashed")
    c.points(f.pts(np.log10(M), E), r=2.6)
    c.circle(f(0, a), 0.1, width=0.9, fill="white")
    c.text(f(-0.25, 0.34), "0.238 V?", pos="center")
    g = pl.Frame(c, (0, 0.105), (0.220, 0.236), box=(9.4, 0, 15.6, 4.3))
    g.axes("m", r"E + 0.118\log m", "mol/kg", "V", xticks=(0, 0.02, 0.04, 0.06, 0.08, 0.1),
           yticks=(0.220, 0.224, 0.228, 0.232, 0.236),
           yticklabels=("0.220", "0.224", "0.228", "0.232", "0.236"))
    c.points(g.pts(M, Y), r=2.6)
    c.text(g(0.012, 0.2215), "where does it meet the axis?", pos="right", gap=0)
    c.arrow(g(0.011, 0.2215), g(0.0008, 0.2222), width=0.8)
