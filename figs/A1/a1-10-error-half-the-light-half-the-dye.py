"""A1, Chapter 10, fig:bee-error-half. A wrong rule that counts the missing light, beside the law."""

import numpy as np
from _a1_10 import ANALYTE, STRUT, W, WRONG, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

X = np.linspace(0, 4, 200)


@figure("a1-10-error-half-the-light-half-the-dye", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Light in percent against the amount of dye, where 1 is the amount that takes half. The wrong rule is a straight line from 100 through 50 at 1 to zero at 2. The law is a "
            "curve from 100 through 50 at 1, 25 at 2 and 12.5 at 3.")
def half(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 4), (0, 100), box=(1.2, 1.3, W - 0.3, 6.3))
    f.axes("", "", "", "", xticks=(0, 1, 2, 3, 4), xticklabels=("0", "1", "2", "3", "4"), yticks=(0, 25, 50, 75, 100), yticklabels=("0", "25", "50", "75", "100"), grid=True)
    f.curve((X, 100 * 0.5 ** X), color=ANALYTE, width=2.2)
    f.curve(((0, 2), (100, 0)), color=WRONG, width=1.8, dash="dashed")
    for x in (0, 1, 2, 3):
        c.circle(f(x, 100 * 0.5 ** x), 0.1, fill=ANALYTE, color=None)
    p = f(2, 0)
    for a, b in (((-0.15, -0.15), (0.15, 0.15)), ((-0.15, 0.15), (0.15, -0.15))):
        c.segment((p[0] + a[0], p[1] + a[1]), (p[0] + b[0], p[1] + b[1]), color=WRONG, width=2.0)
    c.text(f(2.12, 6), STRUT + "\u201cblack at twice the dye\u201d", pos="right", color=WRONG)
    c.text(f(2.08, 30), STRUT + "the law: a quarter is left", pos="right", color=ANALYTE)
    c.text((W - 0.3, 0.35), STRUT + "amount of dye; 1 takes half the light", pos="left", color="mutedtext")
    c.text((0.15, 6.7), STRUT + "light, percent", pos="right", color="mutedtext")
