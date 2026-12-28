"""Shared by the figures of E3, Chapter 14: people as signs without bodies, front pages, tables with a head, and the numbers of the
studies that the chapter tells of."""

import math

from _e3_05 import record
from _e3_09 import (
    BACK,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    PROTEIN,
    SUGAR,
    WATER,
    H,
    Plot,
    W,
    bent,
    chip,
    cross,
    dashed,
    dot,
    draw,
    figure,
    graph,
    hook,
    lines,
    molecules,
    np,
    page,
    panel,
    smooth,
    tint,
    words,
)
from _e3_plot import card

ILL, MORE, SMOKE, CALM, AMBER = "#1F2328", "#BE123C", "#57534E", "#0F6868", "#B45309"       # ill, added by the food, a smoker, a trial, the other group
PAPER = "#FBFAF5"


def person(c, x, y, r=0.16, fill="white", color=GREY, width=1.0):
    """A person as a sign: a head and shoulders, with the middle of the head at (x, y)."""
    c.polygon([(x + 1.35 * r * math.cos(t), y - 2.55 * r + 1.45 * r * math.sin(t)) for t in np.linspace(0, math.pi, 17)], fill=fill, color=color, width=width)
    c.circle((x, y), 0.78 * r, fill=fill, color=color, width=width)


def bold(t):
    return rf"\textbf{{{t}}}"


def grid(c, x0, y1, wide, high, head=None, color=GREY, k=0.9):
    """A table. wide: the widths of the columns, high: the heights of the rows from above. Gives the middles of columns and rows."""
    x1, y0 = x0 + sum(wide), y1 - sum(high)
    if head is not None:
        c.polygon([(x0, y1 - high[0]), (x1, y1 - high[0]), (x1, y1), (x0, y1)], fill=tint(head, k), color=None, layer=BACK)
    y, ys = y1, []
    for h in high:
        ys.append(y - h / 2)
        y -= h
        c.segment((x0, y), (x1, y), color=color, width=0.6)
    c.segment((x0, y1), (x1, y1), color=INK, width=1.0)
    c.segment((x0, y0), (x1, y0), color=INK, width=1.0)
    x, xs = x0, []
    for w in wide:
        xs.append(x + w / 2)
        x += w
    return xs, ys


def arrow(c, p, q, color=GREY, width=1.8, **kw):
    c.path([p, q], color=color, width=width, arrow="->", **kw)


def orange(c, x, y, r=0.4):
    """An orange with a leaf."""
    c.circle((x, y), r, fill="#FDBA74", color="#C2410C", width=1.2)
    c.polygon([(x, y + r), (x + 0.5 * r, y + 1.45 * r), (x + 0.95 * r, y + 1.2 * r), (x + 0.5 * r, y + 0.98 * r)], fill="#86A873", color="#15803D", width=0.9)
    for a, b in ((-0.35, 0.2), (0.2, -0.3), (0.35, 0.25), (-0.15, -0.45)):
        c.circle((x + a * r, y + b * r), 0.03, fill="#C2410C", color=None)


def cup(c, x, y, w=0.7, h=0.6, fill="#A47551"):
    """A cup with a handle that stands with its middle on (x, y)."""
    c.path([(x + w / 2 + 0.17 * math.cos(t), y + 0.55 * h + 0.17 * math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 15)], color=INK, width=1.6)
    c.polygon([(x - 0.4 * w, y), (x + 0.4 * w, y), (x + w / 2, y + h), (x - w / 2, y + h)], fill=fill, color=INK, width=1.2)


__all__ = ["AMBER", "BACK", "CALM", "FILL", "FINE", "FULL", "GREY", "ILL", "INK", "MORE", "PAPER", "PROTEIN", "SMOKE", "SUGAR", "WATER", "H", "Plot", "W",
           "arrow", "bent", "bold", "card", "chip", "cross", "cup", "dashed", "dot", "draw", "figure", "graph", "grid", "hook", "lines", "math",
           "molecules", "np", "orange", "page", "panel", "person", "record", "smooth", "tint", "words"]


def luck(seed):
    """Random numbers between 0 and 1 (mulberry32): the same ones as in the moving figures of the chapter."""
    m, a = 0xFFFFFFFF, seed & 0xFFFFFFFF
    while True:
        a = (a + 0x6D2B79F5) & m
        t = ((a ^ (a >> 15)) * (a | 1)) & m
        t ^= (t + ((t ^ (t >> 7)) * (t | 61) & m)) & m
        yield ((t ^ (t >> 14)) & m) / 4294967296


def drawn_groups(n, draw):
    """Two groups of n people by lot out of 2n, of whom 3 in 10 smoke. A list of 2n truth values: the first n are group A."""
    r, k = luck(7919 * draw + 7), round(0.6 * n)
    people = [i < k for i in range(2 * n)]
    for i in range(2 * n - 1, 0, -1):
        j = int(next(r) * (i + 1))
        people[i], people[j] = people[j], people[i]
    return people


def drawn_gaps(n, draw):
    """n gaps between two equal groups, in units of their uncertainty."""
    r = luck(7919 * draw + 7)
    return [math.sqrt(-2 * math.log(1 - next(r))) * math.cos(2 * math.pi * next(r)) for _ in range(n)]


__all__ += ["drawn_gaps", "drawn_groups", "luck"]
