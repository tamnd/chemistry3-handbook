"""S15, Chapter 11, fig:bur-problem-class. Twenty invented results of a class as a plot of dots."""

from statistics import median

from _s15 import MARK, page
from _s15_11 import words

from chb.figlib import FULL, figure

RESULTS = [4.7] + [4.8] * 2 + [4.9] * 4 + [5.0] * 6 + [5.1] * 3 + [5.2] * 2 + [5.3] + [6.2]
# The sums in tenths of a gram: 1011 / 200 = 5.055, which rounds to 5.06, and 949 / 190 = 4.9947, which rounds to 4.99.
assert len(RESULTS) == 20 and [sum(round(10 * v) for v in r) for r in (RESULTS, RESULTS[:-1])] == [1011, 949] and median(RESULTS) == 5.0


@figure("s15-11-problem-class", size=(FULL, 2.0), kind="graph",
        alt="A plot of dots over a line from 4.6 to 6.3 g in 100 mL. One dot at 4.7, two at 4.8, four at 4.9, six at 5.0, three at 5.1, two at 5.2, one at 5.3, and one far away at 6.2.")
def f(c):
    page(c, FULL, 2.0)

    def at(v):
        return 0.9 + (v - 4.6) * 6.9

    y = 1.35
    c.arrow((0.4, y), (13.1, y), width=1.0)
    for k in range(18):
        v = 4.6 + k / 10
        c.segment((at(v), y - (0.12 if k % 2 == 0 else 0.07)), (at(v), y), width=0.8)
        if k % 2 == 0:
            c.text((at(v), y - 0.15), f"{v:.1f}", pos="below", gap=1)
    seen = {}
    for v in RESULTS:
        n = seen[v] = seen.get(v, 0) + 1
        c.circle((at(v), y + 0.28 + 0.52 * (n - 1)), 0.2, n=28, width=0.8, fill=MARK)
    words(c, 6.73, 0.35, "grams of acid in 100 mL of vinegar")
