"""Shared by the figures of P5, Chapter 2: the states of a box and of a spring, the sum over a mixture, a shaded product, and
words on the page.

The length of the box is 1, so that a place runs from 0 to 1, and the density has the unit one over the length of the box.
Run the file by itself: it compares the integrals and the times with the numbers of the text.
"""

import math

from _p5 import (
    GREY,
    JUMP,
    LOST,
    RIGHT,
    SHAKE,
    STRUT,
    TURN,
    WRONG,
    atom,
    page,
    says,
    tint,
)
from chb.figlib import BACK, FULL, MARK, figure
from chb.figlib.physics import Frame

W = 2.54 * FULL                                    # the width of the page in centimetres
PLUS, MINUS = "#C2410C", "#1D4ED8"                 # areas and charges with plus and with minus; the sign stands beside them
UNIT = 6.62607015e-34 / (8 * 9.1093837139e-31 * 1e-18)     # the turns in a second of state 1 of a box of 1 nm for an electron
N = 200


def say(c, x, y, words, pos="right", color="ink", size="small", gap=0):
    """Words on the page that do not jump up or down with their letters."""
    c.text((x, y), words if words.startswith("$") else STRUT + words, pos=pos, color=color, size=size, gap=gap)


def box(n, x):
    """State n of the box from 0 to 1."""
    return math.sqrt(2) * math.sin(n * math.pi * x)


def mixed(a, b, x, phase):
    """The density of an equal mixture of states a and b, when the hand between them has turned by this angle."""
    return (box(a, x) ** 2 + box(b, x) ** 2) / 2 + box(a, x) * box(b, x) * math.cos(phase)


def area(f, n=2000):
    """The sum of f over the box in n strips."""
    return sum(f((k + 0.5) / n) for k in range(n)) / n


def step(a, b):
    """The integral of state a, the place and state b, as a part of the length of the box."""
    return area(lambda x: box(a, x) * (x - 0.5) * box(b, x))


def spring(v, q):
    """State v of the spring for the place q, by the ladder."""
    low, high = 0.0, math.pi ** -0.25 * math.exp(-q * q / 2)
    for k in range(v):
        low, high = high, math.sqrt(2 / (k + 1)) * q * high - math.sqrt(k / (k + 1)) * low
    return high


def shaded(c, f, g, x0, x1, n=N, line="ink", width=1.1):
    """The curve g in the frame f, with the area above the line in the colour of plus and below it in that of minus."""
    xs = [x0 + (x1 - x0) * k / n for k in range(n + 1)]
    for colour, keep in ((PLUS, lambda v: max(v, 0.0)), (MINUS, lambda v: min(v, 0.0))):
        c.path([f(x0, 0), *(f(x, keep(g(x))) for x in xs), f(x1, 0)], closed=True, color=colour, width=0, fill=tint(colour, 0.6), layer=BACK)
    c.path([f(x, g(x)) for x in xs], color=line, width=width)


def walls(c, f, low=True):
    """The two walls of the box and its floor in the frame f."""
    (x0, x1), (y0, y1) = f.xr, f.yr
    for x in (x0, x1):
        c.segment(f(x, y0), f(x, y1), width=1.6)
    if low:
        c.segment(f(x0, 0), f(x1, 0), color=GREY, width=0.6)


def hand(c, x, y, r, angle, colour="ink", face=True):
    """A clock hand that has turned by this angle to the right of twelve."""
    if face:
        c.circle((x, y), r, color=GREY, width=0.7)
    c.arrow((x, y), (x + 0.88 * r * math.sin(angle), y + 0.88 * r * math.cos(angle)), color=colour, width=1.3)


def check():
    for (a, b), value in {(1, 2): 0.18013, (1, 4): 0.01441, (1, 6): 0.00397, (2, 3): 0.19454, (3, 4): 0.19851, (1, 3): 0, (2, 4): 0, (1, 5): 0}.items():
        assert abs(abs(step(a, b)) - value) < 1e-5, (a, b, step(a, b))
    assert (round(1e15 / UNIT, 1), round(1e15 / UNIT / 4, 2), round(1e15 / UNIT / 3, 2)) == (11.0, 2.75, 3.67)


if __name__ == "__main__":
    check()

__all__ = [
    "BACK",
    "FULL",
    "GREY",
    "JUMP",
    "LOST",
    "MARK",
    "MINUS",
    "PLUS",
    "RIGHT",
    "SHAKE",
    "STRUT",
    "TURN",
    "UNIT",
    "WRONG",
    "Frame",
    "W",
    "area",
    "atom",
    "box",
    "figure",
    "hand",
    "math",
    "mixed",
    "page",
    "say",
    "says",
    "shaded",
    "spring",
    "step",
    "tint",
    "walls",
]
