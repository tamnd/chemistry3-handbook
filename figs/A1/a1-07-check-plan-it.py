"""A1, Chapter 7, fig:edt-check-plan. Three mixtures and four plans, for the check. P goes with 2, Q with 1, R with 3."""

from _a1_07 import AL, CA, EDGE, MG, STRUT, ZN, logk, page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

MIX = (("P", "Zn^2+", ZN, "Mg^2+", MG), ("Q", "Ca^2+", CA, "Mg^2+", MG), ("R", "Al^3+", AL, "Mg^2+", MG))
PLANS = ("pH 12, EDTA directly", "pH 5, EDTA directly", "pH 5, too much EDTA, zinc back", "pH 10, EDTA directly")
assert logk("Zn", 5) - logk("Mg", 5) > 6 and logk("Al", 5) - logk("Mg", 5) > 6 and logk("Ca", 10) - logk("Mg", 10) < 2


@figure("a1-07-check-plan-it", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left, three mixtures. P has zinc and magnesium, zinc is wanted. Q has calcium and magnesium, calcium is wanted. R has aluminium and magnesium, aluminium is wanted. "
            "Right, four plans: 1, pH 12, EDTA directly. 2, pH 5, EDTA directly. 3, pH 5, too much EDTA, zinc back. 4, pH 10, EDTA directly.")
def plan(c):
    page(c, FULL, 2.6)
    c.text((2.6, 6.2), STRUT + "mixture")
    c.text((9.6, 6.2), STRUT + "plan")
    for k, (name, one, c1, two, c2) in enumerate(MIX):
        y = 4.95 - 1.75 * k
        c.rounded_rect(0.2, y - 0.62, 5.0, y + 0.62, 0.12, color=EDGE, width=0.9, fill="#FBFCFE")
        c.text((0.75, y), STRUT + name)
        c.label((2.3, y), ch.tex(one), pos="center", gap=0, color=c1, size="normalsize")
        c.segment((1.85, y - 0.36), (2.75, y - 0.36), color=c1, width=1.8)
        c.label((3.9, y), ch.tex(two), pos="center", gap=0, color=c2, size="normalsize")
    for k, words in enumerate(PLANS):
        y = 5.13 - 1.29 * k
        c.rounded_rect(6.0, y - 0.45, 13.25, y + 0.45, 0.12, color=EDGE, width=0.9, fill="#FFF9F0")
        c.text((6.5, y), STRUT + str(k + 1))
        c.text((7.1, y), STRUT + words, pos="right", gap=0)
