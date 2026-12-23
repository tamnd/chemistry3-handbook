"""Shared by the figures of S14, Chapter 3: the rule of Bragg, layers of ions with their rays, the peaks of a crystal over the
angle, the box of rock salt with its places, and light behind a film with fine lines.

X-rays are violet and red light is red. A plus ion is small and red, a minus ion is large and blue, as in Chapter 2. Lengths
are in picometres for crystals and in nanometres for films; angles are in degrees and are measured from the layer.
"""

import math
from itertools import pairwise

from _s14 import MARK, MINUS, PLUS, page, tint
from _s14_02 import PAPER, STEEL, STRUT, View, atom, bars, ion

from chb.figlib import FILL
from chb.figlib import physics as ph

RAY, RED, LATE, DARK = "#6D28D9", "#DC2626", "#B45309", "#1F2328"
LAMBDA = 110.0                                     # pm, the rays of the chapter
COPPER = 154.06                                    # pm, the rays of the data lab
SALT, SYLVITE, FLUORIDE, MAGNESIA = 564.02, 629.3, 463.4, 421.3      # pm, the edges of the cells


def bragg(d, n=1, rays=LAMBDA):
    """The angle in degrees at which layers d apart reflect with the second layer late by n waves, or None."""
    s = n * rays / (2 * d)
    return math.degrees(math.asin(s)) if s <= 1 else None


def film(step, n=1, wave=630.0):
    """The angle in degrees of the picture number n behind a film with this step, or None. Both lengths are in nm."""
    s = n * wave / step
    return math.degrees(math.asin(s)) if s <= 1 else None


def colour(nm):
    """About the colour of light with this wavelength in nm on a screen: six straight pieces, darker at the two ends."""
    ends = [(380, (0.5, 0, 1)), (440, (0, 0, 1)), (490, (0, 1, 1)), (510, (0, 1, 0)), (580, (1, 1, 0)), (645, (1, 0, 0)), (750, (1, 0, 0))]
    for (a, p), (b, q) in pairwise(ends):
        if a <= nm <= b:
            low = 0.35 + 0.65 * (nm - 380) / 40 if nm < 420 else 0.35 + 0.65 * (750 - nm) / 50 if nm > 700 else 1.0
            return "#" + "".join(f"{round(255 * ((u + (nm - a) / (b - a) * (v - u)) * low) ** 0.8):02X}" for u, v in zip(p, q))
    raise ValueError(f"{nm} nm is not light that an eye sees")


def along(p, angle, d):
    a = math.radians(angle)
    return p[0] + d * math.cos(a), p[1] + d * math.sin(a)


def wave(c, x0, x1, y, length, high, late=0.0, colour=RAY, width=1.3, dash="solid", n=160):
    """A wave from x0 to x1 round the height y. late is how many waves it comes later."""
    pts = [(x0 + (x1 - x0) * i / n, y + high * math.sin(2 * math.pi * ((x1 - x0) * i / n / length - late))) for i in range(n + 1)]
    c.path(pts, color=colour, width=width, dash=dash)


def layer(c, x0, x1, y, step=0.55, r=(0.1, 0.16), first=True, pale=False):
    """A layer of ions in turn, with a thin line through their middles."""
    c.segment((x0, y), (x1, y), color="muted", width=0.5)
    m = round((x1 - x0) / step)
    for i in range(m + 1):
        plus = (i % 2 == 0) == first
        ion(c, x0 + i * (x1 - x0) / m, y, plus, r[0 if plus else 1], pale=pale, sign=False)


def curve(c, f, peaks, colour=RAY, wide=0.22, width=1.5, low=1.5):
    """The current of the chamber over the angle: thin peaks (angle, height) on a low, flat line."""
    x0, x1 = f.xr
    n = 900
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)] + [p[0] for p in peaks]
    xs.sort()
    ys = [low + sum(h * math.exp(-(((x - a) / wide) ** 2)) for a, h in peaks) for x in xs]
    f.curve((xs, ys), color=colour, width=width)


def dark(c, x0, y0, x1, y1):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=DARK, layer=FILL)


def lamp(c, x, y, r=0.09, colour=RED, halo=True):
    """A small light on a dark ground, with a pale ring round it."""
    if halo:
        c.circle((x, y), 2.0 * r, color=None, fill=tint(colour, 0.35), layer=FILL)
    c.circle((x, y), r, color=colour, fill=tint(colour, 0.55), width=1.0)


def eye(c, x, y, turn=90.0, s=0.34):
    """An eye from the side that looks in the direction `turn`."""
    def at(u, v):
        a = math.radians(turn)
        return x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a))

    top = [at(math.cos(t) * 0.95 - 0.1, math.sin(t) * 0.75) for t in [math.pi * (0.25 + 1.5 * i / 30) for i in range(31)]]
    c.path(top, color="ink", width=1.2, fill="white")
    front = [at(0.58 + 0.28 * math.cos(t), 0.52 * math.sin(t)) for t in [math.pi * (-0.5 + i / 20) for i in range(21)]]
    c.path(front, color="ink", width=1.2, fill="white")
    c.circle(at(0.55, 0), 0.24 * s, color="ink", fill="ink", width=0.3)


def cube(c, view, a=(0, 0, 0), b=(1, 1, 1), colour="#6B7280", width=0.8, fill=None, hidden=True):
    """The twelve edges of a box from the corner a to the corner b. The three edges behind are dashed."""
    corners = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]

    def at(p):
        return view(tuple(a[m] + p[m] * (b[m] - a[m]) for m in range(3)))

    if fill:
        for face in (((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)), ((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)), ((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1))):
            c.path([at(p) for p in face], closed=True, color=None, fill=fill, layer=FILL)
    for p in corners:
        for m in range(3):
            if p[m] == 0:
                q = tuple(1 if t == m else p[t] for t in range(3))
                behind = (0, 1, 0) in (p, q)
                if behind and not hidden:
                    continue
                c.segment(at(p), at(q), color=colour, width=0.5 if behind else width, dash="dashed" if behind else "solid")


def _middles(n):
    """The places of a box in steps of half an edge that stand in the middle in n of the three directions."""
    return [(i, j, k) for i in range(3) for j in range(3) for k in range(3) if (i, j, k).count(1) == n]


PLACES = {"corners": _middles(0), "edges": _middles(1), "faces": _middles(2), "centre": _middles(3)}
assert [len(PLACES[k]) for k in ("corners", "faces", "edges", "centre")] == [8, 6, 12, 1]


def cell(c, view, lit=("corners", "faces", "edges", "centre"), r=(0.2, 0.3), kinds=None):
    """The box of rock salt with chloride on the corners. The places in lit have their full colour, the others are pale.
    view counts steps of half an edge from the middle of the box."""
    cube(c, view, (-1, -1, -1), (1, 1, 1))
    kinds = kinds or {"corners": False, "faces": False, "edges": True, "centre": True}
    items = [(view.depth(tuple(q - 1 for q in p)), name, p) for name in kinds for p in PLACES[name]]
    for _, name, p in sorted(items):
        plus = kinds[name]
        ion(c, *view(tuple(q - 1 for q in p)), plus, view.s * r[0 if plus else 1], pale=name not in lit, sign=name in lit)


__all__ = ["COPPER", "DARK", "FILL", "FLUORIDE", "LAMBDA", "LATE", "MAGNESIA", "MARK", "MINUS", "PAPER", "PLACES", "PLUS", "RAY", "RED", "SALT", "STEEL",
           "STRUT", "SYLVITE", "View", "along", "atom", "bars", "bragg", "cell", "colour", "cube", "curve", "dark", "eye", "film", "ion", "lamp", "layer", "page",
           "ph", "tint", "wave"]
