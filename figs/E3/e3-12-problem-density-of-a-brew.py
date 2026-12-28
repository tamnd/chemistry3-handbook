"""E3, Chapter 12, fig:mbc-problem-density. The density of a vat on eleven days, invented data."""

from _e3_12 import (
    FULL,
    dot,
    figure,
    graph,
    page,
    words,
)


@figure("e3-12-problem-density-of-a-brew", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Eleven open rings. The density falls slowly from 1.048 on day 0, faster between day 1 and day 3, and then less and "
            "less. From day 8 on it stays at 1.010 grams per millilitre.")
def problem_density_of_a_brew(c):
    page(c, FULL, 2.35)
    D = (1.048, 1.045, 1.036, 1.026, 1.019, 1.014, 1.012, 1.011, 1.010, 1.010, 1.010)
    f = graph(c, (0, 10), (1.0, 1.06), (1.6, 1.35, 12.6, 5.0), list(range(11)), [1.0, 1.01, 1.02, 1.03, 1.04, 1.05, 1.06], "days", "density in g/mL", yl=["1.00", "1.01", "1.02", "1.03", "1.04", "1.05", "1.06"])
    for k, v in enumerate(D):
        dot(c, f.P((k, v)), "open", r=0.12)
    words(c, 9.6, 4.09, "open rings: invented data", color="mutedtext")
