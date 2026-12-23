"""S13, Chapter 10, fig:tre-problem-three-prices. The first and the second price of three elements without names."""

import csv
import os

from _s13 import ELECTRON, page

from chb.figlib import WIDE, figure, tint

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data/P1/moore-1958/extract/table-34.csv"), encoding="utf-8") as f:
    ROWS = {r["symbol"]: [1.000276 * float(r[k]) for k in ("I", "II")] for r in csv.DictReader(f) if r["II"] and r["symbol"] in ("K", "Ca", "Br")}
SHOWN = {"Br": ("11.8", "21.6"), "K": ("4.34", "31.8"), "Ca": ("6.11", "11.9")}          # A, B, C
for _s, _t in SHOWN.items():
    assert all(abs(float(t) - v) < 0.06 for t, v in zip(_t, ROWS[_s], strict=True)), (_s, ROWS[_s])


@figure("s13-10-problem-three-prices", size=(WIDE, 2.0), kind="graph",
        alt="Pairs of bars for three elements A, B and C. A: first price 11.8, second 21.6 eV. B: 4.34 and 31.8 eV. C: 6.11 and 11.9 eV.")
def prices(c):
    page(c, WIDE, 2.0)
    for i, (s, words) in enumerate(SHOWN.items()):
        y = 4.2 - 1.65 * i
        c.text((0.5, y), "ABC"[i], pos="center", size="large")
        for j, (v, t) in enumerate(zip(ROWS[s], words, strict=True)):
            yy = y + 0.33 - 0.66 * j
            c.text((2.5, yy), ("first", "second")[j], pos="left", size="footnotesize")
            c.path([(2.6, yy - 0.24), (2.6 + 0.19 * v, yy - 0.24), (2.6 + 0.19 * v, yy + 0.24), (2.6, yy + 0.24)], closed=True, fill=tint(ELECTRON, 0.75 - 0.4 * j),
                   color=ELECTRON, width=0.7)
            c.label((2.65 + 0.19 * v, yy), rf"{t}\ \mathrm{{eV}}", pos="right", size="footnotesize")
