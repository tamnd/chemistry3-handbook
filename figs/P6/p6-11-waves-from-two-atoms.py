"""P6, Chapter 11, fig:rdf-two-waves. The ways from two atoms to a far point differ."""

from _p6_11 import ENERGY, FULL, GREY, WAY, arrow, ball, cos, page, sin, words

from chb.figlib import figure


@figure("p6-11-waves-from-two-atoms", size=(FULL, 2.8), kind="drawing",
        alt="From the left even lines, the wave, come to two atoms. From each atom a line goes up to the right in the same "
            "direction. Two dashed lines at right angles mark the difference of the ways: a piece before the lower atom and a "
            "piece after it, both drawn thick.")
def fig(c):
    page(c, FULL, 2.8)
    d, a, b = 2.6, 0.6, -1.25
    p = (5.0, 4.3)
    q = (p[0] + d * cos(b), p[1] + d * sin(b))
    for i in range(7):
        c.segment((0.7 + 0.42 * i, 1.0), (0.7 + 0.42 * i, 5.4), color=WAY, width=1.3 if i % 2 == 0 else 0.5)
    words(c, 2.0, 5.85, "the wave comes in", color=WAY)
    for s, n in ((p, 2.6), (q, 5.2)):
        c.segment((3.6, s[1]), s, color=GREY, width=0.9)
        arrow(c, s, (s[0] + n * cos(a), s[1] + n * sin(a)), color=GREY, width=0.9)
    t = -d * cos(a - b)
    assert t > 0.5
    foot = (q[0] + t * cos(a), q[1] + t * sin(a))
    for e in ((p[0], q[1]), foot):
        c.segment(p, e, color=GREY, width=0.9, dash="dashed")
        c.segment(q, e, color=ENERGY, width=2.8)
    c.segment(p, q, width=1.2)
    for s in (p, q):
        ball(c, *s, 0.24)
    words(c, p[0] - 0.1, q[1] - 0.6, "more way before", color=ENERGY)
    words(c, foot[0] + 0.35, foot[1] - 0.25, "and after", pos="right", color=ENERGY)
    words(c, (p[0] + q[0]) / 2 + 0.22, (p[1] + q[1]) / 2 - 0.05, "$r$")
    words(c, 10.1, 5.4, "to one far place", pos="right")
    words(c, 10.1, 4.9, "on the screen", pos="right")
    c.segment(p, q, color=GREY, width=0.8, dash="dotted")
