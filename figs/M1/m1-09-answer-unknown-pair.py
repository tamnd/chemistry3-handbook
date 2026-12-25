"""M1, Chapter 9, fig:cop-answer-unknown-pair. Each point of the problem allows a line of pairs. Five lines meet near 2 and 0.4."""

from _m1_09 import ONE, THREE, TWO, graph, page, words
from chb.figlib import FULL, figure


@figure("m1-09-answer-unknown-pair", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Six straight lines with the first ratio to the right and the second upwards. Five of them meet near 2 and 0.4. The line of the third point passes far from this spot.")
def answer_unknown_pair(c):
    page(c, FULL, 3.2)
    f = graph(c, (0, 4), (0, 2), (1.5, 1.25, 8.3, 6.65), [0, 1, 2, 3, 4], [0, 0.5, 1, 1.5, 2], "$r_1$", "$r_2$")
    for x, y in ((0.10, 0.21), (0.25, 0.43), (0.40, 0.47), (0.55, 0.72), (0.70, 0.83), (0.85, 0.92)):
        up, base = x * x * (1 - y) / (y * (1 - x) ** 2), x * (1 - 2 * y) / (y * (1 - x))
        a, b = max(0, -base / up), min(4, (2 - base) / up)
        bad = x == 0.40
        c.segment(f(a, base + up * a), f(b, base + up * b), color=TWO if bad else ONE, width=1.5, dash="dashed" if bad else "solid")
    c.circle(f(2, 0.4), 0.24, color=THREE, width=1.6)
    words(c, 8.8, 4.6, "the third point", pos="right", colour=TWO)
    words(c, 8.8, f(0, 0.4)[1], "the other five meet here", pos="right", colour=THREE)
