"""Shared by the figures of E1: the colours of the volume, the page in centimetres, and the molecule with two ends.

A surfactant has a round head and a zigzag tail. A head with a minus is blue, a head with a plus is red, a head with no
charge is teal, and the sign stands in the head, so colour is never the only sign. The tail is grey. A metal ion is
purple and has its symbol. Water is a pale blue ground, fat is a pale brown one with dots.
"""

import math

from chb.figlib import BACK, FILL, tint

MINUS, PLUS, PLAIN = "#1D4ED8", "#BE123C", "#0F6868"           # the head of a surfactant, by its charge
TAIL, METAL = "#6B7280", "#86198F"
WATER, FAT, SOLID = "#0284C7", "#B45309", "#6B7280"
HEADS = {-1: MINUS, 1: PLUS, 0: PLAIN}


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def polar(p, angle, r):
    """The point at the distance r from p in the direction `angle`, in degrees."""
    return p[0] + r * math.cos(math.radians(angle)), p[1] + r * math.sin(math.radians(angle))


def sign(c, p, s, charge, colour="white"):
    """A plus or a minus from two bars, so that it has the size of its ball and not that of a letter."""
    if not charge:
        return
    w = max(0.8, 5.5 * s)
    c.segment((p[0] - s, p[1]), (p[0] + s, p[1]), color=colour, width=w)
    if charge > 0:
        c.segment((p[0], p[1] - s), (p[0], p[1] + s), color=colour, width=w)


def tail(c, p, angle, length=1.1, corners=11, swing=0.055, colour=TAIL, width=1.1, bend=0.0):
    """The chain as a zigzag from p in the direction `angle`. A corner is a carbon. bend turns the chain on its way, in
    degrees from its start to its end, for a chain that is not stretched. Gives the end of the chain."""
    pts, step = [p], length / corners
    q, a = p, angle - bend / 2
    for k in range(1, corners + 1):
        q = polar(q, a, step)
        pts.append(polar(q, a + 90, swing if k % 2 else -swing))
        a += bend / corners
    c.path(pts, color=colour, width=width)
    return pts[-1]


def surfactant(c, p, angle=90.0, charge=-1, length=1.1, r=0.15, corners=None, bend=0.0, swing=0.055, colour=None, width=1.1):
    """A molecule with its head at p and its tail in the direction `angle`. With no number of corners, one stands on each
    millimetre of the tail. Gives the end of the tail."""
    end = tail(c, polar(p, angle, 0.9 * r), angle, length, corners or max(3, round(10 * length)), swing, width=width, bend=bend)
    colour = colour or HEADS[charge]
    c.circle(p, r, fill=colour, color="white", width=0.5)
    sign(c, p, 0.55 * r, charge)
    return end


def ion(c, p, symbol, r=0.24, colour=METAL):
    """An ion as a ball with its symbol in math, as r"\\mathrm{Ca^{2+}}"."""
    c.circle(p, r, fill=tint(colour, 0.78), color=colour, width=0.8)
    c.label(p, symbol, pos="center", size="footnotesize", tick=True)


def water(c, x0, y0, x1, y1, skin=True):
    """Water as a pale ground, with its surface as a line at y1."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(WATER, 0.86), layer=BACK)
    if skin:
        c.segment((x0, y1), (x1, y1), color=WATER, width=0.9, layer=BACK)


def dots(inside, x0, y0, x1, y1, step=0.24):
    """The places of a pattern of dots in a box, those for which inside(x, y) holds."""
    rows = range(int((y1 - y0) / (0.866 * step)) + 1)
    at = [(x0 + step * (i + 0.5 * (j % 2)), y0 + 0.866 * step * j) for j in rows for i in range(int((x1 - x0) / step) + 1)]
    return [(x, y) for x, y in at if inside(x, y)]


def fat_drop(c, p, r, step=0.24):
    """A drop of fat: pale brown with dots."""
    c.circle(p, r, fill=tint(FAT, 0.72), color=FAT, width=0.8, layer=FILL)
    for q in dots(lambda x, y: math.hypot(x - p[0], y - p[1]) < r - 0.09, p[0] - r, p[1] - r, p[0] + r, p[1] + r, step):
        c.circle(q, 0.018, color=FAT, fill=FAT, width=0.2, layer=FILL)


def fat_film(c, x0, y0, x1, y1, step=0.24):
    """A film of fat: the same ground as a drop."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=FAT, width=0.8, fill=tint(FAT, 0.72), layer=FILL)
    for q in dots(lambda x, y: y1 - y > 0.06 and x1 - x > 0.06, x0 + 0.1, y0 + 0.08, x1, y1, step):
        c.circle(q, 0.018, color=FAT, fill=FAT, width=0.2, layer=FILL)


def solid(c, x0, y0, x1, y1, words="", colour=SOLID):
    """A plate, a hair or skin: a grey block with a word in it."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.8), layer=FILL)
    if words:
        c.text(((x0 + x1) / 2, (y0 + y1) / 2), words, pos="center")


__all__ = ["FAT", "HEADS", "METAL", "MINUS", "PLAIN", "PLUS", "SOLID", "TAIL", "WATER", "dots", "fat_drop", "fat_film", "ion", "page",
           "polar", "sign", "solid", "surfactant", "tail", "water"]
