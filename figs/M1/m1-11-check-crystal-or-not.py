"""M1, Chapter 11, fig:tac-check-crystal. Check question: three packs of chains. A has all groups on one side, B has no pattern, C is one-sided with a longer group here and there."""

from _m1_11 import LOOSE, comb, page, panel, words
from chb.figlib import FULL, figure


@figure("m1-11-check-crystal-or-not", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three boxes A, B and C with three chains each. In A all beads are above the line. In B they are on both sides. In C they are above the line, and some are large orange squares.")
def check_crystal_or_not(c):
    page(c, FULL, 2.6)
    for x0, name, rows_ in ((0.2, "A", ("uuuuuuu", "uuuuuuu", "uuuuuuu")), (4.7, "B", ("uduuddu", "dduduud", "uududdd")), (9.2, "C", ("uuuuuuu", "uuuuuuu", "uuuuuuu"))):
        panel(c, x0, 0.25, x0 + 4.05, 5.6, k=0.97)
        words(c, x0 + 0.3, 6.0, name)
        for j, word in enumerate(rows_):
            xs = comb(c, x0 + 0.65, 4.4 - 1.6 * j, word, step=0.46, high=0.45, r=0.11)
            for k in {0: (2,), 1: (0, 5), 2: (3,)}[j] if name == "C" else ():
                c.segment((xs[k], 4.4 - 1.6 * j), (xs[k], 5.0 - 1.6 * j), color="ink", width=1.0)
                c.polygon([(xs[k] - 0.17, 4.7 - 1.6 * j), (xs[k] + 0.17, 4.7 - 1.6 * j), (xs[k] + 0.17, 5.15 - 1.6 * j), (xs[k] - 0.17, 5.15 - 1.6 * j)], fill=LOOSE, color="ink", width=0.8)
