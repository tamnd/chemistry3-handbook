"""B3, Chapter 5, fig:dmg-two-scatters. Two sets of 20 cultures from a program, one with changes in every round of doubling and one with changes in the last round only. The moving figure is interactive/two-scatters."""

import statistics

from _b3 import EDGE, page
from _b3_05 import HOT, words
from chb.figlib import FULL, figure

EARLY = (6, 4, 1, 0, 2, 2, 0, 3, 3, 16, 4, 26, 3, 0, 0, 1, 8, 0, 21, 8)
LATE = (5, 6, 4, 5, 2, 7, 1, 5, 5, 3, 4, 7, 3, 2, 7, 2, 5, 5, 9, 5)


@figure("b3-05-two-scatters", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two rows of 20 columns with the same scale. In the first set five places are empty and three columns are high, up to 26. In the second set all columns are between 1 and 9.")
def two_scatters(c):
    page(c, FULL, 2.7)
    for x0, row, ink, name, mean, var in ((0.95, EARLY, HOT, "first set", 5.4, 51), (7.6, LATE, "#0F6868", "second set", 4.6, 3.9)):
        if round(statistics.mean(row), 1) != mean or abs(statistics.pvariance(row) / var - 1) > 0.02:
            raise ValueError(f"{name}: {statistics.mean(row)} and {statistics.pvariance(row)}")
        y0, unit, step = 1.0, 0.16, 0.28
        for n in (0, 10, 20):
            c.segment((x0, y0 + n * unit), (x0 + 20 * step, y0 + n * unit), color=EDGE if n == 0 else "#E2E8F0", width=1.0 if n == 0 else 0.8)
            words(c, x0 - 0.15, y0 + n * unit, str(n), "left")
        for k, n in enumerate(row):
            a = x0 + (k + 0.15) * step
            if n:
                c.polygon([(a, y0), (a + 0.7 * step, y0), (a + 0.7 * step, y0 + n * unit), (a, y0 + n * unit)], fill=ink, color=None)
            else:
                c.circle((a + 0.35 * step, y0 + 0.12), 0.06, color="#475569", width=0.8)
        words(c, x0 + 10 * step, 0.4, "20 cultures")
        words(c, x0 + 0.1, 5.75, name, "right", ink)
        words(c, x0 + 0.1, 5.3, f"variance {var}", "right")
    words(c, 0.1, 6.35, "changed cells", "right", "mutedtext")
