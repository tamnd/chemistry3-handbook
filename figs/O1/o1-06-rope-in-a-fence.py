"""O1, Chapter 6, fig:mir-rope. A rope through a fence: the upright wave passes, the level wave stops."""

import math

import numpy as np
from _o1_06 import LIGHT, grey, page, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
WOOD = "#B08A5B"
BACK = np.array([0.27, 0.36])                           # one step away from the reader, on the page


def fence(c, x, y, near):
    """Two boards of a fence that stands across the rope, with a slot between them. near is the board on the reader's side."""
    lo, hi = (-1.75, -0.16) if near else (0.16, 1.75)
    base = [np.array([x, y - 1.35]) + BACK * lo, np.array([x, y - 1.35]) + BACK * hi]
    top = [p + (0, 2.7) for p in base[::-1]]
    c.path([tuple(p) for p in base + top], closed=True, fill=tint(WOOD, 0.35), color="ink", width=1.0)
    for t in (0.33, 0.67):
        p = base[0] + t * (base[1] - base[0])
        c.segment(tuple(p), tuple(p + (0, 2.7)), color=WOOD, width=0.8)


def rope(c, x0, x1, y, size, level, fixed):
    """A piece of the rope. An upright wave moves up and down on the page, a level one toward the reader and back.
    The place `fixed` stays where it is."""
    s = np.linspace(x0, x1, 200)
    wave = size * np.sin(2 * math.pi * (s - fixed) / 1.6)
    pts = [(u + w * BACK[0], y + w * BACK[1]) if level else (u, y + 0.62 * w) for u, w in zip(s, wave)]
    c.path(pts, color="ink", width=2.8)
    c.path(pts, color="#D9A15F", width=1.6)


@figure("o1-06-rope-in-a-fence", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Twice a rope that runs through the slot between two upright boards. On the left the rope swings up and down before and behind the "
            "fence. On the right it swings from side to side before the fence, and behind the fence it is straight.")
def ropes(c):
    page(c, FULL, 1.95)
    y = 2.75
    for x, level, text in ((3.35, False, "up and down: it passes"), (10.1, True, "from side to side: it stops")):
        fence(c, x, y, False)
        rope(c, x, x + 2.95, y, 0.0 if level else 0.95, False, x)
        rope(c, x - 2.95, x, y, 0.9 if level else 0.95, level, x)
        fence(c, x, y, True)
        words(c, x, 0.35, text)
        a = (x - 2.3, y + 1.45)
        d = BACK * 0.95 if level else np.array([0, 0.5])
        c.path([tuple(a - d), tuple(a + d)], color=LIGHT, width=1.6, arrow="->")
        c.path([tuple(a + d), tuple(a - d)], color=LIGHT, width=1.6, arrow="->")
    c.segment((6.72, 0.2), (6.72, 4.7), color="light", width=0.8)
    grey(c, 5.4, 4.3, "the wave runs", pos="center")
    c.path([(4.6, 3.95), (6.1, 3.95)], color="muted", width=1.0, arrow="->")
