"""P3, Chapter 10, fig:mix-lab-bubbles. The things of the lab: two baths, three cups, one scale and the bottle."""

from _p3 import page
from _p3_10 import FIRST, SECOND, lines, tint

from chb.figlib import FULL, figure

H = 2.35


def cup(c, x, y, letter, bubbles):
    """An open cup with water, its spoon and its letter. (x, y) is the middle of its floor."""
    c.path([(x - 0.5, y), (x + 0.5, y), (x + 0.62, y + 1.35), (x - 0.62, y + 1.35)], closed=True, fill=tint(SECOND, 0.75), color=None)
    c.segment((x + 0.15, y + 0.15), (x + 0.75, y + 2.3), width=2.2, color="muted")
    c.path([(x - 0.7, y + 1.8), (x - 0.5, y), (x + 0.5, y), (x + 0.7, y + 1.8)], width=1.1)
    if bubbles:
        for u, v in ((-0.35, 0.3), (-0.1, 1.05), (-0.42, 0.95), (0.42, 0.7), (0.05, 0.2)):
            c.circle((x + u, y + v), 0.06, fill="white", color=SECOND, width=0.6)
    c.circle((x - 0.05, y + 0.62), 0.26, fill="white", color="ink", width=0.7)
    c.text((x - 0.05, y + 0.62), letter)


@figure("p3-10-lab-bubbles", size=(FULL, H), kind="apparatus",
        alt="From left to right: a warm bath at about 40 degrees Celsius with two open cups, W with bubbles and S without; a bath with ice and one open cup C with a "
            "few bubbles; a pocket scale; and a bottle of sparkling water that is back in the fridge. Each cup has its own spoon.")
def lab(c):
    page(c, FULL, H)
    for x0, x1, colour, cups, words in ((0.4, 4.6, FIRST, ((1.6, "W", True), (3.35, "S", False)), ("warm bath, 40 °C",)),
                                        (5.3, 7.9, SECOND, ((6.6, "C", True),), ("bath with ice",))):
        c.path([(x0, 1.3), (x1, 1.3), (x1, 2.75), (x0, 2.75)], closed=True, color=None, fill=tint(colour, 0.85))
        for x, letter, b in cups:
            cup(c, x, 1.45, letter, b)
        c.path([(x0, 3.0), (x0, 1.3), (x1, 1.3), (x1, 3.0)], width=1.3)
        lines(c, ((x0 + x1) / 2, 0.75), words)
    for x, y in ((5.6, 2.55), (7.6, 2.5), (5.62, 1.95), (7.62, 1.85)):
        c.path([(x - 0.17, y - 0.15), (x + 0.15, y - 0.18), (x + 0.18, y + 0.15), (x - 0.15, y + 0.17)], closed=True, fill="white", color=SECOND, width=0.7)
    c.path([(8.7, 1.3), (10.7, 1.3), (10.6, 1.75), (8.8, 1.75)], closed=True, fill="light", width=1.0)
    c.segment((8.85, 1.85), (10.55, 1.85), width=2.0)
    c.path([(9.2, 1.39), (10.2, 1.39), (10.2, 1.66), (9.2, 1.66)], closed=True, fill="white", width=0.6)
    lines(c, (9.7, 0.75), ("scale, 0.01 g",))
    x = 12.2
    c.path([(x - 0.5, 1.3), (x + 0.5, 1.3), (x + 0.5, 4.0), (x - 0.5, 4.0)], closed=True, color=None, fill=tint(SECOND, 0.75))
    c.path([(x - 0.5, 1.3), (x + 0.5, 1.3), (x + 0.5, 4.3), (x + 0.18, 4.95), (x + 0.18, 5.3), (x - 0.18, 5.3), (x - 0.18, 4.95), (x - 0.5, 4.3)], closed=True, width=1.1)
    c.path([(x - 0.24, 5.3), (x + 0.24, 5.3), (x + 0.24, 5.6), (x - 0.24, 5.6)], closed=True, fill="muted", width=0.8)
    lines(c, (x, 0.75), ("the bottle,",))
    lines(c, (x, 0.3), ("back in the fridge",))
    c.segment((0.3, 1.22), (13.1, 1.22), width=0.8, color="muted")
    lines(c, (2.5, 5.3), ("W: sparkling, S: still",))
    lines(c, (6.6, 5.3), ("C: sparkling",))
    lines(c, (2.5, 4.75), ("no lid on any cup",), colour="mutedtext")
