"""Shared by the figures of P3: the page in centimetres and the colours of the volume.

Heat, work, entropy and the Gibbs energy have one colour each on every page, and a letter or a word repeats the colour, so
that a figure reads in grey too.
"""

from chb.figlib import tint

HEAT, WORK, ENTROPY, GIBBS = "#BE123C", "#1D4ED8", "#86198F", "#0F6868"
MATTER, STOCK = "#B45309", "#374151"      # a substance that crosses a border; what a system has
GREY = "#6B7280"
STRUT = r"\strut "                        # keeps the words of a row on one line


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


__all__ = ["ENTROPY", "GIBBS", "GREY", "HEAT", "MATTER", "STOCK", "STRUT", "WORK", "page", "tint"]
