"""M1, Chapter 9, fig:cop-azeotrope. The model pair 0.2 and 0.6: f = 0.8/2.2 at the crossing, and the way of the mixture on both sides."""

from _m1_09 import GREY, ONE, THREE, curve, dot, page, square, words
from chb.figlib import FULL, figure


@figure("m1-09-azeotrope", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="A curve crosses the diagonal at one third. Arrows on the lower axis go away from this mixture on both sides. To the left the mixture becomes poorer in monomer 1, to the right richer.")
def azeotrope(c):
    page(c, FULL, 3.2)
    r1, r2 = 0.2, 0.6
    same = (1 - r2) / (2 - r1 - r2)
    f = square(c, (1.5, 1.55, 6.7, 6.75), "share in the mixture", "share in the chain", down=1.05)
    curve(c, f, r1, r2)
    c.segment(f(same, 0), f(same, same), color=THREE, width=1.1, dash="dotted")
    dot(c, f(same, same), colour=THREE)
    y = f(0, 0)[1] + 0.22
    c.arrow((f(same, 0)[0] - 0.12, y), (f(0.06, 0)[0], y), color=THREE, width=1.3)
    c.arrow((f(same, 0)[0] + 0.12, y), (f(0.92, 0)[0], y), color=THREE, width=1.3)
    words(c, 7.3, 6.0, r"$r_1 = 0.2,\quad r_2 = 0.6$", pos="right", colour=ONE)
    words(c, 7.3, 5.1, f"crossing at {same:.2f}", pos="right", colour=THREE)
    words(c, 7.3, 4.6, "the chain takes what is there", pos="right")
    words(c, 7.3, 3.5, "right of it: the chain has less", pos="right")
    words(c, 7.3, 3.05, "of monomer 1, more of it stays", pos="right")
    words(c, 7.3, 2.1, "arrows: the way of the mixture", pos="right", colour=GREY)
