"""O1, Chapter 13, fig:oxy-check-side. Three products of opened epoxides for the check question."""

from _o1_13 import page, shape, words

from chb.figlib import FULL, figure

H = 1.35
THREE = ("2-ethoxy-2-methylpropan-1-ol", "1-ethoxy-2-methylpropan-2-ol", "trans-2-methoxy-1-methylcyclohexan-1-ol")


@figure("o1-13-check-which-side-opens", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three products. 1: 2-ethoxy-2-methylpropan-1-ol. 2: 1-ethoxy-2-methylpropan-2-ol. 3: trans-2-methoxy-1-methylcyclohexan-1-ol.")
def check_side(c):
    page(c, FULL, H)
    for k, name in enumerate(THREE):
        x = 2.3 + 4.45 * k
        shape(c, name, x, 1.7)
        words(c, x - 2.0, 3.1, f"{k + 1}", "accent")
