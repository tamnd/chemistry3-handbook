"""Shared by the figures of F6, Chapter 12: wheat, a loaf, a table of words, cards with a date, and the numbers of Crookes.

    page(c, FULL, 3.0)                              the canvas in centimetres
    ear(c, 3, 1, 1.2)                               an ear of wheat on its stalk, 1.2 high, with its foot at (3, 1)
    loaf(c, 3, 1, 1.4)                              a loaf 1.4 wide that lies at the height 1
    grid(c, (0.1, 4, 8, 13.4), 5, 0.6, rows)        a table; gives the lower edge
    card(c, 3, 1, 2.4, ["May 1915", "saltpetre"])   words in a frame, the first line in bold letters

The numbers come from data/F6/crookes-1898. A number that a source prints is blue, and one that we computed is black.
"""

import csv
import math

from _f6_10 import (
    CREAM,
    FULL,
    GREY,
    INK,
    ROOT,
    SLIP,
    SOFT,
    SOURCE,
    STRUT,
    TODAY,
    WOOD,
    Graph,
    W,
    bold,
    box,
    chair,
    dot,
    figure,
    page,
    paper,
    person,
    rect,
    sack,
    say,
    strip,
    tint,
    today,
    when,
)
from chb.figlib import photo

WHEAT, SOIL, SALT, FIELD, ARMY = "#C98A0A", "#8A6B4A", "#64748B", "#4D7C0F", "#7F1D1D"
STRAW = "#E9C46A"


def rows(name):
    with open(ROOT / "data/F6/crookes-1898/extract" / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


EATERS = {int(r["year"]): (float(r["bread_eaters_million"]), int(r["acres_million"]), r["kind"]) for r in rows("bread-eaters.csv")}
OUT = {int(r["year"]): int(r["tons"]) / 1e6 for r in rows("exports.csv") if r["months"] == "12"}       # million tons in a full year
P, EACH, YIELD, SOWN, NEW, GROWTH = 516.5, 4.5, 12.7, 163, 100, 0.0112
LAND = SOWN + NEW


def year_of(eaten=EACH, crop=YIELD, new=NEW, growth=GROWTH):
    """The year in which the land is used up, by the sum of Crookes."""
    return 1898 + math.log((SOWN + new) * crop / (eaten * P)) / math.log(1 + growth)


assert round(year_of(), 1) == 1930.6 and round(year_of(crop=14.0)) == 1939 and round(year_of(growth=0.02), 1) == 1916.3


def ear(c, x, y, h=1.2, color=WHEAT, lean=0.0):
    """An ear of wheat on a stalk with a leaf."""
    top = (x + lean, y + h)
    c.segment((x, y), top, color=color, width=0.9)
    c.path([(x + 0.3 * lean, y + 0.3 * h), (x + 0.3 * lean + 0.09 * h, y + 0.5 * h), (x + 0.3 * lean + 0.16 * h, y + 0.46 * h)], color=color, width=0.8)
    for k in range(4):
        v, r = y + h * (0.66 + 0.1 * k), 0.05 * h
        u = x + lean * (0.66 + 0.1 * k)
        for d in (-1, 1):
            c.polygon([(u, v - 0.6 * r), (u + d * 1.25 * r, v + 0.5 * r), (u + d * 0.9 * r, v + 1.9 * r), (u, v + 0.9 * r)], color=color, fill=STRAW, width=0.5)
    c.polygon([(top[0] - 0.7 * r, top[1] - r), (top[0], top[1] + 1.6 * r), (top[0] + 0.7 * r, top[1] - r)], color=color, fill=STRAW, width=0.5)


def stand(c, x0, x1, y, n, h=1.2, seed=3):
    """A strip of a field with n ears on it, in even steps from x0 to x1, with the ground at the height y."""
    c.polygon([(x0, y - 0.35), (x1, y - 0.35), (x1, y), (x0, y)], color=SOIL, fill=tint(SOIL, 0.55), width=0.8)
    for k in range(n):
        u = math.sin(12.9898 * (k + seed)) * 43758.5453 % 1.0
        ear(c, x0 + (x1 - x0) * (k + 0.5) / n, y, h * (0.92 + 0.12 * u), lean=0.1 * (u - 0.5))


def loaf(c, x, y, w=1.4):
    """A loaf of bread with three cuts."""
    h, crust = 0.52 * w, "#A8661F"
    pts = [(x - 0.5 * w, y + 0.16 * h)] + [(x - 0.5 * w * math.cos(math.pi * k / 24), y + 0.3 * h + 0.7 * h * math.sin(math.pi * k / 24)) for k in range(25)] + [(x + 0.5 * w, y + 0.16 * h), (x + 0.42 * w, y), (x - 0.42 * w, y)]
    c.polygon(pts, color=crust, fill="#D99A4E", width=1.2)
    for d in (-0.24, 0, 0.24):
        c.path([(x + (d - 0.05) * w, y + 0.5 * h), (x + (d + 0.05) * w, y + 0.86 * h)], color="#FBE7C6", width=2.0)


def card(c, x, y, w, lines, color=SOURCE, h=None, fill=0.93, size="footnotesize", lead=0.42):
    """A card with its middle at (x, y). The first line is bold. Gives its lower and its upper edge."""
    h = h or lead * len(lines) + 0.22
    box(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, color, tint(color, fill), 0.9)
    v = y + lead * (len(lines) - 1) / 2
    say(c, x, v, bold(lines[0]), size=size)
    if len(lines) > 1:
        say(c, x, v - lead, lines[1:], size=size, lead=lead)
    return y - h / 2, y + h / 2


def grid(c, xs, top, h, table, head=SOURCE, pad=0.14, middle=(), size="footnotesize", lead=0.4):
    """A table of words. xs are the edges of the columns, h the height of one row or a list of heights, and table a list of rows. The first
    row is the head. A cell is a string, a list of lines, or a pair (words, colour). The columns in middle have their words in the middle."""
    hs = [h] * len(table) if isinstance(h, int | float) else list(h)
    y = top
    for j, (row, dy) in enumerate(zip(table, hs, strict=True)):
        rect(c, xs[0], y - dy, xs[-1], y, None, tint(head, 0.86) if j == 0 else "#F7F8FA" if j % 2 == 0 else "white", 0)
        for k, cell in enumerate(row):
            words, ink = cell if isinstance(cell, tuple) else (cell, INK)
            lines = [words] if isinstance(words, str) else list(words)
            if j == 0:
                lines = [bold(w) if w else w for w in lines]
            v = y - dy / 2 + lead * (len(lines) - 1) / 2
            if k in middle:
                say(c, (xs[k] + xs[k + 1]) / 2, v, lines, color=ink, size=size, lead=lead)
            else:
                say(c, xs[k] + pad, v, lines, pos="right", color=ink, size=size, lead=lead)
        y -= dy
        c.segment((xs[0], y), (xs[-1], y), color=SOFT, width=0.7)
    for x in xs[1:-1]:
        c.segment((x, top), (x, y), color=SOFT, width=0.7)
    c.polygon([(xs[0], y), (xs[-1], y), (xs[-1], top), (xs[0], top)], color=GREY, fill=None, width=0.9)
    return y


__all__ = [
    "ARMY",
    "CREAM",
    "EACH",
    "EATERS",
    "FIELD",
    "FULL",
    "GREY",
    "GROWTH",
    "INK",
    "LAND",
    "NEW",
    "OUT",
    "SALT",
    "SLIP",
    "SOFT",
    "SOIL",
    "SOURCE",
    "SOWN",
    "STRUT",
    "TODAY",
    "WHEAT",
    "WOOD",
    "YIELD",
    "Graph",
    "P",
    "W",
    "bold",
    "box",
    "card",
    "chair",
    "dot",
    "ear",
    "figure",
    "grid",
    "loaf",
    "math",
    "page",
    "paper",
    "person",
    "photo",
    "rect",
    "sack",
    "say",
    "stand",
    "strip",
    "tint",
    "today",
    "when",
    "year_of",
]
