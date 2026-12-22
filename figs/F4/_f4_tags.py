"""Shared by the figures of F4: words cut into parts, each part a tag with a note under it, and the page in centimetres.

A tag is a box with a part of a name or of a formula in it. Tags that touch belong to one word. The colour says what the
part does, and the note says it in words, so that the figure reads in grey too.
"""

from chb.figlib import tint

PLUS, MINUS = "#1D4ED8", "#BE123C"       # what belongs to the positive and to the negative ion
MARK, COUNT = "#0F6868", "#B45309"       # a rule or a result; a count or a number
STRUT = r"\strut "                       # keeps the words of a row on one line
H = 0.62                                 # the height of a tag, in cm


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def tag(c, x, y, words, w, colour=None, math=False, note="", h=H, low=0.0, above=False):
    """A tag with its left lower corner at (x, y) and the width w. Gives the x of its right side."""
    c.rounded_rect(x, y, x + w, y + h, 0.08, width=0.8, fill=tint(colour, 0.84) if colour else "white", color=colour or "muted")
    c.label((x + w / 2, y + h / 2), words if math else STRUT + words, pos="center", math=math)
    if note:
        c.text((x + w / 2, y + h + 0.24 + low if above else y - 0.26 - low), note, color=colour or "mutedtext")
    return x + w


def word(c, x, y, parts, h=H, gap=0.0):
    """Tags in a row: each part is (words, width, colour, note) or with True at the end for math. Gives the right end."""
    for words, w, colour, note, *math in parts:
        x = tag(c, x, y, words, w, colour, bool(math and math[0]), note, h=h) + gap
    return x - gap


def cross(c, x, y, r=0.16, colour="#BE123C", width=1.6):
    """The mark of a wrong form."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour="#0F6868", width=1.8):
    """The mark of a right form."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


__all__ = ["COUNT", "H", "MARK", "MINUS", "PLUS", "STRUT", "cross", "hook", "page", "tag", "tint", "word"]
