"""Shared by the figures of Q1: the page in centimetres and the colours of the volume.

The two signs of a wave function are blue and orange, and a letter or a hatching repeats them, so that a figure reads in grey too.
A nucleus is dark, an energy that has to be paid is red and an energy that is gained is green. A measured point is a filled dot,
a computed value is a line, and a value of a trial function is a dashed line (docs/plan/volumes/Q1.md, section 1).
"""

from chb.figlib import tint

PLUS, MINUS = "#1D4ED8", "#B45309"        # the two signs of a function, not charges
KINETIC, POTENTIAL, TOTAL = "#BE123C", "#0F6868", "#111827"   # the cost of room, the pull, and their sum
SQUARE = "#6D28D9"                        # the square of a function: density and chance
GREY = "#6B7280"
STRUT = r"\strut "                        # keeps the words of a row on one line


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


__all__ = ["GREY", "KINETIC", "MINUS", "PLUS", "POTENTIAL", "SQUARE", "STRUT", "TOTAL", "page", "tint"]
