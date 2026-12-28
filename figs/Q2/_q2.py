"""Shared by the figures of Q2: the page in centimetres, the colours of the methods and the three marks of a number.

A colour stands for a kind of method (docs/plan/volumes/Q2.md, section 1): Hartree-Fock grey, a functional of the density and its slope
green, a hybrid functional blue, a wave function red, a force field or a fitted method orange, a measured value black. A measured value
is a filled circle, a value that we computed an open circle, a value that others computed a triangle.
"""

from chb.figlib import BACK, tint
from chb.figlib import physics as pl

MEASURED, HF, SLOPE, HYBRID, WAVE, FORCE = "#111827", "#6B7280", "#166534", "#1D4ED8", "#BE123C", "#B45309"
INK, GOOD, BAD = "#111827", "#166534", "#BE123C"
STRUT = r"\strut "                        # keeps the words of a row on one line


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def lines(c, x, y, *words, step=0.42, pos="center", gap=0, **kw):
    """Some lines of words under each other. The first one is at the height y."""
    for i, w in enumerate(words):
        c.text((x, y - i * step), STRUT + w, pos=pos, gap=gap, **kw)


def card(c, x0, y0, x1, y1, color="muted", fill="white", r=0.12, width=0.7, dash="solid"):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, dash=dash, layer=BACK)


def box(c, x0, y0, x1, y1, *words, color=INK, k=0.9, step=0.42, **kw):
    """A tinted box with its words in the middle."""
    card(c, x0, y0, x1, y1, color=color, fill=tint(color, k), width=1.0)
    lines(c, (x0 + x1) / 2, (y0 + y1) / 2 + step * (len(words) - 1) / 2, *words, step=step, **kw)


def bar(c, x0, y0, x1, y1, color, k=0.55, width=0.8, dash="solid"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=tint(color, k), width=width, dash=dash)


def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


def measured(c, p, color=MEASURED, r=2.2):
    c.point(p, color=color, r=r)


def computed(c, p, color, r=2.2):
    c.point(p, color=color, hollow=True, r=r)


def by_others(c, p, color, r=0.11):
    x, y = p
    c.polygon([(x - r, y - 0.7 * r), (x + r, y - 0.7 * r), (x, y + r)], color=color, fill="white", width=1.0)


def num(v, digits=2, sign=False):
    """A number with the minus sign of the book."""
    s = f"{v:+.{digits}f}" if sign else f"{v:.{digits}f}"
    return s.replace("-", "−")


__all__ = ["BAD", "BACK", "FORCE", "GOOD", "HF", "HYBRID", "INK", "MEASURED", "SLOPE", "STRUT", "WAVE", "bar", "box", "by_others", "card",
           "computed", "frame", "lines", "measured", "num", "page", "pl", "tint"]
