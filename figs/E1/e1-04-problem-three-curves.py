"""E1, Chapter 4, fig:sun-problem-curves. Problem: the absorbance of a film with one of four invented filters."""

import math

from _e1_04 import AMBER, OCR, UVA, UVB, page, say

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def p(w):
    return 1.6 * math.exp(-(((w - 305) / 28) ** 2))


def q(w):
    return 1.2 * math.exp(-(((w - 355) / 30) ** 2))


def r(w):
    return 1.0 * math.exp(-(((w - 285) / 18) ** 2))


def s(w):
    return 0.6 / (1 + math.exp((w - 380) / 3.5))


assert max(range(280, 401), key=q) == 355 and p(355) < 0.07 and r(355) < 0.001
assert abs(p(332) - q(332)) < 0.1 and round(s(340), 2) == 0.6


@figure("e1-04-problem-three-curves", size=(FULL, 2.7), kind="graph",
        alt="Absorbance from 280 to 400 nm of films with one of four invented filters. P has a peak of 1.6 at 305 nm and ends near 355 nm. Q has a peak of 1.2 at 355 nm. R has a peak of 1.0 at 285 nm. "
            "S is flat at 0.6 up to 365 nm and then falls.")
def curves(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (280, 400), (0, 1.8), box=(1.1, 1.0, 11.0, 5.95))
    f.axes("", "", xticks=(280, 300, 320, 340, 360, 380, 400), yticks=(0, 0.5, 1, 1.5))
    say(c, 6.0, 0.25, "wavelength in nm")
    say(c, 0.4, 6.5, "absorbance of the film", pos="right")
    for name, g, colour, dash, at in (("P", p, UVB, "solid", 312), ("Q", q, UVA, "solid", 363), ("R", r, AMBER, "dashed", 291), ("S", s, OCR, "dotted", 385)):
        c.path([f(w, g(w)) for w in range(280, 401)], color=colour, width=2.0, dash=dash)
        x, y = f(at, g(at))
        say(c, x + (0.35 if name != "R" else 0.45), y + (0.15 if name != "R" else 0.12), name, colour)
