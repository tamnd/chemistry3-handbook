"""P2, Chapter 6, fig:fas-tap-and-sponge. A tap that drips on a sponge: a picture of the clock, and where it fails."""

import math
import random

from _p2_06 import IODINE, STARCH, VITC

from chb.figlib import FILL, FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them


def tap(c, x, y):
    """A tap seen from the side, with its mouth at (x, y)."""
    c.path([(x - 0.5, y), (x - 0.5, y + 1.0), (x - 2.6, y + 1.0), (x - 2.6, y + 2.2), (x + 0.1, y + 2.2),
            (x + 0.5, y + 1.8), (x + 0.5, y)], closed=True, width=0.9, fill="light!45")
    c.path([(x - 1.2, y + 2.2), (x - 1.2, y + 2.8)], width=1.4)
    c.path([(x - 2.0, y + 2.85), (x - 0.4, y + 2.85)], width=2.0)


def drop(c, x, y, r=0.32):
    """A drop of iodine with its point up."""
    a = [math.radians(t) for t in range(150, 391, 12)]
    c.path([(x, y + 2.3 * r)] + [(x + r * math.cos(t), y + r * math.sin(t)) for t in a], closed=True, color=IODINE,
           fill=IODINE, width=0.4)


def sponge(c, x, y, w, h, wet):
    """A sponge with its holes; its lower part, `wet` of the height, is full."""
    c.rounded_rect(x, y, x + w, y + h, 0.35, color=None, fill=tint(VITC, 0.62), layer=FILL)
    if wet:
        c.path([(x, y + 0.2), (x + 0.2, y), (x + w - 0.2, y), (x + w, y + 0.2), (x + w, y + wet * h - 0.05),
                (x, y + wet * h - 0.05)], color=None, fill=tint(IODINE, 0.45), closed=True, layer=FILL)
    rnd = random.Random(3)
    for i in range(18):
        p = (x + w * (i % 6 + 0.25 + 0.5 * rnd.random()) / 6, y + h * (i // 6 + 0.25 + 0.5 * rnd.random()) / 3)
        c.circle(p, 0.1 + 0.08 * rnd.random(), color=VITC, width=0.6, fill="white")
    c.rounded_rect(x, y, x + w, y + h, 0.35, color=VITC, width=1.0)


@figure("p2-06-tap-and-sponge", size=(FULL, 3.0), kind="drawing",
        alt="Two drawings. Left: a tap lets drops of iodine fall on a sponge, which is vitamin C, and the table under "
            "it stays dry. Right: the sponge is full and a dark blue puddle spreads. Below, the three places where "
            "the picture differs from the glass.")
def tap_and_sponge(c):
    for x, wet, words in ((3.4, 0.45, "before: the table is dry"), (17.4, 1.0, "after: a blue puddle")):
        tap(c, x, 6.6)
        drop(c, x, 5.3)
        drop(c, x, 3.9)
        c.segment((x - 3.4, 0), (x + 5.0, 0), width=0.9)
        if wet == 1.0:
            c.path([(x - 3.1, 0.03), (x - 2.7, 0.3), (x - 1.7, 0.42), (x + 1.7, 0.42), (x + 3.2, 0.34), (x + 4.0, 0.03)],
                   closed=True, color=STARCH, fill=STARCH, width=0.4)
        sponge(c, x - 2.4, 0.08 if wet < 1 else 0.3, 4.8, 2.5, wet)
        c.text((x + 0.6, -0.9), words)
    c.text((4.5, 7.9), "tap: the slow step", pos="right")
    c.text((4.3, 5.2), "drops: iodine", pos="right", color=IODINE)
    c.text((6.2, 1.4), "sponge: vitamin C", pos="right", color=VITC)
    c.text((0, -2.3), "Where the picture fails", pos="right", gap=0, color="muted")
    for i, words in enumerate(("A tap gets water from outside. The glass makes iodine from the iodide in it.",
                               "A sponge keeps the water. Vitamin C turns iodine back into iodide.",
                               "A wet sponge can be used again. Vitamin C is used up.")):
        c.point((0.25, -3.3 - 0.95 * i), color="muted", r=1.3)
        c.text((0.7, -3.3 - 0.95 * i), words, pos="right", gap=0)
