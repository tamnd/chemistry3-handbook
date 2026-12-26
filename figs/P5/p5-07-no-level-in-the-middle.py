"""P5, Chapter 7, fig:ram-no-level. The energies of nitrogen and of two lamps to scale, with dashed lines that are no levels."""

from _p5 import GREY, SHAKE, STRUT, page
from _p5_07 import BLUE, MINUS, N2, VIOLET, comes_out, place

from chb.figlib import figure


@figure("p5-07-no-level-in-the-middle", size=(5.3, 3.2), kind="energy-profile",
        alt="An axis of energy from 0 to 25,000. Two solid lines near the bottom are the lowest state and the first step of the dance at 2330. For the violet lamp an arrow goes up from 0 to a dashed line at 24,712 and another one comes down to 2330. For the blue lamp the same with a dashed line at 22,945. A note at the dashed lines says: no level here.")
def nothing(c):
    page(c, 5.3, 3.2)
    fy = lambda e: 0.75 + e / 25000 * 6.4
    c.arrow((1.5, fy(0)), (1.5, fy(26500)), width=0.8)
    for e in range(0, 25001, 5000):
        c.segment((1.4, fy(e)), (1.5, fy(e)), width=0.8)
        c.text((1.35, fy(e)), STRUT + f"{e:,}", pos="left", size="small", gap=0)
    c.text((1.65, fy(26300)), STRUT + "cm$^{-1}$", pos="right", size="small", gap=0)
    for e, name in ((0, "lowest state"), (N2, "one step, 2330")):
        c.segment((2.2, fy(e)), (10.4, fy(e)), width=1.6)
        c.text((10.5, fy(e)), STRUT + name, pos="right", size="small", gap=0)
    for x, lamp, name in ((3.2, VIOLET, "violet lamp"), (7.2, BLUE, "blue lamp")):
        top = place(lamp)
        c.segment((x - 0.5, fy(top)), (x + 2.2, fy(top)), color=GREY, width=1.1, dash="dashed")
        c.arrow((x, fy(0)), (x, fy(top)), width=1.4)
        c.arrow((x + 1.7, fy(top)), (x + 1.7, fy(N2)), color=SHAKE, width=1.4)
        c.text((x + 0.1, fy(12500)), STRUT + f"{top:,.0f}", pos="right", size="small", gap=0)
        c.text((x + 1.8, fy(10000)), STRUT + f"{place(comes_out(lamp, N2)):,.0f}", pos="right", size="small", color=SHAKE, gap=0)
        c.text((x + 0.85, fy(top) + 0.02), STRUT + name, pos="above", size="small", gap=0)
    c.text((10.5, fy(23900)), STRUT + "dashed: no level", pos="right", size="small", color="mutedtext", gap=0)
    c.text((10.5, fy(22200)), STRUT + "of the molecule", pos="right", size="small", color="mutedtext", gap=0)
    c.text((6.3, 0.2), STRUT + f"24,712 {MINUS} 22,382 $=$ 22,945 {MINUS} 20,615 $=$ 2330", size="small")
