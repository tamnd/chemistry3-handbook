"""T1, Chapter 12, Section 7. Double size, double cost: the wrong line, crossed out, and the rule of 0.6 below it."""

from _t1 import page
from _t1_12 import GREY, PLANT, cross, dot, line, plot, words

from chb.figlib import FULL, figure

H = 3.2


@figure("t1-12-error-double-is-double", size=(FULL, H), kind="graph",
        alt="A graph of the cost of a tank against its size, from 0 to 10 times. A straight grey line, crossed out, says double size, double cost, and reaches 10 at the size 10. Below it the curve of the rule of 0.6 passes 1.52 at the size 2 and 3.98 at the size 10.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (3.0, 1.2, 10.4, 6.9), (0, 10), (0, 10), range(0, 11, 2), range(0, 11, 2), xlabel="size of the tank", ylabel="cost", grid=True)
    c.segment(at(0, 0), at(10, 10), color=GREY, width=1.6)
    p = at(6, 6)
    cross(c, p[0] - 0.4, p[1] - 0.14, p[0] + 0.4, p[1] + 0.14)
    words(c, *at(3.6, 7.6), ["double size,", "double cost"], colour="mutedtext", halo=True)
    line(c, at, lambda s: s**0.6, 0, 10, color=PLANT, width=2.2)
    for s, name in ((2, "1.52"), (10, "3.98")):
        q = at(s, s**0.6)
        dot(c, q, PLANT)
        words(c, q[0] + (0.35 if s < 10 else 0.12), q[1] + (-0.33 if s < 10 else 0), name, pos="center" if s < 10 else "right", gap=2, colour=PLANT, halo=s < 10)
    words(c, at(10, 0)[0] + 0.12, at(0, 10)[1], "10", pos="right", gap=2, colour="mutedtext")
    words(c, *at(7.4, 2.35), "the rule of 0.6", colour=PLANT, halo=True)
