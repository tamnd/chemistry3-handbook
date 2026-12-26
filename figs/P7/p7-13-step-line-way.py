"""P7, Chapter 13, fig:pwr-step-line-way. Three losses and their signs in a curve, in a spectrum and in a change."""

import math

from _p7_13 import MARK, STEP, STRUT, WALK, WAY, page

from chb.figlib import FULL, figure

X = (2.3, 6.05, 9.8)
W = 3.0


def volts(t):
    """A sketch of a whole curve, t from 0 to 1, in parts of the height."""
    return 0.86 - 0.075 * math.log(t / 0.012) - 0.12 * t + 0.13 * math.log(1 - t / 1.02)


@figure("p7-13-step-line-way", size=(FULL, 3.2), kind="drawing",
        alt="A grid with three columns, the step, the walk and the way. Upper row: the same falling curve with its steep beginning marked, then its straight middle, then its plunge at the end. Middle row: the same spectrum with "
            "the half circle marked, then the distance from the corner to its left end, then the slanted line at the right end. Lower row, what helps: finer grains; a thinner wall; more air or stirring.")
def signs(c):
    page(c, FULL, 3.2)
    for x, name, colour, part, words in zip(X, ("the step", "the walk", "the way"), (STEP, WALK, WAY), ((0.012, 0.16), (0.25, 0.68), (0.8, 0.975)), ("finer grains", "a thinner wall", "more air, stirring"), strict=True):
        c.text((x + W / 2, 7.65), STRUT + r"\textbf{" + name + "}")
        # the curve
        y0, h = 4.75, 2.4
        c.arrow((x, y0), (x + W + 0.15, y0), width=0.6)
        c.arrow((x, y0), (x, y0 + h), width=0.6)
        c.curve([(x + W * t, y0 + h * volts(t)) for t in [0.012 + 0.963 * k / 200 for k in range(201)]], color="muted", width=0.9)
        a, b = part
        c.curve([(x + W * t, y0 + h * volts(t)) for t in [a + (b - a) * k / 80 for k in range(81)]], color=colour, width=2.8, layer=MARK)
        # the spectrum
        y0 = 1.95
        r, left, right = 0.62, x + 0.7, x + 0.7 + 1.24
        c.arrow((x, y0), (x + W + 0.15, y0), width=0.6)
        c.arrow((x, y0), (x, y0 + 1.75), width=0.6)
        arc = [(left + r + r * math.cos(math.pi * (1 - k / 80)), y0 + r * math.sin(math.pi * (1 - k / 80))) for k in range(81) if k < 77]
        way = [arc[-1], (right + 0.05, y0 + 0.1), (right + 0.85, y0 + 0.9)]
        c.path(arc, color="muted", width=0.9)
        c.path(way, color="muted", width=0.9)
        if name == "the step":
            c.path(arc, color=colour, width=2.8, layer=MARK)
        elif name == "the walk":
            c.segment((x, y0), (left, y0), color=colour, width=3.2, layer=MARK)
        else:
            c.path(way, color=colour, width=2.8, layer=MARK)
        c.text((x + W / 2, 1.0), STRUT + words)
    for y, one, two in ((6.0, "in a", "curve"), (2.75, "in a", "spectrum"), (1.0, "what helps", "")):
        c.text((0.15, y + (0.25 if two else 0)), STRUT + one, pos="right", gap=0)
        if two:
            c.text((0.15, y - 0.22), STRUT + two, pos="right", gap=0)
