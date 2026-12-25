"""A3, Chapter 11: drift to the value."""

from _a3_11 import ANALYTE, DISTURB, GREY, Graph, cup, many, model, page, ring, screen, slow, words
from chb.figlib import FULL, figure


@figure("a3-11-drift-to-the-value", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The pH on the screen against the time. The curve starts at 4.00, rises quickly, gets slower and comes near to a dashed "
            "line at 7.00. Three marks show a reading of 6.14 after 10 seconds, 6.75 after 20 seconds and 6.98 after 40 seconds.")
def drift_to_the_value(c):
    page(c, FULL, 2.7)
    g = Graph(c, (0, 60), (3.6, 7.5), (1.5, 1.3, 11.3, 4.7), [0, 10, 20, 30, 40, 50, 60], [4, 5, 6, 7], "seconds after the change of the cup", "pH on the screen")
    c.segment(g(0, 7), g(60, 7), color=GREY, width=0.9, dash="dashed")
    c.path([g(t, v) for t, v in many(slow, 0, 60, 200)], color=ANALYTE, width=1.8)
    for t, who in ((10, "Ann"), (20, "Ben"), (40, "Cleo")):
        x, y = g(t, slow(t))
        ring(c, x, y, 0.14)
        words(c, x + 0.15, y - 0.45, f"{who}: {slow(t):.2f}", pos="right")
    words(c, g(0, 4)[0] + 0.3, g(0, 4)[1], "the last cup", DISTURB, "right")
    model(c, 13.0, 1.7)
