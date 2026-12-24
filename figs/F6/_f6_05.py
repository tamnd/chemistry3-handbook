"""Shared by the figures of F6, Chapter 5: desks, bulbs, pans, bells, cards and the numbers of 1789.
All places are in centimetres.

    page(c, FULL, 3.0)                              the canvas
    desk(c, 3, 1, 2.6)                              a table with its middle at x = 3 and its feet at y = 1
    balance(c, x, y, 2.0, tip=0)                    a balance that stands at (x, y)
    bell(c, x0, x1, y, 1.2)                         a glass bell that stands at the height y
"""

import math

from _f6 import CREAM, GREY, INK, SLIP, SOURCE, STRUT, TODAY, WOOD, canvas, chair, dot, span, strip, tint, today, when

from chb.figlib import FULL, WIDE, figure, particles, photo

GLASS, METAL, RED, WATER, ICE, STONE = "#5B7C99", "#8C939D", "#B4322A", "#7FB3D5", "#BFDDF0", "#9CA3AF"
FIRE = "#D9480F"
# one colour for each person; the name stands beside it each time
SCHEELE, PRIESTLEY, LAVOISIER, PAULZE = "#7C5A3A", "#6D3FA0", "#A61E4D", "#0B7285"
W = 2.54 * FULL

# the numbers of 1789: Traite, pages 36 to 39, 103 and 104, and the atomic weights of today
POWDER, QUICK = 45.0, 41.5                        # grains
AIR = (50.0, 42.0, 43.0)                          # cubic inches before, and after
ICE_OF = {"charcoal": 96.5, "hydrogen": 295 + 9 / 16 + 3.5 / 128, "phosphorus": 100.0}      # pounds of ice for one pound
NOW = {"charcoal": 393.5 / 12.011, "hydrogen": 285.8 / 2.016, "phosphorus": 24.3}           # kJ/g today
MELT = 0.334                                      # kJ for 1 g of ice
MASS = {"Hg": 200.59, "O": 15.999, "Pb": 207.2, "Zn": 65.38, "Cu": 63.546}

page = canvas


def ch(species):
    """A formula inside the words of a figure."""
    return f"${particles.tex(species)}$"


def say(c, x, y, words, pos="center", color=INK, size="footnotesize", lead=0.42):
    """Words on one or several lines. words is a string or a list of strings; y is the height of the first line."""
    for k, line in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - k * lead), STRUT + line, pos=pos, gap=0, color=color, size=size)


def card(c, x0, y0, x1, y1, colour=GREY, k=0.94, width=0.8, r=0.1, **kw):
    c.rounded_rect(x0, y0, x1, y1, r, color=colour, width=width, fill=tint(colour, k), **kw)


def box(c, x0, y0, x1, y1, fill, color=None, width=0.8):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=fill, width=width)


def desk(c, x, y, w, h=1.5):
    """A table seen from the front: the middle at x, the feet at y, the top at y + h."""
    for s in (-1, 1):
        c.segment((x + s * (w / 2 - 0.18), y), (x + s * (w / 2 - 0.18), y + h - 0.1), color=WOOD, width=2.6)
    box(c, x - w / 2, y + h - 0.16, x + w / 2, y + h, tint(WOOD, 0.45), WOOD, 1.0)


def sheet(c, x, y, w, h, lines=4, fill=CREAM):
    """A sheet of paper with lines of writing, its lower left corner at (x, y)."""
    box(c, x, y, x + w, y + h, fill, WOOD, 0.8)
    for k in range(lines):
        v = y + h * (k + 1) / (lines + 1)
        c.segment((x + 0.12 * w, v), (x + (0.88 if k else 0.6) * w, v), color=GREY, width=0.6)


def bell(c, x0, x1, y, h, fill="#F4F9FC", width=1.3):
    """A glass bell with a knob, open at the foot."""
    r = (x1 - x0) / 2
    m, dome = (x0 + x1) / 2, min(r, h * 0.6)
    arch = [(m - r * math.cos(math.pi * k / 24), y + h - dome + dome * math.sin(math.pi * k / 24)) for k in range(25)]
    line = [(x0, y), *arch, (x1, y)]
    c.polygon(line, color=None, fill=fill)
    c.path(line, color=GLASS, width=width)
    c.circle((m, y + h + 0.1), 0.1, n=20, color=GLASS, fill="white", width=1.0)


def balance(c, x, y, s=1.0, tip=0.0, h=1.7, pans=True):
    """A balance with its foot at (x, y); s is half the length of the beam and tip the rise of the right pan. Gives the two pans."""
    c.polygon([(x - 0.35 * s, y), (x + 0.35 * s, y), (x + 0.12 * s, y + 0.14), (x - 0.12 * s, y + 0.14)], color=METAL, fill=tint(METAL, 0.4), width=0.8)
    c.segment((x, y + 0.1), (x, y + h), color=METAL, width=2.4)
    a, b = (x - s, y + h - tip), (x + s, y + h + tip)
    c.segment(a, b, color=INK, width=1.8)
    c.circle((x, y + h), 0.07, n=20, color=INK, fill="white", width=0.9)
    out = []
    for px, py in (a, b):
        low, r = py - 0.62 * h, 0.36 * s
        if pans:
            c.path([(px - r, low), (px, py), (px + r, low)], color=GREY, width=0.7)
            c.path([(px - r, low), (px - 0.6 * r, low - 0.1), (px + 0.6 * r, low - 0.1), (px + r, low)], color=METAL, width=1.5, closed=True)
        out.append((px, low))
    return out


def heap(c, x, y, w, h, colour, k=0.3):
    """A small heap of powder on the height y."""
    c.polygon([(x - w / 2, y), (x - 0.3 * w, y + 0.6 * h), (x - 0.08 * w, y + h), (x + 0.12 * w, y + 0.93 * h), (x + 0.33 * w, y + 0.5 * h), (x + w / 2, y)],
              color=colour, fill=tint(colour, k), width=0.8)


def mouse(c, x, y, s=1.0, colour="#8B7E74"):
    """A small mouse seen from the side, with the nose to the right and the feet at y."""
    body = [(x + s * 0.5 * math.cos(2 * math.pi * k / 36), y + s * (0.24 + 0.25 * math.sin(2 * math.pi * k / 36))) for k in range(36)]
    c.path([(x - 0.46 * s, y + 0.14 * s), (x - 0.75 * s, y + 0.05 * s), (x - 1.0 * s, y + 0.2 * s)], color=colour, width=1.2)
    c.polygon(body, color=colour, fill=tint(colour, 0.45), width=0.9)
    c.polygon([(x + 0.3 * s, y + 0.44 * s), (x + 0.86 * s, y + 0.2 * s), (x + 0.32 * s, y + 0.06 * s)], color=colour, fill=tint(colour, 0.45), width=0.9)
    c.circle((x + 0.34 * s, y + 0.5 * s), 0.13 * s, n=20, color=colour, fill=tint(colour, 0.25), width=0.9)
    c.circle((x + 0.58 * s, y + 0.27 * s), 0.035 * s, n=12, color=INK, fill=INK)


def bulb(c, x, y, r, end, low, fill="#F4F9FC", width=1.3, lip=0.0):
    """A bulb with a long neck: the middle of the bulb at (x, y). The neck goes up, over to end = (x, y) and down to the height low
    on its way. Gives the points of the middle line of the neck."""
    ex, ey = end
    top = y + 1.75 * r
    pts = [(x + 0.1 * r, y + 0.7 * r), (x + 0.35 * r, top - 0.25), (x + 1.0 * r + 0.2, top), (0.45 * x + 0.55 * ex, top - 0.35), (ex - 0.62, low + 0.75), (ex - 0.32, low), (ex, low + 0.2), (ex, ey)]
    line = smooth(pts)
    c.path(line, color=GLASS, width=9.5)
    c.path(line, color=fill, width=7.0)
    c.circle((x, y), r, n=48, color=GLASS, fill=fill, width=width)
    c.path(line[2:14], color=fill, width=7.0)
    return line


def smooth(p, n=9):
    """A soft line through points (Catmull and Rom)."""
    q, out = [p[0], *p, p[-1]], []
    for a, b, d, e in zip(q, q[1:], q[2:], q[3:], strict=False):
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * b[i] + (d[i] - a[i]) * t + (2 * a[i] - 5 * b[i] + 4 * d[i] - e[i]) * t * t
                                    + (3 * b[i] - a[i] - 3 * d[i] + e[i]) * t ** 3) for i in (0, 1)))
    return [*out, p[-1]]


__all__ = ["AIR", "CREAM", "FIRE", "FULL", "GLASS", "GREY", "ICE", "ICE_OF", "INK", "LAVOISIER", "MASS", "MELT", "METAL", "NOW", "PAULZE",
           "POWDER", "PRIESTLEY", "QUICK", "RED", "SCHEELE", "SLIP", "SOURCE", "STONE", "STRUT", "TODAY", "W", "WATER", "WIDE", "WOOD",
           "balance", "bell", "box", "bulb", "card", "ch", "chair", "desk", "dot", "figure", "heap", "math", "mouse", "page", "particles",
           "photo", "say", "sheet", "smooth", "span", "strip", "tint", "today", "when"]
