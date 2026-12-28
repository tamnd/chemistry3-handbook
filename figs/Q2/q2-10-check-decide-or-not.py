"""Q2, Chapter 10, fig:irn-check-decide. Three invented cases with two candidates each, and the spread of the method."""

from _q2_10 import FULL, GREY, HYBRID, SMALL, page, rect, words

from chb.figlib import figure

CASES = ((2.0, 1.8, 9.5), (2.0, 1.2, 2.1), (2.0, 7.0, 10.5))


@figure("q2-10-check-decide-or-not", size=(FULL, 2.3), kind="graph",
        alt="Three cases with a grey band of 2 ppm for the spread on known molecules. Case 1: A has a misfit of 1.8 and B of 9.5. Case 2: A 1.2 and B 2.1. "
            "Case 3: A 7.0 and B 10.5.")
def fig(c):
    page(c, FULL, 2.3)
    for i, (spread, a, b) in enumerate(CASES):
        x, k = 0.9 + 4.45 * i, 0.32
        rect(c, x, 1.0, x + 3.4, 1.0 + k * spread, fill=GREY, k=0.7)
        c.segment((x, 1.0), (x + 3.4, 1.0), width=0.9)
        c.segment((x, 1.0), (x, 4.75), width=0.9)
        for t in (0, 5, 10):
            c.segment((x - 0.1, 1.0 + k * t), (x, 1.0 + k * t), width=0.8)
            words(c, x - 0.3, 1.0 + k * t, str(t), size=SMALL)
        for u, v, s in ((1.0, a, "A"), (2.4, b, "B")):
            c.segment((x + u, 1.0), (x + u, 1.0 + k * v), color=HYBRID, width=9)
            words(c, x + u, 0.6, s)
        words(c, x + 1.7, 5.3, f"case {i + 1}")
    words(c, 6.8, 0.05, "misfit in ppm. Grey: the spread on known molecules", size=SMALL)
