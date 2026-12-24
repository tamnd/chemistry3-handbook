"""Shared by the figures of P6: the page in centimetres, the colours of the volume, and the small things that come back in
each chapter: a square of paper with its mark, a bead, a ladder of levels with its dots, a box, and the kinds of points.

A way, the number of ways, an energy, a store and a factor have one colour each on every page, and a letter, a sign or a
kind of line repeats the colour, so that a figure reads in grey too (docs/plan/volumes/P6.md, section 1).
"""

from chb.figlib import BACK, MARK, tint

WAY, MANY = "#1D4ED8", "#B45309"          # one way; all the ways of a count
ENERGY, STORE = "#BE123C", "#57606B"      # an energy with its arrow; the large store around the sample
FACTOR = "#0F6868"                        # the Boltzmann factor and each curve that comes from it
EVEN, ODD = "#1D4ED8", "#BE123C"          # the two kinds of hydrogen: a filled dot and an open ring
MEASURED = "#111827"                      # a number from an instrument
GREY = "#6B7280"
STRUT = r"\strut "                        # keeps the words of a row on one line


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def square(c, x, y, marked, a=0.42, colour=WAY):
    """A square of paper with its lower left corner at (x, y). A mark is a filled dot, no mark is an empty square."""
    c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, color=colour, width=0.8,
           fill=tint(colour, 0.80) if marked else "white")
    if marked:
        c.circle((x + a / 2, y + a / 2), 0.21 * a, color=colour, width=0.4, fill=colour, layer=MARK)


def bead(c, x, y, r=0.15, colour=WAY, light=False):
    """A bead or a molecule as a disc. light leaves the disc nearly white, for a second kind."""
    c.circle((x, y), r, color=colour, width=0.8, fill=tint(colour, 0.88) if light else colour, layer=MARK)


def ladder(c, x0, x1, y0, step, energies, counts=(), colour="ink", r=0.09):
    """Levels as lines from x0 to x1. The level with the energy e is at y0 + step * e, and counts gives its dots."""
    for e in energies:
        c.segment((x0, y0 + step * e), (x1, y0 + step * e), color=colour, width=1.0)
    for e, n in zip(energies, counts):
        for i in range(n):
            c.circle((x0 + (x1 - x0) * (i + 1) / (n + 1), y0 + step * e + r), r, color=WAY, width=0.4, fill=WAY, layer=MARK)


def box(c, x0, y0, x1, y1, fill=None, width=1.1):
    """A closed box, seen from the side. fill is a colour, and it is used as a light tint."""
    if fill:
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(fill, 0.86), layer=BACK)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, width=width)


def measured(c, points, colour=MEASURED, r=0.07):
    """Filled dots: somebody measured these."""
    for p in points:
        c.circle(p, r, color=colour, width=0.5, fill=colour, layer=MARK)


def invented(c, points, colour="ink", r=0.08):
    """Open rings: numbers that we made up. The figure has the word "invented" beside them."""
    for p in points:
        c.circle(p, r, color=colour, width=0.9, fill="white", layer=MARK)


__all__ = ["ENERGY", "EVEN", "FACTOR", "GREY", "MANY", "MEASURED", "ODD", "STORE", "STRUT", "WAY", "bead", "box", "invented",
           "ladder", "measured", "page", "square", "tint"]
