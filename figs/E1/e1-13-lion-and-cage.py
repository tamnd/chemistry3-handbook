"""E1, Chapter 13, fig:cla-lion-and-cage. One lion without a cage and with a cage."""

import math

from _e1 import page
from _e1_13 import FRONT, GREY, WARN, note
from _e1_13b import curve, person

from chb.figlib import FILL, FULL, figure, tint

FUR = "#8A6D00"


def lion(c, x, y):
    """A lion that looks to the right, with its feet at the height y."""
    for d in (-1.0, -0.65, 0.55, 0.9):
        c.rounded_rect(x + d - 0.13, y, x + d + 0.13, y + 1.0, 0.08, color=FUR, width=0.9, fill=tint(FUR, 0.6), layer=FILL)
    c.rounded_rect(x - 1.2, y + 0.75, x + 1.1, y + 1.75, 0.42, color=FUR, width=1.0, fill=tint(FUR, 0.6), layer=FILL)
    c.path([(x - 1.15, y + 1.45), (x - 1.6, y + 1.65), (x - 1.75, y + 2.05)], color=FUR, width=1.8)
    c.circle((x - 1.77, y + 2.12), 0.13, color=FUR, width=0.8, fill=FUR)
    hx, hy = x + 1.2, y + 2.05
    c.path([(hx + r * math.cos(math.pi * k / 14), hy + r * math.sin(math.pi * k / 14)) for k in range(28) for r in ((0.85 if k % 2 else 0.68),)], closed=True,
           color=FUR, width=0.9, fill=tint(FRONT, 0.35))
    c.circle((hx, hy), 0.48, color=FUR, width=0.9, fill=tint(FUR, 0.75))
    for s in (-1, 1):
        c.circle((hx + 0.18 * s, hy + 0.14), 0.05, color="ink", width=0.4, fill="ink")
    c.path([(hx - 0.09, hy - 0.02), (hx + 0.09, hy - 0.02), (hx, hy - 0.12)], closed=True, color="ink", width=0.5, fill="ink")
    curve(c, hx, hy - 0.1, 0.24, 0.2, 180, 360, color="ink", width=0.8)
    for s in (-1, 1):
        c.path([(hx + 0.17 * s, hy - 0.23), (hx + 0.09 * s, hy - 0.27), (hx + 0.13 * s, hy - 0.4)], closed=True, color="ink", width=0.5, fill="white")


@figure("e1-13-lion-and-cage", size=(FULL, 2.35), kind="drawing",
        alt="Two pictures of the same lion with a visitor beside it. On the left there is no cage: it can bite, and it is likely to. On the right it is behind "
            "the bars of a closed cage: it can bite, and it is not likely to.")
def lions(c):
    page(c, FULL, 2.35)
    for k in range(2):
        x = 2.4 + 6.9 * k
        lion(c, x, 1.75)
        person(c, x + 3.35, 1.75, 1.9)
        c.segment((x - 2.0, 1.75), (x + 4.0, 1.75), color=GREY, width=1.0)
        if k:
            for j in range(13):
                c.segment((x - 2.0 + 0.36 * j, 1.75), (x - 2.0 + 0.36 * j, 5.0), color="ink", width=1.3)
            for y in (1.75, 5.0):
                c.segment((x - 2.05, y), (x + 2.37, y), color="ink", width=2.2)
        note(c, x - 2.0, 1.2, "what it can do: bite", colour=WARN)
        note(c, x - 2.0, 0.62, ("how likely: likely", "how likely: not likely")[k], colour=FRONT)
    note(c, 2.4 - 2.0, 5.55, "no cage", colour="mutedtext")
    note(c, 9.3 - 2.0, 5.55, "a closed cage", colour="mutedtext")
