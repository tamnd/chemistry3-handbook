"""Shared by the figures of I1, Chapter 5: the five metals, their numbers, and the balls and molecules around them.

The heights of the ladders come from the data set alkali-metals (data/I1/alkali-metals). The other numbers stand here once,
with the source that the chapter cites. `near` stops the drawing when a printed number and the computed one do not agree.
"""

import importlib.util
import math
import os

from _i1_03 import (
    FINE,
    GOLD,
    MARK,
    PULL,
    PUSH,
    STRUT,
    WRONG,
    card,
    lines,
    near,
    page,
    tex,
)
from chb.figlib import elements as el
from chb.figlib import tint

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("alkali_metals", os.path.join(HERE, "..", "..", "data", "I1", "alkali-metals", "fetch.py"))
D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(D)

M = D.METALS                                                                              # Li, Na, K, Rb, Cs
UP, DOWN = el.role("heat in"), el.role("heat out")
BLUE, BRONZE = "#1E3A8A", "#B87333"                                                       # the thin and the strong liquid
MELT = dict(zip(M, (180.5, 97.8, 63.7, 39.3, 28.5), strict=True))                         # °C, refs/pubchemelements2026
DENSE = dict(zip(M, (0.53, 0.97, 0.86, 1.53, 1.93), strict=True))                         # g/cm³, the same
FIRST = dict(zip(M, (520.2, 495.8, 418.8, 403.0, 375.7), strict=True))                    # kJ/mol, refs/kramida2024
SECOND = dict(zip(M, (7298, 4562, 3051, 2633, 2234), strict=True))
SIZE = dict(zip(M, (68, 99, 134, 149, 177), strict=True))                                 # pm, Chapter 2
ACROSS = dict(zip(M, (1.36, 1.94, 2.66, 2.94, 3.34), strict=True))                        # Å, refs/pedersen1987
HOLE = {4: (1.2, 1.5), 5: (1.7, 2.2), 6: (2.6, 3.2)}                                      # Å, the same: oxygen atoms, hole
SHADE = {"Li": "#D9574F", "Na": "#E0A92E", "K": "#8E5AA8", "Rb": "#7B8794", "Cs": "#4F7FB5"}    # five series, always named

__all__ = [
    "ACROSS",
    "BLUE",
    "BRONZE",
    "DENSE",
    "DOWN",
    "FINE",
    "FIRST",
    "GOLD",
    "HOLE",
    "MARK",
    "MELT",
    "PULL",
    "PUSH",
    "SECOND",
    "SHADE",
    "SIZE",
    "STRUT",
    "UP",
    "WRONG",
    "D",
    "M",
    "ammonia",
    "bar",
    "blob",
    "card",
    "cloud",
    "cross",
    "flask",
    "ion",
    "lines",
    "near",
    "page",
    "ringed",
    "tex",
    "thousands",
    "tick",
    "tint",
    "water",
]


def thousands(n):
    """A whole number as the book prints it: a comma from 10,000 on."""
    return f"{n:,}".replace(",", "{,}") if n >= 10000 else str(n)


def ion(c, x, y, s, r, charge=1, size=FINE, show="symbol"):
    """An ion as a ball with its symbol and its charge."""
    el.atom(c, (x, y), s, r=r, show=show, charge=charge, size=size)


def cloud(c, x, y, r, words=True, colour=BLUE, size=FINE):
    """A solvated electron: a cloud without an edge."""
    for k, share in ((1.0, 0.14), (0.8, 0.3), (0.6, 0.5), (0.4, 0.75)):
        c.circle((x, y), k * r, fill=tint(colour, share), color="none", width=0)
    if words:
        c.label((x, y), "e^-", pos="center", size=size, color="white")


def _spun(x, y, dx, dy, a):
    t = math.radians(a)
    return x + dx * math.cos(t) - dy * math.sin(t), y + dx * math.sin(t) + dy * math.cos(t)


def water(c, x, y, a, r=0.3, size=None):
    """A water molecule at (x, y). Its oxygen atom points in the direction a (degrees), and its hydrogen atoms away."""
    for t in (127.8, -127.8):
        el.atom(c, _spun(x, y, 0.95 * r * math.cos(math.radians(t)), 0.95 * r * math.sin(math.radians(t)), a), "H", r=0.62 * r, show="none")
    el.atom(c, (x, y), "O", r=r, show="symbol" if size else "none", size=size or FINE)


def ammonia(c, x, y, a, r=0.3, inward=True):
    """An ammonia molecule at (x, y), flat on the page. inward: its hydrogen atoms point in the direction a, else the nitrogen."""
    a = a if inward else a + 180
    for t in (0, 62, -62):
        el.atom(c, _spun(x, y, 1.0 * r * math.cos(math.radians(t)), 1.0 * r * math.sin(math.radians(t)), a), "H", r=0.55 * r, show="none")
    el.atom(c, (x, y), "N", r=r, show="none")


def ringed(c, x, y, r, bridges, ball=0.3, turn=90, colour="#43474D", width=2.4, show="none"):
    """A crown from above: an oxygen atom at the distance r before each bridge, and in each bridge its number of carbon atoms."""
    pts, oxygen, n = [], [], len(bridges)
    for i, carbons in enumerate(bridges):
        for j in range(carbons + 1):
            t = math.radians(turn) + 2 * math.pi / n * (i + j / (carbons + 1))
            q = r if j == 0 else 1.3 * r
            pts.append((x + q * math.cos(t), y + q * math.sin(t)))
            if j == 0:
                oxygen.append(pts[-1])
    c.path(pts, closed=True, color=colour, width=width)
    for p in pts:
        if p not in oxygen:
            c.circle(p, 0.32 * ball, fill=colour, color=colour, width=0.4)
    for p in oxygen:
        el.atom(c, p, "O", r=ball, show=show)


def bar(c, x0, y0, x1, y1, colour, share=0.75, width=0.7):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(colour, share) if share < 1 else colour, width=width)


def tick(c, x, y, s=0.2, colour=MARK, width=2.4):
    c.path([(x - s, y), (x - 0.25 * s, y - 0.75 * s), (x + s, y + 0.8 * s)], color=colour, width=width)


def cross(c, x, y, s=0.18, colour=WRONG, width=2.4):
    c.segment((x - s, y - s), (x + s, y + s), color=colour, width=width)
    c.segment((x - s, y + s), (x + s, y - s), color=colour, width=width)


def flask(c, x, y, w, h, colour=None, full=0.6):
    """A round glass beaker with its lower left corner at (x, y), full to the share `full` with a liquid."""
    if colour:
        c.polygon([(x + 0.04, y + 0.04), (x + w - 0.04, y + 0.04), (x + w - 0.04, y + full * h), (x + 0.04, y + full * h)], fill=colour,
                  color="none", width=0)
    c.path([(x - 0.08, y + h), (x, y + h - 0.1), (x, y), (x + w, y), (x + w, y + h - 0.1), (x + w + 0.08, y + h)], width=1.3)


def blob(x, y, r, spikes=0, deep=0.0, n=240):
    """The outline of a drop: a circle, or a circle with spikes that stick out by the share `deep`."""
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        k = 1 + (deep * (max(0.0, math.cos(spikes * t)) ** 6) * (0.75 + 0.25 * math.cos(3 * t + 1)) if spikes else 0)
        out.append((x + r * k * math.cos(t), y + r * k * math.sin(t)))
    return out
