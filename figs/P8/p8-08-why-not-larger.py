"""P8, Chapter 8: the two reasons why a round ball stops growing: the heads push, and the tails are too short."""

from _p8_08 import BACK, EDGE, FULL, GREY, REPEL, WRONG, cut, figure, math, page, panel, polar, soap, tint, words

REACH, PIECE = 1.67, 0.350                   # nm and cubic nm
assert int(4 / 3 * math.pi * REACH ** 3 / PIECE) == 55 and round(4 / 3 * math.pi * REACH ** 3 / PIECE) == 56


@figure("p8-08-why-not-larger", size=(FULL, 3.1), kind="particles",
        alt="Two panels. Left, a part of the outside of a ball with five heads close together, each with a minus, and orange arrows that "
            "push them apart. Right, a ball that is too large, cut open: the tails reach inwards for 1.67 nanometres and a grey hole "
            "stays in the middle, crossed out.")
def larger(c):
    page(c, FULL, 3.1)
    panel(c, 0.15, 0.95, 6.55, 7.0, "the heads push")
    panel(c, 6.9, 0.95, 13.3, 7.0, "the tails are too short")
    mid = (3.35, -0.6)
    for k in range(5):
        a = 90 + 14.5 * (k - 2)
        soap(c, polar(mid, a, 4.9), a + 180, -1, 2.0, 0.3, bend=(12, -16, 8, -10, 14)[k], swing=0.09, width=1.6)
    for k in range(4):
        a = 90 + 14.5 * (k - 1.5)
        p = polar(mid, a, 5.45)
        for s in (-1, 1):
            c.arrow(polar(p, a - 90 * s, 0.05), polar(p, a - 90 * s, 0.52), color=REPEL, width=1.5)
    words(c, 3.35, 5.6, "less room for each minus", colour=REPEL)
    ball = (10.1, 3.75)
    cut(c, ball, 26, length=1.2, r=0.17, core=1.0, bend=8)
    c.circle(ball, 0.98, fill=tint(GREY, 0.75), color=WRONG, width=1.6, dash="dashed", layer=BACK)
    words(c, *ball, ["a hole:", "impossible"], colour=WRONG)
    words(c, 3.35, 0.45, "this costs more with each new member")
    words(c, 10.1, 0.45, "a tail reaches 1.67 nm, not more")
    assert EDGE
