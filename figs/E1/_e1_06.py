"""Shared by the figures of Chapter 6 of E1: atoms of a metal and its skin, pans in section, eggs, drops and chains.

Iron is grey, chromium is purple, oxygen is red. A chain of a protein is teal; a dark dot on it is a place that holds on to water
and ions, a brown dot is a place like oil. Oil is the pale brown of the volume. Sizes are in centimetres.
"""

import math
import random

from _e1 import FAT, METAL, WATER, polar

from chb.figlib import BACK, FILL, MARK, tint

IRON, CHROME, OXYGEN, STEEL = "#8B95A1", METAL, "#C81E1E", "#5B6470"
COPPER, CHAIN, HOLD, OILY = "#B4531A", "#0F6868", "#1D4ED8", "#B45309"
HOT, RUST, WHITE, YOLK = "#DC2626", "#A8501E", "#E7E2D3", "#E0A100"


def quad(c, x0, y0, x1, y1, **kw):
    """An upright rectangle."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, **kw)


def atom(c, p, r, colour, layer=FILL):
    c.circle(p, r, fill=tint(colour, 0.35), color=colour, width=0.5, layer=layer)


def skin(c, x0, x1, y, thick=0.1, colour=CHROME):
    """The oxide on a flat metal, as a thin band with its lower side at y."""
    quad(c, x0, y, x1, y + thick, color=None, fill=colour, layer=FILL)


def oxygen(c, p, turn=30, r=0.13):
    """A molecule of oxygen from the air."""
    for s in (0, 180):
        atom(c, polar(p, turn + s, 0.8 * r), r, OXYGEN, MARK)


def flame(c, x, y, s=0.5):
    c.path([(x - 0.42 * s, y), (x - 0.5 * s, y + 0.5 * s), (x - 0.16 * s, y + 0.95 * s), (x, y + 1.6 * s), (x + 0.2 * s, y + 0.95 * s), (x + 0.5 * s, y + 0.5 * s),
            (x + 0.42 * s, y)], closed=True, color=HOT, width=0.9, fill=tint(YOLK, 0.5), layer=FILL)


def pan(c, x, y, w, high=0.8, thick=0.22, colour=STEEL, handle=1.6):
    """A pan in section with its floor from (x, y) to (x + w, y), its wall leaning out and its handle at the right."""
    s, t = 0.35 * high, thick
    c.path([(x - s, y + t + high), (x, y), (x + w, y), (x + w + s, y + t + high), (x + w + s - 0.75 * t, y + t + high), (x + w - 0.55 * t, y + t), (x + 0.55 * t, y + t),
            (x - s + 0.75 * t, y + t + high)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.55), layer=FILL)
    if handle:
        a = (x + w + 0.8 * s, y + t + 0.82 * high)
        c.path([a, (a[0] + handle, a[1] + 0.28), (a[0] + handle, a[1] + 0.06), (a[0] - 0.06, a[1] - 0.2)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.4), layer=FILL)


def egg(c, x, y, w, h=0.42):
    """A fried egg in section on a floor at y, w wide, with its middle at x."""
    pts = [(x - w / 2 + w * k / 24, y + h * (1 - abs(2 * k / 24 - 1) ** 3.2)) for k in range(25)]
    c.path(pts, closed=True, color="#8A836F", width=0.8, fill=WHITE, layer=FILL)
    cap = [(x + 0.62 * h * 1.9 * math.cos(math.radians(a)), y + 0.86 * h + 0.85 * h * math.sin(math.radians(a))) for a in range(0, 181, 12)]
    c.path(cap, closed=True, color="#A87900", width=0.8, fill=tint(YOLK, 0.25), layer=FILL)


def cap(theta, volume):
    """Width and height of a drop that is a piece of a ball, from its angle in degrees and its volume."""
    t = math.radians(theta)
    r = (3 * volume / (math.pi * (2 - 3 * math.cos(t) + math.cos(t) ** 3))) ** (1 / 3)
    return 2 * r * math.sin(t), r * (1 - math.cos(t)), r


def drop(c, x, y, theta, volume, colour=WATER):
    """A drop on a floor at y with its middle at x. Gives its width between the edges, its height and its radius."""
    w, h, r = cap(theta, volume)
    top = [(x + r * math.sin(math.radians(a)), y + h - r + r * math.cos(math.radians(a))) for a in [-theta + 2 * theta * k / 60 for k in range(61)]]
    c.path(top, closed=True, color=colour, width=1.1, fill=tint(colour, 0.8), layer=FILL)
    return w, h, r


def chain(c, pts, places=(), r=0.075, width=1.6):
    """A chain through the points pts; places is a list of (point, "hold" or "oily")."""
    c.path(pts, color=CHAIN, width=width, layer=FILL)
    for p, kind in places:
        colour = HOLD if kind == "hold" else OILY
        c.circle(p, r, fill=colour, color=colour, width=0.3, layer=MARK)


def folded(c, p, size=0.75, turn=0.0, r=0.07):
    """A protein in its shape: a tangle with the holding places outside and the oily ones in its middle."""
    a = math.radians(turn)
    raw = [(0.78 * math.sin(3 * t + 0.5), 0.78 * math.sin(4 * t)) for t in [2 * math.pi * 0.97 * k / 150 for k in range(151)]]
    pts = [(p[0] + size * (x * math.cos(a) - y * math.sin(a)), p[1] + size * (x * math.sin(a) + y * math.cos(a))) for x, y in raw]
    far = [math.hypot(x, y) for x, y in raw]
    at = [(pts[k], "hold" if far[k] > 0.72 else "oily") for k in range(0, 151, 6) if far[k] > 0.72 or far[k] < 0.5]
    chain(c, pts, at, r, 1.4)


def wavy(x0, x1, y, swing=0.16, wave=1.1, seed=0, n=90):
    """The points of an open chain that lies about level."""
    return [(x0 + (x1 - x0) * k / n, y + swing * math.sin(2 * math.pi * (x1 - x0) * k / n / wave + seed) + 0.4 * swing * math.sin(5.1 * k / n * (x1 - x0) + 2 * seed)) for k in range(n + 1)]


def oxide(c, x0, x1, y, rows, r=0.13, share=0.8, seed=6, metal=None):
    """Rows of ions of the skin, with 2 metal ions for 3 of oxygen, placed by chance. Gives the oxygen ions of the upper row.

    The list metal takes the metal ions of the upper row."""
    rng, top = random.Random(seed), []
    step = 2.02 * r
    for j in range(rows):
        for i in range(int((x1 - x0) / step)):
            p = (x0 + r + step * (i + 0.5 * (j % 2)) + rng.uniform(-0.14, 0.14) * r, y + r + 0.88 * step * j + rng.uniform(-0.14, 0.14) * r)
            if p[0] > x1 - 0.8 * r:
                continue
            if rng.random() < 0.6:
                atom(c, p, r, OXYGEN)
                if j == rows - 1:
                    top.append(p)
            else:
                atom(c, p, 0.8 * r, CHROME if rng.random() < share else IRON)
                if metal is not None and j == rows - 1:
                    metal.append(p)
    return top


__all__ = ["BACK", "CHAIN", "CHROME", "COPPER", "FAT", "FILL", "HOLD", "HOT", "IRON", "MARK", "OILY", "OXYGEN", "RUST", "STEEL", "WATER", "WHITE", "YOLK", "atom", "cap",
           "chain", "drop", "egg", "flame", "folded", "oxide", "oxygen", "pan", "polar", "quad", "skin", "tint", "wavy"]
