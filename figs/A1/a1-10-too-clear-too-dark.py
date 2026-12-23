"""A1, Chapter 10, fig:bee-too-clear. Three samples, each beside one with 10 percent less dye, and an instrument that jitters."""

import math

from _a1_10 import ANALYTE, STRUT, TITRANT, W, page

from chb.figlib import FULL, figure

JITTER = 0.5
SAMPLES = ((0.05, "89.1", "90.2", 84, 96), (0.434, "36.8", "40.7", 33, 45), (2.0, "1.0", "1.6", 0, 12))
for a, one, less, _, _ in SAMPLES:
    assert f"{100 * 10 ** -a:.1f}" == one and f"{100 * 10 ** (-0.9 * a):.1f}" == less, a
Y0, UNIT = 1.65, 0.3


@figure("a1-10-too-clear-too-dark", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Three windows of a light scale, each 12 percent high. Left, 89.1 and 90.2 percent, right, 1.0 and 1.6 percent: the bands of half a percent up and down touch or "
            "overlap. In the middle, 36.8 and 40.7 percent, the two bands stand well apart.")
def clear_dark(c):
    page(c, FULL, 2.8)
    for k, (a, one, less, low, high) in enumerate(SAMPLES):
        x = 1.0 + 4.45 * k
        at = lambda t, low=low: Y0 + UNIT * (t - low)
        c.polygon([(x, Y0), (x + 3.3, Y0), (x + 3.3, at(high)), (x, at(high))], fill="#F8FAFC", color="muted", width=0.7)
        for t in range(low, high + 1, 4):
            c.segment((x - 0.1, at(t)), (x, at(t)), color="muted", width=0.7)
            c.text((x - 0.2, at(t)), STRUT + str(t), pos="left")
        for words, colour, x0, up in ((one, ANALYTE, x + 0.25, -1), (less, TITRANT, x + 0.85, 1)):
            t = 100 * 10 ** (-a * (1 if up < 0 else 0.9))
            c.polygon([(x0, at(max(t - JITTER, low))), (x0 + 1.1, at(max(t - JITTER, low))), (x0 + 1.1, at(t + JITTER)), (x0, at(t + JITTER))], fill=colour, color=None, opacity=0.3)
            c.segment((x0, at(t)), (x0 + 1.1, at(t)), color=colour, width=1.8)
            c.text((x + 2.05, at(t) + {0.05: 0.22 * up, 0.434: 0, 2.0: 0.42 if up > 0 else 0}[a]), STRUT + words, pos="right", color=colour)
        c.text((x + 1.65, 1.15), STRUT + ("too clear", "good", "too dark")[k])
        c.text((x + 1.65, 0.6), STRUT + f"$A$ = {a:g}", color="mutedtext")
    c.text((0.1, 5.75), STRUT + "light, percent", pos="right", color="mutedtext")
