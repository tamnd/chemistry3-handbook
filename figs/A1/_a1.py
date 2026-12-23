"""Shared by the figures of A1: the page in centimetres, the colours of the volume, the marks for right and wrong, and the
strip of the seven verbs that stands at the top of each chapter.

The analyte, the titrant, the product, the indicator and the matrix have one colour each on every page. A letter or a
pattern repeats each colour, so that a figure reads in grey too.
"""

from chb.figlib import tint

ANALYTE, TITRANT, PRODUCT, INDICATOR, MATRIX = "#1D4ED8", "#B45309", "#0F6868", "#86198F", "#6B7280"
RIGHT, WRONG = "#0F6868", "#BE123C"
GREY = "#6B7280"
STRUT = r"\strut "                       # keeps the words of a row on one line
VERBS = ("ask", "sample", "prepare", "separate", "measure", "compare", "tell")


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def cross(c, x, y, r=0.16, colour=WRONG, width=1.6):
    """The mark of a wrong thing."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=1.8):
    """The mark of a right thing."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


def strip(c, x0, x1, y, lit=(), h=0.62, colour=ANALYTE, broken=()):
    """The seven verbs of an analysis as seven fields from x0 to x1 with their middle at the height y. lit are the verbs in
    colour, broken the verbs with a cross. Gives the x of the middle of each field."""
    for v in (*lit, *broken):
        if v not in VERBS:
            raise ValueError(f"{v} is not one of the seven verbs")
    step, tip, at = (x1 - x0) / 7, 0.22, {}
    for k, v in enumerate(VERBS):
        a, b, on = x0 + k * step + 0.03, x0 + (k + 1) * step - 0.03, v in lit
        ink = WRONG if v in broken else colour if on else GREY
        way = [(a, y - h / 2), (b, y - h / 2), (b + tip, y), (b, y + h / 2), (a, y + h / 2), (a + tip, y)]
        c.polygon(way, color=ink, width=1.5 if on or v in broken else 0.7, fill=tint(ink, 0.8 if on or v in broken else 0.94))
        at[v] = (a + b + tip) / 2
        c.text((at[v], y), STRUT + v, color=ink if on or v in broken else "ink")
        if v in broken:
            cross(c, at[v], y + h / 2 + 0.25, 0.13)
    return at


__all__ = ["ANALYTE", "GREY", "INDICATOR", "MATRIX", "PRODUCT", "RIGHT", "STRUT", "TITRANT", "VERBS", "WRONG", "cross", "hook",
           "page", "strip", "tint"]
