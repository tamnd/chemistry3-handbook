"""S15, Chapter 3, fig:tbl-which-way-to-divide. Ten grams of salt, divided and multiplied by 58.4: a pinch of a mole or a sack of salt."""

from _s15 import GREY, MARK, ONE, bag, page
from _s15_03 import heap, weigh

from chb.figlib import FULL, figure

assert round(584 * 58.44 / 1000) == 34


@figure("s15-03-which-way-to-divide", size=(FULL, 2.35), kind="drawing",
        alt="Two rows. Both start with 10 g of salt on a scale. In the upper row the sum divides by 58.4 and gives 0.17 mol, less than the number of grams: it can be right. In the lower row it multiplies and gives 584 mol, and this would be a sack of 34 kg.")
def f(c):
    page(c, FULL, 2.35)
    for y, op, res, col in ((3.5, r"{\div}\,58.4", r"0.17\ \mathrm{mol}", MARK), (0.55, r"{\times}\,58.4", r"584\ \mathrm{mol}", ONE)):
        top = weigh(c, 1.7, y, "10 g", w=2.4)
        heap(c, 1.7, top, 1.5, 0.5, k=0.9)
        c.arrow((3.3, y + 0.7), (5.3, y + 0.7), color=col, width=1.2)
        c.label((4.3, y + 0.8), op, pos="above", color=col)
        c.label((6.5, y + 0.7), res, pos="center", size="large")
        c.arrow((7.7, y + 0.7), (8.7, y + 0.7), color=col, width=1.2)
    heap(c, 9.8, 3.95, 1.5, 0.5, k=0.9)
    c.text((10.8, 4.4), "10 g of salt:", pos="right")
    c.text((10.8, 3.98), "it fits", pos="right", color=MARK)
    bag(c, 9.8, 0.3, w=1.9, h=2.4, colour=GREY)
    c.text((9.8, 0.95), "34 kg")
    c.text((10.95, 1.6), "a sack of salt:", pos="right")
    c.text((10.95, 1.18), "this cannot be", pos="right", color=ONE)
    c.segment((0.3, 2.95), (13.1, 2.95), color="muted", width=0.5)
