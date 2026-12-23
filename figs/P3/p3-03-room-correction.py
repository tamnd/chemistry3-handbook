"""P3, Chapter 3, fig:tab-room. Two slopes, one moment, and two equal areas. The slopes are made steeper so that they can be seen."""

import numpy as np
from _p3_03 import GREY, HEAT, STOCK, grey, page, physics, tint, words

from chb.figlib import FULL, figure

S1, S2, A, B = 0.10, -0.045, 3.0, 9.0                # K/min before and after; the heating runs from A to B (minutes)
STEP = 5.0


def lower(t):
    return 0.3 + S1 * t


def upper(t, tm):
    return lower(tm) + STEP + S2 * (t - tm)


def curve(t, tm):
    """A rise that follows the leak: from the first line to the last one, quick at first."""
    x = np.clip((t - A) / (B - A), 0, 1)
    s = (1 - np.exp(-4 * x)) / (1 - np.exp(-4))
    return (1 - s) * lower(t) + s * upper(t, tm)


def middle():
    """The time at which the two areas are equal."""
    lo, hi = A, B
    for _ in range(60):
        tm = (lo + hi) / 2
        t = np.linspace(A, B, 4001)
        y = curve(t, tm)
        left = np.trapezoid(np.where(t < tm, y - lower(t), 0), t)
        right = np.trapezoid(np.where(t >= tm, upper(t, tm) - y, 0), t)
        lo, hi = (tm, hi) if left < right else (lo, tm)
    assert abs(left - right) < 0.01
    return tm


@figure("p3-03-room-correction", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="A curve of temperature against time with a slow climb, a quick rise and a slow fall. The first line is carried forward and the last line back to "
            "the time t m. Two grey areas on the two sides of t m are equal. An arrow at t m between the lines is the corrected rise.")
def room(c):
    page(c, FULL, 3.2)
    tm = middle()
    f = physics.Frame(c, (0, 15), (0, 6.6), box=(1.1, 1.0, 12.9, 7.4))
    f.axes("", "", "", "", xticks=(), yticks=())
    t1, t2 = np.linspace(A, tm, 80), np.linspace(tm, B, 80)
    c.path([tuple(f(t, curve(t, tm))) for t in t1] + [tuple(f(t, lower(t))) for t in t1[::-1]], closed=True, fill=tint(GREY, 0.65), color=None)
    c.path([tuple(f(t, curve(t, tm))) for t in t2] + [tuple(f(t, upper(t, tm))) for t in t2[::-1]], closed=True, fill=tint(GREY, 0.65), color=None)
    t = np.linspace(0, 15, 400)
    c.path([tuple(f(x, curve(x, tm))) for x in t], color=STOCK, width=2.0)
    c.segment(tuple(f(A, lower(A))), tuple(f(tm + 1.2, lower(tm + 1.2))), color=STOCK, width=1.2, dash="dashed")
    c.segment(tuple(f(tm - 1.2, upper(tm - 1.2, tm))), tuple(f(B, upper(B, tm))), color=STOCK, width=1.2, dash="dashed")
    c.arrow(tuple(f(tm, lower(tm))), tuple(f(tm, upper(tm, tm))), color=HEAT, width=2.2, both=True)
    c.segment(tuple(f(tm, 0)), tuple(f(tm, lower(tm))), color="muted", width=0.8, dash="dotted")
    p = f(tm, 0)
    c.text((p[0], p[1] - 0.12), r"$t_\mathrm{m}$", pos="below", gap=1)
    words(c, *(f(tm, 2.3) + (2.5, 0)), "the corrected rise", HEAT)
    c.segment(tuple(f(tm, 2.3) + (0.9, 0)), tuple(f(tm, 2.3) + (0.08, 0)), color=HEAT, width=0.7)
    words(c, *f(1.5, 1.2), "before", STOCK)
    words(c, *f(12.6, 5.9), "after", STOCK)
    q = f((A + tm) / 2 + 0.25, 1.35)
    c.segment(tuple(q), tuple(q + (-1.1, 1.6)), color="muted", width=0.6)
    words(c, q[0] - 1.15, q[1] + 1.8, "area 1", GREY)
    q = f(tm + 0.8, upper(tm, tm) - 0.5)
    c.segment(tuple(q), tuple(q + (1.6, -1.0)), color="muted", width=0.6)
    words(c, q[0] + 1.7, q[1] - 1.2, "area 2 = area 1", GREY)
    words(c, 12.0, 0.45, "time")
    grey(c, 0.2, 7.85, "temperature", pos="right")
