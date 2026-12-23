"""P3, Chapter 13, fig:sqz-k-phi. The factor that the real gases bring into the constant."""

import math

from _p3_13 import ATM, FEED, HOT, PLUM, dot, lnphis, page, ph, settle, words

from chb.figlib import FULL, figure

COLOURS = "real"
def factor(p):
    return math.exp(lnphis(settle(*FEED, HOT, p * ATM, True), FEED, p * ATM, HOT))


PS = [1] + [20 * k for k in range(1, 51)]
YS = [factor(p) for p in PS]
assert [round(factor(p), 2) for p in (100, 300, 1000)] == [0.89, 0.66, 0.22]


@figure("p3-13-k-phi", size=(FULL, 3.1), kind="graph",
        alt="The factor K phi at 450 degrees Celsius against the pressure from 0 to 1000 atmospheres. It begins at 1 and "
            "falls: 0.89 at 100, 0.66 at 300 and 0.22 at 1000 atmospheres. After 100 atmospheres the curve is dashed.")
def k_phi(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (0, 1000), (0, 1.05), box=(1.6, 1.05, 11.4, 6.9))
    f.axes("p", "K_\\phi", "atm", "", xticks=(0, 200, 400, 600, 800, 1000), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0))
    f.curve((PS[:6], YS[:6]), color=PLUM, width=2.2)
    c.path([f(p, y) for p, y in zip(PS[5:], YS[5:])], color=PLUM, width=1.5, dash="dashed")
    for p, t, pos in ((100, "0.891", "above right"), (300, "0.66", "above right"), (1000, "0.22", "above left")):
        dot(c, f(p, factor(p)), PLUM)
        words(c, f(p, factor(p)), t, pos=pos, color=PLUM, gap=5)
    words(c, f(430, 0.86), "dashed: beyond the points of 1923", pos="right", color="mutedtext", gap=0)
