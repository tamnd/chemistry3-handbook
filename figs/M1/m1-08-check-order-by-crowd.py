"""M1, Chapter 8, fig:cei-check-order. Two pairs of monomers for the check question."""

from _m1_08 import FULL, W, figure, page, panel, shape, words

PAIRS = (("pair 1", ("propene", "2-methylpropene")), ("pair 2", ("methyl-acrylate", "methyl-methacrylate")))


@figure("m1-08-check-order-by-crowd", size=(FULL, 1.55), kind="structure",
        alt="Two pairs of formulas. Pair 1: propene and 2-methylpropene. Pair 2: methyl acrylate and methyl methacrylate.")
def f(c):
    page(c, FULL, 1.55)
    for (title, names), (x0, x1) in zip(PAIRS, ((0.1, 5.5), (5.7, W - 0.1)), strict=True):
        panel(c, x0, 0.1, x1, 3.85)
        words(c, (x0 + x1) / 2, 3.45, title, "mutedtext")
        for k, name in enumerate(names):
            x = x0 + (x1 - x0) * (0.25 + 0.5 * k)
            shape(c, name, x, 2.0)
            words(c, x, 0.55, name.replace("methyl-", "methyl ") if name.startswith("methyl") else name)
