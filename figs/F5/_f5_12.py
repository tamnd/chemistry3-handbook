"""Shared by the figures of F5, Chapter 12: a sum for a CAS number, a pair of axes in centimetres, computers and sheets.

The numbers in the pictures are worked out here in Python and not taken from the Go programs, so that a picture and a listing
are two ways to the same answer.
"""

from _f5 import BAD, CHOSEN, GOOD, LOST, RAW, STRUT, page, tint
from _f5_01 import FINE, PAPER, PITCH, card, cross, lines, row, strip, tick, tt

from chb.figlib import BACK, FILL

AVOGADRO = 0.602214076                                     # the constant times 10 to the minus 24
VOLUME, WATER = 129.171, 18.015                            # the cell of ice in Å³, and g/mol


def places(digits):
    """The products of the check sum, from the left: (place, digit)."""
    return [(len(digits) - k, int(d)) for k, d in enumerate(digits)]


def last_digit(number):
    """The sum of a CAS number, the digit that it needs at its end, and the one that stands there."""
    a, b, end = number.split("-")
    total = sum(p * d for p, d in places(a + b))
    return total, total % 10, int(end)


def density(units, mass, volume):
    return units * mass / (AVOGADRO * volume)


class Frame:
    """A pair of axes. The lower left corner is at (x, y), and w and h are the sizes, all in cm."""

    def __init__(self, c, x, y, w, h, xs, ys):
        self.c, self.x, self.y, self.w, self.h, self.xs, self.ys = c, x, y, w, h, xs, ys
        c.path([(x, y + h), (x, y), (x + w, y)], color="ink", width=1.0)

    def at(self, a, b):
        (x0, x1), (y0, y1) = self.xs, self.ys
        return self.x + self.w * (a - x0) / (x1 - x0), self.y + self.h * (b - y0) / (y1 - y0)

    def bottom(self, values, words=None, name=""):
        for k, v in enumerate(values):
            px, _ = self.at(v, self.ys[0])
            self.c.segment((px, self.y), (px, self.y - 0.1), color="ink", width=0.9)
            self.c.text((px, self.y - 0.36), STRUT + (words[k] if words else str(v)), size=FINE)
        if name:
            self.c.text((self.x + self.w / 2, self.y - 0.85), STRUT + name)

    def left(self, values, words=None, name="", grid=True):
        for k, v in enumerate(values):
            _, py = self.at(self.xs[0], v)
            if grid and v != self.ys[0]:
                self.c.path([(self.x, py), (self.x + self.w, py)], color="light", width=0.7, layer=BACK)
            self.c.segment((self.x - 0.1, py), (self.x, py), color="ink", width=0.9)
            self.c.text((self.x - 0.2, py), STRUT + (words[k] if words else str(v)), pos="left", gap=0, size=FINE)
        if name:
            self.c.text((self.x - 0.1, self.y + self.h + 0.35), STRUT + name, pos="right", gap=0)


def box(c, x0, y0, x1, y1, color="ink", fill="white", width=1.0, dash="solid"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=color, width=width, fill=fill, dash=dash, layer=FILL)


def computer(c, x, y, w=2.6, h=1.7, color="ink"):
    """A screen on a foot. (x, y) is the middle of the foot. Gives the middle of the screen."""
    c.rounded_rect(x - w / 2, y + 0.4, x + w / 2, y + 0.4 + h, 0.12, color=color, width=1.2, fill="#F8FAFC", layer=FILL)
    c.polygon([(x - 0.2, y + 0.12), (x + 0.2, y + 0.12), (x + 0.2, y + 0.4), (x - 0.2, y + 0.4)], fill="#CBD5E1", color=color, width=0.8)
    c.segment((x - 0.7, y + 0.12), (x + 0.7, y + 0.12), color=color, width=1.4)
    return x, y + 0.4 + h / 2


def sheet(c, x, y, w=1.5, h=1.9, color="ink", k=4):
    """A sheet of a journal with lines for the words. (x, y) is its lower left corner."""
    box(c, x, y, x + w, y + h, color=color)
    for i in range(k):
        yy = y + h - 0.35 - i * (h - 0.6) / max(k - 1, 1)
        c.segment((x + 0.2, yy), (x + w - 0.2 - 0.25 * (i % 2), yy), color="muted", width=1.2)


def head(c, x0, y0, x1, y1, words, good, dy=0.45):
    """A card with a tick or a cross and a name in the colour of its answer."""
    colour = GOOD if good else BAD
    card(c, x0, y0, x1, y1, color=colour, width=1.2)
    (tick if good else cross)(c, x0 + 0.42, y1 - dy)
    c.text((x0 + 0.8, y1 - dy), STRUT + words, pos="right", gap=0, color=colour)


def dot(c, p, r=0.09, color="ink", ring=False):
    c.circle(p, r, color=color, width=1.4 if ring else 0.7, fill="white" if ring else color)


assert last_digit("7732-18-5") == (105, 5, 5) and last_digit("7732-81-5") == (112, 2, 5)
assert f"{density(4, WATER, VOLUME):.3f}" == "0.926"

__all__ = ["AVOGADRO", "BACK", "BAD", "CHOSEN", "FILL", "FINE", "Frame", "GOOD", "LOST", "PAPER", "PITCH", "RAW", "STRUT", "VOLUME", "WATER",
           "box", "card", "computer", "cross", "density", "dot", "head", "last_digit", "lines", "page", "places", "row", "sheet", "strip",
           "tick", "tint", "tt"]
