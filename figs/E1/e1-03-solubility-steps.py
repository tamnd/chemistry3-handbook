"""E1, Chapter 3, fig:tee-steps. Calcium in water saturated with hydroxyapatite, the nine measured points of 1977."""

from _e1_03 import CALCIUM, STRUT, TABLE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("e1-03-solubility-steps", size=(FULL, 2.6), kind="graph",
        alt="Nine points of calcium against pH. At pH 6.4 the water holds 0.1 millimoles in a litre, at pH 5.4 it holds 0.7, at pH 4.4 it holds 7.7, and at pH 3.8 it holds "
            "36. To the left, where the water is more acid, the points climb fast.")
def steps(c):
    f = ph.Frame(c, (3.5, 6.6), (0, 40), box=(0, 0, 12.2, 5.0))
    f.axes(None, None, xticks=[3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5], yticks=[0, 10, 20, 30, 40])
    for x, y, _ in TABLE:
        c.segment(f(x, 0), f(x, y), color=CALCIUM, width=1.0)
    c.points([f(x, y) for x, y, _ in TABLE], color=CALCIUM, r=3.2)
    for (x, y, _), words, up in ((TABLE[8], "36.4", 0), (TABLE[7], "14.7", 0), (TABLE[6], "7.7", 0), (TABLE[2], "0.72", 1), (TABLE[0], "0.10", 1)):
        c.text(f(x, y), STRUT + words, pos="above" if up else "right", gap=4)
    c.text((0.1, 5.4), STRUT + "calcium in the water, mmol/L", pos="right", gap=0)
    c.text((0.0, -0.95), STRUT + "more acid", pos="right", gap=0, color="mutedtext")
    c.text((12.2, -0.95), STRUT + "less acid", pos="left", gap=0, color="mutedtext")
    c.text((6.1, -0.95), STRUT + "pH")
    c.view(-0.95, 12.5, -1.2, 5.65)
