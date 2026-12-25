"""M1, Chapter 10: datalab axes."""

from _m1_10 import graph, page, words

from chb.figlib import FULL, figure


H = 2.4


@figure("m1-10-datalab-axes", size=(FULL, H), aspect="auto", kind="graph",
        alt="Empty axes: chains for each agent from 0.8 to 1.3 against the starter for each agent from 0 to 0.7. A thick grey line lies at 1.")
def axes(c):
    page(c, FULL, H)
    f = graph(c, (0, 0.7), (0.8, 1.3), (1.4, 1.2, 12.9, 5.2), tuple(round(0.1 * k, 1) for k in range(8)), (0.8, 0.9, 1, 1.1, 1.2, 1.3), "starter for each agent", "chains for each agent")
    c.segment(f(0, 1), f(0.7, 1), color="muted", width=3.0)
    words(c, *f(0.69, 1.04), "one chain for each agent", "mutedtext", "left")
