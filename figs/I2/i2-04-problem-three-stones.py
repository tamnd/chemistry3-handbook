"""I2, Chapter 4, fig:cfs-stones. Chromium in three stones: gap against distance, with the curve of the fifth power through ruby."""

import numpy as np
from _i2_04 import page
from _i2_numbers import STONES
from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
HUES = {"ruby": "#BE123C", "spinel": "#9D174D", "emerald": "#15803D"}


@figure("i2-04-problem-three-stones", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A graph of the gap of chromium(III) from 15,000 to 20,000 per centimetre against the distance from chromium to oxygen, 195 to 200 pm. A curve falls slowly through the point of ruby, "
            "196.5 pm and 18,070. Spinel at 198.0 pm and 18,520 stands above the curve, emerald at 197.3 pm and 16,130 stands far below it. Each point has a bar of 1 pm to both sides.")
def problem_three_stones(c):
    page(c, FULL, 2.7)
    g = ph.Frame(c, (195, 200), (15000, 20000), box=(1.9, 1.2, 10.3, 6.3))
    g.axes("", "", "", "", xticks=range(195, 201), yticks=range(15000, 20001, 1000), yticklabels=[f"{v:,}".replace(",", "{,}") for v in range(15000, 20001, 1000)], over=0.15)
    r0, d0 = STONES["ruby"][1][0], STONES["ruby"][2]
    xs = np.linspace(195, 200, 40)
    g.curve((xs, d0 * (r0 / xs) ** 5), color="muted")
    for name, (_, ways, gap, *_) in STONES.items():
        r = sum(ways) / len(ways)
        c.segment(g(r - 1, gap), g(r + 1, gap), color=HUES[name], width=1.0)
        for s in (-1, 1):
            p = g(r + s, gap)
            c.segment((p[0], p[1] - 0.09), (p[0], p[1] + 0.09), color=HUES[name], width=1.0)
        g.point(r, gap, color=HUES[name])
        at = g(r, gap)
        c.text((at[0], at[1] + 0.32), name, gap=0, color=HUES[name])
    at = g(200, d0 * (r0 / 200) ** 5)
    c.label((at[0] + 0.15, at[1]), r"\propto 1/R^5", pos="right", gap=0, color="muted")
    c.text((6.1, 0.35), r"distance $R$ from chromium to oxygen, in pm", gap=0)
    c.text((2.2, 6.6), r"gap in cm$^{-1}$", pos="right", gap=0)
