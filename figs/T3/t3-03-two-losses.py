"""T3, Chapter 3, fig:cta-two-losses. A loss that the equation plans, and a loss that nobody planned."""

from _t3 import GONE, GREY, MASS, page, says, tint, words

from chb.figlib import figure


def half(c, x, y, r, side, colour, hatch=False):
    """Half a disc with its flat side at x: side is -1 for the left half and 1 for the right half."""
    import math
    pts = [(x + side * r * math.cos(a), y + r * math.sin(a)) for a in [math.pi * (i / 16 - 0.5) for i in range(17)]]
    c.polygon(pts, fill=tint(colour, 0.7 if hatch else 0.5), color=colour, width=0.8)


def tail(c, x, y):
    c.polygon([(x - 0.13, y - 0.13), (x + 0.13, y - 0.13), (x + 0.13, y + 0.13), (x - 0.13, y + 0.13)], fill=tint(GONE, 0.6), color=GONE, width=0.8)


@figure("t3-03-two-losses", size=(5.3, 3.1), kind="drawing",
        alt="Two rows of ten pairs of half discs. In the upper row each pair is joined to a full disc, and below each one lies a small ochre square that left: the loss by the plan. In the lower row nine pairs are joined and one pair stays apart: the loss against the plan.")
def losses(c):
    page(c, 5.3, 3.1)
    for y, title, right in ((6.3, "by the plan", "the equation gives off ten small parts"), (2.9, "against the plan", "one pair of ten never joins")):
        words(c, 0.3, y + 0.85, title, pos="right")
        words(c, 13.1, y + 0.85, right, pos="left", colour=GONE)
        for i in range(10):
            x = 0.95 + 1.28 * i
            apart = 0.16 if y < 4 and i == 6 else 0.0
            half(c, x - apart, y, 0.36, -1, GONE if apart else MASS)
            half(c, x + apart, y, 0.36, 1, GONE if apart else MASS)
            if y > 4:
                tail(c, x, y - 0.85)
    c.segment((0.3, 4.55), (13.1, 4.55), color=GREY, width=0.6)
    words(c, 0.3, 1.7, "mended by: a better flask, more time, another catalyst", pos="right", colour="mutedtext")
    words(c, 0.3, 4.95, "mended by: another reaction", pos="right", colour="mutedtext")
    says(c, 13.2, 0.4, "invented for ten pairs")
