"""S15, Chapter 11, fig:bur-counts-all-acids. Six molecules of acetic acid and one of citric acid give nine H+."""

from _s15 import COUNTS, TWO, page
from _s15_11 import MARK, ion, words

from chb.figlib import FULL, figure, tint


def acid(c, x, y, name, n, colour):
    """An acid molecule as a frame with its formula, and the H+ that it can give under it."""
    c.rounded_rect(x - 0.98, y - 0.3, x + 0.98, y + 0.3, 0.12, color=colour, width=1.0, fill=tint(colour, 0.88))
    c.label((x, y), name, pos="center")
    for i in range(n):
        u = x + (i - (n - 1) / 2) * 0.66
        c.segment((u, y - 0.3), (u, y - 0.5), width=0.9)
        ion(c, u, y - 0.72, "H+", 0.28)


@figure("s15-11-counts-all-acids", size=(FULL, 2.0), kind="particles",
        alt="Six frames with the formula CH3COO-, each with one H+ joined to it, and one frame with the formula C6H5O7 3- with three H+ joined to it. A line under all of them says: the titration counts nine H+.")
def f(c):
    page(c, FULL, 2.0)
    for i in range(6):
        acid(c, 1.3 + 2.4 * (i % 3), 4.0 - 1.55 * (i // 3), r"\mathrm{CH_3COO^-}", 1, TWO)
    acid(c, 11.0, 3.3, r"\mathrm{C_6H_5O_7^{3-}}", 3, COUNTS)
    words(c, 3.7, 4.75, "acetic acid")
    words(c, 11.0, 4.05, "citric acid")
    c.brace((12.3, 1.35), (0.3, 1.35))
    words(c, 6.3, 0.55, r"the titration counts 6 + 3 = 9 H$^+$", color=MARK)
