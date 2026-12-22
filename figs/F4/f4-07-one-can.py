"""F4, Chapter 7, fig:arr-one-can. Two flat drawings of one can: a circle and a rectangle, joined by the sign of two drawings."""

import math

from _f4_arrows import arrow
from _f4_tags import page, tint

from chb.figlib import FULL, figure

H = 1.75
R, TALL = 0.95, 2.6


@figure("f4-07-one-can", size=(FULL, H), aspect="auto", kind="drawing",
        alt="On the left a circle and a rectangle with a two-headed arrow between them. On the right a can, which looks like a "
            "circle from above and like a rectangle from the side.")
def one_can(c):
    page(c, FULL, H)
    y = 2.55
    fill = tint("#B45309", 0.8)
    c.circle((1.4, y), R, fill=fill, width=1.0)
    arrow(c, "resonance", (2.85, y), 1.3, "accent", 1.2)
    c.polygon([(4.7, y - TALL / 2), (4.7 + 2 * R, y - TALL / 2), (4.7 + 2 * R, y + TALL / 2), (4.7, y + TALL / 2)], fill=fill, width=1.0)
    c.segment((7.75, 0.8), (7.75, 4.2), color="light", width=0.8)
    x, b, lo, hi = 10.1, 0.3, y - TALL / 2 + 0.15, y + TALL / 2 - 0.15
    low = [(x + R * math.cos(t), lo + b * math.sin(t)) for t in (math.pi + math.pi * i / 30 for i in range(31))]
    c.path([(x - R, hi), *low, (x + R, hi)], closed=True, fill=fill, width=1.0)
    c.path([(x + R * math.cos(2 * math.pi * i / 60), hi + b * math.sin(2 * math.pi * i / 60)) for i in range(60)],
           closed=True, fill=tint("#B45309", 0.9), width=1.0)
    c.text((3.5, 0.35), "two drawings", color="muted")
    c.text((x, 0.35), "one can", color="muted")
