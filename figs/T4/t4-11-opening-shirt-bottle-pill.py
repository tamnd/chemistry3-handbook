"""T4, Chapter 11, fig:btx-opening-shirt-bottle-pill. Three things of a day, and the one ring that is in all of them."""

from _t4_11 import FULL, GREY, POLY, RING, arrow, bottle, f, figure, hexa, page, shirt, tablet, tint, unit, words

H = 3.15


@figure("t4-11-opening-shirt-bottle-pill", size=(FULL, H), kind="drawing",
        alt="A blue shirt and a clear bottle on the left, both joined to one unit of polyester with a coloured benzene ring. A round tablet on the right, joined to the formula of "
            "aspirin with the same coloured ring.")
def draw(c):
    page(c, FULL, H)
    c.rounded_rect(0.1, 0.15, 8.35, 3.35, 0.15, color=GREY, width=0.8, fill=tint(GREY, 0.95))
    c.rounded_rect(8.75, 0.15, 13.45, 3.35, 0.15, color=GREY, width=0.8, fill=tint(GREY, 0.95))
    shirt(c, 2.4, 5.8, 3.0, POLY)
    bottle(c, 6.1, 4.25, 3.3, "#2F6FB0", 0.6)
    tablet(c, 11.1, 5.6, 0.95)
    for a, b in (((2.4, 4.2), (3.3, 3.45)), ((6.1, 4.1), (5.3, 3.45)), ((11.1, 4.7), (11.1, 3.45))):
        arrow(c, [a, b], colour=GREY)
    # one unit of the polyester
    x, y = 3.3, 1.95
    hexa(c, x, y, 0.58, [(180, f("CO"), "ink"), (0, f("CO{-}O{-}CH2{-}CH2{-}O"), "ink")], colour=RING, width=1.8, fill=tint(RING, 0.85))
    c.segment((1.0, y), (1.6, y), width=1.2)
    c.segment((7.45, y), (7.95, y), width=1.2)
    words(c, 4.2, 0.65, "polyester: this unit again and again")
    # aspirin
    x, y = 10.0, 2.05
    hexa(c, x, y, 0.58, [(0, f("O{-}CO{-}CH3"), "ink"), (60, f("COOH"), "ink")], colour=RING, width=1.8, fill=tint(RING, 0.85))
    words(c, 11.1, 0.65, "aspirin")
