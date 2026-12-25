"""M1, Chapter 8, fig:cei-problem-order. Three monomers with one double bond and different groups."""

from _m1_08 import FULL, W, figure, page, shape, words


@figure("m1-08-problem-order-three", size=(FULL, 1.2), kind="structure",
        alt="Three formulas. a, but-1-ene. b, 2-methylbut-1-ene. c, 2,3-dimethylbut-1-ene.")
def f(c):
    page(c, FULL, 1.2)
    for k, (name, text) in enumerate((("but-1-ene", "(a) but-1-ene"), ("2-methylbut-1-ene", "(b) 2-methylbut-1-ene"), ("2-3-dimethylbut-1-ene", "(c) 2,3-dimethylbut-1-ene"))):
        x = W * (k + 0.5) / 3
        shape(c, name, x, 1.85)
        words(c, x, 0.4, text)
