"""B3, Chapter 6, fig:trx-many-weak. The share of the time that a start is taken, with 0 to 4 helpers: the weight is 0.001, and each helper gives 5.94 kJ/mol, a factor of ten. Invented energies."""

import math

from _b3 import note, page
from _b3_01 import plot, words
from _b3_06 import FACTOR, curve
from chb.figlib import FULL, figure


@figure("b3-06-many-weak-make-one-strong", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Five points on an S-shaped curve. Share of the time in percent against the number of helpers: 0.1 at none, 1.0 at one, 9.1 at two, 50 at three, 91 at four.")
def many_weak(c):
    page(c, FULL, 2.35)

    def share(n):
        w = 0.001 * math.exp(n * 5.94 / (0.008314 * 310))
        return 100 * w / (1 + w)
    if any(abs(share(n) - v) > 0.2 for n, v in enumerate((0.1, 1.0, 9.1, 50, 91))):
        raise ValueError([share(n) for n in range(5)])
    at = plot(c, 1.7, 1.15, 10.4, 3.9, (0, 4), (0, 100), (0, 1, 2, 3, 4), (0, 25, 50, 75, 100), "helpers at the start", "percent of the time that the start is taken")
    curve(c, [at(k / 10, share(k / 10)) for k in range(41)], FACTOR, 1.4)
    for n, word in enumerate(("0.1", "1.0", "9.1", "50", "91")):
        p = at(n, share(n))
        c.circle(p, 0.13, fill=FACTOR, color="white", width=0.8)
        words(c, p[0] + (0.2 if n in (0,) else -0.1), p[1] + 0.32, word, "right" if n == 0 else "left")
    note(c, 5.9, 0.4, "invented energies")
