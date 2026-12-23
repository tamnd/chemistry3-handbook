"""S1, Chapter 8, fig:bnd-cup-to-pieces. A paper cup, two halves, eight pieces."""

from _s1 import Art, page, strip
from _s1_08 import paper_cup, pieces

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-08-cup-to-pieces", size=(FULL, 1.6), kind="story",
        alt="Three pictures. One: a white paper cup with a blue band. Two: the cup is torn into two halves. Three: eight small pieces of paper, some with a part of the blue band.")
def cup_to_pieces(c):
    page(c, FULL, 1.6)
    (a0, _, a1, _), (b0, _, b1, _), (d0, _, d1, _) = strip(c, 3, FULL, 1.6, top=1.25)
    paper_cup(Art(c, ((a0 + a1) / 2 + 0.1, 0.6), 1.35))
    for s in (-1, 1):
        paper_cup(Art(c, ((b0 + b1) / 2 + 0.1 + 0.4 * s, 0.6), 1.35, turn=-8 * s), side=s)
    pieces(Art(c, ((d0 + d1) / 2 + 0.05, 1.05), 1.08))
