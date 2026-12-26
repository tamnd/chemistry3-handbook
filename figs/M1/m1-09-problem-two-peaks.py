"""M1, Chapter 9, fig:cop-problem-two-peaks. All chains of the model pair when 99 of 100 units have reacted."""

from _m1_09 import MODEL, ONE, drift, graph, page, tint
from chb.figlib import FULL, figure


@figure("m1-09-problem-two-peaks", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A bar graph of the chains of one product by their share of A, in ten classes. The highest bar is between 0.7 and 0.8, a second hill is between 0 and 0.1.")
def problem_two_peaks(c):
    page(c, FULL, 2.8)
    n = 3960
    rows = drift(0.5, *MODEL, [0.99 * (k + 0.5) / n for k in range(n)])
    count = [0] * 10
    for r in rows:
        count[min(9, int(10 * r[2]))] += 100 / n
    f = graph(c, (0, 1), (0, 50), (2.8, 1.25, 10.6, 6.1), [0, 0.2, 0.4, 0.6, 0.8, 1], [0, 10, 20, 30, 40, 50], "share of A in a chain", "of 100 units")
    for k, v in enumerate(count):
        c.polygon([f(k / 10 + 0.008, 0), f(k / 10 + 0.092, 0), f(k / 10 + 0.092, v), f(k / 10 + 0.008, v)], fill=tint(ONE, 0.55), color=ONE, width=0.9)
