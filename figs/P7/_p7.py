"""Shared by the figures of P7: the page in centimetres, the colours of the volume, and the small things that come back in
each chapter: an electron, an ion, a plate of metal, a liquid, a box, and the three kinds of points.

The oxidized form, the reduced form, metal and water have one colour each on every page, and a letter, a sign or a kind of
line repeats the colour, so that a figure reads in grey too (docs/plan/volumes/P7.md, section 1).
"""

from chb.figlib import BACK, MARK, tint
from chb.figlib import elements as el

OXIDIZED, REDUCED = "#B45309", "#86198F"      # the two forms of a couple: a solid line and a dashed line
METAL, WATER = "#57606B", "#1F6FB8"           # water is used only as a light tint
COPPER, ZINC = el.colour("Cu"), "#8895A1"     # as in P2, Chapter 11
ELECTRON = "#0F6868"                          # in a picture of particles: electrons, and nothing else
CATION, ANION = "#BE123C", "#1D4ED8"          # an ion when its charge is the point
GREY = "#6B7280"
STRUT = r"\strut "                            # keeps the words of a row on one line


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def _minus(c, x, y, r, colour):
    c.segment((x - 0.5 * r, y), (x + 0.5 * r, y), color=colour, width=0.9, layer=MARK)


def electron(c, x, y, r=0.12):
    """One electron: a teal dot with its minus sign."""
    c.circle((x, y), r, color=ELECTRON, width=0.4, fill=ELECTRON, layer=MARK)
    _minus(c, x, y, r, "white")


def ion(c, x, y, sign, r=0.16, light=False, name=""):
    """One ion as a disc with its sign: sign is 1 or -1. light leaves the disc nearly white. name stands under the disc."""
    if sign not in (1, -1):
        raise ValueError("the sign of an ion is 1 or -1")
    ink = CATION if sign > 0 else ANION
    c.circle((x, y), r, color=ink, width=0.8, fill=tint(ink, 0.85) if light else ink, layer=MARK)
    pen = ink if light else "white"
    _minus(c, x, y, r, pen)
    if sign > 0:
        c.segment((x, y - 0.5 * r), (x, y + 0.5 * r), color=pen, width=0.9, layer=MARK)
    if name:
        c.text((x, y - r), STRUT + name, pos="below", color=ink, gap=1)


def plate(c, x0, y0, x1, y1, colour=METAL):
    """A strip or a plate of metal, seen from the side."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, width=0.7, fill=tint(colour, 0.15))


def liquid(c, x0, y0, x1, y1, k=0.86):
    """Water or a solution, with its surface."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(WATER, k), layer=BACK)
    c.segment((x0, y1), (x1, y1), color=WATER, width=0.7)


def vessel(c, x0, y0, x1, y1):
    """An open box or a glass, seen from the side."""
    c.path([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], width=1.1)


def meter(c, x, y, r=0.42, letter="V"):
    """A meter in a line of wire: a ring with the letter of its unit."""
    c.circle((x, y), r, width=1.0, fill="white", layer=MARK)
    c.text((x, y), letter, layer=MARK)


def measured(c, points, colour="ink", r=0.07):
    """Filled dots: somebody measured these."""
    for p in points:
        c.circle(p, r, color=colour, width=0.5, fill=colour, layer=MARK)


def invented(c, points, colour="ink", r=0.08):
    """Open rings: numbers that we made up. The figure has the word "invented" beside them."""
    for p in points:
        c.circle(p, r, color=colour, width=0.9, fill="white", layer=MARK)


__all__ = ["ANION", "CATION", "COPPER", "ELECTRON", "GREY", "METAL", "OXIDIZED", "REDUCED", "STRUT", "WATER", "ZINC", "electron",
           "invented", "ion", "liquid", "measured", "meter", "page", "plate", "tint", "vessel"]
