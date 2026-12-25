"""A3, Chapter 11: check which line."""

from _a3_11 import INK, Graph, ion, model, nernst, page, ring, words
from chb.figlib import FULL, figure


@figure("a3-11-check-which-line", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Three lines, voltage against activity. A rises by 59 millivolts for each step of ten, B rises by about 30, and C falls "
            "by 59.")
def check_which_line(c):
    page(c, FULL, 2.6)
    g = Graph(c, (-5, -1), (-30, 260), (1.7, 1.3, 10.2, 4.4), [(k, f"$10^{{{k}}}$") for k in range(-5, 0)], [0, 100, 200], "activity of the ion of the electrode", "voltage, mV")
    for s, b, t in ((nernst(), 10, "A"), (nernst(charge=2), 40, "B"), (-nernst(), 220, "C")):
        c.segment(g(-5, b), g(-1, b + 4 * s), color=INK, width=1.7)
        for k in range(5):
            ring(c, *g(-5 + k, b + s * k), 0.1)
        words(c, 12.1, g(-1, b + 4 * s)[1], t, pos="right")
    model(c, 13.3, 6.2)
