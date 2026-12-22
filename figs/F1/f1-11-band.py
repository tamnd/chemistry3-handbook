"""F1, Chapter 11, fig:cha-band. A band of dye in a thin tube at three times, as shade and as curve."""

import math

from _f1_11 import HEAVY

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

TIMES = ((1, "1 h"), (4, "4 h"), (16, "16 h"))


@figure("f1-11-band", size=(FULL, 1.9), aspect="auto", panels=3, share=True, kind="graph",
        alt="Three graphs of the amount of dye against the place in a tube, after 1, 4 and 16 hours. The hill is 1, 2 and 4 millimetres wide to each side and gets lower, "
            "to a half and to a quarter. A strip under each hill shows the dye as a shade.")
def band(*frames):
    for c, (hours, words) in zip(frames, TIMES, strict=True):
        s = math.sqrt(hours)
        c.caption = "after " + words
        pl.plot_frame(c, -12, 12, 0, 1.4, x=r"\text{mm}", y="", xticks=(-10, 0, 10), yticks=(), grid=False)
        for i in range(-48, 48):
            x = (i + 0.5) / 4
            share = math.exp(-x * x / (2 * s * s)) / s
            c.polygon([(x - 0.13, 1.15), (x + 0.13, 1.15), (x + 0.13, 1.32), (x - 0.13, 1.32)], fill=tint(HEAVY, 1 - 0.95 * share ** 0.6), color="none", width=0)
        c.path([(-12, 1.15), (12, 1.15), (12, 1.32), (-12, 1.32), (-12, 1.15)], color="muted", width=0.6)
        c.path([(x / 8, math.exp(-(x / 8) ** 2 / (2 * s * s)) / s) for x in range(-96, 97)], color=HEAVY, width=1.6)
        c.segment((-s, 0.607 / s), (s, 0.607 / s), color="ink", width=0.8)
