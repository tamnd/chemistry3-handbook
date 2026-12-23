"""P4, Chapter 11, fig:hel-check-two-numbers. Two invented enzymes for a check question."""

from _p4_11 import BACK, FORWARD, WIDE, frame, page

from chb.figlib import figure

ONE, TWO = (10, 2), (20, 10)
r = lambda s, v: v[0] * s / (v[1] + s)
assert (ONE[0] / ONE[1], TWO[0] / TWO[1]) == (5, 2) and r(6, ONE) == r(6, TWO) == 7.5


@figure("p4-11-check-two-numbers", size=(WIDE, 2.75), kind="graph",
        alt="The rate against S from 0 to 40 millimoles in a litre for two enzymes. Enzyme 1 rises fast and nears 10. Enzyme 2 rises more slowly, "
            "crosses the first curve and nears 20. Dashed lines stand at 10 and at 20.")
def two(c):
    page(c, WIDE, 2.75)
    f = frame(c, (0, 40), (0, 20), (1.0, 1.05, 8.4, 6.0))
    f.axes("[\\mathrm{S}]", "r_0", "mmol/L", "", xticks=range(0, 41, 5), yticks=range(0, 21, 5), over=0.3)
    for v, colour in ((ONE, FORWARD), (TWO, BACK)):
        c.segment(f(0, v[0]), f(40, v[0]), color=colour, width=1.1, dash="dashed")
        f.curve(lambda s, v=v: r(s, v), 0, 40, color=colour, n=300)
    c.text(f(40, r(40, ONE)), "enzyme 1", pos="right", gap=5, color=FORWARD)
    c.text(f(40, r(40, TWO)), "enzyme 2", pos="right", gap=5, color=BACK)
