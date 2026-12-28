"""T2, Chapter 3, fig:cdc-opening-hand-on-a-door. An oven that is cut open: the hot space, the wool between two sheets, the hand."""

from _t2_03 import BACK, FULL, GREY, HEAT, MAIN, STEEL, WOOD, degrees, figure, flux, hand, hatch, oven, page, rect, says, tint, words


@figure("t2-03-opening-hand-on-a-door", size=(FULL, 3.1), kind="drawing",
        alt="A cut through an oven. On the left the hot space with a tray and 200 degrees. In the middle a layer of wool between two "
            "thin sheets of steel. On the right a hand lies flat on the outer sheet, which has 36 degrees.")
def views(c):
    page(c, FULL, 3.1)
    c.polygon([(0.5, 0.9), (5.6, 0.9), (5.6, 6.6), (0.5, 6.6)], fill=tint(HEAT, 0.72), color=None, width=0, layer=BACK)
    hatch(c, 0.5, 6.6, 5.6, 7.2)
    hatch(c, 0.5, 0.3, 5.6, 0.9)
    hatch(c, 5.75, 0.3, 7.75, 7.2)
    for x in (5.6, 7.75):
        rect(c, x, 0.3, x + 0.15, 7.2, colour=STEEL, fill=STEEL, k=0.3, width=0.7)
    # the tray with a loaf
    c.segment((0.5, 2.6), (5.6, 2.6), color=STEEL, width=1.8)
    c.path([(1.5, 2.68), (1.35, 3.1), (1.6, 3.55), (2.4, 3.8), (3.3, 3.8), (4.0, 3.55), (4.25, 3.1), (4.1, 2.68)], closed=True, fill=tint(WOOD, 0.45),
           color=WOOD, width=1.2, smooth=True)
    words(c, 2.8, 5.7, "in the oven")
    words(c, 2.8, 5.2, "200 °C", colour=HEAT)
    for y in (1.75, 4.5):
        flux(c, (3.7, y), (5.5, y), "heat", width=1.8)
        flux(c, (5.95, y), (7.6, y), "heat", width=1.0)
    rect(c, 6.15, 2.85, 7.35, 3.65, colour=None, fill="#FFFFFF", k=0.0, width=0, layer=MAIN)
    words(c, 6.75, 3.25, ["wool,", "5 cm"])
    hand(c, 7.92, 4.2, 1.35)
    words(c, 8.5, 6.75, "in the kitchen: 20 °C", pos="right")
    words(c, 10.0, 5.2, ["the outer sheet:", f"{oven(5):.0f} °C"], pos="right", colour=HEAT)
    c.segment((9.9, 5.45), (7.95, 6.1), color=GREY, width=0.6)
    words(c, 8.1, 0.8, "two thin sheets of steel", pos="right")
    c.segment((8.05, 0.8), (7.85, 0.95), color=GREY, width=0.6)
    says(c, 13.2, 0.25, "computed")
