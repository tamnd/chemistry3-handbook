"""O1, Chapter 12, fig:rad-problem-judge. Three drawings of the first turning step: a full arrow, three hooks, two hooks."""

from _o1 import bent
from _o1_12 import page, state, step, way, words

from chb.figlib import FULL, figure

H = 2.45


@figure("o1-12-error-full-arrow", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three rows with a chlorine atom and methane on the left and the products on the right. A: one full arrow goes from the C-H bond to the "
            "chlorine atom, and the products are HCl and CH3 with a single electron. B: three hooks, one from the chlorine atom and two from the "
            "C-H bond, and the products are HCl and CH3 with a single electron. C: two hooks that meet between chlorine and hydrogen, and the "
            "products are HCl and CH3 without a dot.")
def error_full_arrow(c):
    page(c, FULL, H)
    m = step("chlorine-atom-and-methane")
    for k, letter in enumerate("ABC"):
        y = 5.2 - 1.95 * k
        words(c, 0.5, y, letter, "accent")
        d, at = state(c, m, 1, 1.4, y, bond=1.35, letters="all", arrows=letter == "B")
        cl, h, carbon = at(1), at(2), at(3)
        middle, gap = (h + carbon) / 2, (cl + h) / 2
        if letter == "A":
            bent(c, middle + (0, 0.1), cl + (0.32, 0.3), rise=-0.42)
        if letter == "C":
            bent(c, cl + (0.42, 0.06), gap + (0.0, 0.12), rise=0.32, half=True)
            bent(c, middle + (0, 0.1), gap + (0.1, 0.12), rise=-0.42, half=True)
        x = way(c, 7.0, y)
        if letter == "C":
            c.label((x + 0.55, y), r"\mathrm{H{-}Cl\;+\;CH_3}", pos="right", gap=0)
        else:
            c.label((x + 0.55, y), r"\mathrm{H{-}Cl\;+\;CH_3}\,{\bullet}", pos="right", gap=0)
