"""P2, Chapter 2, fig:sol-volumetric-steps. Weigh, dissolve, rinse, fill up to the ring."""

import math

from _p2_02 import SOLID, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

BLUE = "#5B8DB8"


def heap(c, x, y, w):
    c.path([(x - w, y), (x - 0.55 * w, y + 0.35 * w), (x, y + 0.5 * w), (x + 0.6 * w, y + 0.3 * w), (x + w, y)],
           closed=True, width=0.6, fill=tint(SOLID, 0.72))


def dropper(c, x, y):
    """A pipette with one drop under it."""
    c.path([(x - 0.12, y), (x + 0.12, y), (x + 0.3, y + 0.9), (x + 0.3, y + 2.6), (x - 0.3, y + 2.6), (x - 0.3, y + 0.9)],
           closed=True, width=0.8, fill=tint(BLUE, 0.7))
    c.circle((x, y - 0.55), 0.17, color=None, fill=BLUE)


def funnel(c, x, y):
    c.path([(x - 1.9, y + 2.3), (x - 0.42, y + 0.6), (x - 0.42, y - 1.2)], width=1.0)
    c.path([(x + 1.9, y + 2.3), (x + 0.42, y + 0.6), (x + 0.42, y - 1.2)], width=1.0)


def tilted(c, x, y):
    """A beaker that pours: its lip is at (x, y), and the last of the solution runs along the lower wall."""
    w, h = 2.9, 3.5
    ex, ey = math.cos(math.radians(28)), math.sin(math.radians(28))      # from the lip along the lower wall to the floor
    c.segment((x - 0.1 * ey, y + 0.12), (x + h * ex - 0.1 * ey, y + h * ey + 0.12), color=BLUE, width=1.6)
    c.path([(x, y), (x + h * ex, y + h * ey), (x + h * ex - w * ey, y + h * ey + w * ex), (x - w * ey, y + w * ex)],
           width=1.0)


@figure("p2-02-volumetric-steps", size=(FULL, 2.95), panels=4, kind="apparatus",
        alt="Four steps. One: a balance shows 6.16 grams of a white salt. Two: the salt dissolves in a beaker that is "
            "half full of water, with a stirring rod. Three: the solution runs from the tilted beaker through a funnel "
            "into a flask with a long neck, and rinsing water follows. Four: a dropper fills the flask to the ring.")
def volumetric_steps(a, b, d, e):
    words = (("weigh", "Epsom salt"), ("dissolve", "in some water"), ("pour and rinse", "two times"),
             ("fill up", "to the ring"))
    for c, (one, two) in zip((a, b, d, e), words, strict=True):
        c.text((0, -1.3), one)
        c.text((0, -3.0), two, color="muted")
        c.view(-5.4, 5.4, -3.6, 21.4)
    a.path([(-4.0, 0), (4.0, 0), (3.4, 2.7), (-3.4, 2.7)], closed=True, width=1.0, fill=tint("muted", 0.8))
    a.rounded_rect(-2.6, 0.5, 2.6, 2.2, 0.15, width=0.6, fill="white")
    a.text((0, 1.35), "6.16 g")
    a.segment((0, 2.7), (0, 3.2), width=1.6)
    a.path([(-2.8, 3.25), (2.8, 3.25)], width=1.6)
    heap(a, 0, 3.38, 1.6)
    ch.glass.beaker(b, (0, 0), 100, 50, BLUE)
    b.segment((-0.8, 0.5), (2.2, 8.6), width=2.0, color="muted")
    flask = ch.glass.volumetric_flask(d, (0, 0), 100, 55, BLUE)
    x, y = flask.port("mouth")
    funnel(d, x, y)
    tilted(d, 0.9, y + 3.6)
    d.path([(0.9, y + 3.6), (0.45, y + 2.6), (0.15, y + 1.2), (0.0, y - 1.0)], color=BLUE, width=1.6)
    flask = ch.glass.volumetric_flask(e, (0, 0), 100, 100, BLUE)
    x, y = flask.port("mouth")
    dropper(e, x, y + 0.9)
    x, y = flask.port("mark")
    e.arrow((x + 2.4, y), (x + 0.4, y), width=0.9)
    e.text((x + 2.5, y), "ring", pos="right", gap=0)
