"""Shared by the figures of F2, Chapter 4: the colours, the scales and balances, and the things that stand on them.

A drawing is in centimetres of its own page unless its program says so. The functions take the point in the middle of the floor of a thing.
"""

import math

from chb.figlib import tint

WATER = "#3B78A8"        # water and what a water reading gives
SOLID = "#8A6A2F"        # a powder, a grain, honey
PUSH = "#B3471B"         # a push that should not be there, an error, a warning
STEEL = "#5F6B78"        # metal, and the body of a balance
SKIN = "#C98F62"         # a hand


def display(c, x, y, w, h, words, colour="ink", size="normalsize"):
    """A display with its middle at (x, y)."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12 * h, fill=tint(STEEL, 0.9), width=0.6)
    c.text((x, y), words, color=colour, size=size, gap=0)


def scale(c, x, y, words, w=3.0, h=0.85, size="normalsize", colour="ink"):
    """A kitchen scale or a laboratory balance without doors. Gives the height of the top of its pan."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + 0.44 * w, y + h), (x - 0.44 * w, y + h)], fill=tint(STEEL, 0.72), width=0.9)
    display(c, x, y + 0.48 * h, 0.62 * w, 0.62 * h, words, size=size, colour=colour)
    c.segment((x, y + h), (x, y + h + 0.14), width=2.2, color=STEEL)
    c.rounded_rect(x - 0.42 * w, y + h + 0.12, x + 0.42 * w, y + h + 0.22, 0.05, fill=tint(STEEL, 0.4), width=0.7)
    return y + h + 0.22


def heap(c, x, y, w, h=None, colour=SOLID):
    """A heap of powder with its middle at x, w wide."""
    h = 0.32 * w if h is None else h
    pts = [(x - w / 2 + w * t, y + h * math.sin(math.pi * t) ** 0.8 * (1 + 0.08 * math.sin(9 * t))) for t in [i / 16 for i in range(17)]]
    c.path(pts, closed=True, fill=tint(colour, 0.5), color=colour, width=0.6)


def grains(c, places, r=0.045, colour=SOLID):
    for p in places:
        c.circle(p, r, fill=tint(colour, 0.3), color=colour, width=0.4)


def boat(c, x, y, w=1.6, h=0.3):
    """A weighing boat, seen from the side."""
    c.path([(x - w / 2, y + h), (x - 0.36 * w, y), (x + 0.36 * w, y), (x + w / 2, y + h)], width=1.0)


def jar(c, x, y, w=1.3, h=1.3, fill=0.6, colour=SOLID, lid=False, label=""):
    """A glass jar or a weighing bottle."""
    if fill:
        c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + fill * h), (x - w / 2, y + fill * h)], closed=True, color=None,
               fill=tint(colour, 0.55))
        c.segment((x - w / 2, y + fill * h), (x + w / 2, y + fill * h), color=colour, width=0.6)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], width=1.0)
    if lid:
        c.rounded_rect(x - 0.58 * w, y + h, x + 0.58 * w, y + h + 0.2, 0.05, fill=tint(STEEL, 0.55), width=0.8)
    if label:
        c.text((x, y + 0.3 * h), label, gap=0)


def _turn(pts, tip, angle, size, flip):
    a = math.radians(angle)
    out = []
    for u, v in pts:
        v = -v if flip else v
        out.append((tip[0] + size * (u * math.cos(a) - v * math.sin(a)), tip[1] + size * (u * math.sin(a) + v * math.cos(a))))
    return out


def hand(c, tip, angle=0, size=1.0, flip=False):
    """A pointing hand from the side. The finger tip is at `tip`, and the finger and the arm go away from it in the
    direction `angle`. The fingers that are bent lie on the right of this direction, or on the left with flip=True."""
    out = [(0.02, 0.0), (0.06, 0.1), (0.2, 0.13), (0.75, 0.15), (1.15, 0.22), (1.6, 0.26), (2.5, 0.26), (2.5, -0.34), (1.75, -0.38),
           (1.45, -0.62), (1.1, -0.66), (0.88, -0.58), (0.8, -0.42), (0.86, -0.24), (0.7, -0.13), (0.2, -0.12), (0.06, -0.09)]
    c.path(_turn(out, tip, angle, size, flip), closed=True, fill=tint(SKIN, 0.62), color=SKIN, width=0.9)
    for line in ([(0.86, -0.24), (1.05, -0.2), (1.25, -0.24)], [(0.8, -0.42), (1.0, -0.4), (1.15, -0.44)], [(0.12, 0.11), (0.24, 0.06), (0.05, 0.03)]):
        c.path(_turn(line, tip, angle, size, flip), color=SKIN, width=0.7)
    c.path(_turn([(2.2, 0.32), (2.2, -0.4), (3.0, -0.44), (3.0, 0.36)], tip, angle, size, flip), closed=True, fill="white", width=0.8)


def jug(c, x, y, w=1.9, h=2.4, level=0.5, colour=WATER, marks=4):
    """A measuring jug with its handle on the right and its spout on the left."""
    b, t = 0.42 * w, 0.5 * w

    def half(z):
        return b + (t - b) * z
    c.path([(x + half(0.85), y + 0.85 * h), (x + 0.86 * w, y + 0.82 * h), (x + 0.84 * w, y + 0.3 * h), (x + half(0.22), y + 0.2 * h)],
           width=1.6, color=STEEL)
    c.path([(x - b, y), (x + b, y), (x + half(level), y + level * h), (x - half(level), y + level * h)], closed=True, color=None,
           fill=tint(colour, 0.7))
    c.segment((x - half(level), y + level * h), (x + half(level), y + level * h), color=colour, width=0.9)
    c.path([(x - t - 0.16 * w, y + 1.03 * h), (x - half(0.86), y + 0.86 * h), (x - b, y), (x + b, y), (x + t, y + h)], width=1.0)
    for i in range(1, marks + 1):
        z = level * i / 2 if marks == 2 else 0.2 * i
        c.segment((x - 0.16 * w, y + z * h), (x + 0.16 * w, y + z * h), width=0.8, color="ink")


def up_arrows(c, xs, y0, y1, colour=PUSH, width=1.0):
    for x in xs:
        pts = [(x + 0.07 * math.sin(2 * math.pi * t / 8), y0 + (y1 - y0) * t / 16) for t in range(17)]
        c.path(pts, color=colour, width=width, arrow="->")
