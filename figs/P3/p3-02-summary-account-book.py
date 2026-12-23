"""P3, Chapter 2, fig:acc-summary. The ideas of the chapter and how one leads to the next."""

from _p3 import GIBBS, HEAT, STOCK, STRUT, WORK, page
from _p3_ideas import box, link

from chb.figlib import FULL, figure

W, H = FULL, 3.15


@figure("p3-02-summary-account-book", size=(W, H), kind="map",
        alt="A map of ideas. A falling weight and a flame warm the same water, so there is one stock, delta U equals q plus w. From there three ways go on. Work is the area below the outer pressure, and it is largest on the slowest path. "
            "At fixed volume the heat is delta U. At fixed pressure it is delta H. Without heat the work is delta U, and the gas gets hot or cold.")
def summary(c):
    page(c, W, H)
    a = box(c, 2.05, 6.9, 3.7, 1.15, ["paddle or flame:", "the same warm water"], HEAT)
    b = box(c, 6.85, 6.9, 3.3, 1.15, ["one stock $U$", "with two doors"], STOCK, strong=True)
    d = box(c, 11.6, 6.9, 3.3, 1.15, [r"$\Delta U = q + w$", "for one border"], STOCK, strong=True)
    e = box(c, 2.05, 4.0, 3.7, 1.15, ["work: the area below", "the outer pressure"], WORK)
    f = box(c, 6.85, 4.0, 3.3, 1.15, ["$V$ fixed:", r"$q = \Delta U$"], HEAT)
    g = box(c, 11.6, 4.0, 3.3, 1.15, ["no heat:", r"$w = \Delta U$"], WORK)
    h = box(c, 2.05, 1.0, 3.7, 1.15, ["the slowest path", "gives the most"], WORK)
    i = box(c, 6.85, 1.0, 3.3, 1.15, ["$p$ fixed:", r"$q = \Delta H$"], GIBBS, strong=True)
    j = box(c, 11.6, 1.0, 3.3, 1.15, ["a pump gets hot,", "rising air gets cold"], HEAT)
    link(c, a, b, STRUT + "so", side=1)
    link(c, b, d, STRUT + "and", side=1)
    link(c, d, e, "")
    link(c, d, f, "")
    link(c, d, g, STRUT + "$q = 0$", side=1)
    link(c, e, h, STRUT + "many steps", side=1)
    link(c, f, i, STRUT + "and the push on the air", side=1)
    link(c, g, j, STRUT + "so", side=1)
