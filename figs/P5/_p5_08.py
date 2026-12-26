"""Shared by the figures of P5, Chapter 8: the states of a spring, the weights of a row for two equal springs, a pair of
valleys, plain axes, and the row of a spectrum in its colours.

Lengths of a model are in units of sigma, the width of the lowest cloud, and its energies are in steps. Then the valley is
x*x/4, and a shift d gives a mean of d*d/4 steps. Run the file by itself: it compares the weights with the text.
"""

import math

import numpy as np
from _p5 import GLASS, GREY, JUMP, LOST, RIGHT, SHAKE, STRUT, TURN, WRONG, atom, cross, hook, molecule, page, photon, says, tint, visible
from chb.figlib import BACK, FULL, MARK, figure
from chb.figlib.physics import Frame

W = 2.54 * FULL                       # the width of the page in centimetres
PLUS, MINUS = TURN, SHAKE             # the hills of a state; the sign stands beside them


def say(c, x, y, words, pos="right", color="ink", size="small", gap=0):
    """Words on the page that do not jump up or down with their letters."""
    c.text((x, y), words if words.startswith("$") else STRUT + words, pos=pos, color=color, size=size, gap=gap)


def num(x):
    """A number with a comma between the thousands."""
    return f"{round(x):,}"


def spring(v, x, middle=0.0):
    """State v of a spring at the places x, in units of sigma: the square has the area 1."""
    q = (np.asarray(x, float) - middle) / math.sqrt(2)
    low, high = 0 * q, np.exp(-q * q / 2) / (2 * math.pi) ** 0.25
    for k in range(v):
        low, high = high, math.sqrt(2 / (k + 1)) * q * high - math.sqrt(k / (k + 1)) * low
    return high


def weight(v, mean):
    """The weight of the band to state v for two equal springs."""
    return math.exp(-mean) * mean**v / math.factorial(v)


def width_at_half(step, sigma, change):
    """The width of the smooth hill at half of its height for two equal springs."""
    return 2 * math.sqrt(2 * math.log(2)) * step * change / 2 / sigma


def fine(x, y, n=1200):
    """A curve of few points that is zero at both ends, with n points: the sum of the waves that fit between the points."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    q = np.linspace(x[0], x[-1], n)
    return q, np.sinc((q[:, None] - x[None, :]) / (x[1] - x[0])) @ y


def morse(x, depth, middle, a):
    """A valley with an end."""
    return depth * (1 - np.exp(-a * (np.asarray(x, float) - middle))) ** 2


def axes(c, f, xs=(), ys=(), x="", y="", xn=num, yn=str, left=True, size="footnotesize"):
    """Two plain axes at the edges of the frame, with their numbers. x stands under the right end, y over the left one."""
    (x0, x1), (y0, y1) = f.xr, f.yr
    c.segment(f(x0, y0), f(x1, y0), width=0.9)
    if left:
        c.segment(f(x0, y0), f(x0, y1), width=0.9)
    for t in xs:
        p = f(t, y0)
        c.segment(p, (p[0], p[1] - 0.1), width=0.8)
        say(c, p[0], p[1] - 0.32, xn(t), pos="center", size=size)
    for t in ys:
        p = f(x0, t)
        c.segment(p, (p[0] - 0.1, p[1]), width=0.8)
        say(c, p[0] - 0.18, p[1], yn(t), pos="left", size=size)
    if x:
        p = f(x1, y0)
        say(c, p[0], p[1] - 0.72, x, pos="left", color="mutedtext")
    if y:
        p = f(x0, y1)
        say(c, p[0] - 0.05, p[1] + 0.27, y, color="mutedtext")


def above(c, f, waves, words=True):
    """The wavelengths in nm on the upper edge of a frame whose x is a wavenumber."""
    (x0, x1), (_, y1) = f.xr, f.yr
    c.segment(f(x0, y1), f(x1, y1), color=GREY, width=0.6)
    for nm in waves:
        p = f(1e7 / nm, y1)
        c.segment(p, (p[0], p[1] + 0.1), color=GREY, width=0.7)
        say(c, p[0], p[1] + 0.31, f"{nm} nm" if words else str(nm), pos="center", size="footnotesize", color=GREY)


def colours(c, f, y0, y1, n=80):
    """A strip in the colours of the light under a frame whose x is a wavenumber, from y0 to y1 on the page."""
    a, b = f.xr
    for k in range(n):
        p, q = a + (b - a) * k / n, a + (b - a) * (k + 1) / n
        u, v = f(p, 0)[0], f(q, 0)[0] + 0.01
        c.polygon([(u, y0), (v, y0), (v, y1), (u, y1)], color=None, width=0, fill=visible(min(700, max(400, 2e7 / (p + q)))))


def hill(c, f, xs, ys, colour, light=0.7, width=1.1, base=0.0, line=True):
    """A curve with its area."""
    pts = [f(x, y) for x, y in zip(xs, ys, strict=True)]
    c.path([f(xs[0], base), *pts, f(xs[-1], base)], closed=True, color=None, width=0, fill=tint(colour, light), layer=BACK)
    if line:
        c.path(pts, color=colour, width=width)


def signed(c, f, xs, ys, height, light=0.65, width=1.0):
    """The hills of a state: the area over the base line, teal where the function is plus and orange where it is minus."""
    xs, ys, height = (np.asarray(a, float) for a in (xs, ys, height))
    edge = [0, *(np.nonzero(np.diff(np.sign(ys)))[0] + 1), len(xs)]
    for a, b in zip(edge[:-1], edge[1:], strict=True):
        if b - a > 2:
            hill(c, f, xs[a:b], height[a:b], PLUS if ys[(a + b) // 2] > 0 else MINUS, light, width)


def check():
    for mean, row in {0.5: (0.607, 0.303, 0.076, 0.013), 1: (0.368, 0.368, 0.184, 0.061, 0.015), 3: (0.050, 0.149, 0.224, 0.224, 0.168)}.items():
        assert all(abs(weight(v, mean) - w) < 6e-4 for v, w in enumerate(row))
    x = np.linspace(-12, 16, 28001)
    for d in (1, 2, 3.5, 5):
        assert abs((spring(1, x, d) * spring(0, x)).sum() ** 2 * 1e-6 - weight(1, d * d / 4)) < 1e-6
    assert round(width_at_half(1, 1, 2), 3) == 2.355


if __name__ == "__main__":
    check()

__all__ = [
    "BACK", "FULL", "GLASS", "GREY", "JUMP", "LOST", "MARK", "MINUS", "PLUS", "RIGHT", "SHAKE", "TURN", "WRONG", "Frame", "W", "above", "atom",
    "axes", "colours", "cross", "figure", "fine", "hill", "hook", "math", "molecule", "morse", "np", "num", "page", "photon", "say", "says", "signed",
    "spring", "tint", "visible", "weight", "width_at_half",
]
