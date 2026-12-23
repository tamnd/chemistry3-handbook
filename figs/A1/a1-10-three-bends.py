"""A1, Chapter 10, fig:bee-three-bends. Stray light, a broad band on a flank, and a dye with two forms."""

import numpy as np
from _a1_10 import ANALYTE, STRUT, TITRANT, W, WRONG, page, share_acid, stray, through_band

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T = np.linspace(0, 3, 90)
ACID = 1.0e-4                                               # mol/L at the end of the axis: ten times the constant of the dye
C = np.linspace(1e-7, ACID, 120)
READ = np.array([v * share_acid(v) for v in C])
assert abs(READ[-1] / ACID - 0.73) < 0.005


@figure("a1-10-three-bends", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Three small graphs of reading against concentration, each with the thin straight line of the law. Left, the line bends down to a flat ceiling at 2. Middle, it bends down "
            "softly. Right, it starts low and bends up.")
def bends(c):
    page(c, FULL, 2.6)
    for k, (words, colour) in enumerate((("stray light", WRONG), ("a broad band", TITRANT), ("two forms", ANALYTE))):
        x0 = 0.35 + 4.5 * k
        f = ph.Frame(c, (0, 3 if k < 2 else 1), (0, 3 if k < 2 else 1), box=(x0, 0.95, x0 + 3.75, 5.2))
        f.axes("", "", "", "", xticks=(), xticklabels=(), yticks=(), yticklabels=())
        if k < 2:
            f.curve(((0, 3), (0, 3)), color="muted", width=0.8)
            f.curve((T, stray(T, 0.01) if k == 0 else through_band(685, 20, T)), color=colour, width=2.2)
        else:                                               # the law through the last point
            f.curve(((0, 1), (0, 1)), color="muted", width=0.8)
            f.curve((C / ACID, READ / READ[-1]), color=colour, width=2.2)
        c.text((x0 + 1.85, 5.75), STRUT + words, color=colour)
    c.segment((0.35, 0.95 + 4.25 * 2 / 3), (4.1, 0.95 + 4.25 * 2 / 3), color=WRONG, width=0.8, dash="dashed")
    c.text((0.5, 0.95 + 4.25 * 2 / 3 + 0.27), STRUT + "ceiling 2", pos="right", color=WRONG)
    c.text((W - 0.25, 0.4), STRUT + "concentration", pos="left", color="mutedtext")
    c.text((0.2, 6.3), STRUT + "reading", pos="right", color="mutedtext")
