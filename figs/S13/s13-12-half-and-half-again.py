"""S13, Chapter 12, fig:dec-half-and-half-again. The share that is left after 0 to 4 half-lives, as bars."""

from _s13 import page
from _s13_12 import GONE, LIVE

from chb.figlib import FULL, figure

WORDS = "1", "1/2", "1/4", "1/8", "1/16"


@figure("s13-12-half-and-half-again", size=(FULL, 2.4), kind="graph",
        alt="Five bars, for 0, 1, 2, 3 and 4 half-lives. The first is full. Each one after it is half as high as the one before: one "
            "half, one quarter, one eighth and one sixteenth. The part that is gone is an empty frame over the bar.")
def bars(c):
    page(c, FULL, 2.4)
    y0, h, w = 1.35, 4.0, 1.5
    for k, words in enumerate(WORDS):
        x = 1.0 + 2.5 * k
        top = y0 + h * 0.5 ** k
        c.path([(x, y0), (x + w, y0), (x + w, y0 + h), (x, y0 + h)], closed=True, color=GONE, width=0.7, dash="dashed")
        c.path([(x, y0), (x + w, y0), (x + w, top), (x, top)], closed=True, color="ink", width=0.8, fill=LIVE)
        c.label((x + w / 2, top + 0.3), words, pos="center")
        c.label((x + w / 2, y0 - 0.32), str(k), pos="center")
        if k:
            c.arrow((x - 0.95, y0 + 2 * (top - y0) - 0.06), (x - 0.05, top + 0.04), color="ink", width=0.7)
    c.text((1.0 + 2.5 * 2 + w / 2, 0.4), "Time (half-lives)")
