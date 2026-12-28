"""Shared by the figures of Q2, Chapter 6: the page in centimetres, the colours, the three marks, bars in parts, a table with ruled
lines, stairs and small molecules. The numbers come from `_q2_06_numbers.py`, and an `assert` compares them with the text.

A filled circle is measured, an open circle is computed here, a triangle is computed by others. Flying, turning and shaking have one
colour each on every page, and a pattern repeats it: plain, oblique lines, dots.
"""

import numpy as np
from math import cos, exp, log, log10, pi, radians, sin, sqrt

import _q2_06_numbers as num
from chb.figlib import BACK, FILL, FULL, MARK, elements, figure, models, molecules, tint
from chb.figlib import physics as pl

R, ROOM = num.R, num.ROOM
MEASURED, GREY = "#111827", "#6B7280"
HF, GRADIENT, HYBRID, WAVEFUNCTION = "#6B7280", "#15803D", "#1D4ED8", "#BE123C"       # the colours of the volume for the methods
FLY, TURN, SHAKE = "#0F6868", "#B45309", "#7C3AED"
SMALL = "footnotesize"


def page(c, height, width=FULL):
    """The canvas in centimetres, with the lower left corner at (0, 0)."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, s, pos="center", color="ink", step=0.42, **kw):
    """Words at (x, y). A list gives lines, one under the other, with the first at y."""
    for i, row in enumerate([s] if isinstance(s, str) else s):
        c.text((x, y - step * i), row, pos=pos, color=color, **kw)


def rect(c, x0, y0, x1, y1, color="ink", fill=None, width=0.8, k=0.8, layer=None):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=color, width=width, fill=tint(fill, k) if fill else None,
           **({} if layer is None else {"layer": layer}))


def pattern(c, x0, y0, x1, y1, color):
    """Oblique lines for the turning and dots for the shaking."""
    if color == TURN:
        h, x = y1 - y0, x0 - (y1 - y0) + 0.08
        while x < x1:
            a, b = max(x, x0), min(x + h, x1)
            if b - a > 0.02:
                c.segment((a, y0 + a - x), (b, y0 + b - x), color=color, width=0.5, layer=FILL)
            x += 0.16
    if color == SHAKE:
        nx, ny = int((x1 - x0) / 0.17), int((y1 - y0) / 0.17)
        for i in range(nx):
            for j in range(ny):
                c.circle((x0 + (x1 - x0) * (i + 0.5) / nx, y0 + (y1 - y0) * (j + 0.5) / ny), 0.022, n=8, color=None, fill=color, layer=FILL)


def part(c, x0, y0, x1, y1, color, k=0.7):
    """One part of a bar, with its colour and its pattern."""
    rect(c, x0, y0, x1, y1, color=color, fill=color, k=k, width=0.6, layer=FILL)
    pattern(c, x0, y0, x1, y1, color)


def key(c, x, y, items, step=2.6):
    """The names of the parts in a row, each behind a small field."""
    for i, (s, color) in enumerate(items):
        part(c, x + step * i, y - 0.14, x + step * i + 0.4, y + 0.14, color)
        words(c, x + step * i + 0.52, y, s, pos="right", color=color)


def lifted(c, x, y, s, color="ink", w=0.42):
    """A number on a bar, with white paper behind it."""
    rect(c, x - w, y - 0.18, x + w, y + 0.18, color=None, fill="#FFFFFF", k=0.0, width=0.0, layer=MARK)
    c.text((x, y), s, pos="center", color=color, size=SMALL)


def graph(c, where, xr, yr, xt, yt, xname, yname, over=0.18, low=0.8, high=0.45, **kw):
    """A frame with its axes. The name of the upright axis stands over it, the other one under the middle."""
    f = pl.Frame(c, xr, yr, box=where)
    f.axes("", "", xticks=xt, yticks=yt, over=over, **kw)
    if xname:
        words(c, (where[0] + where[2]) / 2, where[1] - low, xname)
    if yname:
        words(c, where[0] - 0.35, where[3] + high, yname, pos="right")
    return f


def filled(c, p, color=MEASURED, r=0.085):
    """Measured."""
    c.circle(p, r, color=color, width=0.6, fill=color, layer=MARK)


def ring(c, p, color=HYBRID, r=0.095):
    """Computed here."""
    c.circle(p, r, color=color, width=1.2, fill="white", layer=MARK)


def triangle(c, p, color="ink", r=0.13):
    """Computed by others."""
    c.path([(p[0] + r * cos(radians(a)), p[1] + r * sin(radians(a))) for a in (90, 210, 330)], closed=True, color=color, width=1.0,
           fill="white", layer=MARK)


def table(c, x, y, widths, head, rows, height=0.56, left=1, colours=None, head_lines=1):
    """A table with its upper left corner at (x, y). The first `left` columns begin at their left edge, and the others end at their right
    one. colours maps (row, column) to a colour, with -1 for a whole row."""
    colours, edges = colours or {}, [x]
    for w in widths:
        edges.append(edges[-1] + w)
    c.segment((x, y), (edges[-1], y), width=1.1)
    top = y - 0.34
    for j, s in enumerate(head):
        put = (edges[j] + 0.08, "right") if j < left else (edges[j + 1] - 0.08, "left")
        words(c, put[0], top, s, pos=put[1], step=0.4, color=GREY)
    y1 = y - 0.28 - 0.4 * head_lines
    c.segment((x, y1), (edges[-1], y1), width=0.7)
    for i, row in enumerate(rows):
        yy = y1 - height * (i + 0.5)
        for j, s in enumerate(row):
            put = (edges[j] + 0.08, "right") if j < left else (edges[j + 1] - 0.08, "left")
            if s:
                words(c, put[0], yy, s, pos=put[1], color=colours.get((i, j), colours.get((i, -1), "ink")))
    y2 = y1 - height * len(rows)
    c.segment((x, y2), (edges[-1], y2), width=1.1)
    return edges, y1, y2


def stair(c, x0, x1, y0, y1, color, up=None, width=1.1):
    """One step from the height y0 to y1, as a field with an arrow in it."""
    rect(c, x0, min(y0, y1), x1, max(y0, y1), color=color, fill=color, k=0.86, width=0.6, layer=BACK)
    if abs(y1 - y0) > 0.25:
        c.arrow(((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1), color=color, width=width)


def spring(c, p, q, turns=5, high=0.12, color="ink", width=0.9):
    (x0, y0), (x1, y1) = p, q
    d = sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    pts = [p]
    for i in range(2 * turns):
        s, h = d * (i + 0.5) / (2 * turns), high * (1 if i % 2 else -1)
        pts.append((x0 + s * ux - h * uy, y0 + s * uy + h * ux))
    c.path([*pts, q], color=color, width=width)


def arc(c, x, y, r, a0, a1, color="ink", width=1.1, n=40, flat=1.0, arrow="->"):
    """An arc about (x, y) from the angle a0 to a1 in degrees. flat presses it, so that it looks like a circle seen from the side."""
    c.path([(x + r * cos(radians(a0 + (a1 - a0) * i / n)), y + flat * r * sin(radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)],
           color=color, width=width, arrow=arrow)


def two(c, x, y, a="N", b="N", turn=0.0, r=0.27, show="symbol"):
    """A molecule of two atoms with its middle at (x, y)."""
    dx, dy = 0.82 * r * cos(radians(turn)), 0.82 * r * sin(radians(turn))
    for s, k in ((a, -1), (b, 1)):
        elements.atom(c, (x + k * dx, y + k * dy), s, r=r * (0.8 if s == "H" else 1.0), show=show)


PAIRS = {"carbon-monoxide": ("C", "O", 1.128), "nitrogen": ("N", "N", 1.098), "hydrogen": ("H", "H", 0.741)}   # angstroms, refs/huberherzberg2026


def solid(c, name, x, y, scale=0.8, turn=0.0, tilt=0.0, xyz=None, **kw):
    """A molecule of structures/ in space, with its middle at (x, y). The three molecules of two atoms are drawn from their distance."""
    if name in PAIRS:
        a, b, d = PAIRS[name]
        c.fixed = 1.0
        dx, dy = scale * d / 2 * cos(radians(20)), scale * d / 2 * sin(radians(20))
        for h in ((0,) if a == "H" else (-1, 0, 1)):                                     # one line for H2, three for CO and N2
            u, v = -h * 0.2 * scale * sin(radians(20)), h * 0.2 * scale * cos(radians(20))
            c.segment((x - dx + u, y - dy + v), (x + dx + u, y + dy + v), width=1.1, layer=FILL)
        for s, k in ((a, -1), (b, 1)):
            r = scale * models.radius(s)
            elements.atom(c, (x + k * dx, y + k * dy), s, r=r, show="symbol" if r >= models.LETTER else "none")
        return
    models.molecule(c, molecules.structure(f"structures/{name}.yaml"), turn=turn, tilt=tilt, scale=scale, at=(x, y), xyz=xyz, **kw)


def gauche(angle=120.0):
    """The places of butane after a turn about the middle bond of the straight shape."""
    _, places = models.mo.solid(molecules.structure("structures/butane.yaml"))
    p = np.asarray(places, float)
    a = p[1]
    u = (p[2] - a) / np.linalg.norm(p[2] - a)
    t = radians(angle)
    out = p.copy()
    for i in (3, 9, 10, 11, 12, 13):
        v = p[i] - a
        out[i] = a + v * cos(t) + np.cross(u, v) * sin(t) + u * (u @ v) * (1 - cos(t))
    return out


__all__ = ["BACK", "FILL", "FLY", "FULL", "GRADIENT", "GREY", "HF", "HYBRID", "MARK", "MEASURED", "R", "ROOM", "SHAKE", "SMALL", "TURN",
           "WAVEFUNCTION", "arc", "cos", "elements", "exp", "figure", "filled", "gauche", "graph", "key", "lifted", "log", "log10", "models", "molecules",
           "num", "page", "part", "pattern", "pi", "pl", "radians", "rect", "ring", "sin", "solid", "spring", "sqrt", "stair", "table", "tint",
           "triangle", "two", "words"]
