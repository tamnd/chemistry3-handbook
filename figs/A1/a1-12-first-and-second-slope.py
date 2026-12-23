"""A1, Chapter 12, fig:elc-slopes. One titration, two ways to its end: slopes, and a line."""

import random

from _a1_12 import ANALYTE, PRODUCT, RIGHT, STRUT, TITRANT, dot, gran, page, ring, ruler

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

KA, KW, C0, V0, CB = 10 ** -4.76, 1e-14, 0.05, 40.0, 0.1       # 40 mL of a weak acid, 0.05 mol/L, with 0.1 mol/L of base: the end is at 20 mL


def ph_at(v):
    """The pH after v mL, from the balance of the charges."""
    lo, hi = 0.0, 14.0
    for _ in range(60):
        p = (lo + hi) / 2
        h = 10 ** -p
        left = h + CB * v / (V0 + v) - KW / h - C0 * V0 / (V0 + v) * KA / (KA + h)
        lo, hi = (p, hi) if left > 0 else (lo, p)
    return (lo + hi) / 2


R = random.Random(12)
VS = [4, 7, 10, 12, 14, 16, 18, 18.8, 19.2, 19.5, 19.7, 19.9, 20.1, 20.3, 20.5, 20.8, 21.2, 22]
ROWS = [(v, round(ph_at(v) + R.gauss(0, 0.01), 2)) for v in VS]
FIRST = [((a + b) / 2, (q - p) / (b - a)) for (a, p), (b, q) in zip(ROWS, ROWS[1:], strict=False)]
SECOND = [((a + b) / 2, (q - p) / (b - a)) for (a, p), (b, q) in zip(FIRST, FIRST[1:], strict=False)]
LINE = [(v, 1e6 * y) for v, y in gran(ROWS[:7])]
END, STEEP = ruler(LINE[2:])


@figure("a1-12-first-and-second-slope", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Three graphs of one titration with the end at 20 mL. First: the slope has a sharp peak at 20 mL. Second: the slope of the slope jumps from far above zero to far below it at 20 mL. Third: the "
            "points from 10 to 18 mL lie on a falling line that meets the axis at 20 mL. The dots that a way does not use are open.")
def slopes(c):
    page(c, FULL, 2.7)
    w, gap, low, top = 3.7, 1.05, 1.15, 5.35
    parts = (("the slope", "it has a peak", FIRST, (17.5, 22.5), (0, max(y for _, y in FIRST) * 1.15), ANALYTE),
             ("the slope of the slope", "it crosses zero", SECOND, (17.5, 22.5), (-1.15 * max(abs(y) for _, y in SECOND), 1.15 * max(abs(y) for _, y in SECOND)), PRODUCT),
             ("the Gran plot", "it is a line", LINE, (0, 25), (0, 330), RIGHT))
    for k, (head, foot, rows, xs, ys, ink) in enumerate(parts):
        x0 = 0.15 + k * (w + gap)
        f = ph.Frame(c, xs, ys, box=(x0, low, x0 + w, top))
        zero = f(xs[0], 0)[1]
        c.segment((x0, zero), (x0 + w, zero), color="ink", width=1.0)
        c.segment((x0, low), (x0, top), color="ink", width=1.0)
        for t in ((18, 19, 20, 21, 22) if k < 2 else (0, 5, 10, 15, 20, 25)):
            x = f(t, 0)[0]
            c.segment((x, low), (x, low - 0.1), color="ink", width=0.9)
            c.text((x, low - 0.35), f"{t}", size="footnotesize")
        if k < 2:
            c.segment((x0, low), (x0 + w, low), color="ink", width=1.0)
        x = f(20, 0)[0]
        c.path([(x, low), (x, top)], color=TITRANT, width=1.1, dash="dashed")
        inside = [(v, y) for v, y in rows if xs[0] <= v <= xs[1]]
        if k < 2:
            c.path([f(v, y) for v, y in inside], color=ink, width=1.3)
        else:
            c.path(f.fn(lambda v: STEEP * (v - END), 0, END), color=ink, width=1.5)
        for v, y in inside:
            (ring if (k < 2 and abs(v - 20) > 1.1) or (k == 2 and v < 10) else dot)(c, *f(v, y), ink, 0.09)
        c.text((x0 + w / 2, 6.35), STRUT + head)
        c.text((x0 + w / 2, 5.75), STRUT + foot, color=ink)
        c.text((x0 + w, 0.3), "mL", pos="left", gap=0, color="mutedtext")
