"""T4, Chapter 10, fig:ole-summary-doors. The chapter on one page: partner, doorkeeper, product, and what is left over."""

from _t4_10 import CHLOR, FULL, GONE, GOOD, GREY, METAL, NEW, OXY, arrow, figure, page, tint, words

H = 3.4
ROWS = [(OXY, "oxygen", "silver", "ethylene oxide", "carbon dioxide"), (OXY, "oxygen", "palladium, copper", "ethanal", "a little"),
        (CHLOR, "chlorine", "the way back", "vinyl chloride", "water"), (NEW, r"$\mathrm{CO}$ and $\mathrm{H_2}$", "rhodium, helpers", "straight aldehyde", "the branched one"),
        (METAL, "more ethene", "a radical, a metal", "polyethylene", "heat")]


@figure("t4-10-summary-doors", size=(FULL, H), kind="drawing",
        alt="A table with five rows. Oxygen over silver gives ethylene oxide and leaves carbon dioxide. Oxygen with palladium and copper gives ethanal and leaves a little. "
            "Chlorine with its way back gives vinyl chloride and leaves water. Carbon monoxide with hydrogen on rhodium gives a straight aldehyde and leaves the "
            "branched one. More ethene gives polyethylene and leaves heat.")
def views(c):
    page(c, FULL, H)
    for x, name in ((1.55, "partner"), (4.95, "doorkeeper"), (8.6, "product"), (11.8, "left over")):
        words(c, x, 8.2, name, colour=GREY)
    for k, (ink, partner, keeper, product, rest) in enumerate(ROWS):
        y = 7.1 - 1.5 * k
        c.circle((0.42, y), 0.12, n=24, fill=GOOD, color=GOOD, width=0.6)
        words(c, 0.7, y, partner, pos="right", colour=ink)
        c.rounded_rect(3.4, y - 0.42, 6.5, y + 0.42, 0.12, fill=tint(ink, 0.88), color=ink, width=1.0)
        words(c, 4.95, y, keeper)
        arrow(c, [(2.85, y), (3.35, y)], colour=ink, width=1.4)
        arrow(c, [(6.55, y), (7.1, y)], colour=ink, width=1.4)
        words(c, 7.2, y, product, pos="right")
        arrow(c, [(9.85, y), (10.35, y)], "gone")
        words(c, 10.5, y, rest, pos="right", colour=GONE)
        if k < 4:
            c.segment((0.2, y - 0.75), (13.2, y - 0.75), color="#D4D4D8", width=0.6)
