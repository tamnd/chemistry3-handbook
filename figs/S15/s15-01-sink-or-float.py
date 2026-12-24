"""S15, Chapter 1, fig:gra-sink-or-float. Ice, aluminium and gold in water. The part of the ice below the surface is computed."""

from _s15 import MARK, WATER, page
from _s15_01b import cube

from chb.figlib import FILL, WIDE, figure, tint

COLOURS = "real"
ICE, SEA = 0.917, 0.997                           # g/cm3
under = ICE / SEA
assert round(under, 2) == 0.92


@figure("s15-01-sink-or-float", size=(WIDE, 2.2), kind="drawing",
        alt="A glass tank with water of 1.00 g/cm3. A cube of ice with 0.92 g/cm3 floats, and only a thin slice of it is above the water. A cube of aluminium with 2.70 g/cm3 and a cube of gold with 19.3 g/cm3 lie on the bottom.")
def tank(c):
    page(c, WIDE, 2.2)
    x0, x1, y0, level = 0.5, 10.3, 0.8, 4.4
    c.path([(x0, y0), (x1, y0), (x1, level), (x0, level)], closed=True, color=None, fill=tint(WATER, 0.88), layer=FILL)
    c.segment((x0, level), (x1, level), color=WATER, width=1.0)
    a = 1.35
    cube(c, 1.4, level - under * a, a, "#A9C9DD")
    c.segment((1.4, level), (1.4 + a, level), color=WATER, width=1.0)
    cube(c, 4.4, y0 + 0.03, a, "#8A9099")
    cube(c, 7.6, y0 + 0.03, a, "#D4A017")
    c.path([(x0, 5.1), (x0, y0), (x1, y0), (x1, 5.1)], width=1.5)
    for x, y, name, rho in ((2.2, 2.55, "ice", "0.92"), (5.2, 3.4, "aluminium", "2.70"), (8.4, 3.4, "gold", "19.3")):
        c.text((x, y), name)
        c.label((x, y - 0.48), rf"{rho}\ \text{{g/cm}}^3", pos="center", color=MARK)
    c.label((5.4, 0.4), r"\text{water: } 1.00\ \text{g/cm}^3", pos="center", color="mutedtext")
