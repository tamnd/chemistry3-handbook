"""Shared by the figures of T6, Chapter 13: grains that die, the tank with cells, chains of two kinds and light in a layer.

A grain at work is green and a dead one is pale with a grey ring, coke is black, and sulfur is yellow with its letter. A cell is a green oval.
All numbers of the plants and of the cells are invented; they stand in the text of the chapter.
"""

import math

from _t6 import GREY, LINE, tint

from chb.figlib import FILL, MAIN, MARK

LIVE, COKE, SULFUR, CELL, FOOD = "#2B7A3D", "#1F2328", "#E0B000", "#2B7A3D", "#B7791F"
MUMAX, KS, FEED, YIELD = 0.50, 0.10, 10.0, 0.5            # 1/h, g/L, g/L, g of cells from 1 g of food


def left(t, half=100.0):
    """The activity after t days."""
    return 0.5 ** (t / half)


def turned(chances):
    """The conversion of a tube for a k tau."""
    return 1 - math.exp(-chances)


def growth(food, top=MUMAX, half=KS):
    return top * food / (half + food)


def food_at(d):
    """The food left in the steady tank at the dilution rate d."""
    return KS * d / (MUMAX - d)


def cells_at(d):
    return max(0.0, YIELD * (FEED - food_at(d))) if d < MUMAX * FEED / (KS + FEED) else 0.0


def after(d, x, s, hours, top=MUMAX, half=KS, feed=FEED, step=0.002):
    """Cells and food after some hours at the dilution rate d, from x and s, in small steps with the slope in the middle."""

    def slope(x, s):
        g = growth(max(s, 0.0), top, half) * x
        return g - d * x, d * (feed - s) - g / YIELD

    for _ in range(round(hours / step)):
        a, b = slope(x, s)
        a, b = slope(x + step / 2 * a, s + step / 2 * b)
        x, s = x + step * a, s + step * b
    return x, s


def grain(c, x, y, r, a=1.0, layer=MAIN):
    """A grain of catalyst with the activity a: full green when fresh, pale when dead."""
    c.circle((x, y), r, fill=tint(LIVE, 0.92 - 0.8 * a), color=LIVE if a > 0.3 else GREY, width=0.9, layer=layer)


def bed(c, x0, y0, x1, y1, alive, r=0.16):
    """Grains in rows from x0 to x1. alive(s) is the activity at the part s of the way."""
    n, m = int((x1 - x0) / (2.12 * r)), int((y1 - y0) / (2.12 * r))
    dx, dy = (x1 - x0) / n, (y1 - y0) / m
    for i in range(n):
        for j in range(m):
            grain(c, x0 + dx * (i + 0.5), y0 + dy * (j + 0.5), r, alive((i + 0.5) / n))


def sulfur(c, x, y, r=0.24):
    c.circle((x, y), r, fill=SULFUR, color=LINE, width=0.8, layer=MARK)
    c.text((x, y), "S", color="ink")


def cell(c, x, y, r=0.16, turn=0.4, layer=MAIN):
    """A cell on paper: an oval, of no species."""
    pts = [(x + 1.35 * r * math.cos(t) * math.cos(turn) - 0.85 * r * math.sin(t) * math.sin(turn), y + 1.35 * r * math.cos(t) * math.sin(turn) + 0.85 * r * math.sin(t) * math.cos(turn)) for t in (2 * math.pi * i / 24 for i in range(24))]
    c.path(pts, closed=True, color=CELL, width=1.0, fill=tint(CELL, 0.55), layer=layer)


def shine(u, dark=(38, 42, 52), bright=(248, 190, 20)):
    """The colour of a liquid that gets the share u of the light."""
    return "#" + "".join(f"{round(a + (b - a) * u):02X}" for a, b in zip(dark, bright, strict=True))


def lamp(c, x, y, r=0.3):
    """A lamp seen from above: a disc with rays."""
    c.circle((x, y), r, fill="#FFE27A", color=LINE, width=1.0, layer=MARK)


def star(c, x, y, r=0.17, colour=LIVE):
    """A molecule that has reacted in the light."""
    pts = [(x + (r if i % 2 == 0 else 0.42 * r) * math.cos(math.pi / 2 + math.pi * i / 5), y + (r if i % 2 == 0 else 0.42 * r) * math.sin(math.pi / 2 + math.pi * i / 5)) for i in range(10)]
    c.path(pts, closed=True, color=colour, width=0.6, fill=colour, layer=MARK)


def through(depth, conc, eps=1000.0):
    """The share of the light that is left after a depth in mm, for a concentration in mmol/L."""
    return 10 ** (-eps * conc * 1e-3 * depth / 10)


__all__ = ["COKE", "FILL", "FOOD"]
