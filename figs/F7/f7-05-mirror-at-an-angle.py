"""F7, Chapter 5, fig:mtx-any-mirror. A mirror line at 25 degrees, and the arrows x and y with their pictures at twice the angle."""

import math

from _f7 import MIRROR, page
from _f7_05 import DARK, X, Y, arrows2, line, matrix, polar

from chb.figlib import FULL, figure

ANGLE = 25


@figure("f7-05-mirror-at-an-angle", size=(FULL, 2.6), kind="drawing",
        alt="Left, a broken orange line at 25 degrees and the arrow x to the right. Its picture lies at 50 degrees. In the middle the same line and the arrow y upward. Its picture lies at 40 degrees below the arrow x. Right, the four numbers: 0.64 and 0.77 in the first column, 0.77 and minus 0.64 in the second.")
def picture(c):
    page(c, FULL, 2.6)
    m, r = line(ANGLE)[:2, :2], 1.8
    for k, at in enumerate(((2.35, 2.9), (7.1, 2.9))):
        c.circle(at, r, color="light", width=0.8)
        c.segment(polar(2.15, ANGLE + 180, at), polar(2.15, ANGLE, at), color=MIRROR, width=1.4, dash="dashed")
        c.circle(at, 0.05, color=None, fill=DARK)
        color, start, end = ((X, 0, 2 * ANGLE), (Y, 90, 2 * ANGLE - 90))[k]
        c.arrow(at, polar(r, start, at), color="muted", width=1.1, dash="dashed")
        c.arrow(at, polar(r, end, at), color=color, width=2.0)
        c.label(polar(r + 0.28, start, at), "xy"[k], pos="center", size="small", color="mutedtext")
        c.label(polar(r + 0.28, end, at), "xy"[k] + "'", pos="center", size="small", color=color)
        for a, b in ((start, ANGLE), (ANGLE, end)):
            lo, hi = sorted((a, b))
            c.path([polar(0.8 if k == 0 else 0.6, lo + (hi - lo) * t / 20, at) for t in range(21)], color=MIRROR, width=1.0)
            c.label(polar(1.18 if k == 0 else 0.98, (lo + hi) / 2, at), rf"{hi - lo}^\circ", pos="center", size="small", color=MIRROR)
        v = (math.cos(math.radians(end)), math.sin(math.radians(end)))
        assert abs(m[0, k] - v[0]) < 1e-6 and abs(m[1, k] - v[1]) < 1e-6
    matrix(c, (11.7, 2.9), m, cell=(1.0, 0.9), heads=("x", "y"), columns=(X, Y))
    assert arrows2
