"""T3, Chapter 11, fig:fpr-check-same. Three pairs of results with their ranges."""

import math

from _t3 import MASS, page, says, words
from _t3_11 import PAPER, bar, graph, phi

from chb.figlib import figure

PAIRS = (("1", 2.0, 2.2, 0.25), ("2", 1.0, 2.6, 0.20), ("3", 2.2, 2.8, 0.20))           # name, A, B, spread
WINS = [phi(math.log(b / a) / (s * math.sqrt(2))) for _, a, b, s in PAIRS]
assert [round(100 * w) for w in WINS] == [61, 100, 80]


@figure("t3-11-check-same-or-not", size=(5.3, 2.8), kind="graph", aspect="auto",
        alt="Three pairs of upright bars with thin range lines. Pair 1: 2.0 and 2.2 kilograms, the ranges reach from 1.2 to 3.6 and overlap nearly completely. Pair 2: 1.0 and 2.6 kilograms, the ranges do not meet. Pair 3: 2.2 and 2.8 kilograms, the ranges overlap by about half.")
def fig(c):
    page(c, 5.3, 2.8)
    f = graph(c, (1.5, 1.75, 12.7, 5.9), (0, 12), (0, 4.5), [], [0, 1, 2, 3, 4], "", "kg CO$_2$e for one job")
    for k, (name, a, b, s) in enumerate(PAIRS):
        for j, (v, ink) in enumerate(((a, MASS), (b, PAPER))):
            x = 1.0 + 4 * k + 1.1 * j
            p, q = f(x, 0), f(x + 0.8, v)
            bar(c, p[0], p[1], q[0] - p[0], q[1] - p[1], ink, hatch=False, k=0.6)
            lo, hi = (v * math.exp(z * 1.96 * s) for z in (-1, 1))
            c.segment(tuple(f(x + 0.4, lo)), tuple(f(x + 0.4, hi)), width=1.1)
            for z in (lo, hi):
                c.segment(tuple(f(x + 0.28, z)), tuple(f(x + 0.52, z)), width=1.1)
            words(c, f(x + 0.4, 0)[0], 1.45, "AB"[j])
        words(c, f(1.95 + 4 * k, 0)[0], 0.95, f"pair {name}")
    says(c, 13.2, 0.3, "invented")
