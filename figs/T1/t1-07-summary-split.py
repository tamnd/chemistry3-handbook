"""T1, Chapter 7, summary. The tank, the lens and three questions on one card."""

from _t1 import MASS, arrow, page, words
from _t1_07 import GREY, LIQ, VAP, X, Y, lens, ring, tank
from _t1_08 import dot, panel

from chb.figlib import FULL, figure

H = 3.3


@figure("t1-07-summary-split", size=(FULL, H), kind="drawing",
        alt="A card with three parts. Left: a tank with a feed z that comes in, a vapour y that leaves at the top and a liquid x that leaves at the bottom. Right: the lens with a point at z and a level line whose ends are x and y. Below: three questions in order. 1: Is there a split, does the point lie in the lens? 2: What is in each layer? The two ends of the line. 3: How much of each? The two arms.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.15, 0.15, 13.3, 8.2)
    tank(c, 2.3, 3.75, 3.9, 7.0, 0.42, r=0.35)
    arrow(c, [(0.6, 5.4), (2.25, 5.4)], colour=MASS, width=1.5)
    arrow(c, [(3.1, 7.0), (3.1, 7.55), (5.0, 7.55)], colour=VAP, width=1.5)
    arrow(c, [(3.1, 3.75), (3.1, 3.2), (5.0, 3.2)], colour=LIQ, width=1.5)
    words(c, 1.3, 5.8, r"feed, $z$")
    words(c, 5.1, 7.55, r"vapour, $y$", pos="right", colour=VAP)
    words(c, 5.1, 3.2, r"liquid, $x$", pos="right", colour=LIQ)
    at = lens(c, (7.9, 3.95, 12.5, 7.4), ylim=(1.6, 8.6), xticks=(), yticks=(), xlabel="Share of the light one", ylabel="Pressure")
    p = 4.2
    c.segment(at(X, p), at(0.5, p), color=LIQ, width=2.4)
    c.segment(at(0.5, p), at(Y, p), color=VAP, width=2.4)
    ring(c, at(X, p), LIQ)
    ring(c, at(Y, p), VAP)
    dot(c, at(0.5, p), "ink", 0.11)
    words(c, at(X, p)[0] - 0.25, at(X, p)[1] + 0.2, r"$x$", colour=LIQ)
    words(c, at(0.5, p)[0], at(0, p)[1] + 0.35, r"$z$")
    words(c, at(Y, p)[0] + 0.3, at(Y, p)[1] - 0.15, r"$y$", colour=VAP)
    for k, (q, a) in enumerate((("Is there a split at all?", "the point lies in the lens"), ("What is in each layer?", "the two ends of the line"), ("How much of each layer?", "the two arms"))):
        y = 2.15 - 0.65 * k
        words(c, 0.7, y, f"{k + 1}", pos="right", colour=GREY)
        words(c, 1.3, y, q, pos="right")
        words(c, 7.0, y, a, pos="right", colour=MASS)
