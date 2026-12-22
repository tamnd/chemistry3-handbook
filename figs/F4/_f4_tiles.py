"""Ions as tiles for F4, Chapter 3: the length of a tile is the charge of the ion. A salt is done when the row of the
positive tiles is as long as the row of the negative tiles."""

import math

from chb.figlib import tint
from chb.figlib.elements import formula

PLUS, MINUS = "#1D4ED8", "#BE123C"


def smallest(a, b):
    """The smallest numbers of ions with a and with b charges whose charges cancel."""
    g = math.gcd(a, b)
    return b // g, a // g


def tile(c, x, y, symbol, charge, unit=0.8, h=0.62):
    """One tile with its left lower corner at (x, y), with a mark for each charge. Gives its right side."""
    colour, n = (PLUS, charge) if charge > 0 else (MINUS, -charge)
    c.rounded_rect(x + 0.02, y, x + n * unit - 0.02, y + h, 0.07, fill=tint(colour, 0.84), color=colour, width=0.9)
    for k in range(1, n):
        c.segment((x + k * unit, y), (x + k * unit, y + 0.08), color=colour, width=0.6)
    c.label((x + n * unit / 2, y + h / 2), formula(symbol, charge), pos="center")
    return x + n * unit


def rows(c, x, y, plus, minus, p, q, unit=0.8, h=0.62, gap=0.08):
    """p positive tiles over q negative tiles, with the left lower corner of the whole at (x, y). plus and minus are
    (symbol, charge). Gives the right ends of the two rows."""
    u = v = x
    for _ in range(p):
        u = tile(c, u, y + h + gap, *plus, unit=unit, h=h)
    for _ in range(q):
        v = tile(c, v, y, *minus, unit=unit, h=h)
    return u, v
