"""P3, Chapter 12, fig:ext-water-gas-two-tables. The constant from the paper of 1945 and from the tables of 1998."""

import math

from _p3_12 import GIBBS, OLD, RIGHT, constant, dot, page, ph, shift, words

from chb.figlib import FULL, figure

COLOURS = "real"
FINE = [298.15 + k * (1500 - 298.15) / 200 for k in range(201)]
ROWS = [(t if t > 299 else 298.15, k) for t, k in OLD.items() if t != 300]
RATIO = [(t, constant(shift(t), t) / k) for t, k in ROWS]
OTHER = 10 ** (41.25820 - 16.25283 - 22.88551)                  # at 500 K from Table 8 of the same paper
assert len(ROWS) == 13 and round(OTHER, 1) == 131.8
assert all(1.044 < r < 1.052 for t, r in RATIO if t != 500) and round(dict(RATIO)[500], 3) == 1.093


@figure("p3-12-water-gas-two-tables", size=(FULL, 3.6), kind="graph",
        alt="Two graphs against the temperature. Above, the constant falls from 100,000 to 0.4 on a scale of powers of ten; the dots of 1945 "
            "lie on the line of 1998. Below, the newer value divided by the older one is close to 1.05 at each temperature, but 1.09 at 500 K. "
            "An open circle at 500 K, from another table of the old paper, lies at 1.045 with the rest.")
def two_tables(c):
    page(c, FULL, 3.6)
    f = ph.Frame(c, (200, 1500), (-1, 5.3), box=(1.7, 4.4, 11.4, 8.4))
    f.axes("", "K", "", "", xticks=(300, 500, 700, 900, 1100, 1300, 1500), xticklabels=[""] * 7, yticks=(-1, 0, 1, 2, 3, 4, 5),
           yticklabels=("0.1", "1", "10", "100", "1000", "10⁴", "10⁵"))
    f.curve((FINE, [math.log10(constant(shift(t), t)) for t in FINE]), color=GIBBS, width=1.4)
    for t, k in ROWS:
        dot(c, f(t, math.log10(k)), RIGHT)
    words(c, f(620, 2.6), "line: tables of 1998", pos="right", color=GIBBS)
    words(c, f(620, 1.95), "dots: paper of 1945", pos="right", color=RIGHT)
    g = ph.Frame(c, (200, 1500), (1.0, 1.1), box=(1.7, 0.95, 11.4, 3.6))
    g.axes("T", "\\text{newer divided by older}", "K", "", xticks=(300, 500, 700, 900, 1100, 1300, 1500), yticks=(1, 1.02, 1.04, 1.06, 1.08, 1.1),
           yticklabels=("1.00", "", "1.04", "", "1.08", ""))
    for t, r in RATIO:
        dot(c, g(t, r), RIGHT)
    dot(c, g(500, constant(shift(500), 500) / OTHER), RIGHT, r=0.1, open_=True)
    c.arrow(g(500, 1.088), g(500, 1.052), color="muted", width=0.9)
    words(c, g(500, 1.093), "the odd one: 126.0 in one table,", pos="right", gap=6)
    words(c, g(500, 1.077), "131.8 from another in the same paper", pos="right", gap=6)
