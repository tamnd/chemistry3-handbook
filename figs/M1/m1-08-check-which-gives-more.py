"""M1, Chapter 8, fig:cei-check-which-gives-more. Two monomers that differ in one methyl group."""

from _m1_08 import FULL, W, figure, page, panel, shape, words


@figure("m1-08-check-which-gives-more", size=(FULL, 1.45), kind="structure",
        alt="The skeletal formulas of methyl acrylate and of methyl methacrylate. The second one has one more methyl group at the double bond.")
def f(c):
    page(c, FULL, 1.45)
    m = W / 2
    for x, name, t in ((m / 2, "methyl-acrylate", "methyl acrylate"), (1.5 * m, "methyl-methacrylate", "methyl methacrylate")):
        panel(c, x - m / 2 + 0.1, 0.1, x + m / 2 - 0.1, 3.58)
        shape(c, name, x, 2.15)
        words(c, x, 0.5, t)
