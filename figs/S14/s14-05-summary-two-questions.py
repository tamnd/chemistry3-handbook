"""S14, Chapter 5, fig:une-summary-two-questions. Is a bond polar? Is the molecule polar? Two questions, one after the other."""

from _s14_05 import MARK, page
from _s14_tags import box, link
from chb.figlib import FULL, figure

GREY, GOLD = "#6B7280", "#B45309"


@figure("s14-05-summary-two-questions", size=(FULL, 3.0), kind="map",
        alt="A map. The first question: is a bond polar? Compare two numbers of the table. If no, the molecule has no ends as a rule, for example H2. If yes, the "
            "second question: do the arrows cancel? Look at the shape. If they cancel, no ends: CO2 and CCl4. If a sum is left, two ends: H2O and SO2.")
def two(c):
    page(c, FULL, 3.0)
    a = box(c, 3.1, 6.35, 5.4, 1.55, [r"\textbf{1. Is a bond polar?}", "Compare two numbers", "of the table."], MARK, strong=True)
    b = box(c, 3.1, 3.55, 5.4, 1.55, [r"\textbf{2. Do the arrows cancel?}", "You need the shape", "of the molecule."], MARK, strong=True)
    n = box(c, 10.4, 6.35, 5.0, 1.55, [r"\textbf{no ends}, as a rule", r"$\mathrm{H_2}$, $\mathrm{Cl_2}$"], GREY)
    z = box(c, 10.4, 3.55, 5.0, 1.55, [r"\textbf{polar bonds, no ends}", r"$\mathrm{CO_2}$, $\mathrm{CCl_4}$, $\mathrm{BF_3}$"], GREY)
    p = box(c, 3.1, 0.9, 5.4, 1.2, [r"\textbf{a polar molecule}, two ends", r"$\mathrm{H_2O}$, $\mathrm{SO_2}$, HCl"], GOLD, strong=True)
    link(c, a, n, "no")
    link(c, a, b, "yes")
    link(c, b, z, "yes")
    link(c, b, p, "no, a sum is left", side=1)
