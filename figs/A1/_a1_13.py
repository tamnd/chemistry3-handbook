"""Shared by the figures of A1, Chapter 13: the four sources of the opening with their colours, bars and squares of them, the bones of
a budget, and a page with lines.

The length of a bar and the side of a square is a standard uncertainty. Each source has its name beside it, so the figures read in grey.
"""

import math

from _a1 import (
    ANALYTE,
    GREY,
    INDICATOR,
    PRODUCT,
    RIGHT,
    STRUT,
    TITRANT,
    WRONG,
    page,
    strip,
    tint,
)
from chb.figlib import physics as ph

W = 13.46                                  # the width of a page across the text, in centimetres
SMALL = "footnotesize"
IODINE, END, GLASS, REPEATS = TITRANT, ANALYTE, GREY, PRODUCT
SOURCES = (("iodine", 0.30, IODINE), ("end point", 0.60, END), ("glass", 0.10, GLASS), ("repeats", 0.40, REPEATS))


def total(*u):
    """The root of the sum of the squares."""
    return math.sqrt(sum(a * a for a in u))


TOTAL = total(*(u for _, u, _ in SOURCES))
assert f"{TOTAL:.2f}" == "0.79"


def bar(c, x, y, length, colour, h=0.36, words="", name="", dash=False):
    """A bar from x to the right with its middle at y, its name on the left and its number on the right."""
    c.polygon([(x, y - h / 2), (x + length, y - h / 2), (x + length, y + h / 2), (x, y + h / 2)], fill="white" if dash else tint(colour, 0.45), color=colour,
              width=0.9, dash="dashed" if dash else "solid")
    if name:
        c.text((x - 0.12, y), STRUT + name, pos="left")
    if words:
        c.text((x + length + 0.1, y), STRUT + words, pos="right")


def square(c, x, y, side, colour, inside="", below="", k=0.62):
    """A square with its lower left corner at (x, y)."""
    c.polygon([(x, y), (x + side, y), (x + side, y + side), (x, y + side)], fill=tint(colour, k), color=colour, width=1.1)
    if inside:
        c.text((x + side / 2, y + side / 2), STRUT + inside)
    for k, t in enumerate([below] if isinstance(below, str) else below):
        if t:
            c.text((x + side / 2, y - 0.32 - 0.42 * k), STRUT + t)


def spine(c, x0, x1, y, head, wide=2.6, high=1.1):
    """The spine of the bones with the result in a box at its right end."""
    c.arrow((x0, y), (x1, y), width=2.0)
    c.rounded_rect(x1 + 0.03, y - high / 2, x1 + wide, y + high / 2, 0.12, fill=tint(PRODUCT, 0.85), color=PRODUCT, width=1.3)
    for k, t in enumerate(head):
        c.text((x1 + wide / 2, y + 0.42 * ((len(head) - 1) / 2 - k)), STRUT + t)


def bone(c, x, y, name, colour, small=(), up=True, high=2.3, lean=0.75, arm=2.1, wide=None, dash=False):
    """A large bone whose foot stands on the spine at (x, y), with its name at the outer end and its small bones on the left."""
    s = 1 if up else -1
    top = (x - lean, y + s * high)
    c.arrow(top, (x, y + s * 0.03), color=colour, width=1.6, dash="dashed" if dash else "solid")
    wide = wide or 0.19 * len(name) + 0.45
    a, b = top[1], top[1] + s * 0.56
    c.rounded_rect(top[0] - wide / 2, min(a, b), top[0] + wide / 2, max(a, b), 0.09, fill=tint(colour, 0.85), color=colour, width=1.0, dash="dashed" if dash else "solid")
    c.text((top[0], (a + b) / 2), STRUT + name)
    for k, t in enumerate(small):
        z = high * (1 - (k + 0.75) / (len(small) + 0.35))
        p = (x - lean * z / high, y + s * z)
        c.arrow((p[0] - arm, p[1]), (p[0] - 0.03, p[1]), color=colour, width=0.7)
        c.text((p[0] - arm - 0.05, p[1] + 0.2), STRUT + t, pos="right", size=SMALL, gap=0)


def sheet(c, x0, y0, x1, y1, fill="#FFFEF7"):
    """A page of paper."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color="muted", width=0.9)


def graph(c, xr, yr, box, xname, yname, xticks, yticks, xlabels=None, ylabels=None, grid=True):
    """A graph in the box (left, bottom, right, top), with the name of x below its axis and the name of y above the other one."""
    f = ph.Frame(c, xr, yr, box=box)
    f.axes("", "", "", "", xticks=xticks, yticks=yticks, xticklabels=xlabels, yticklabels=ylabels, grid=grid)
    if xname:
        c.text(((box[0] + box[2]) / 2, box[1] - 0.85), STRUT + xname)
    if yname:
        c.text((box[0] - 0.75, box[3] + 0.45), STRUT + yname, pos="right")
    return f


def dot(c, p, colour="ink", r=0.09, hollow=False):
    c.circle(p, r, n=24, fill="white" if hollow else colour, color=colour, width=1.0)


def whisker(c, a, b, colour="ink", width=1.8, cap=0.13, middle=True):
    """A bar of doubt from a to b, flat or upright, with a dot in the middle."""
    c.segment(a, b, color=colour, width=width)
    flat = abs(a[1] - b[1]) < 1e-9
    for p in (a, b):
        c.segment((p[0], p[1] - cap) if flat else (p[0] - cap, p[1]), (p[0], p[1] + cap) if flat else (p[0] + cap, p[1]), color=colour, width=width)
    if middle:
        dot(c, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), colour)


__all__ = ["ANALYTE", "END", "GLASS", "GREY", "INDICATOR", "IODINE", "PRODUCT", "REPEATS", "RIGHT", "SMALL", "SOURCES", "STRUT", "TITRANT", "TOTAL", "W",
           "WRONG", "bar", "bone", "dot", "graph", "page", "sheet", "spine", "square", "strip", "tint", "total", "whisker"]
