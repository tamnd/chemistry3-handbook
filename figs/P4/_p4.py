"""Shared by the figures of P4: the page in centimetres and the colours of the volume.

What is used up, what forms and the hidden substance between them have one colour each on every page, and a letter or a kind
of line repeats the colour, so that a figure reads in grey too. A measured point is a filled dot, a computed value is a line,
and an invented value is an open ring with the word "invented" (docs/plan/volumes/P4.md, section 1).
"""

from chb.figlib import tint

USED, FORMED, HIDDEN = "#1D4ED8", "#B45309", "#86198F"
FORWARD, BACK = "#0F6868", "#BE123C"      # a step and its way back
GREY = "#6B7280"
STRUT = r"\strut "                        # keeps the words of a row on one line


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


__all__ = ["BACK", "FORMED", "FORWARD", "GREY", "HIDDEN", "STRUT", "USED", "page", "tint"]
