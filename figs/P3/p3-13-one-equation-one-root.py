"""P3, Chapter 13, fig:sqz-one-equation-one-root. The curve of the mixture and one level line for each pressure."""

import math

from _p3_13 import AMMO, ATM, GOLD, HOT, K, dot, page, ph, share, words

from chb.figlib import FULL, figure

COLOURS = "real"
def left(y):
    return y / (1 - y) ** 2


def q(p):
    return math.sqrt(27) / 16 * p * ATM * math.sqrt(K(HOT))


CROSS = {p: share(HOT, p * ATM) for p in (10, 50, 100, 300)}
assert all(abs(left(y) / q(p) - 1) < 1e-6 for p, y in CROSS.items()) and round(q(100), 3) == 0.230


@figure("p3-13-one-equation-one-root", size=(FULL, 3.3), kind="graph",
        alt="The curve y over one minus y squared against the mole fraction of ammonia y from 0 to 0.5. It starts at zero and "
            "climbs without end. Level lines for 10, 50, 100 and 300 atmospheres at 450 degrees Celsius cross it at 0.022, "
            "0.094, 0.162 and 0.320.")
def one_equation_one_root(c):
    page(c, FULL, 3.3)
    f = ph.Frame(c, (0, 0.45), (0, 1.0), box=(1.6, 1.05, 10.3, 7.4))
    f.axes("y", "q", "", "", xticks=(0, 0.1, 0.2, 0.3, 0.4), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0))
    ys = [0.0038 * k for k in range(101)]
    f.curve((ys, [left(y) for y in ys]), color=AMMO, width=2.1)
    c.text(f(0.372, 0.93), "$\\dfrac{y}{(1-y)^2}$", pos="left", color=AMMO, gap=4)
    for p, y in CROSS.items():
        c.segment(f(0, q(p)), f(0.45, q(p)), color=GOLD, width=1.0)
        c.segment(f(y, 0), f(y, q(p)), color="muted", width=0.7, dash="dashed")
        dot(c, f(y, q(p)), AMMO)
        words(c, f(0.45, q(p)), f"{p} atm", pos="right" if p > 10 else "above left", color=GOLD, gap=4 if p > 10 else 2)
    words(c, f(CROSS[100], 0.02), "0.162", pos="above right", color=AMMO, gap=2)
    words(c, f(CROSS[300], 0.02), "0.320", pos="above right", color=AMMO, gap=2)
