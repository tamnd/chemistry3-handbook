"""A3, Chapter 7, fig:ift-cut. A sum that stops at once gives feet, and one that fades gives a wider line without them."""

import numpy as np
from _a3_07 import ANALYTE, WRONG, curve, foot, frame, line, page, panel, say, soft
from chb.figlib import FULL, figure


@figure("a3-07-cut-off-too-soon", size=(FULL, 3.1), aspect="auto", kind="spectrum",
        alt="Two columns. Left, a wave that stops at full height; its line is narrow and has feet that go below zero on both sides. Right, the same wave made smaller and smaller toward its end; its line is wider and has nearly no feet.")
def cut_off_too_soon(c):
    page(c, FULL, 3.1)
    for x0, title, fade, shape in ((0.1, "stops at once", lambda s: 1 + 0 * s, foot), (6.85, "fades out first", lambda s: 1 - s, soft)):
        panel(c, x0, 0.1, x0 + 6.5, 7.75)
        say(c, x0 + 3.25, 7.35, title, bold=True)
        g = frame(c, (0, 1.12), (-1, 1), (x0 + 0.4, 5.3, x0 + 6.1, 6.9))
        line(c, g, 0, 0, 1.12, 0)
        curve(c, g, lambda s, f=fade: np.where(s <= 1, f(s) * np.cos(2 * np.pi * 14 * s), 0), "ink", 1.0, n=1100)
        h = frame(c, (-3.5, 3.5), (-0.25, 1.05), (x0 + 0.4, 1.3, x0 + 6.1, 4.8))
        line(c, h, -3.5, 0, 3.5, 0, hue="muted")
        curve(c, h, shape, ANALYTE, 1.7, n=600)
        say(c, x0 + 3.25, 0.65, "one mark is 1/(longest way)", small=True, hue="muted")
        c.segment(tuple(h(-3.5, -0.25)), tuple(h(3.5, -0.25)), color="ink", width=1.0)
        for t in (-3, -2, -1, 0, 1, 2, 3):
            x, y = h(t, -0.25)
            c.segment((x, y), (x, y - 0.1), width=0.9)
    c.arrow((5.1, 3.0), (4.0, 1.65), color=WRONG, width=1.1)
    say(c, 5.25, 3.3, "a foot", hue=WRONG)
