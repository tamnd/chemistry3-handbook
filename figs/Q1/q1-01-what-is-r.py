"""Q1, Chapter 1, fig:col-what-is-r. A circle, a ball and a cloud with a small dense part, and what r is for each."""

import random

from _q1 import GREY, KINETIC, PLUS, STRUT, page, tint
from _q1_01 import cloud, nucleus

from chb.figlib import FULL, figure


@figure("q1-01-what-is-r", size=(FULL, 2.5), kind="drawing", aspect="auto",
        alt="Three pictures. A circle with a line r from the nucleus to it. An evenly filled ball with a line r to its edge. A wide "
            "cloud with a small dense part of red dots at the nucleus and a question mark in place of r.")
def what_is_r(c):
    page(c, FULL, 2.5)
    xs, y, s = (2.2, 6.7, 11.2), 3.75, 1.55
    c.circle((xs[0], y), s, color=PLUS, width=1.4)
    c.circle((xs[1], y), s, color=PLUS, width=0.9, fill=tint(PLUS, 0.8))
    cloud(c, (xs[2], y), 0.62, n=420, seed=5, out=3.2, color=PLUS)
    luck = random.Random(2)
    for _ in range(45):
        c.point((xs[2] + luck.gauss(0, 0.06), y + luck.gauss(0, 0.06)), color=KINETIC, r=0.5)
    for x in xs[:2]:
        nucleus(c, (x, y), 0.08, sign=False)
        c.segment((x, y), (x + s * 0.8, y + s * 0.6), color="ink", width=1.0, arrow="->")
        c.text((x + s * 0.33, y + s * 0.42), "$r$", pos="center")
    c.segment((xs[2] + 0.75, y - 1.45), (xs[2] + 0.14, y - 0.2), color=KINETIC, width=0.9, arrow="->")
    c.text((xs[2] + 0.75, y - 1.5), "one percent, here", pos="below", gap=2, size="footnotesize", color=KINETIC)
    for x, a, b in ((xs[0], "a circle", "one $r$"), (xs[1], "a ball", "$r$ of the edge"), (xs[2], "a cloud", "which $r$?")):
        c.text((x, 1.05), STRUT + a, pos="center")
        c.text((x, 0.45), STRUT + b, pos="center", color=GREY)
