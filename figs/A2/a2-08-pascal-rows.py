"""A2, Chapter 8, fig:cpl-pascal. The combs of zero to six equal neighbours, with their letters and names."""

from _a2_08 import FULL, GREY, PROTON, STRUT, bars, figure, page, row

NAMES = (("s", "singlet"), ("d", "doublet"), ("t", "triplet"), ("q", "quartet"), ("quint", "quintet"), ("sext", "sextet"), ("sept", "septet"))


@figure("a2-08-pascal-rows", size=(FULL, 3.55), aspect="auto", kind="drawing",
        alt="Seven rows of bars, one under the other. The numbers under the bars are 1; 1, 1; 1, 2, 1; 1, 3, 3, 1; 1, 4, 6, 4, 1; 1, 5, 10, 10, 5, 1; and "
            "1, 6, 15, 20, 15, 6, 1. On the left is the number of neighbours, from 0 to 6, and on the right the letter and the name, from singlet to septet.")
def rows(c):
    page(c, FULL, 3.55)
    for n, (letter, name) in enumerate(NAMES):
        y, x0 = 8.05 - 1.24 * n, 6.3 - 0.5 * n
        c.segment((2.9, y), (9.7, y), color=GREY, width=0.6)
        bars(c, x0, 1.0, y, row(n), 0.72, PROTON, 3.0)
        for k, v in enumerate(row(n)):
            c.text((x0 + k, y - 0.23), STRUT + str(v), size="footnotesize")
        c.text((0.2, y + 0.25), STRUT + f"{n} neighbour" + ("" if n == 1 else "s"), pos="right", gap=0)
        c.text((10.2, y + 0.25), STRUT + letter, pos="right", gap=0, color=PROTON)
        c.text((11.4, y + 0.25), STRUT + name, pos="right", gap=0)
