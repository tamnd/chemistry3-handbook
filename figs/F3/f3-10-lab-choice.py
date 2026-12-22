"""F3, Chapter 10, fig:odd-lab-choice. The limited vote of the flour for every limit from a fifth of a width to a hundred widths."""

import math

from _f3_10 import FAR, FLOUR, MID, READ, mad, mean, median, near

from chb.figlib import FULL, figure


def middle(k):
    m, s = median(FLOUR), 1.4826 * mad(FLOUR)
    for _ in range(300):
        m = mean([min(max(x, m - k * s), m + k * s) for x in FLOUR])
    return m


@figure("f3-10-lab-choice", size=(FULL, 2.5), kind="graph", aspect="auto",
        alt="The middle of the flour against the limit in widths, on a logarithmic axis from 0.2 to 100. The curve starts near 3.3, is flat near 3.2 "
            "from 1 to 3 widths, climbs from 5 widths on, and stays at 4.28, the mean, from about 50 widths. A point marks 1.5 widths and 3.21.")
def choice(c):
    assert all(near(middle(k), v, 2) for k, v in ((1, 3.25), (1.5, 3.21), (2, 3.21), (3, 3.26), (100, 4.28)))
    low, high = math.log10(0.2), 2.0
    c.polygon([(0, 3.0), (math.log10(3), 3.0), (math.log10(3), 4.5), (0, 4.5)], fill="#EFEBF5", color="#EFEBF5", width=0.2)
    c.segment((low, 3.0), (high, 3.0), width=0.6)
    c.segment((low, 3.0), (low, 4.5), width=0.6)
    for v in (3.0, 3.5, 4.0, 4.5):
        c.tick((low, v), direction=(1, 0))
        c.label((low, v), f"{v:.1f}", pos="left", size="footnotesize", tick=True)
    for k in (0.2, 0.5, 1, 2, 3, 5, 10, 20, 50, 100):
        c.tick((math.log10(k), 3.0))
        c.label((math.log10(k), 3.0), f"{k:g}", pos="below", size="footnotesize", tick=True)
    line = [(low + (high - low) * i / 150, middle(10 ** (low + (high - low) * i / 150))) for i in range(151)]
    for a, b in zip(line, line[1:], strict=False):
        c.segment(a, b, color=MID, width=1.8)
    c.point((math.log10(1.5), middle(1.5)), color=MID, r=3.4)
    c.text((math.log10(1.5), 3.4), "1.5 widths", pos="above", color=MID, gap=3)
    for v, words, colour in ((mean(FLOUR), "mean of all", FAR), (median(FLOUR), "median", READ)):
        c.segment((low, v), (high, v), color=colour, width=0.8, dash="dashed")
        c.text((low, v) if v > 4 else (high, v), words, pos="above right" if v > 4 else "above left", color=colour, gap=3)
    c.text((low - 0.12, 4.75), "middle, in µg/g", pos="right", gap=0)
    c.text(((low + high) / 2, 2.62), "limit, in widths", pos="center", gap=0)
