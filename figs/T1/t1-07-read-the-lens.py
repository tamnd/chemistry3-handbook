"""T1, Chapter 7, Section 3. One point in the lens: two ends and two arms."""

from _t1 import page, words
from _t1_07 import LIQ, VAP, X, Y, lens, ring
from _t1_08 import dot

from chb.figlib import FULL, figure

H = 3.2


@figure("t1-07-read-the-lens", size=(FULL, H), kind="graph",
        alt="The lens for propane and butane at 20 degrees Celsius. A full point stands inside it at the share 0.50 and 4.2 bar. A level line goes through the point from the straight line on the left to the curve on the right. Its left end, at 0.34, is the liquid. Its right end, at 0.67, is the vapour. The left arm is a little shorter than the right arm.")
def way(c):
    page(c, FULL, H)
    at = lens(c, (1.3, 1.35, 11.6, 6.95), ylim=(2, 8.5), yticks=(2, 3, 4, 5, 6, 7, 8))
    p = 4.2
    base = at(0, 2)[1]
    for x, colour in ((X, LIQ), (0.5, "ink"), (Y, VAP)):
        c.segment(at(x, p), (at(x, p)[0], base), color=colour, width=0.8, dash="dashed")
    c.segment(at(X, p), at(0.5, p), color=LIQ, width=3.0)
    c.segment(at(0.5, p), at(Y, p), color=VAP, width=3.0)
    ring(c, at(X, p), LIQ)
    ring(c, at(Y, p), VAP)
    dot(c, at(0.5, p), "ink", 0.13)
    x, y = at(X, p)
    words(c, x - 0.25, y + 0.3, "liquid, 0.34", pos="left", colour=LIQ)
    x, y = at(Y, p)
    words(c, x + 0.25, y - 0.3, "vapour, 0.67", pos="right", colour=VAP)
    words(c, *at((X + 0.5) / 2, p - 0.32), "0.16", colour=LIQ)
    words(c, *at((Y + 0.5) / 2, p + 0.3), "0.17", colour=VAP)
    c.segment(at(0.5, p), at(0.6, 5.2), color="ink", width=0.7)
    words(c, *at(0.69, 5.45), "the whole tank")
    assert (round(0.5 - X, 2), round(Y - 0.5, 2)) == (0.16, 0.17)
