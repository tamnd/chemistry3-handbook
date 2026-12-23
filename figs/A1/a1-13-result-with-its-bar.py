"""A1, Chapter 13, fig:ubg-result-bar. The result with its expanded uncertainty, the label, and the five tablets."""

from _a1_13 import PRODUCT, STRUT, WRONG, W, dot, graph, page, whisker
from chb.figlib import FULL, figure

H = 1.85


@figure("a1-13-result-with-its-bar", size=(FULL, H), aspect="auto", kind="graph",
        alt="A thick bar from 488 to 504 mg with a dot at 496. The dashed line of the label at 500 goes through it. Below are the five single tablets as open points between 490.8 and 500.5.")
def result(c):
    page(c, FULL, H)
    f = graph(c, (484, 508), (0, 3), (0.4, 1.15, W - 0.4, 4.0), "vitamin C in one tablet, in mg", "", range(484, 509, 4), [], None, [])
    c.segment(f(500, 0), f(500, 3), color=WRONG, width=1.4, dash="dashed")
    c.text(f(500, 3), STRUT + "label 500", pos="above", color=WRONG)
    whisker(c, f(488, 2.05), f(504, 2.05), PRODUCT, 3.4, 0.2)
    c.text(f(496, 2.05), STRUT + r"496 $\pm$ 8", pos="above", gap=6)
    for m in (491.7, 500.5, 497.6, 490.8, 499.4):
        dot(c, f(m, 0.75), "ink", 0.11, hollow=True)
    c.text(f(490.2, 0.75), STRUT + "five tablets", pos="left", color="mutedtext")
