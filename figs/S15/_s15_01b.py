"""More things for the figures of S15 Chapter 1: an egg, a walnut, a screw and a cube."""

import math

from _s15 import GREY

from chb.figlib import tint

EGG, WALNUT = "#C2874A", "#7C4A21"


def egg(c, x, y, h=0.52):
    points = []
    for k in range(24):
        t = 2 * math.pi * k / 24
        points.append((x + 0.37 * h * math.sin(t) * (1 - 0.18 * math.cos(t)), y - 0.5 * h * -math.cos(t)))
    c.path(points, closed=True, width=0.6, color=EGG, fill=tint(EGG, 0.72))


def walnut(c, x, y, r=0.16):
    c.circle((x, y), r, width=0.6, color=WALNUT, fill=tint(WALNUT, 0.6))
    c.path([(x - 0.1 * r, y + r), (x + 0.25 * r, y + 0.35 * r), (x - 0.2 * r, y - 0.3 * r), (x + 0.1 * r, y - r)], color=WALNUT, width=0.6)


def bowl(c, x, y, w=2.6, h=0.75):
    """A bowl from the side, drawn over the things in it."""
    side = [(x + w / 2 * math.cos(math.radians(a)), y + h + h * math.sin(math.radians(a))) for a in range(180, 361, 10)]
    c.path(side, closed=True, width=0.9, fill=tint("#0369A1", 0.8))


def screw(c, x, y, h, colour=GREY):
    """A screw that stands on its tip, h high, with the tip at (x, y)."""
    w = 0.10 * h + 0.03
    c.path([(x, y), (x + w, y + 0.18 * h), (x + w, y + 0.82 * h), (x - w, y + 0.82 * h), (x - w, y + 0.18 * h)], closed=True, width=0.6, color=colour, fill=tint(colour, 0.7))
    for k in range(1, 6):
        v = y + h * (0.14 + 0.11 * k)
        c.segment((x - 1.25 * w, v - 0.03 * h), (x + 1.25 * w, v + 0.03 * h), color=colour, width=0.7)
    c.path([(x - 2.4 * w, y + h), (x + 2.4 * w, y + h), (x + w, y + 0.82 * h), (x - w, y + 0.82 * h)], closed=True, width=0.7, color=colour, fill=tint(colour, 0.4))


def cube(c, x, y, a, colour):
    """A cube with the lower left corner of its front at (x, y) and the edge a."""
    d = 0.32 * a
    c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, width=0.8, fill=tint(colour, 0.6))
    c.path([(x, y + a), (x + d, y + a + d), (x + a + d, y + a + d), (x + a, y + a)], closed=True, width=0.8, fill=tint(colour, 0.75))
    c.path([(x + a, y), (x + a + d, y + d), (x + a + d, y + a + d), (x + a, y + a)], closed=True, width=0.8, fill=tint(colour, 0.45))


__all__ = ["bowl", "cube", "egg", "screw", "walnut"]
