"""M1, Chapter 9, fig:cop-like-a-boiling-diagram. Vapour over an ideal liquid mixture (vapour pressures 4 to 1) and the model pair have one and the same curve."""

from _m1_09 import MODEL, ONE, TWO, curve, page, square, words
from chb.figlib import FULL, figure


@figure("m1-09-like-a-boiling-diagram", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two square graphs with the same curve. Left: the share in the vapour against the share in the liquid for a liquid with four times the vapour pressure of the other. Right: the share in the chain against the share in the mixture for the ratios 4 and one quarter.")
def like_a_boiling_diagram(c):
    page(c, FULL, 3.0)
    f = square(c, (1.4, 1.25, 6.2, 6.05), "share in the liquid", "share in the vapour")
    c.path([f(k / 100, 4 * k / (4 * k + 100 - k)) for k in range(101)], color=TWO, width=1.9)
    words(c, *f(0.62, 0.3), "vapour pressures", colour=TWO)
    words(c, *f(0.62, 0.2), "4 to 1", colour=TWO)
    f = square(c, (8.2, 1.25, 13.0, 6.05), "share in the mixture", "share in the chain")
    curve(c, f, *MODEL)
    words(c, *f(0.62, 0.3), "ratios", colour=ONE)
    words(c, *f(0.62, 0.2), "4 and 1/4", colour=ONE)
