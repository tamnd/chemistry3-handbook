"""T4, Chapter 9, fig:crk-where-the-heat-goes. The energy for one tonne as a band that splits. Its height is the number of gigajoules."""

from _t4_09 import ENERGY, FULL, GOOD, GREY, figure, math, page, says, tint, words

H = 2.9
IN, OUT, LEFT, NEED = 18.9, 14.1, 4.7, 4.9
assert abs(IN - OUT - LEFT) < 0.15


def band(c, x0, y0, x1, y1, h, ink):
    """A band of the height h from the lower corner (x0, y0) to (x1, y1), with a soft bend."""
    s = [(1 - math.cos(math.pi * k / 40)) / 2 for k in range(41)]
    low = [(x0 + (x1 - x0) * k / 40, y0 + (y1 - y0) * v) for k, v in enumerate(s)]
    c.polygon([*low, *[(x, y + h) for x, y in reversed(low)]], fill=tint(ink, 0.6), color=ink, width=0.9)


@figure("t4-09-where-the-heat-goes", size=(FULL, H), kind="graph",
        alt="A wide band of 18.9 gigajoules of fuel and electricity comes in from the left. It splits. 14.1 gigajoules leave as steam and fuel gas for others, "
            "and 4.7 are left for the ethene. A bar beside it shows the 4.9 gigajoules that the reaction of ethane needs.")
def views(c):
    page(c, FULL, H)
    k = 0.2
    c.polygon([(3.1, 1.9), (6.2, 1.9), (6.2, 1.9 + k * IN), (3.1, 1.9 + k * IN)], fill=tint(ENERGY, 0.6), color=ENERGY, width=0.9)
    words(c, 4.65, 1.9 + k * IN / 2, ["18.9 GJ"])
    words(c, 1.5, 1.9 + k * IN / 2, ["fuel and", "electricity"])
    band(c, 6.2, 1.9 + k * LEFT, 8.8, 3.6, k * OUT, "#8F5B00")
    band(c, 6.2, 1.9, 8.8, 1.3, k * LEFT, GOOD)
    words(c, 9.0, 3.6 + k * OUT / 2, ["14.1 GJ go out as steam", "and fuel gas, and work", "somewhere else"], pos="right")
    words(c, 9.0, 1.3 + k * LEFT / 2, ["4.7 GJ are left", "for the ethene"], pos="right", colour=GOOD)
    c.segment((12.35, 1.3), (12.35, 1.3 + k * NEED), color=GREY, width=3.0)
    words(c, 12.35, 2.75, ["reaction:", "4.9 GJ"], colour=GREY)
    says(c, 13.2, 0.3, "measured in plants, 1997, for all feeds together")
