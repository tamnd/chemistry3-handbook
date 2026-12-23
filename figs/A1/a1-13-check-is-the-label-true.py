"""A1, Chapter 13, fig:ubg-check-label. Three results and one label, for the check."""

from _a1_13 import ANALYTE, STRUT, WRONG, W, graph, page, whisker
from chb.figlib import FULL, figure

H = 1.95


@figure("a1-13-check-is-the-label-true", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three bars on one axis with a dashed line of the label at 500 mg. Box A goes from 477 to 491. Box B is long and goes from 472 to 512. Box C goes from 493 to 505.")
def label(c):
    page(c, FULL, H)
    f = graph(c, (468, 516), (0, 4), (1.5, 1.15, W - 0.4, 4.3), "vitamin C in one tablet, in mg", "", range(470, 516, 10), [1, 2, 3], None, [r"\text{box C}", r"\text{box B}", r"\text{box A}"], grid=False)
    c.segment(f(500, 0), f(500, 4), color=WRONG, width=1.4, dash="dashed")
    c.text(f(500, 4), STRUT + "label 500", pos="above", color=WRONG)
    for y, m, u in ((3, 484, 7), (2, 492, 20), (1, 499, 6)):
        whisker(c, f(m - u, y), f(m + u, y), ANALYTE, 2.6, 0.16)
        if y == 1:
            c.text(f(m + u, y), STRUT + rf"{m} $\pm$ {u}", pos="right", gap=8)
        else:
            c.text(f(m, y), STRUT + rf"{m} $\pm$ {u}", pos="above", gap=5)
