"""E3, Chapter 8. Problem: five readings of a row of dilutions. Invented."""

from _e3_08 import FULL, dot, figure, graph, page


@figure("e3-08-problem-dilution", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The reading of an instrument against the share of cabbage water. Five open rings at the shares 0.05, 0.10, 0.20, "
             "0.50 and 1.00 with the readings 0.12, 0.24, 0.48, 1.14 and 1.75. All are invented.")
def problem_dilution(c):
    page(c, FULL, 2.7)
    f = graph(c, (0, 1.05), (0, 2.5), (1.2, 1.15, 13.0, 6.0), (0, 0.2, 0.4, 0.6, 0.8, 1.0), (0, 0.5, 1, 1.5, 2, 2.5), "share of cabbage water in the sample", "reading of the instrument", xl=("0", "0.2", "0.4", "0.6", "0.8", "1"), yl=("0", "0.5", "1", "1.5", "2", "2.5"))
    for x, y in ((0.05, 0.12), (0.10, 0.24), (0.20, 0.48), (0.50, 1.14), (1.00, 1.75)):
        dot(c, f.P((x, y)), "open")
