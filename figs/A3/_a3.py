"""Shared by the figures of A3: the page in centimetres, the colours of the volume, and the five boxes of an instrument.

    page(c, 5.35, 2.4)
    at = five(c, 0.2, 13.4, 2.6, lit=("detector",), names={"source": "room lamp"})
    model(c, 13.3, 0.3)                                      # the word for invented numbers

The analyte is blue, what disturbs is orange with hatching, and the blank is grey. Each has a second mark too, so that a
figure reads in grey: the analyte is a full circle, the disturbance is hatched, the blank is an open circle.
"""

from chb.figlib import tint

ANALYTE, DISTURB, BLANK = "#1D4ED8", "#B45309", "#6B7280"
RIGHT, WRONG = "#0F6868", "#BE123C"
GREY = "#6B7280"
STRUT = r"\strut "                       # keeps the words of a row on one line

# the five parts of each instrument in their usual order, and the colour of each on every page
PARTS = ("source", "sample", "selector", "detector", "number")
PART = {"source": "#A16207", "sample": "#1D4ED8", "selector": "#86198F", "detector": "#0F6868", "number": "#374151"}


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


def model(c, x, y, words="model", pos="left"):
    """The word "model" for a figure with invented numbers, with its right end at (x, y)."""
    c.text((x, y), STRUT + words, pos=pos, color="mutedtext", gap=0)


def hatch(c, x0, y0, x1, y1, colour=DISTURB, step=0.22, width=0.7):
    """A field with slanting lines: the second mark of what disturbs."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(colour, 0.85), color=colour, width=0.8)
    w, h, k = x1 - x0, y1 - y0, step
    while k < w + h:
        c.segment((x0 + max(0, k - h), y0 + min(k, h)), (x0 + min(k, w), y0 + max(0, k - w)), color=colour, width=width)
        k += step


def dot(c, x, y, what="analyte", r=0.12):
    """One particle: the analyte is full, a blank is open, and what disturbs is a square with a line."""
    if what == "analyte":
        c.circle((x, y), r, fill=ANALYTE, color=ANALYTE, width=0.6)
    elif what == "blank":
        c.circle((x, y), r, fill="white", color=BLANK, width=1.2)
    elif what == "disturbance":
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=tint(DISTURB, 0.7), color=DISTURB, width=1.0)
        c.segment((x - r, y - r), (x + r, y + r), color=DISTURB, width=0.8)
    else:
        raise ValueError(f"{what} is not analyte, blank or disturbance")


def five(c, x0, x1, y, lit=(), names=None, order=PARTS, h=1.0, gap=0.42, arrows=True):
    """The five parts of an instrument in a row from x0 to x1 with their middle at y. order is another order, or fewer parts.
    lit are the parts in full colour; without it all have their colour. names gives the words of an instrument under the
    names of its parts, as {"source": "flame"}, one line or a list of lines. Gives the middle of each box by its part."""
    names = names or {}
    for p in (*order, *lit, *names):
        if p not in PART:
            raise ValueError(f"{p} is not one of {', '.join(PARTS)}")
    w, at = (x1 - x0 - gap * (len(order) - 1)) / len(order), {}
    for k, p in enumerate(order):
        a, ink = x0 + k * (w + gap), PART[p] if not lit or p in lit else GREY
        c.rounded_rect(a, y - h / 2, a + w, y + h / 2, 0.12, color=ink, width=1.6 if p in lit else 0.9, fill=tint(ink, 0.8 if p in lit else 0.92))
        c.text((a + w / 2, y), STRUT + p, color=ink if not lit or p in lit else "mutedtext")
        words = names.get(p, ())
        for j, t in enumerate([words] if isinstance(words, str) else words):
            c.text((a + w / 2, y - h / 2 - 0.3 - 0.4 * j), STRUT + t)
        if k and arrows:
            c.arrow((a - gap + 0.05, y), (a - 0.05, y), color="ink", width=0.9)
        at[p] = (a + w / 2, y)
    return at


__all__ = ["ANALYTE", "BLANK", "DISTURB", "GREY", "PART", "PARTS", "RIGHT", "STRUT", "WRONG", "cross", "dot", "five", "hatch", "hook", "model", "page", "tint"]
