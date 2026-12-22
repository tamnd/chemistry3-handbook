"""F3, Chapter 5, fig:bud-type-a. The 20 simulated fills of Chapter 3 and what they foretell for five fills in one cup."""

from collections import Counter
from math import sqrt
from random import Random

from _f3_04 import deviation, mean
from _f3_05 import DISPLAY, READ, SPREAD, reach

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

# The same numbers as in f3-03-lab-result: simulated with a fixed start.
_r = Random(1)
FILLS = [round(_r.gauss(9.98, 0.10), 2) for _ in range(20)]
S = deviation(FILLS)
FIVE = sqrt(5) * S
assert abs(S - 0.097) < 0.0005 and f"{sqrt(5) * 0.097:.2f} {100 * sqrt(5) * 0.097 / DISPLAY:.2f}" == "0.22 0.43"


@figure("f3-05-type-a", size=(FULL * 0.9, 2.3), aspect="auto", kind="graph",
        alt="Two rows over one axis of the distance from the mean, from minus 0.3 to 0.3 grams. Above, 20 dots of single fills with a range "
            "of 0.097 grams on each side. Below, a range of 0.22 grams on each side for five fills in one cup.")
def type_a(c):
    f = ph.Frame(c, (-0.52, 0.52), (0, 5))
    c.segment(f(-0.33, 0), f(0.33, 0), width=0.7)
    for t in (-0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3):
        c.segment(f(t, 0), f(t, -0.1), width=0.6)
        c.text(f(t, -0.42), f"{t:g}".replace("-", "−"), size="footnotesize", pos="center")
    c.text(f(0, -1.05), "distance from the mean, in g", pos="center")
    seen = Counter()
    for v in sorted(FILLS):
        k = round((v - mean(FILLS)) / 0.02)
        c.point(f(0.02 * k, 3.4 + 0.36 * seen[k]), color=READ, r=2.0)
        seen[k] += 1
    for y, u, name, words in ((2.8, S, "20 single fills", "0.097 g"), (1.0, FIVE, "five fills in one cup", "0.22 g")):
        a, b = f(-u, y), f(u, y)
        reach(c, a[0], b[0], a[1], cap=0.06)
        c.text(f(-0.51, y), name, pos="right", gap=0)
        c.text(f(u + 0.02, y), words, pos="right", gap=0, color=SPREAD)
    c.point(f(0, 1.0), color=SPREAD, r=2.6)
