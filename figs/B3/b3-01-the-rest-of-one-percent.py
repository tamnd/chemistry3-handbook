"""B3, Chapter 1, fig:tfp-rest. One percent by mass and one to one by number. Computed: 1 microgram of DNA with threads of 5000 pairs, and a protein of 30,000 g/mol."""

from _b3 import DNA, PROTEIN, page
from _b3_01 import helix, panel, words
from _b3_numbers import PAIR_MASS
from chb.figlib import FULL, figure

NA = 6.02214076e23


@figure("b3-01-the-rest-of-one-percent", size=(FULL, 2.75), aspect="auto", kind="particles",
        alt="Left a square of a hundred dots, 99 of them for DNA and one for protein. Right twelve threads of DNA, and twelve small balls of protein between them.")
def the_rest_of_one_percent(c):
    page(c, FULL, 2.75)
    threads, protein = 0.99e-6 / (5000 * PAIR_MASS) * NA, 1e-8 / 3e4 * NA
    if not 0.9 < threads / protein < 1.1:
        raise ValueError("the picture says one to one")
    panel(c, 0.1, 0.85, 6.0, 6.3, DNA, 0.97)
    panel(c, 6.6, 0.85, 13.4, 6.3, DNA, 0.97)
    words(c, 3.05, 6.65, "by mass: 99 to 1")
    words(c, 10.05, 6.65, "by number: 1 to 1")
    for k in range(100):
        x, y = 0.75 + 0.51 * (k % 10), 1.28 + 0.51 * (k // 10)
        c.circle((x, y), 0.17, fill=PROTEIN if k == 37 else DNA, color=None)
    for k in range(12):
        a, b = 6.9 + 2.25 * (k % 3), 5.7 - 1.3 * (k // 3)
        helix(c, a, b, 1.65, high=0.13, turns=2.2, width=1.1)
        c.circle((a + (0.35, 1.2, 0.75, 1.5)[(k * 5 + 1) % 4], b - 0.55), 0.16, fill=PROTEIN, color=None)
    c.circle((2.1, 0.4), 0.17, fill=DNA, color=None)
    words(c, 2.4, 0.4, "1 percent of the mass", "right")
    c.circle((6.75, 0.4), 0.16, fill=PROTEIN, color=None)
    words(c, 7.05, 0.4, "protein", "right")
    helix(c, 9.0, 0.4, 1.0, high=0.13, turns=1.4, width=1.1)
    words(c, 10.2, 0.4, "a thread of 5000 pairs", "right")
