"""P3, Chapter 3, fig:tab-page. The readings of a burning of benzoic acid, from page 247 of the paper."""

import csv

from _p3_03 import GREY, HEAT, STOCK, STRUT, page, rect, tint, words

from chb.figlib import FULL, figure


@figure("p3-03-lab-dickinson-page", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Eighteen readings in three blocks with the time of the clock and the resistance in ohm. Before: ten from 27.3308 at 1:44:42 to 27.3345 at 1:52:28. During: 27.47 at "
            "1:53:29. After: seven, from 27.605 at 1:55:11 to 27.6054 at 2:05:40.")
def table(c):
    page(c, FULL, 2.9)
    with open("data/P3/dickinson-1915/extract/combustion.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 18
    block = lambda k: [(r["time"], r["ohm"]) for r in rows if r["period"] == k]
    b = block("before")
    for x, name, col, part in ((0.2, "before", STOCK, b), (6.4, "during", HEAT, block("during")), (9.5, "after", STOCK, block("after"))):
        n = 2 if name == "before" else 1
        w = 5.8 if n == 2 else 2.7 if name == "during" else 3.7
        rect(c, x, 0.4, x + w, 7.0, tint(col, 0.94), None)
        words(c, x + w / 2, 6.55, name, col)
        c.segment((x, 6.2), (x + w, 6.2), color=col, width=1.0)
        for m in range(n):
            q = x + (w / n) * (m + 0.5)
            half = w / n / 2
            words(c, q - 0.4 * half, 5.8, "clock", GREY, size="footnotesize")
            words(c, q + 0.5 * half, 5.8, "ohm", GREY, size="footnotesize")
            for k, (t, r) in enumerate(part[5 * m:5 * m + 5] if n == 2 else part):
                y = 5.15 - 0.68 * k
                c.text((q - 0.4 * half, y), STRUT + t, gap=0)
                c.text((q + 0.5 * half, y), STRUT + r, gap=0)
    words(c, 3.1, 1.0, "lit at 1:52:47", HEAT)
