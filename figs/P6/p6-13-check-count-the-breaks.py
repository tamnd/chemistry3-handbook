"""P6, Chapter 13, fig:nei-check-breaks. Three rings of six squares for the reader to count."""

from _p6_13 import FULL, cell, cos, page, radians, sin, words
from chb.figlib import figure


@figure("p6-13-check-count-the-breaks", size=(0.9 * FULL, 1.6), kind="drawing",
        alt="Three rings of six squares. A: all dark. B: three dark squares, then three light ones. C: dark and light take turns.")
def f(c):
    page(c, 0.9 * FULL, 1.6)
    for x, name, s in ((2.0, "A", "DDDDDD"), (6.05, "B", "DDDLLL"), (10.1, "C", "DLDLDL")):
        for i, m in enumerate(s):
            w = radians(120 - 60 * i)
            cell(c, x + 1.15 * cos(w) - 0.31, 2.35 + 1.15 * sin(w) - 0.31, 0.62, m == "D")
        words(c, x, 2.35, name)
