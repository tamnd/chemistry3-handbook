"""Shared by the figures of S13: the colours of the volume, the page in centimetres, and the three particles of the atom.

Protons are red with a plus, neutrons are grey with no sign, and electrons are blue with a minus. The sign stands in the
ball, so colour is never the only sign. Metals, non-metals and the elements between have one colour and one pattern each.
"""

import math

from chb.figlib import FILL, tint

PROTON, NEUTRON, ELECTRON = "#BE123C", "#6B7280", "#1D4ED8"
METAL, NONMETAL, BETWEEN = "#0D9488", "#B45309", "#86198F"      # with stripes, with no pattern, with dots
KINDS = {"metal": METAL, "nonmetal": NONMETAL, "between": BETWEEN}


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def _sign(c, x, y, s, plus, colour="white"):
    """A plus or a minus from two bars, so that it has the size of the ball and not of a letter."""
    w = max(0.8, 5.5 * s)
    c.segment((x - s, y), (x + s, y), color=colour, width=w)
    if plus:
        c.segment((x, y - s), (x, y + s), color=colour, width=w)


def electron(c, x, y, r=0.11):
    c.circle((x, y), r, fill=ELECTRON, color=ELECTRON, width=0.4)
    _sign(c, x, y, 0.55 * r, False)


def proton(c, x, y, r=0.17):
    c.circle((x, y), r, fill=PROTON, color="white", width=0.5)
    _sign(c, x, y, 0.55 * r, True)


def neutron(c, x, y, r=0.17):
    c.circle((x, y), r, fill=NEUTRON, color="white", width=0.5)


def places(n, r):
    """n places for balls of radius r in the tightest round heap that rows of balls give, from the middle out. The heap
    has the same look each time, and no place depends on chance."""
    d = 1.92 * r
    rows = [(d * (i + 0.5 * (j % 2)), d * 0.866 * j) for i in range(-12, 13) for j in range(-12, 13)]
    best = None
    for u, v in ((0, 0), (d / 2, 0), (d / 2, 0.289 * d)):        # the middle is a ball, a touching point or a gap
        heap = sorted(((x - u, y - v) for x, y in rows), key=lambda q: (round(math.hypot(*q), 6), round(math.atan2(q[1], q[0]), 6)))[:n]
        size = math.hypot(*heap[-1])
        if best is None or size < best[0] - 1e-9:
            best = size, heap
    return best[1]


def nucleus(c, x, y, protons, neutrons, r=0.17):
    """A nucleus as a heap of balls with the right counts, protons and neutrons mixed. Gives the radius of the heap."""
    at = places(protons + neutrons, r)
    mixed = sorted(range(len(at)), key=lambda k: (k * 0.618034) % 1)
    red = set(mixed[:protons])
    for k, (u, v) in enumerate(at):
        (proton if k in red else neutron)(c, x + u, y + v, r)
    return max(math.hypot(u, v) for u, v in at) + r


def shells(c, x, y, counts, first=0.55, step=0.42, r=0.09, start=90.0):
    """The rings of a shell model, with the electrons of each shell evenly on its ring. The rings are dashed: they are a
    count and not a path, and the caption says so. Gives the radius of the last ring."""
    for k, n in enumerate(counts):
        q = first + k * step
        c.circle((x, y), q, color="muted", width=0.5, dash="dashed")
        for i in range(n):
            a = math.radians(start + 360.0 * i / n)
            electron(c, x + q * math.cos(a), y + q * math.sin(a), r)
    return first + (len(counts) - 1) * step


def tile(c, x, y, symbol, kind=None, top="", low="", w=1.0, h=1.1):
    """A card of the table with its lower left corner at (x, y): the symbol, a number over it and one under it. kind is
    metal, nonmetal or between, and gives the colour and the pattern."""
    colour = KINDS[kind] if kind else None
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color=None, fill=tint(colour, 0.84) if colour else "white", layer=FILL)
    if kind == "metal":
        for k in range(1, 5):
            u = w * k / 5
            c.segment((x + u, y + h), (x + u - 0.12 * w, y + h - 0.12 * w), color=colour, width=0.8)
    if kind == "between":
        for k in range(1, 5):
            c.circle((x + w * k / 5, y + h - 0.07 * w), 0.022, color=colour, fill=colour, width=0.3)
    c.rounded_rect(x, y, x + w, y + h, 0.05, color=colour or "muted", width=0.9)
    c.label((x + w / 2, y + 0.47 * h), rf"\smash{{\mathrm{{{symbol}}}}}\vphantom{{\mathrm{{H}}}}", pos="center", size="large")
    if top:
        c.label((x + w / 2, y + 0.79 * h), top, pos="center", size="footnotesize", tick=True)
    if low:
        c.label((x + w / 2, y + 0.14 * h), low, pos="center", size="footnotesize", tick=True)


__all__ = ["BETWEEN", "ELECTRON", "KINDS", "METAL", "NEUTRON", "NONMETAL", "PROTON", "electron", "neutron", "nucleus", "page", "places",
           "proton", "shells", "tile"]
