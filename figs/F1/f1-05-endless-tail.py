"""F1, Chapter 5, fig:are-endless-tail. The area under a decay, cut into pieces of one half-life."""

import math

from _f1_05 import AREA, CURVE

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-endless-tail", size=(WIDE, 2.7), kind="graph",
        alt="A curve that falls to a half in each half-life, from 1 down to 0.016 after six half-lives. The area under it is cut at each "
            "half-life. The pieces have the parts 1/2, 1/4, 1/8, 1/16 and 1/32 of the whole area, each lighter than the one before.")
def endless_tail(c):
    f = ph.Frame(c, (0, 6.4), (0, 1.1), box=(0, 0, 11.6, 6.0))
    for i in range(6):
        xs = [i + 0.05 * j for j in range(21)]
        part = (0.5 ** i - 0.5 ** (i + 1))
        area = sum((0.5 ** p + 0.5 ** q) / 2 * (q - p) for p, q in zip(xs, xs[1:], strict=False)) * math.log(2)
        assert abs(area / part - 1) < 1e-3
        c.polygon([f(i, 0), *(f(x, 0.5 ** x) for x in xs), f(i + 1, 0)], fill=tint(AREA, 0.45 + 0.08 * i), color="white", width=1.0)
    f.axes("", "", "", "", xticks=(0, 1, 2, 3, 4, 5, 6), yticks=(0, 0.25, 0.5, 0.75, 1), over=0.3)
    c.curve([f(0.1 * i, 0.5 ** (0.1 * i)) for i in range(65)], color=CURVE, width=1.7)
    c.text(f(0.45, 0.33), "1/2", pos="center")
    c.text(f(1.45, 0.16), "1/4", pos="center")
    for i, name in ((2, "1/8"), (3, "1/16"), (4, "1/32"), (5, "1/64")):
        c.text(f(i + 0.5, 0.5 ** (i + 0.5)), name, pos="above", gap=5)
    c.text((0.1, 6.6), "height", pos="right", gap=0)
    c.text((11.6, -1.25), "time in half-lives", pos="left", gap=0)
