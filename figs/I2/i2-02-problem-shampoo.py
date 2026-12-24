"""I2, Chapter 2, fig:lig-shampoo. Etidronate and citrate as ions with all their lone pairs."""

from _i2_02 import molecule, page, panel, put

from chb.figlib import FULL, figure


@figure("i2-02-problem-shampoo", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Left the etidronate ion with four charges: two phosphorus atoms on one carbon, each with three oxygen atoms, and an OH group and a methyl group on the "
            "same carbon. Right the citrate ion with three charges: three acid groups without protons and one OH group. All lone pairs are drawn.")
def problem_shampoo(c):
    page(c, FULL, 2.3)
    panel(c, 0.1, 0.15, 6.3, 5.7, r"etidronate, 4$-$")
    panel(c, 6.45, 0.15, 13.35, 5.7, r"citrate, 3$-$")
    put(c, molecule("etidronate-4"), (3.2, 2.65), bond=1.05, pairs="all")
    put(c, molecule("citrate-3"), (9.9, 2.65), bond=0.93, pairs="all")
