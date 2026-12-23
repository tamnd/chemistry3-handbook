"""S15, Chapter 6, fig:lou-check-by-size. One unit of baking soda and one molecule of carbon dioxide, with their masses."""

from _s15 import COUNTS, GREY, page
from _s15_06 import M, fm, mol, write

from chb.figlib import FULL, figure, tint

assert f"{M['NaHCO3']:.0f}" == "84" and f"{M['CO2']:.0f}" == "44"


@figure("s15-06-check-by-size", size=(FULL, 1.7), kind="drawing",
        alt="Left one unit of NaHCO3, a sodium ion with the sign plus beside a hydrogencarbonate ion with the sign minus, with a bar of 84 u. Right one molecule of CO2 with a bar of 44 u, a little more than half as long.")
def f(c):
    page(c, FULL, 1.7)
    mol(c, 1.6, 2.5, "Na+", 0.42, show="symbol")
    mol(c, 3.4, 2.5, "HCO3-", 0.42)
    c.label((4.45, 3.15), "-", pos="center", size="large")
    mol(c, 10.2, 2.5, "CO2", 0.42)
    write(c, 2.9, 3.85, fm("NaHCO3"), "large")
    write(c, 10.2, 3.85, fm("CO2"), "large")
    for x, m, colour in ((0.4, 84, GREY), (8.8, 44, COUNTS)):
        w = 0.07 * m
        c.path([(x, 0.6), (x + w, 0.6), (x + w, 1.15), (x, 1.15)], closed=True, width=0.8, fill=tint(colour, 0.65))
        c.text((x + w / 2, 0.87), f"{m} u")
