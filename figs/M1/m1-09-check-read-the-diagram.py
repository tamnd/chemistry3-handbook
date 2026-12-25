"""M1, Chapter 9, fig:cop-check-read-the-diagram. The question of the check, the model pair 2 and 0.5."""

from _m1_09 import THREE, chain_share, curve, dot, page, square, words
from chb.figlib import FULL, figure


@figure("m1-09-check-read-the-diagram", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A curve in the square diagram above the diagonal. The mixture 0.6 is marked on the lower axis with a question mark at the curve.")
def check_read_the_diagram(c):
    page(c, FULL, 3.0)
    f = square(c, (4.0, 1.25, 8.9, 6.15), "share of A in the mixture", "share of A in the chain")
    curve(c, f, 2, 0.5)
    c.segment(f(0.6, 0), f(0.6, chain_share(0.6, 2, 0.5)), color=THREE, width=1.2, dash="dashed")
    dot(c, f(0.6, 0), colour=THREE)
    words(c, *f(0.6, 0.86), "?", colour=THREE)
