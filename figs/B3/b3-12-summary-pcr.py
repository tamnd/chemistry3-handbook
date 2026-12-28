"""B3, Chapter 12, fig:pcr-summary. From two primers to a number."""

import math

from _b3 import GREY, WRONG
from _b3_01 import lines, panel, words
from _b3_12 import CURVES, SHORT_ONE, TO_LEFT, TO_RIGHT, page, rungs, way
from chb.figlib import FULL, figure

BOXES = (("two primers", ["say which text"]), ("two set ends", ["from cycle three on"]), ("growth", ["$N_n = N_0(1 + y)^n$"]), ("a curve", ["crosses a line"]))



@figure("b3-12-summary-pcr", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A chain of four boxes: two primers say which text, a copy with two set ends from cycle three on, growth by one plus the yield, and a curve that crosses a line. From the curve two arrows go on. One goes to a sentence: a text was in the glass. The other goes through the yield and a ladder to an amount.")
def summary(c):
    page(c, FULL, 2.9)
    for k, (title, under) in enumerate(BOXES):
        x = 0.1 + 3.5 * k
        panel(c, x, 3.75, x + 2.9, 7.2, GREY, 0.96)
        words(c, x + 1.45, 6.85, title)
        lines(c, x + 1.45, 4.1, under, colour="mutedtext")
        if k < 3:
            c.arrow((x + 2.95, 5.4), (x + 3.45, 5.4), color="ink", width=1.4)
    way(c, 0.5, 1.6, 5.75, TO_RIGHT, 0.14)
    way(c, 2.6, 1.5, 5.15, TO_LEFT, 0.14, under=True)
    rungs(c, 4.0, 6.1, 5.3, 5.6)
    way(c, 4.0, 6.1, 5.66, SHORT_ONE)
    way(c, 6.1, 4.0, 5.24, SHORT_ONE, under=True)
    way(c, 4.0, 4.6, 5.66, TO_RIGHT)
    way(c, 6.1, 5.5, 5.24, TO_LEFT, under=True)
    for n in range(5):
        c.polygon([(7.5 + 0.42 * n, 4.6), (7.78 + 0.42 * n, 4.6), (7.78 + 0.42 * n, 4.6 + 0.115 * 2**n), (7.5 + 0.42 * n, 4.6 + 0.115 * 2**n)], fill=SHORT_ONE, color=None)
    d = CURVES["D3"]
    c.path([(10.95 + 2.2 * k / 39, 4.6 + 2.1 * (v - 0.19)) for k, v in enumerate(d)], color="#15803D", width=1.8)
    c.segment((10.95, 4.6 + 0.21), (13.15, 4.6 + 0.21), color=WRONG, width=0.9)
    panel(c, 0.1, 0.35, 6.0, 2.6, "#0F6868", 0.93)
    words(c, 3.05, 2.15, "one sentence", colour="#0F6868")
    lines(c, 3.05, 1.45, ["A text that both primers fit", "was in this glass."])
    panel(c, 7.6, 0.35, 13.5, 2.6, "#B45309", 0.93)
    words(c, 10.55, 2.15, "one amount", colour="#B45309")
    lines(c, 10.55, 1.45, ["only with the yield and a ladder,", "or beside a second glass"])
    c.path([(11.2, 3.7), (11.2, 3.15), (3.05, 3.15)], color="ink", width=1.2)
    c.arrow((3.05, 3.15), (3.05, 2.65), color="ink", width=1.2)
    c.arrow((12.4, 3.7), (12.4, 2.65), color="ink", width=1.2)
    if not math.isclose(d[0], 0.2004):
        raise ValueError("this is not the curve of glass D3")
