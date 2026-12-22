"""P1, Chapter 9, fig:bon-opening. A crystal of salt, a copper wire and a candle, before and after one blow."""

import math

from _p1_09 import COPPER, SALT, tint

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

CANDLE = "#EBD9A6"
DEEP = 0.42                                            # the board is seen a little from above


def cube(c, x, y, w, h=None, turn=0.35):
    """A block with square corners that stands at (x, y), with its top and one side."""
    h = w if h is None else h
    dx, dy = turn * w, DEEP * 0.6 * w
    front = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    c.polygon([(x, y + h), (x + w, y + h), (x + w + dx, y + h + dy), (x + dx, y + h + dy)], fill=tint(SALT, 0.88), width=0.7)
    c.polygon([(x + w, y), (x + w + dx, y + dy), (x + w + dx, y + h + dy), (x + w, y + h)], fill=tint(SALT, 0.45), width=0.7)
    c.polygon(front, fill=tint(SALT, 0.7), width=0.7)


def hammer(c, x, y):
    """The head of a hammer with its face down at (x, y), and a part of the handle."""
    c.polygon([(x + 0.26, y + 0.62), (x + 1.35, y + 0.86), (x + 1.35, y + 1.04), (x + 0.26, y + 0.86)], fill="#C9A878", width=0.7)
    c.rounded_rect(x - 0.3, y, x + 0.3, y + 1.15, 0.06, fill="#8A9097", width=0.8)


def rod(c, x0, x1, y, r, colour):
    """A round bar that lies from x0 to x1 with its axis at the height y."""
    c.path([(x0, y - r), (x1, y - r), *[(x1 + 0.45 * r * math.sin(a), y - r * math.cos(a)) for a in
                                        (math.pi * i / 12 for i in range(13))], (x0, y + r)], fill=colour, width=0.8, closed=True)
    c.path([(x0 + 0.45 * r * math.cos(a), y + r * math.sin(a)) for a in (math.pi * i / 18 for i in range(36))], closed=True,
           fill="#F6EFE0" if colour == CANDLE else tint(colour, 0.5), width=0.8)


@figure("p1-09-opening", size=(FULL, 2.7), kind="drawing",
        alt="Three solids on a board, before and after one blow of a hammer. A crystal of salt has become seven smaller "
            "blocks with flat sides and square corners. A round copper wire has a wide flat part in its middle and is "
            "in one piece. A stick of candle wax has a dent with the shape of the hammer.")
def opening(c):
    top, low = 2.0, 0.0
    for x, words in ((0.0, "salt crystal"), (4.1, "copper wire"), (8.2, "candle wax")):
        for y in (top, low):
            c.polygon([(x - 0.35, y - 0.12), (x + 3.0, y - 0.12), (x + 3.45, y + 0.5), (x + 0.1, y + 0.5)], fill="#EFE7DA",
                      width=0.4, color="muted")
        c.text((x + 1.5, low - 0.5), words)
    c.text((-0.7, top + 0.4), "before", pos="left")
    c.text((-0.7, low + 0.4), "after", pos="left")
    cube(c, 0.95, top + 0.08, 0.85)
    hammer(c, 1.5, top + 1.45)
    for x, y, w, h in ((1.35, 0.3, 0.42, 0.42), (0.55, 0.24, 0.36, 0.5), (2.2, 0.26, 0.3, 0.3), (0.2, 0.0, 0.3, 0.2),
                       (1.0, -0.02, 0.4, 0.3), (1.8, 0.0, 0.26, 0.4), (2.4, -0.04, 0.2, 0.2)):
        cube(c, x, low + y, w, h)
    rod(c, 4.3, 7.0, top + 0.3, 0.13, COPPER)
    hammer(c, 5.6, top + 0.75)
    rod(c, 4.3, 5.1, low + 0.3, 0.13, COPPER)
    rod(c, 6.15, 7.0, low + 0.3, 0.13, COPPER)
    c.path([(5.05, 0.2), (5.25, 0.02), (5.6, -0.04), (6.0, 0.02), (6.25, 0.2), (6.25, 0.4), (6.05, 0.56), (5.7, 0.62),
            (5.3, 0.56), (5.05, 0.4)], closed=True, fill=tint(COPPER, 0.25), width=0.8)
    rod(c, 8.4, 11.0, top + 0.38, 0.3, CANDLE)
    hammer(c, 9.75, top + 1.0)
    rod(c, 8.4, 11.0, low + 0.38, 0.3, CANDLE)
    c.path([(9.42, 0.7), (9.46, 0.45), (10.04, 0.45), (10.08, 0.7)], closed=True, fill="white", color="white", width=0.8)
    c.path([(9.42, 0.68), (9.46, 0.45), (10.04, 0.45), (10.08, 0.68)], width=0.8)
