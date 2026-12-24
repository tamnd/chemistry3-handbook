"""B1, Chapter 5, fig:fld-helpers. A barrel (chaperone) that gives a chain a room of its own, in three steps. Cut open, not to scale."""

from _b1 import STRUT, badge, page, tint
from _b1_05 import ball, beads, opened
from chb.figlib import FULL, figure

WALL, EDGE = tint("#6B7280", 0.6), "#4B5563"


def barrel(c, x, y, room, kind, lid):
    """Two rings, cut open. room is half the width of the upper hollow, kind the groups on its wall; lid is the height of the lid or None."""
    for s in (-1, 1):
        c.polygon([(x + s * 0.75, y), (x + s * 1.65, y), (x + s * 1.65, y + 1.5), (x + s * 0.75, y + 1.5)], fill=WALL, color=EDGE, width=0.9)
        c.polygon([(x + s * room, y + 1.6), (x + s * 1.65, y + 1.6), (x + s * 1.65, y + 3.7), (x + s * room, y + 3.7)], fill=WALL, color=EDGE, width=0.9)
        c.polygon([(x, y + 1.45), (x + s * 0.8, y + 1.45), (x + s * 0.8, y + 1.65), (x, y + 1.65)], fill=WALL, color=None)
        for k in range(3):
            if kind == "oily":
                badge(c, "oily", x + s * (room + 0.02), y + 3.52 - 0.36 * k, 0.15)
            else:
                badge(c, "polar", x + s * (room + 0.02), y + 2.1 + 0.62 * k, 0.15)
    if lid is not None:
        c.path([(x - 1.6, y + 3.8 + lid), (x - 1.45, y + 4.35 + lid), (x - 0.6, y + 4.7 + lid), (x + 0.6, y + 4.7 + lid), (x + 1.45, y + 4.35 + lid), (x + 1.6, y + 3.8 + lid), (x + 0.95, y + 3.8 + lid),
                (x + 0.5, y + 4.2 + lid), (x - 0.5, y + 4.2 + lid), (x - 0.95, y + 3.8 + lid)], closed=True, fill=tint("#7C3AED", 0.7), color="#7C3AED", width=0.9)


@figure("b1-05-helpers-of-folding", size=(FULL, 3.2), kind="story",
        alt="A barrel of two rings, cut open, three times. First: an open chain lies on the upper rim, and the oily beads of the chain touch ochre oily groups on the rim. Second: a lid closes the barrel, the wall inside has green polar "
            "groups, and the chain is a ball that floats free in the hollow. Third: the lid is lifted, and the folded ball is above the barrel.")
def draw(c):
    page(c, FULL, 3.2)
    xs, y = (2.0, 6.7, 11.3), 1.1
    barrel(c, xs[0], y, 0.72, "oily", None)
    beads(c, opened(xs[0], y + 4.2, 0.36, tails=((150, 200, 160, 120, 90), (150, 200, 160, 120, 90))), r=0.13, width=1.4)
    barrel(c, xs[1], y, 1.05, "polar", 0.0)
    ball(c, xs[1], y + 2.75, 0.32, turn=20, r=0.12)
    barrel(c, xs[2], y, 0.72, "oily", None)
    c.path([(xs[2] + 1.55, y + 3.95), (xs[2] + 2.0, y + 4.3), (xs[2] + 1.85, y + 5.2), (xs[2] + 1.2, y + 5.85), (xs[2] + 1.05, y + 5.3), (xs[2] + 1.4, y + 4.7)], closed=True, fill=tint("#7C3AED", 0.7), color="#7C3AED", width=0.9)
    ball(c, xs[2] - 0.35, y + 4.95, 0.32, turn=50, r=0.12)
    for a, b in ((0, 1), (1, 2)):
        c.arrow((xs[a] + 1.9, y + 2.4), (xs[b] - 1.9, y + 2.4), color="ink", width=1.1)
    c.text(((xs[0] + xs[1]) / 2, y + 2.4), STRUT + "ATP", pos="above", gap=3)
    c.text((xs[1], 6.6), STRUT + "lid", color="#7C3AED")
    for x, words in zip(xs, ("held at the oily rim", "in a room of its own", "free again")):
        c.text((x, 0.55), STRUT + words)
