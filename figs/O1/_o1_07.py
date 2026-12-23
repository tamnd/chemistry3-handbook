"""Shared by the figures of O1, Chapter 7: the rule from a height to a half-life, times in words, a hill that is drawn through
given points, and the colours of the two ways out of one valley.

The rule is the one of volume P4, Chapter 8: k = (kB T/h) exp(-height/RT), with the height as a Gibbs energy in kJ/mol. A number
that the text gives is checked here or in the program of its figure with an assert.
"""

import math

import numpy as np

from chb.figlib import tint

from _o1 import STRUT, page
from _o1_numbers import R

HILL, LOW, HIGH = "#0F6868", "#1D4ED8", "#B45309"       # one way; the lower and the higher of two ways
COLD, WARM = "#1D4ED8", "#BE123C"
GREY = "#6B7280"
KB, PLANCK, ZERO = 1.380649e-23, 6.62607015e-34, 273.15
YEAR = 365.25 * 86400
UNITS = ((YEAR, "years"), (86400.0, "days"), (3600.0, "hours"), (60.0, "minutes"), (1.0, "s"), (1e-3, "ms"), (1e-6, "µs"), (1e-9, "ns"))


def tries(celsius=25.0):
    """The number of tries in a second."""
    return KB * (celsius + ZERO) / PLANCK


def constant(height, celsius=25.0):
    """The rate constant in 1/s of a reaction of one molecule over a hill of this height in kJ/mol."""
    return tries(celsius) * math.exp(-height / (R * (celsius + ZERO)))


def half(height, celsius=25.0):
    """The half-life in seconds."""
    return math.log(2) / constant(height, celsius)


def words(seconds, figures=2):
    """A time in the unit that fits, with two figures."""
    for size, name in UNITS:
        if seconds >= size:
            n = float(f"{seconds / size:.{figures}g}")
            return f"{n:g} {name}"
    return f"{seconds:.1e} s"


def smooth(points, n=40):
    """The curve through the tops and the valleys (x, y), level at each of them."""
    out = []
    for (x0, y0), (x1, y1) in zip(points, points[1:], strict=False):
        for u in np.linspace(0, 1, n + 1):
            out.append((x0 + u * (x1 - x0), y0 + (y1 - y0) * (1 - math.cos(math.pi * u)) / 2))
    return out


def way(c, xs, ys, half=0.45, colour=HILL, width=1.6, dash="solid"):
    """A profile through the places (x, y) in cm, with level ends that are 2 half wide. Gives its points."""
    pts = [(xs[0] - half, ys[0])]
    pts += smooth([(xs[0] + half, ys[0]), *list(zip(xs, ys, strict=True))[1:-1], (xs[-1] - half, ys[-1])])
    pts += [(xs[-1] + half, ys[-1])]
    c.path(pts, color=colour, width=width, dash=dash)
    return pts


def frame(c, x0, y0, x1, y1, across="progress", up="energy"):
    """The two axes of a profile without numbers, with their words."""
    c.arrow((x0, y0), (x1, y0), color="ink", width=0.6)
    c.arrow((x0, y0), (x0, y1), color="ink", width=0.6)
    if across:
        c.text(((x0 + x1) / 2, y0), across, pos="below", gap=3)
    if up:
        c.text((x0, y1), up, pos="above", gap=2)


def level(c, x0, x1, y):
    """A thin line at the height of a place, from which an arrow starts."""
    c.segment((x0, y), (x1, y), color="muted", width=0.5, dash="dashed")


def number(c, x, y0, y1, words, pos="right", colour="ink", at=0.5):
    """An arrow from the height y0 to the height y1 with words beside it (a string, or a list of lines)."""
    c.arrow((x, y0), (x, y1), color=colour, width=1.1)
    lines = [words] if isinstance(words, str) else words
    for k, t in enumerate(lines):
        c.text((x, y0 + at * (y1 - y0) + 0.42 * ((len(lines) - 1) / 2 - k)), STRUT + t, pos=pos, gap=3, color=colour)


def ground(c, points, base, colour=HILL, k=0.9):
    """The earth under a curve, down to the height base."""
    c.region([(points[0][0], base), *points, (points[-1][0], base)], color=colour, k=k)


def crossing(delta, own):
    """The place (0 to 1) and the height of the pass in the model of two parabolas, for an end that lies delta above the start."""
    x = 0.5 + delta / (8 * own)
    return x, 4 * own * x * x


def two_curves(delta, own, x, mix=0.12):
    """The energy at the progress x on the lower of the two parabolas. The corner at the crossing is rounded off by a small
    mixing of the two, a share of own, and the curve is lifted so that its top stays at the height of the crossing."""
    a, b = 4 * own * x * x, 4 * own * (1 - x) ** 2 + delta
    m = mix * own
    near = m * math.exp(-((x - crossing(delta, own)[0]) / 0.1) ** 2)
    return (a + b) / 2 - math.hypot((a - b) / 2, m) + near


assert f"{tries():.2e}" == "6.21e+12" and f"{constant(80):.3f}" == "0.060" and f"{half(80):.1f}" == "11.6"
assert [words(half(h)) for h in (90, 100, 110, 120)] == ["11 minutes", "10 hours", "24 days", "3.7 years"]
assert words(half(80, 0)) == "4 minutes" and words(half(80, -78)) == "14 years"
assert f"{math.exp(10 / (R * 298.15)):.1f}" == "56.5" and f"{R * 298.15 * math.log(10):.1f}" == "5.7"

__all__ = ["COLD", "GREY", "HIGH", "HILL", "LOW", "R", "STRUT", "WARM", "YEAR", "ZERO", "constant", "crossing", "frame", "ground", "half",
           "level", "number", "page",
           "smooth", "tint", "tries", "two_curves", "way", "words"]
