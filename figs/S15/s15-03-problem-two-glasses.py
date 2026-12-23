"""S15, Chapter 3, fig:tbl-problem-two-glasses. A box with eight molecules of water and a box with five molecules of CO2."""

from _s15 import MARK, page

from chb.figlib import figure
from chb.figlib import chem as ch

W = 5.03


@figure("s15-03-problem-two-glasses", size=(W, 1.9), kind="particles",
        alt="Two boxes. The left one has eight molecules of water, the right one five molecules of carbon dioxide. A line says that each drawn molecule stands for 0.10 mol.")
def f(c):
    page(c, W, 1.9)
    for x, s, n, r in ((0.6, "H2O", 8, 0.32), (6.9, "CO2", 5, 0.32)):
        b = ch.box(c, x, 1.15, x + 5.3, 4.5)
        ch.fill(c, b, {s: n}, r=r, seed=5)
    c.text((3.25, 0.8), "water")
    c.label((9.55, 0.8), r"\mathrm{CO_2}", pos="center")
    c.text((6.4, 0.3), "each drawn molecule stands for 0.10 mol", color=MARK)
