"""P4, Chapter 1, fig:rat-mixing-takes-time. A drop of ink in still water at three times: a drawing, not a photograph."""

import math

from _p4_01 import FULL, WATER, page, tint

from chb.figlib import figure

INK = "#1E3A8A"


def thread(c, pts, w, k):
    """A soft thread: a wide pale line below a thin dark one."""
    c.path(pts, color=tint(INK, min(0.9, k + 0.28)), width=2.6 * w)
    c.path(pts, color=tint(INK, k), width=w)


def ring(c, x, y, r, k):
    pts = [(x + r * math.cos(a / 20 * math.pi), y + 0.3 * r * math.sin(a / 20 * math.pi)) for a in range(41)]
    c.path(pts, color=tint(INK, k), width=1.8)


def line(x0, y0, x1, y1, sway, turns, n=40):
    return [(x0 + (x1 - x0) * (i / n) + sway * math.sin(turns * math.pi * i / n) * (i / n), y0 + (y1 - y0) * i / n) for i in range(n + 1)]


@figure("p4-01-mixing-takes-time", size=(FULL, 2.45), kind="drawing",
        alt="Three glasses of still water. After 1 second a small dark drop hangs on a short thread below the surface. After 5 seconds a ring "
            "of ink sinks on a longer thread, and new threads hang from it. After 20 seconds pale threads and rings reach the bottom, and "
            "most of the water between them is still clear.")
def ink(c):
    page(c, FULL, 2.45)
    for j, name in enumerate(("1 s", "5 s", "20 s")):
        x, w, b, t = 2.2 + 4.5 * j, 1.5, 0.95, 5.0
        c.path([(x - w, b), (x + w, b), (x + w, t), (x - w, t)], closed=True, color=None, fill=tint(WATER, 0.9))
        c.segment((x - w, t), (x + w, t), color=WATER, width=0.7)
        c.path([(x - w, 5.8), (x - w, b), (x + w, b), (x + w, 5.8)], width=1.1)
        c.text((x, 0.4), name, pos="center")
        if j == 0:
            thread(c, line(x, t, x + 0.03, 4.35, 0.04, 2), 1.3, 0.1)
            c.circle((x + 0.03, 4.25), 0.15, n=36, color=INK, fill=INK, width=0.6)
        elif j == 1:
            thread(c, line(x, t, x + 0.1, 3.15, 0.08, 3), 0.9, 0.35)
            ring(c, x + 0.1, 3.1, 0.42, 0.15)
            for dx, y, s in ((-0.32, 2.55, 0.05), (0.05, 2.35, -0.05), (0.5, 2.6, 0.05)):
                thread(c, line(x + 0.1 + dx * 0.95, 3.03, x + 0.1 + dx * 1.15, y, s, 2), 0.8, 0.3)
                ring(c, x + 0.1 + dx * 1.15, y, 0.11, 0.3)
        else:
            thread(c, line(x, t, x + 0.15, 3.4, 0.12, 3), 0.6, 0.6)
            ring(c, x + 0.15, 3.35, 0.6, 0.55)
            for dx, y, s in ((-0.95, 1.35, 0.1), (-0.5, 1.75, -0.12), (0.0, 1.2, 0.1), (0.42, 1.95, -0.1), (0.85, 1.3, 0.12)):
                x1, y0 = x + 0.1 + dx * 1.15, 3.25 + 0.1 * math.cos(3 * dx)
                thread(c, line(x + 0.15 + dx * 0.6, y0, x1, y, s, 3), 0.6, 0.5)
                ring(c, x1, y, 0.2, 0.5)
            c.path([(x - 1.2 + 0.06 * i, 1.03 + 0.03 * math.sin(0.5 * i)) for i in range(41)], color=tint(INK, 0.65), width=2.0)
