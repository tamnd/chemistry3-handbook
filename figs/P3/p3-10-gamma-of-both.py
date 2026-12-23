"""P3, Chapter 10, fig:mix-gamma-of-both. Both activity coefficients of chloroform and acetone, counted from the pure liquids."""

from _p3 import page
from _p3_10 import FIRST, P_ACETONE, P_CHLOROFORM, SECOND, acetone, chloroform, pl, rows_39

from chb.figlib import FULL, figure

H = 2.9


@figure("p3-10-gamma-of-both", size=(FULL, H), kind="graph",
        alt="Activity coefficients against the mole fraction of chloroform. The one of chloroform rises from about 0.5 to 1. The "
            "one of acetone falls from 1 to 0.47 at the last dot, and its line ends at 0.38. They cross near 0.8 at a mole fraction of 0.53. All dots lie below 1.")
def gamma_of_both(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 1), (0.3, 1.1), box=(1.2, 0.9, 9.6, 6.5))
    f.axes(r"x_{\mathrm{A}}", r"\gamma", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(0.4, 0.6, 0.8, 1))
    c.segment(f(0, 1), f(1, 1), color="muted", width=0.9, dash="dashed")
    f.curve(lambda x: chloroform(x) / (x * P_CHLOROFORM), 0.001, 1, color=FIRST, width=0.8)
    f.curve(lambda x: acetone(x) / ((1 - x) * P_ACETONE), 0, 0.999, color=SECOND, width=0.8, dash="dashed")
    c.points(f.pts(*zip(*[(r[0], r[1] / r[0] / P_CHLOROFORM) for r in rows_39()], strict=True)), r=2.4, color=FIRST)
    c.points(f.pts(*zip(*[(r[0], r[2] / (1 - r[0]) / P_ACETONE) for r in rows_39()], strict=True)), r=2.4, color=SECOND)
    c.text(f(1, 1) + (0.12, 0.22), "on Raoult's line", pos="right", color="mutedtext")
    c.text(f(1, 0.94) + (0.12, 0.0), "A, chloroform", pos="right", color=FIRST)
    c.text(f(1, 0.38) + (0.12, 0.2), "B, acetone", pos="right", color=SECOND)
