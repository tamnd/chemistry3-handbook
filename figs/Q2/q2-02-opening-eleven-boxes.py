"""Q2, Chapter 2, fig:lev-opening. The shop with eleven boxes. Data: data/Q2/methods-15."""
from _q2_02 import COLOUR, FULL, INK, STRUT, card, figure, level, lines, page, tint
from _q2_02_shop import clock, shop, two


@figure("q2-02-opening-eleven-boxes", size=(FULL, 3.0), kind="drawing",
        alt="Eleven parcels on three shelves, in the order of their price. On each stand the name of a method and a set, the time of one energy of ethanol, and the mean size of the error for fifteen reactions. "
            "The errors do not fall from box to box in the same order as the price rises.")
def boxes(c):
    page(c, FULL, 3.0)
    w, h = 3.12, 1.95
    for i, ((m, basis), b) in enumerate(sorted(shop().items(), key=lambda e: e[1]["ethanol"])):
        x, y = 0.1 + (i % 4) * 3.38, 5.35 - (i // 4) * 2.5
        colour = COLOUR[m]
        card(c, x, y, x + w, y + h, color=colour, fill=tint(colour, 0.9), width=1.0, r=0.06)
        c.polygon([(x, y + h - 0.6), (x + w, y + h - 0.6), (x + w, y + h), (x, y + h)], color=colour, fill=tint(colour, 0.72), width=1.0)
        c.text((x + w / 2, y + h - 0.3), STRUT + level(m, basis), size="small", color=INK)
        c.text((x + w / 2, y + 0.98), STRUT + clock(b["ethanol"]), color=INK)
        c.text((x + w / 2, y + 0.42), STRUT + "± " + two(b["size"]) + " kJ/mol", color=INK)
    for row in range(3):
        c.segment((0, 5.28 - 2.5 * row), (13.4, 5.28 - 2.5 * row), color=INK, width=1.6)
    lines(c, 10.3, 1.9, "first the time,", "then the mean size", "of the error", pos="right", color="muted")
