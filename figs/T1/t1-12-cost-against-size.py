"""T1, Chapter 12, Section 3. The rule of 0.6 on two kinds of paper, with a band from 0.4 to 0.8."""

from _t1 import page
from _t1_12 import BACK, PLANT, dot, log, plot, tint, words

from chb.figlib import FULL, figure

H = 3.1


@figure("t1-12-cost-against-size", size=(FULL, H), kind="graph",
        alt="Two graphs of cost against size, both measured in units of the first plant. On the left, with equal steps, the curve with the exponent 0.6 rises and gets flatter; it passes 1.52 at the size 2 and 3.98 at the size 10. On the right, with powers of ten from 1 to 100 on both axes, the same rule is a straight line. A pale band from the exponent 0.4 to 0.8 lies round it in both.")
def way(c):
    page(c, FULL, H)
    left = plot(c, (1.0, 1.25, 6.0, 6.5), (0, 10), (0, 7), range(0, 11, 2), range(0, 8), xlabel="size", ylabel="cost", grid=True)
    right = plot(c, (7.8, 1.25, 12.8, 6.5), (1, 100), (1, 100), (1, 10, 100), (1, 10, 100), xlabel="size, powers of ten", ylabel="cost, powers of ten",
                 fx=log, fy=log)
    for k in (2, 5, 20, 50):
        c.segment(right(k, 1), right(k, 100), color="light", width=0.6, layer=BACK)
        c.segment(right(1, k), right(100, k), color="light", width=0.6, layer=BACK)
    for k in (10, 100):
        c.segment(right(k, 1), right(k, 100), color="muted", width=0.7, layer=BACK)
        c.segment(right(1, k), right(100, k), color="muted", width=0.7, layer=BACK)
    us = [k / 20 for k in range(201)]
    vs = [10 ** (k / 20) for k in range(41)]
    for at, xs in ((left, us), (right, vs)):
        c.path([at(u, u**0.4) for u in xs] + [at(u, u**0.8) for u in reversed(xs)], closed=True, color=tint(PLANT, 0.5), width=0.6, fill=tint(PLANT, 0.78), layer=BACK)
        c.curve([at(u, u**0.6) for u in xs], color=PLANT, width=2.0)
    for s, name in ((1, "1"), (2, "1.52"), (10, "3.98")):
        dot(c, left(s, s**0.6), PLANT)
        words(c, left(s, 0)[0] + (0.12 if s < 10 else -0.42), left(0, s**0.6)[1] + (-0.36 if s < 10 else -0.34), name)
        dot(c, right(s, s**0.6), PLANT)
    for e in (0.4, 0.6, 0.8):
        words(c, 12.85, right(1, 100**e)[1], str(e), pos="right", gap=2)
