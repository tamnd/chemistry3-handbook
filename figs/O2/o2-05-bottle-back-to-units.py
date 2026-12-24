"""O2, Chapter 5, fig:acy-bottle-back. Units, chain, bottle, units: a circle for a polyester. An idea and no instruction: no temperature, no helper is named."""

import math

from _o2_05 import CENTRE, IN, OUT, bottle, lines, np, page, words

from chb.figlib import FULL, figure

H = 3.4


def unit(c, x, y, kind, r=0.24):
    """A square for the unit with the ring, a round for the one with two carbon atoms."""
    if kind == 0:
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill="#D7E3FC", color=IN, width=1.0)
    else:
        c.circle((x, y), r, n=40, fill="#FBE3CC", color=OUT, width=1.0)


@figure("o2-05-bottle-back-to-units", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A circle with three stations. At the left single units, squares and rounds. At the top a chain in which squares and rounds take turns. At the right a bottle. An arrow "
            "goes from the units to the chain with the word water leaves, one from the chain to the bottle, and one along the bottom from the bottle back to the units. There "
            "stands: a partner comes in at each C=O; water gives an acid, an alcohol gives a small ester.")
def circle(c):
    page(c, FULL, H)
    for k, (x, y) in enumerate(((1.2, 4.75), (2.0, 4.2), (2.75, 4.85), (1.35, 3.85), (2.6, 3.55), (1.95, 5.25))):
        unit(c, x, y, k % 2)
    words(c, 1.95, 2.95, "the units")
    xs = [4.35 + 0.68 * k for k in range(8)]
    c.path([(xs[0] - 0.5, 7.35), (xs[-1] + 0.5, 7.35)], width=1.6)
    for k, x in enumerate(xs):
        unit(c, x, 7.35, k % 2)
    words(c, 6.73, 6.7, "the chain")
    bottle(c, 11.6, 3.0, 3.0)
    words(c, 11.6, 2.6, "the bottle")

    def arc(x, y, rx, ry, a, b, ink):
        t = np.radians(np.linspace(a, b, 40))
        c.path([(x + rx * math.cos(u), y + ry * math.sin(u)) for u in t], color=ink, width=1.6, arrow="->")
    arc(4.2, 5.6, 2.2, 1.75, 178, 112, CENTRE)
    words(c, 1.75, 7.2, "water leaves", CENTRE)
    arc(9.4, 5.6, 2.2, 1.75, 72, 14, CENTRE)
    arc(6.75, 2.6, 4.6, 1.5, -20, -160, OUT)
    lines(c, 6.75, 2.7, ("a partner comes in at each C=O:", "water gives an acid,", "an alcohol gives a small ester"), OUT, leading=0.46)
