"""A1, Chapter 14, fig:qua-once. A stamp from the first year, and the means of the kilogram for each year with their standard uncertainty."""

import math

from _a1_14 import ANALYTE, GREY, LIMIT, WRONG, kilogram, page, paper, tint, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS, S = kilogram()
YEARS = {}
for t, v in ROWS:
    YEARS.setdefault(int(t), []).append(1000 * v)
MEANS = {y: (sum(v) / len(v), 1000 * S / math.sqrt(len(v))) for y, v in YEARS.items()}
assert [round(MEANS[y][0], 1) for y in (1975, 1984, 1985, 1988)] == [-29.6, -10.7, 10.5, 42.6]


@figure("a1-14-error-once-is-enough", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Left a sheet with a stamp: tested once, good for ever, and a red line through it. Right the means of fourteen years in microgram around zero with bars. They go up from 1975 to 1980, down to 1984, and from 1985 to 1988 "
            "up again, from 10 to 43 microgram.")
def once(c):
    page(c, FULL, 2.45)
    paper(c, 0.15, 1.3, 3.6, 3.9, fold=0.4, fill="#FFFEFA")
    for j in range(3):
        c.segment((0.5, 4.75 - 0.3 * j), (3.0 if j else 2.4, 4.75 - 0.3 * j), color="light", width=1.4)
    c.rounded_rect(0.5, 1.75, 3.4, 3.55, 0.15, color="#1F5FA8", width=2.0)
    words(c, (1.95, 3.0), r"\textbf{TESTED ONCE}", colour="#1F5FA8")
    words(c, (1.95, 2.35), "good for ever", colour="#1F5FA8")
    c.segment((0.35, 1.6), (3.55, 3.7), color=WRONG, width=2.4)
    f = ph.Frame(c, (1974.4, 1988.8), (-64, 62), box=(5.0, 1.05, 13.2, 5.5))
    f.axes("", "", "", "", xticks=(1976, 1980, 1984, 1988), yticks=(-60, -40, -20, 0, 20, 40, 60), yticklabels=("$-60$", "$-40$", "$-20$", "0", "20", "40", "60"), grid=True, over=0.05)
    c.segment(f(1974.4, 0), f(1988.8, 0), color="ink", width=1.0)
    for y, (m, u) in MEANS.items():
        c.segment(f(y, m - u), f(y, m + u), color=ANALYTE, width=1.6)
        c.circle(f(y, m), 0.1, n=20, fill=ANALYTE, color=None)
    words(c, (5.0, 5.85), "mean of the year, µg from the middle", pos="right", colour="mutedtext")
    words(c, (13.2, 0.35), "year", pos="left", colour="mutedtext")
