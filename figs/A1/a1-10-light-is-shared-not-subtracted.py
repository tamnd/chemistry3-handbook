"""A1, Chapter 10, fig:bee-shared. Six equal slices that halve the light, with the light above and the absorbance below."""

import math

from _a1_10 import ANALYTE, STRUT, TEA, W, page, seen, tint

from chb.figlib import FULL, figure

COLOURS = "real"
LIGHT = [100 * 0.5 ** k for k in range(7)]
WORDS = ("100", "50", "25", "12.5", "6.25", "3.13", "1.56")
assert [f"{v:.4g}" for v in LIGHT[:5]] == list(WORDS[:5]) and round(LIGHT[5], 2) in (3.12, 3.13) and round(LIGHT[6], 2) == 1.56
STEP = math.log10(2)
STAIRS = [f"{k * STEP:.3f}" if k else "0" for k in range(7)]
assert STAIRS[1:] == ["0.301", "0.602", "0.903", "1.204", "1.505", "1.806"]
X0, DX = 2.0, 1.72


@figure("a1-10-light-is-shared-not-subtracted", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Six slices in a row. The bars for the light after each slice are 100, 50, 25, 12.5, 6.25, 3.13 and 1.56 percent. Below, the absorbance goes up like "
            "stairs: 0, 0.301, 0.602, 0.903, 1.204, 1.505 and 1.806.")
def shared(c):
    page(c, FULL, 3.0)
    c.text((3.0, 7.0), STRUT + "light, percent", pos="right", color="mutedtext")
    c.text((0.1, 2.75), STRUT + "absorbance", pos="right", color="mutedtext")
    for k in range(7):
        x, h = X0 + k * DX, 2.25 * LIGHT[k] / 100
        c.polygon([(x - 0.4, 4.25), (x + 0.4, 4.25), (x + 0.4, 4.25 + h), (x - 0.4, 4.25 + h)], fill="#F6D775", color="#A9790A", width=0.8)
        c.text((x + (0.1 if k == 0 else 0), 4.25 + h + 0.27), STRUT + WORDS[k])
        a = 0.95 + 0.26 * k
        c.segment((x - DX / 2 if k else x - 0.5, a), (x + DX / 2 if k < 6 else x + 0.5, a), color=ANALYTE, width=1.8)
        if k < 6:
            c.segment((x + DX / 2, a), (x + DX / 2, a + 0.26), color=ANALYTE, width=1.8)
            c.polygon([(x + DX / 2 - 0.13, 3.35), (x + DX / 2 + 0.13, 3.35), (x + DX / 2 + 0.13, 4.12), (x + DX / 2 - 0.13, 4.12)],
                      fill=seen(TEA, 35), color="#5B6472", width=0.7)
        c.text((x, a - 0.32), STRUT + STAIRS[k], color=ANALYTE)
    c.arrow((0.35, 3.73), (X0 + 6 * DX + 0.75, 3.73), color="#A9790A", width=1.0, layer=0)
