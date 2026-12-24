"""Shared by the figures of S15, Chapter 12: the sum of the cup, a line for numbers with bands on it, a display, a card, a tick and a cross.

A prediction is orange, a result is blue, and each of them has its name beside it. All lengths are in centimetres on the page, after page().
"""

from _s15 import MARK, STRUT

from chb.figlib import FILL, tint

M_SODA, M_GAS = 84.01, 44.01                       # g/mol: baking soda and carbon dioxide, one for one
N_A = 6.02e23
SAID, SEEN = "#B45309", "#1D4ED8"                  # what a sum foretells, and what a scale shows
WIDE = 13.46                                      # cm, the width of a full figure


def gas(m):
    """The grams of carbon dioxide from m grams of baking soda."""
    return m / M_SODA * M_GAS


def line(c, x0, x1, y, a, b, marks, digits=2, unit="g", more=0.25):
    """A line for the numbers from a at x0 to b at x1, with the marks and their numbers under it. Gives the function from a number to x."""
    def x_of(v):
        return x0 + (v - a) * (x1 - x0) / (b - a)

    c.path([(x0 - more, y), (x1 + more + 0.1, y)], width=1.0, arrow="->")
    for v in marks:
        c.segment((x_of(v), y - 0.09), (x_of(v), y + 0.09), width=0.8)
        c.text((x_of(v), y - 0.36), STRUT + f"{v:.{digits}f}")
    if unit:
        c.text((x1 + more + 0.2, y), STRUT + unit, pos="right")
    return x_of


def band(c, x0, x1, y, colour=MARK, h=0.36, mid=None):
    """A band from x0 to x1 with its middle at the height y, and a dot at mid."""
    c.path([(x0, y - h / 2), (x1, y - h / 2), (x1, y + h / 2), (x0, y + h / 2)], closed=True, color=colour, width=0.9, fill=tint(colour, 0.6), layer=FILL)
    if mid is not None:
        c.circle((mid, y), 0.06, color=colour, fill=colour, width=0.4)


def display(c, x, y, words, w=2.2, h=0.62, size=""):
    """The display of a calculator or a scale with its middle at (x, y)."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.06, width=0.9, fill=tint("ink", 0.9))
    c.text((x, y), STRUT + words, size=size)


def card(c, x0, y0, x1, y1, colour=MARK):
    """A sheet of paper or a card."""
    c.rounded_rect(x0, y0, x1, y1, 0.1, width=0.9, color=colour, fill=tint(colour, 0.94))


def lines(c, x, y, rows, step=0.46, **how):
    """Lines of words under each other, the first at the height y."""
    for k, t in enumerate(rows):
        c.text((x, y - step * k), STRUT + t, **how)


def tick(c, x, y, r=0.17):
    """A tick for a yes."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + r)], color=MARK, width=1.8)


def cross(c, x, y, r=0.14):
    """A cross for a no."""
    c.segment((x - r, y - r), (x + r, y + r), color="#B91C1C", width=1.8)
    c.segment((x - r, y + r), (x + r, y - r), color="#B91C1C", width=1.8)
