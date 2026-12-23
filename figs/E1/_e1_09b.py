"""Shared by the figures of Sections 9.3 and 9.4 of E1: pipes with a bend, basins, closed bottles and frames.

No bottle in these pictures is open, and no picture shows two cleaners that meet. Sizes are in centimetres.
"""

import math

from _e1 import WATER, polar
from _e1_09 import IRON, quad

from chb.figlib import BACK, FILL, MAIN, tint

PT = 28.35                         # points in a centimetre
WET = tint(WATER, 0.75)
FATC, HAIR, SCUM = "#B45309", "#3F2A1D", "#6B7280"


def bend(x, y, r=0.75, down=1.2, out=1.6):
    """The middle line of a trap under a drain at (x, y): down, round the lower bend, up, over and to the wall."""
    low = y - down
    pts = [(x, y), (x, low)]
    pts += [polar((x + r, low), a, r) for a in range(190, 361, 10)]
    pts += [(x + 2 * r, low + 0.35)]
    pts += [polar((x + 2 * r + 0.45, low + 0.35), a, 0.45) for a in range(170, 89, -10)]
    pts += [(x + 2 * r + 0.45 + out, low + 0.8)]
    return pts, low


def pipe(c, pts, wide=0.62, wet=(), colour=IRON):
    """A pipe cut open along the middle line pts. wet is a part of the line that stands full of water."""
    c.path(pts, color=colour, width=PT * wide, layer=FILL)
    c.path(pts, color="white", width=PT * (wide - 0.12), layer=FILL)
    if wet:
        c.path(list(wet), color=WET, width=PT * (wide - 0.12), layer=FILL)


def full(pts, low, x, r=0.75, over=0.3):
    """The part of the line of a trap that holds water when nobody uses it: up to the lower edge of the way out."""
    return [(x, low + over), *[p for p in pts if p[1] <= low + 0.02 and x <= p[0] <= x + 2 * r + 0.01], (x + 2 * r, low + over)]


def basin(c, x, y, w=3.0, h=1.0, wide=0.62, fill=0.0):
    """A basin in section, with its drain at (x, y). fill is the height of the water in it."""
    a = wide / 2
    if fill:
        k = w / 2 - 0.45 * (1 - fill / h)
        c.path([(x - a, y), (x - w / 2 + 0.45, y + 0.05), (x - k, y + fill), (x + k, y + fill), (x + w / 2 - 0.45, y + 0.05), (x + a, y)], closed=True, color=None,
               fill=WET, layer=BACK)
        c.segment((x - k, y + fill), (x + k, y + fill), color=WATER, width=0.9, layer=FILL)
    for s in (-1, 1):
        c.path([(x + s * a, y - 0.05), (x + s * a, y), (x + s * (w / 2 - 0.45), y + 0.05), (x + s * w / 2, y + h), (x + s * (w / 2 + 0.25), y + h)], color=IRON, width=2.2)


def bottle(c, x, y, w=1.1, h=2.0, colour=IRON, name="", lock=False):
    """A closed bottle with its lower left corner at (x, y). A lock is a cap for small hands: a square with ribs."""
    a, b = x + 0.28 * w, x + 0.72 * w
    c.path([(x, y), (x + w, y), (x + w, y + 0.68 * h), (b, y + 0.84 * h), (a, y + 0.84 * h), (x, y + 0.68 * h)], closed=True, color=colour, width=1.1,
           fill=tint(colour, 0.82), layer=FILL)
    quad(c, a - 0.03, y + 0.84 * h, b + 0.03, y + h, color=colour, width=1.0, fill=tint(colour, 0.35), layer=FILL)
    if lock:
        for k in range(1, 5):
            u = a - 0.03 + (b - a + 0.06) * k / 5
            c.segment((u, y + 0.86 * h), (u, y + 0.98 * h), color="white", width=0.8, layer=MAIN)
    if name:
        quad(c, x + 0.06, y + 0.2 * h, x + w - 0.06, y + 0.5 * h, color=None, fill="white", layer=FILL)
        c.text((x + w / 2, y + 0.35 * h), name)


def frame(c, x, y, w, h, title="", number=None, colour="muted"):
    """A frame of a story with its lower left corner at (x, y), its number and its title above."""
    c.rounded_rect(x, y, x + w, y + h, 0.12, color=colour, width=0.9)
    if title:
        c.text((x + w / 2, y + h + 0.28), f"{number}. {title}" if number else title)


def hairs(c, p, w, n=9, h=0.5):
    """A tangle of hair round p."""
    for k in range(n):
        f = 0.7 * k
        c.path([(p[0] + w * (t / 14 - 0.5), p[1] + h * 0.5 * math.sin(f + 0.5 * t) * math.cos(0.13 * t * (k % 3) + f)) for t in range(15)], color=HAIR, width=0.7, layer=MAIN)


__all__ = ["FATC", "HAIR", "SCUM", "WET", "basin", "bend", "bottle", "frame", "full", "hairs", "pipe"]
