"""Shared by the figures of F2, Chapter 13: waste bottles, beakers with leftovers, a sink, a bag and a jar.

A thing stands with the middle of its floor at (x, y), in centimetres of its own page. The colours say one thing in the whole chapter:
BLUE is a solution with copper, SOLVENT is a liquid that burns, ACID is a liquid with an acid in it, WATER is only water.
"""

import math

from _f2_01 import STEEL, WATER, WOOD, words

from chb.figlib import tint

BLUE = "#1F6FB5"
SOLVENT = "#B3471B"
ACID = "#8A6D00"
SOLID = "#5B3E8C"
GOOD = "#0F6868"


def beaker(c, x, y, w=1.0, h=1.15, level=0.5, colour=WATER, k=0.45):
    """A beaker with a lip. A liquid that looks like water has k=0.88."""
    if level:
        c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level * h), (x - w / 2, y + level * h)], fill=tint(colour, k), color=None)
        c.segment((x - w / 2, y + level * h), (x + w / 2, y + level * h), color=colour, width=0.7)
    c.path([(x - w / 2 - 0.08, y + h + 0.05), (x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], width=1.1)


def waste(c, x, y, w=1.3, h=1.9, level=0.45, colour=SOLVENT, label="", size="scriptsize", line=True):
    """A waste bottle with a closed cap, a label and the line at four fifths."""
    s = 0.76 * h
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level * s), (x - w / 2, y + level * s)], fill=tint(colour, 0.6), color=None)
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + s), (x + 0.2 * w, y + 0.88 * h), (x + 0.2 * w, y + 0.93 * h), (x - 0.2 * w, y + 0.93 * h),
            (x - 0.2 * w, y + 0.88 * h), (x - w / 2, y + s)], closed=True, width=1.1)
    c.rounded_rect(x - 0.27 * w, y + 0.9 * h, x + 0.27 * w, y + 1.02 * h, 0.04, fill=STEEL, color=None)
    if line:
        c.segment((x - w / 2, y + 0.8 * s), (x + w / 2, y + 0.8 * s), width=0.7, dash="dashed")
    if label:
        lines = [label] if isinstance(label, str) else label
        c.rounded_rect(x - 0.44 * w, y + 0.1 * h, x + 0.44 * w, y + 0.14 * h + 0.36 * len(lines), 0.04, fill="white", color=colour, width=0.9)
        words(c, x, y + 0.12 * h + 0.36 * (len(lines) - 0.5), lines, size=size)


def bag(c, x, y, w=1.1, h=1.3, colour=SOLID):
    """A bag for solids, tied at the top."""
    c.path([(x - 0.42 * w, y), (x + 0.42 * w, y), (x + 0.5 * w, y + 0.45 * h), (x + 0.12 * w, y + 0.8 * h), (x + 0.24 * w, y + h), (x - 0.24 * w, y + h), (x - 0.12 * w, y + 0.8 * h),
            (x - 0.5 * w, y + 0.45 * h)], closed=True, fill=tint(colour, 0.75), color=colour, width=1.0)
    c.segment((x - 0.14 * w, y + 0.8 * h), (x + 0.14 * w, y + 0.8 * h), color=colour, width=1.8)


def jar(c, x, y, w=0.9, h=1.1, fill="#4E93CF", level=0.4):
    """A small jar with a solid in it, a lid and an empty label."""
    c.polygon([(x - w / 2 + 0.03, y + 0.03), (x + w / 2 - 0.03, y + 0.03), (x + w / 2 - 0.03, y + level * h), (x - w / 2 + 0.03, y + level * h)], fill=fill, color=None)
    c.rounded_rect(x - w / 2, y, x + w / 2, y + 0.84 * h, 0.08, width=1.0)
    c.rounded_rect(x - 0.54 * w, y + 0.84 * h, x + 0.54 * w, y + h, 0.04, fill=STEEL, color=None)


def crystals(c, x, y, w=1.0, colour=BLUE):
    """A heap of blue crystals."""
    for u, v, r in ((-0.36, 0.09, 0.12), (-0.14, 0.12, 0.16), (0.12, 0.1, 0.15), (0.34, 0.08, 0.12), (-0.24, 0.28, 0.12), (0.02, 0.32, 0.15), (0.24, 0.26, 0.11)):
        p, r = (x + u * w, y + v * w), r * w
        c.polygon([(p[0] - r, p[1] - 0.4 * r), (p[0] - 0.2 * r, p[1] - 0.8 * r), (p[0] + r, p[1] - 0.3 * r), (p[0] + 0.7 * r, p[1] + 0.6 * r), (p[0] - 0.4 * r, p[1] + 0.8 * r)],
                  fill=tint(colour, 0.3), color=colour, width=0.6)


def dish(c, x, y, w=1.6):
    c.path([(x - w / 2, y + 0.24), (x - 0.42 * w, y + 0.03), (x + 0.42 * w, y + 0.03), (x + w / 2, y + 0.24)], width=1.1)


def paper(c, x, y, r=0.5, colour=BLUE, stain=0.45):
    """A used round filter, seen from above at an angle, with a stain."""
    def oval(a, b, v):
        return [(x + a * math.cos(t), v + b * math.sin(t)) for t in [i * math.pi / 18 for i in range(36)]]
    c.path(oval(r, 0.55 * r, y), closed=True, fill="white", width=0.9)
    c.path(oval(1.4 * stain * r, 0.7 * stain * r, y - 0.03), closed=True, fill=tint(colour, 0.55), color=None)


def glove(c, x, y, s=1.0, colour="#3F7D9C"):
    """A glove that lies flat, fingers up."""
    c.path([(x - 0.2 * s, y), (x + 0.2 * s, y), (x + 0.22 * s, y + 0.42 * s), (x + 0.42 * s, y + 0.62 * s), (x + 0.34 * s, y + 0.72 * s), (x + 0.2 * s, y + 0.62 * s),
            (x + 0.2 * s, y + 1.0 * s), (x + 0.1 * s, y + 1.0 * s), (x + 0.08 * s, y + 0.72 * s), (x + 0.05 * s, y + 1.08 * s), (x - 0.05 * s, y + 1.08 * s), (x - 0.06 * s, y + 0.72 * s),
            (x - 0.1 * s, y + 1.02 * s), (x - 0.2 * s, y + 0.98 * s), (x - 0.22 * s, y + 0.4 * s)], closed=True, fill=tint(colour, 0.6), color=colour, width=0.8)


def tap(c, x, y, h=1.5, reach=0.8, colour=STEEL):
    """A water tap that stands at (x, y) and ends `reach` to the left."""
    c.path([(x, y), (x, y + h), (x - reach, y + h), (x - reach, y + h - 0.35)], color=colour, width=4.0)
    c.segment((x - 0.25, y + h + 0.22), (x + 0.25, y + h + 0.22), color=colour, width=2.4)
    c.segment((x, y + h), (x, y + h + 0.22), color=colour, width=2.4)


def sink(c, x0, x1, top, deep=0.9, wall=0.12, level=0.0):
    """A basin in a bench, cut open. Gives the middle of its drain."""
    m, y = (x0 + x1) / 2, top - deep
    if level:
        c.polygon([(x0 + wall, y + 0.1), (x1 - wall, y + 0.1), (x1 - wall, y + level), (x0 + wall, y + level)], fill=tint(WATER, 0.7), color=None)
    c.path([(x0, top), (x0, y), (m - 0.18, y - 0.1)], color=STEEL, width=2.2)
    c.path([(x1, top), (x1, y), (m + 0.18, y - 0.1)], color=STEEL, width=2.2)
    return m, y - 0.1


__all__ = ["ACID", "BLUE", "GOOD", "SOLID", "SOLVENT", "STEEL", "WATER", "WOOD", "bag", "beaker", "crystals", "dish", "glove", "jar", "paper", "sink", "tap", "tint", "waste", "words"]
