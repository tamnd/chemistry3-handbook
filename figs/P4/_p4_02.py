"""Shared by the figures of P4, Chapter 2: the curves of the orders, the busy enzyme, the dye of 2020, the bottle with a hole.

Each order has one colour and one kind of line on every page of the chapter. The numbers of the text are checked here with an
`assert`. The run of the bottle is invented: it comes from the outflow law with the skin of the jet and a fixed seed.
"""

import math

import numpy as np
from _p4 import BACK, FORMED, FORWARD, GREY, HIDDEN, USED, page, tint

from chb.figlib import BACK as UNDER
from chb.figlib import FILL, FULL, WIDE
from chb.figlib import physics as pl

CM = 2.54
WATER = "#2F6DB5"
PALE = "#DDE1E6"

# ------------------------------------------------------------------------------- the orders
COLOUR = {0: BACK, 0.5: HIDDEN, 1: USED, 1.5: FORMED, 2: FORWARD, 3: GREY}
DASH = {0: "dash dot", 0.5: "dashed", 1: "solid", 1.5: "dotted", 2: "solid", 3: "dashed"}
NAME = {0: "0", 0.5: r"\tfrac{1}{2}", 1: "1", 1.5: r"\tfrac{3}{2}", 2: "2", 3: "3"}


def left(n, x):
    """What is left of 1 after x half-lives, for the order n."""
    if n == 1:
        return 0.5 ** x
    base = 1 + (2 ** (n - 1) - 1) * x
    return base ** (1 / (1 - n)) if base > 0 else 0.0


def when(n, f):
    """The time, in half-lives, at which the part f is left."""
    return -math.log2(f) if n == 1 else (f ** (1 - n) - 1) / (2 ** (n - 1) - 1)


assert [round(100 * left(n, 0.5)) for n in (0, 0.5, 1, 2)] == [75, 73, 71, 67]
assert [round(100 * left(n, 1.5)) for n in (0, 0.5, 1, 2)] == [25, 31, 35, 40]
assert [round(when(n, 0.01), 2) for n in (0, 0.5, 1, 2)] == [1.98, 3.07, 6.64, 99.0]


def view(n, c):
    """The power 1 - n of c, and the logarithm for n = 1."""
    return math.log(c) if n == 1 else c ** (1 - n)


def order_curve(c, f, n, a, b, step=1.0, scale=1.0, width=1.5, dash=None, color=None):
    """The curve of the order n on the frame f, for x from a to b in half-lives; step turns x into the axis."""
    end = min(b, when(n, 0.0) if n < 1 else b)
    f.curve(lambda t: scale * left(n, t / step), a * step, end * step, color=color or COLOUR[n], width=width, dash=dash or DASH[n])


# ------------------------------------------------------------------------------- places that get empty
def busy(c, c0, km, rmax):
    """The time at which c is left."""
    return ((c0 - c) + km * math.log(c0 / c)) / rmax


def busy_curve(c0, km, rmax, last, n=240):
    """Points (t, c) down to the time `last`."""
    cs = [c0 * 10 ** (-5 * i / n) for i in range(n + 1)] + list(np.linspace(c0, c0 * 0.05, n))
    pts = sorted((busy(v, c0, km, rmax), v) for v in cs)
    pts = [p for p in pts if p[0] <= last]
    return pts if last - pts[-1][0] < 0.02 * last else [*pts, (last, pts[-1][1])]


assert round(busy(50, 100, 5, 5), 1) == 10.7 and round(busy(11, 100, 5, 5), 1) == 20.0

# ------------------------------------------------------------------------------- two partners
def scarce(m, t):
    """A left of 1 for r = k A B with B from m, at the time t in units of 1/(k B0)."""
    return 1 / (1 + t) if m == 1 else (m - 1) / (m * math.exp((1 - 1 / m) * t) - 1)


def excess_ratio(m, end=0.25, n=200):
    """The slope of the line through ln A of a run that ends when `end` is left, over k B0."""
    last = math.log((m - 1 + end) / end / m) / (1 - 1 / m)
    t = np.linspace(0, last, n)
    return -float(np.polyfit(t, [math.log(scarce(m, v)) for v in t], 1)[0])


assert [round(excess_ratio(m), 3) for m in (5, 10, 20, 50, 100)] == [0.903, 0.952, 0.976, 0.990, 0.995]

# ------------------------------------------------------------------------------- the dye of 2020 (salahudeen2020, Table 1)
OH, K21 = (0.008, 0.016, 0.024), (0.146, 0.230, 0.313)          # mol/L, 1/min at 21 °C
FOOT, SLOPE = (float(v) for v in np.polyfit(OH, K21, 1)[::-1])
MPOW, LNK = (float(v) for v in np.polyfit(np.log(OH), np.log(K21), 1))
line21 = lambda x: FOOT + SLOPE * x                             # noqa: E731
power21 = lambda x: math.exp(LNK) * x ** MPOW                   # noqa: E731
assert abs(FOOT - 0.0627) < 1e-4 and abs(SLOPE - 10.44) < 0.01 and round(MPOW, 2) == 0.69 and round(math.exp(LNK), 2) == 4.06

# ------------------------------------------------------------------------------- the invented run of order two (1 percent of scatter, seed 7)
FADE = (0.833, 0.717, 0.622, 0.547, 0.495, 0.445, 0.417, 0.398, 0.352, 0.327, 0.317, 0.298, 0.279, 0.254, 0.250, 0.245, 0.214, 0.213, 0.189, 0.187)


def fade_fit(n, end):
    """k and the rest in percent (root mean square) of the best curve of order n through the points up to `end`, from the start 1."""
    t = np.array([0.2 * (i + 1) for i in range(len(FADE)) if 0.2 * (i + 1) < end + 1e-9])
    y, ks = np.array(FADE[:len(t)]), np.linspace(0.2, 1.4, 2401)
    m = np.exp(-np.outer(ks, t)) if n == 1 else 1 / (1 + np.outer(ks, t))
    rest = np.sqrt(np.mean((m - y) ** 2, axis=1))
    i = int(np.argmin(rest))
    return float(ks[i]), 100 * float(rest[i])


# ------------------------------------------------------------------------------- the invented run of the bottle
MARKS = list(range(16, 3, -1))
RUN1 = (0, 50, 106, 162, 216, 276, 337, 403, 474, 551, 645, 736, 849)
RUN2 = (0, 75, 158, 253, 365)
assert RUN1[MARKS.index(8)] == 474 and RUN1[-1] - 474 == 375


# ------------------------------------------------------------------------------- signs
def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


def rings(c, f, xs, ys, color=USED, r=1.7):
    """Invented readings: open rings."""
    for x, y in zip(xs, ys, strict=True):
        c.point(f(x, y), color=color, hollow=True, r=r)


def dots(c, f, xs, ys, color=USED, r=2.0):
    """Measured readings: filled dots."""
    for x, y in zip(xs, ys, strict=True):
        c.point(f(x, y), color=color, r=r)


def lines(c, x, y, *words, step=0.42, pos="right", gap=0, **kw):
    """Some lines of words under each other."""
    for i, w in enumerate(words):
        c.text((x, y - i * step), w, pos=pos, gap=gap, **kw)


def card(c, x0, y0, x1, y1, color="muted", fill="white", r=0.12, width=0.7):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, layer=UNDER)


def key(c, x, y, n, words=None, w=0.55):
    """A short piece of the line of an order with its name."""
    c.segment((x, y), (x + w, y), color=COLOUR[n], width=1.5, dash=DASH[n])
    if words:
        c.text((x + w + 0.12, y), words, pos="right", gap=0, color=COLOUR[n])
    else:
        c.label((x + w + 0.12, y), NAME[n], pos="right", gap=0, color=COLOUR[n])


def bottle(c, x, y, w, h, level, hole=0.0, jet=0.0, tape=None, neck=True):
    """A bottle with straight sides: (x, y) is the left lower corner, w and h its sides, level and hole heights in cm above y,
    jet the length of the jet to the right."""
    if level > 0:
        c.path([(x, y), (x + w, y), (x + w, y + level), (x, y + level)], closed=True, color=None, fill=tint(WATER, 0.72), layer=FILL)
        c.segment((x, y + level), (x + w, y + level), color=WATER, width=0.8)
    top = [(x + w, y + h), (x + 0.64 * w, y + h + 0.3 * w), (x + 0.64 * w, y + h + 0.5 * w)] if neck else [(x + w, y + h)]
    c.path([(x + w, y + hole + 0.03), *top], width=1.0)
    c.path([(x + w, y + hole - 0.03), (x + w, y), (x, y), (x, y + h),
            *([(x + 0.36 * w, y + h + 0.3 * w), (x + 0.36 * w, y + h + 0.5 * w)] if neck else [])], width=1.0)
    if jet > 0:
        d = y + hole
        c.path([(x + w + jet * u, d - hole * u * u) for u in np.linspace(0, 1, 16)], color=WATER, width=1.4)


__all__ = ["BACK", "CM", "COLOUR", "DASH", "FADE", "FILL", "FOOT", "FORMED", "FORWARD", "FULL", "GREY", "HIDDEN", "K21", "MARKS", "MPOW",
           "NAME", "OH", "PALE", "RUN1", "RUN2", "SLOPE", "UNDER", "USED", "WATER", "WIDE", "bottle", "busy", "busy_curve", "card",
           "dots", "excess_ratio", "fade_fit", "frame", "key", "left", "line21", "lines", "np", "order_curve", "page", "pl", "power21", "rings", "scarce", "tint", "view",
           "when"]
