"""T1, Chapter 11, Section 4, check question. Three plants, three starts, and two rounds from each. The slopes are 0.6, -0.7 and -1.3."""

from _t1 import page, words
from _t1_02 import card
from _t1_11 import REACT, RED, ROUND, stairs

from chb.figlib import FULL, figure

H = 2.75
CASE = (("A", 0.6, 1.0), ("B", -0.7, 1.2), ("C", -1.3, 4.0))
MID = 5.0


@figure("t1-11-check-staircase", size=(FULL, H), kind="graph",
        alt="Three pictures with the line of equal numbers, a plant's line and two rounds from a start. A: the plant's line rises, less steeply than the line of equal numbers. B: the plant's line falls, less steeply than the other one rises. C: the plant's line falls more steeply than the other one rises.")
def way(c):
    page(c, FULL, H)
    for k, (name, q, x) in enumerate(CASE):
        x0 = 0.1 + 4.48 * k
        card(c, x0, 0.15, x0 + 4.3, 6.8, name)
        s, u0, v0 = 0.34, x0 + 0.55, 1.0

        def at(u, v):
            return u0 + s * u, v0 + s * 1.42 * v

        def g(u, q=q):
            return MID + q * (u - MID)

        c.path([at(0, 0), at(10.2, 0)], width=1.0, arrow="->")
        c.path([at(0, 0), at(0, 10.2)], width=1.0, arrow="->")
        c.path([at(0, 0), at(9.6, 9.6)], color="muted", width=1.5)
        a, b = (0, 9.6) if abs(q) < 1 else (MID - 4.6 / 1.3, MID + 4.6 / 1.3)
        c.path([at(a, g(a)), at(b, g(b))], color=REACT, width=1.9)
        stairs(c, at, g, x, 2, ROUND, 1.5, tip=True)
        c.circle(at(x, 0), 0.1, color=RED, fill=RED)
        words(c, at(x, 0)[0], v0 - 0.37, "start", colour=RED)
