"""E1, Chapter 9, fig:scl-marble. Three things that an acid must not touch."""

import math

from _e1 import page
from _e1_09 import IRON, STONE, cross, quad

from chb.figlib import BACK, FULL, figure, tint


@figure("e1-09-marble-is-stone-too", size=(FULL, 2.1), kind="drawing",
        alt="Three things, each with a red cross. A marble top with a dull spot where a slice of lemon lay. A pearl in its shell. "
            "An enamel sink in section: a thin glass layer on iron.")
def marble(c):
    page(c, FULL, 2.1)
    names = (("marble, limestone", "calcium carbonate"), ("pearl and shell", "calcium carbonate"), ("enamel on iron", "a thin coat of glass"))
    for k, (name, what) in enumerate(names):
        x = 0.1 + 4.55 * k
        c.rounded_rect(x, 0.05, x + 4.2, 5.2, 0.12, color="muted", width=0.8)
        c.text((x + 2.1, 0.95), name)
        c.text((x + 2.1, 0.45), what, color="mutedtext")
        cross(c, (x + 3.7, 4.7))
    c.path([(0.5, 2.1), (3.4, 2.1), (4.0, 3.3), (1.1, 3.3)], closed=True, color=STONE, width=1.0, fill=tint(STONE, 0.75))
    quad(c, 0.5, 1.75, 3.4, 2.1, color=STONE, width=1.0, fill=tint(STONE, 0.6))
    for a, b in (((1.0, 2.35), (2.0, 3.2)), ((2.7, 2.2), (3.5, 3.1))):
        c.path([a, ((a[0] + b[0]) / 2 + 0.15, (a[1] + b[1]) / 2 - 0.1), b], color=STONE, width=0.7)
    pts = [(2.25 + 0.5 * math.cos(t / 10), 2.7 + 0.24 * math.sin(t / 10)) for t in range(63)]
    c.path(pts, closed=True, color="white", width=1.0, fill="white")
    c.segment((2.25, 2.95), (1.6, 4.1), color="muted", width=0.7)
    c.text((1.5, 4.3), "a dull spot")
    x = 6.75
    for r, y in ((1.35, 2.35), (1.05, 2.3), (0.75, 2.25)):
        c.path([(x + r * math.cos(math.radians(a)), y + 0.75 * r * math.sin(math.radians(a))) for a in range(180, 361, 6)], color=STONE, width=1.0)
    c.path([(x - 1.35, 2.35), (x - 0.7, 2.6), (x, 2.45), (x + 0.7, 2.6), (x + 1.35, 2.35)], color=STONE, width=1.2)
    c.path([(x - 1.35, 2.35), *((x + 1.35 * math.cos(math.radians(a)), 2.5 + 1.75 * math.sin(math.radians(a))) for a in range(174, 5, -8)), (x + 1.35, 2.35)], color=STONE, width=1.2, fill=tint(STONE, 0.85), layer=BACK)
    c.circle((x, 2.87), 0.4, color=STONE, width=1.0, fill="white")
    c.circle((x - 0.13, 3.01), 0.07, color=None, fill=tint(STONE, 0.7))
    x = 9.6
    c.path([(x, 3.7), (x + 0.5, 3.7), (x + 0.7, 1.75), (x + 2.7, 1.75), (x + 2.9, 3.7), (x + 3.4, 3.7), (x + 3.4, 3.5), (x + 3.08, 3.5), (x + 2.86, 1.45),
            (x + 0.54, 1.45), (x + 0.32, 3.5), (x, 3.5)], closed=True, color=IRON, width=0.8, fill=tint(IRON, 0.55))
    c.path([(x, 3.72), (x + 0.5, 3.72), (x + 0.7, 1.78), (x + 2.7, 1.78), (x + 2.9, 3.72), (x + 3.4, 3.72)], color="#1D4ED8", width=2.0)
    c.text((x + 1.7, 3.0), "enamel", color="#1D4ED8")
    c.text((x + 1.7, 2.45), "iron below")
