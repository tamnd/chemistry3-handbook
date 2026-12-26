"""A3, Chapter 7, fig:ift-one-point. One reading of the sum goes wrong, and the whole spectrum feels it."""

import numpy as np
from _a3_07 import ANALYTE, WRONG, frame, line, page, panel, say
from chb.figlib import FULL, figure


@figure("a3-07-misconception-bad-spectrum", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Above, two sums that differ in one reading only, marked with a ring. Below, their spectra. The left one has one line on flat ground. The right one has the same line on ground that is wavy everywhere.")
def misconception_bad_spectrum(c):
    page(c, FULL, 2.8)
    m = 128
    n = np.arange(m)
    waves = np.cos(np.pi * np.outer(n + 0.5, n + 0.5) / m)
    fade = 1 - n / m
    good = waves[:, 40] * fade
    bad = good.copy()
    bad[17] += 2.2
    for k, (x0, title, y) in enumerate(((0.1, "all readings right", good), (6.85, "one reading wrong", bad))):
        panel(c, x0, 0.1, x0 + 6.5, 7.0)
        say(c, x0 + 3.25, 6.6, title, bold=True)
        g = frame(c, (0, m - 1), (-1.3, 2.8), (x0 + 0.3, 3.4, x0 + 6.2, 6.3))
        c.path([tuple(p) for p in g.pts(n, y)], color="ink", width=0.8)
        if k:
            c.circle(tuple(g(17, y[17])), 0.18, fill=None, color=WRONG, width=1.5)
        h = frame(c, (0, m - 1), (-0.12, 1.1), (x0 + 0.3, 0.85, x0 + 6.2, 3.2))
        line(c, h, 0, 0, m - 1, 0, hue="muted")
        c.path([tuple(p) for p in h.pts(n, 2 / m * (waves @ y))], color=ANALYTE, width=1.3)
        say(c, x0 + 3.25, 0.45, "the spectrum made from it", small=True, hue="muted")
