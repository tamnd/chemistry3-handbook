"""Shared by the figures of T1: the page in centimetres, the colours of the volume, and the four kinds of arrow.

What flows has one colour on every page, and the arrow repeats it, so that a figure reads in grey too (docs/plan/volumes/T1.md,
section 1): mass is blue-grey with a plain arrow, energy is red with a wavy arrow, what goes round again is violet with a
double head, and what leaves for good is ochre with a bar at its end. The dotted line of an account is orange.
"""

import math

from chb.figlib import BACK, FILL, LABEL, MAIN, MARK, tint

MASS, ENERGY, ROUND, GONE = "#465B73", "#B91C1C", "#6D28D9", "#8F5B00"
LINE = "#D9480F"                              # the dotted line round a part of the world, and nothing else
WATER, SUGAR, FIBRE, MUD = "#1F6FB8", "#9D174D", "#4D7C0F", "#6B3F1D"     # the four threads of a sugar mill
GREY = "#6B7280"
COLOUR = {"mass": MASS, "energy": ENERGY, "round": ROUND, "gone": GONE}
STRUT = r"\strut "                            # keeps the words of a row on one line


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, lines, pos="center", colour="ink", line=0.4, **kw):
    """One line or a list of lines, with the middle of the block at (x, y). A line that starts with $ is math."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    for k, t in enumerate(lines):
        c.text((x, y + line * ((len(lines) - 1) / 2 - k)), t if t.startswith("$") else STRUT + t, pos=pos, color=colour, **kw)


def _wave(p, q, size=0.07, length=0.34):
    """The points of a wavy way from p to q. The last part is straight, for the tip."""
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    end = max(d - 0.2, 0.0)
    n = max(int(end / length), 1)
    out = [p]
    for i in range(1, 12 * n):
        s = end * i / (12 * n)
        t = size * math.sin(2 * math.pi * n * s / end)
        out.append((p[0] + s * u[0] - t * u[1], p[1] + s * u[1] + t * u[0]))
    return [*out, (p[0] + end * u[0], p[1] + end * u[1]), q]


def arrow(c, points, kind="mass", colour=None, width=1.1, dash="solid"):
    """An arrow through the points. kind is mass, energy, round or gone. colour gives another colour with the same mark."""
    ink = colour or COLOUR[kind]
    pts = [tuple(p) for p in points]
    p, q = pts[-2], pts[-1]
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    if kind == "energy":
        pts = [*pts[:-2], *_wave(p, q)]
    c.path(pts, color=ink, width=width, dash=dash, arrow="->")
    if kind == "round":
        back = (q[0] - 0.13 * u[0], q[1] - 0.13 * u[1])
        c.path([(back[0] - 0.05 * u[0], back[1] - 0.05 * u[1]), back], color=ink, width=width, arrow="->")
    if kind == "gone":
        c.segment((q[0] - 0.15 * u[1], q[1] + 0.15 * u[0]), (q[0] + 0.15 * u[1], q[1] - 0.15 * u[0]), color=ink, width=1.6)


def dotted(c, points):
    """The line of an account: closed, dotted, orange, over everything but the words."""
    c.path(points, closed=True, color=LINE, width=1.7, dash="dotted", layer=MARK)


def dotted_box(c, x0, y0, x1, y1, r=0.25):
    """The line of an account as a box with round corners."""
    c.rounded_rect(x0, y0, x1, y1, r, color=LINE, width=1.7, dash="dotted", layer=MARK)


__all__ = ["BACK", "COLOUR", "ENERGY", "FIBRE", "FILL", "GONE", "GREY", "LABEL", "LINE", "MAIN", "MARK", "MASS", "MUD", "ROUND",
           "STRUT", "SUGAR", "WATER", "arrow", "dotted", "dotted_box", "page", "tint", "words"]
