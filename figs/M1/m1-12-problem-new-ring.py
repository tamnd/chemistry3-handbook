"""M1, Chapter 12, fig:rop-problem-new-ring. Cycloocta-1,5-diene."""

from _m1_12 import FULL, figure, page, shape

WIDE = 0.6 * FULL


@figure("m1-12-problem-new-ring", size=(WIDE, 0.95), kind="structure",
        alt="A ring of eight carbon atoms with two double bonds on opposite sides.")
def f(c):
    page(c, WIDE, 0.95)
    shape(c, "cycloocta-1-5-diene", 2.54 * WIDE / 2, 1.2, bond=0.75)
