"""Shared by the figures of F5: the page in centimetres and the colours of the volume.

Raw data are grey, what a person or a program chose is blue, and what gets lost is orange with a cross. A letter, a pattern or a
kind of line repeats each colour, so that a figure reads in grey too. A measured point is a filled dot, a computed value is a
line, and an invented value is an open ring with the word "invented" (docs/plan/volumes/F5.md, section 1).
"""

from chb.figlib import tint

RAW, CHOSEN, LOST = "#6B7280", "#1D4ED8", "#B45309"
GOOD, BAD = "#0F6868", "#BE123C"          # a test that passes and one that fails, always with a word
STRUT = r"\strut "                        # keeps the words of a row on one line


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


__all__ = ["BAD", "CHOSEN", "GOOD", "LOST", "RAW", "STRUT", "page", "tint"]
