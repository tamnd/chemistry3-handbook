"""A1, Chapter 10, fig:bee-check-bend. Readings from three laboratories with a bent line, and one more experiment from each. Invented."""

import math

import numpy as np
from _a1_10 import ANALYTE, STRUT, W, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

C = np.array([5, 10, 15, 20, 30, 40, 50.0])
LAW = 0.045 * C
ONE = -np.log10(0.95 * 10 ** -LAW + 0.05)                        # 5 percent of stray light
TWO = 0.045 * C / (1 + 0.0134 * C)                               # a soft bend, 0.71 at 20 mg/L
THREE = 0.0355 * C * (C / 10) ** 0.2256                          # a dye with two forms, 0.83 at 20 mg/L, 0.71 for 10 mg/L in 2 cm
at = lambda y, c: y[C == c][0]
assert f"{-math.log10(0.05):.2f}" == "1.30" and f"{at(TWO, 20):.2f}" == "0.71" and f"{at(THREE, 20):.2f}" == "0.83" and f"{2 * at(THREE, 10):.2f}" == "0.71"
WORDS = (("more dye: never", "above 1.30"), ("2 cm, 10 mg/L: 0.71", "1 cm, 20 mg/L: 0.71"), ("2 cm, 10 mg/L: 0.71", "1 cm, 20 mg/L: 0.83"))


@figure("a1-10-check-which-bend", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Three small graphs with dots and the thin line of the law. Laboratory 1: the dots stop below 1.30. Laboratory 2: they fall softly below the line; 2 cm with 10 mg/L and 1 cm "
            "with 20 mg/L both read 0.71. Laboratory 3: they rise above the line; the two readings are 0.71 and 0.83.")
def labs(c):
    page(c, FULL, 3.1)
    for k, (y, words) in enumerate(zip((ONE, TWO, THREE), WORDS, strict=True)):
        x0 = 0.75 + 4.45 * k
        f = ph.Frame(c, (0, 50), (0, 3 if k == 2 else 2), box=(x0, 2.55, x0 + 3.45, 6.4))
        top = 3 if k == 2 else 2
        f.axes("", "", "", "", xticks=(0, 20, 40), xticklabels=("0", "20", "40"), yticks=(0, 1, 2, 3)[:top + 1], yticklabels=("0", "1", "2", "3")[:top + 1], grid=True)
        slope = 0.045 if k < 2 else at(THREE, 5) / 5
        end = min(50, top / slope)
        f.curve(((0, end), (0, slope * end)), color="muted", width=0.8)
        for p in f.pts(C, y):
            c.circle(p, 0.09, fill=ANALYTE, color=None)
        c.text((x0 + 1.72, 7.1), STRUT + f"laboratory {k + 1}")
        for j, line in enumerate(words):
            c.text((x0 + 1.72, 1.05 - 0.48 * j), STRUT + line, color="mutedtext")
    c.text((W - 0.3, 1.65), STRUT + "mg/L", pos="left", color="mutedtext")
