"""F1, Chapter 9, fig:eig-prob-unequal. The first pendulum on the loose string with a partner of 50 cm and with one of 48 cm."""

import numpy as np

from _f1_09 import FIRST
from _f1_09e import KAPPA, rest

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def first(cm, t):
    """The place of the first pendulum (50 cm), pulled out by 6 cm, for a partner of `cm`."""
    a, b = 9.81 / 0.50 + KAPPA, 981 / cm + KAPPA
    w, v = np.linalg.eigh([[a, -KAPPA], [-KAPPA, b]])
    return 6 * (v[0] ** 2 @ np.cos(np.sqrt(w)[:, None] * t))


@figure("f1-09-prob-unequal", size=(FULL, 2.6), kind="graph",
        alt="Two curves against the time from 0 to 80 seconds. In the upper one the swing dies down to nothing at 33 seconds and is full again "
            "at 65. In the lower one it only shrinks to about 4 of its 6 centimetres, at 24 seconds, and is full again at 47.")
def prob_unequal(c):
    t = np.linspace(0, 80, 3201)
    for cm, base, words in ((50, 3.0, "(a)"), (48, 0.0, "(b)")):
        f = ph.Frame(c, (0, 82), (-6.5, 6.5), box=(0, base, 11.8, base + 2.4))
        f.axes("", "", xticks=tuple(range(0, 81, 10)), yticks=(-6, 0, 6), over=0.15, xticklabels=("",) * 9 if base else None)
        c.path([f(a, b) for a, b in zip(t, first(cm, t), strict=True)], color=FIRST, width=0.8)
        c.text((11.95, base + 1.2), words, pos="right", gap=0)
    c.text((5.9, -0.8), "time (s)", pos="center", gap=0)
    c.text((0, 5.85), "place (cm)", pos="right", gap=0)
    c.view(-0.8, 12.9, -1.05, 6.15)


tt = np.linspace(0, 80, 16001)
for cm in (50, 48):                                    # the smallest swing of the curve is the one of the formula
    y = np.abs(first(cm, tt))
    tops = [y[i] for i in range(1, len(y) - 1) if y[i - 1] < y[i] >= y[i + 1]]
    assert abs(min(tops) / 6 - rest(cm)) < 0.03, (cm, min(tops) / 6, rest(cm))
