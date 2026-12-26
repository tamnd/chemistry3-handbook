"""M1, Chapter 9, fig:cop-the-diagonal. How to read the diagram, with the curve of the model pair."""

from _m1_09 import GREY, MODEL, ONE, THREE, TWO, curve, dot, page, square, words
from chb.figlib import FULL, figure


@figure("m1-09-the-diagonal", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="A square graph with the share in the mixture to the right and the share in the chain upwards. On the dashed diagonal both are equal. Above it the chain is richer in A, below it poorer. An arrow goes from the mixture 0.5 up to the curve and then to the chain 0.8.")
def the_diagonal(c):
    page(c, FULL, 3.2)
    f = square(c, (1.5, 1.25, 7.0, 6.75), "share of A in the mixture, $f_1$", "share of A in the chain, $F_1$")
    curve(c, f, *MODEL)
    c.arrow(f(0.5, 0), f(0.5, 0.785), color=THREE, width=1.2)
    c.arrow(f(0.5, 0.8), f(0.01, 0.8), color=THREE, width=1.2)
    dot(c, f(0.5, 0.8))
    words(c, *f(0.27, 0.87), "0.8", colour=THREE)
    words(c, *f(0.56, 0.12), "0.5", colour=THREE)
    for y, a, b, colour in ((6.0, "above the diagonal", "the chain has more A than the mixture", ONE), (4.5, "on the diagonal", "chain and mixture are the same", GREY), (3.0, "below the diagonal", "the chain has less A than the mixture", TWO)):
        words(c, 7.6, y, a, pos="right", colour=colour)
        words(c, 7.6, y - 0.45, b, pos="right")
