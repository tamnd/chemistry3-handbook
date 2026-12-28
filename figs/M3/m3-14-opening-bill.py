"""M3, Chapter 14, fig:las-opening. The bill of the rod of aluminium alloy beside that of the stick of pine. Masses from map-of-solids, energies from embodied-energy."""

from _m3_14 import (
    BILL,
    FULL,
    GREY,
    METAL,
    WOOD,
    card,
    figure,
    page,
    rect,
    says,
    slip,
    tint,
    words,
)

PRESS = 0.0938 * 5.5                                      # MJ: 1.52 kWh for a kilogram that is pressed into a form
assert round(PRESS, 1) == 0.5


@figure("m3-14-opening-bill", size=(FULL, 2.95), kind="drawing",
        alt="Two bills on paper. For the aluminium rod of 94 grams: metal as it is sold 14.5 megajoules, pressing it into a rod about 0.5, the way to the shop a question mark, twenty summers in the grass 0, the end a question mark. "
            "For the stick of pine of 43 grams: timber as it is sold 0.37 megajoules.")
def bill(c):
    page(c, FULL, 2.95)
    card(c, 0.1, 0.1, 13.36, 7.39, fill=tint(WOOD, 0.95), color="light")
    rect(c, 0.6, 6.55, 8.0, 6.8, colour=METAL, fill=tint(METAL, 0.55))
    rect(c, 8.8, 6.47, 12.9, 6.88, colour=WOOD, fill=tint(WOOD, 0.6))
    slip(c, 0.6, 1.15, 8.0, 6.1, r"\textbf{a rod of aluminium alloy, 94 g}", [
        ("the metal, as it is sold", rf"\textbf{{{BILL['Al']:.1f} MJ}}"), ("pressing it into a rod, about", f"{PRESS:.1f} MJ"), ("the way to the shop", "?"),
        ("twenty summers in the grass", "0"), ("the end", "?")], step=0.68, first=1.3)
    slip(c, 8.8, 3.6, 12.9, 6.1, r"\textbf{a stick of pine, 43 g}", [("timber, as sold", rf"\textbf{{{BILL['Pi']:.2f} MJ}}")], first=1.3)
    words(c, 10.85, 2.6, ["one litre of petrol", "gives 34.2 MJ"], colour="mutedtext")
    c.segment((0.6, 6.1), (0.6, 6.12), color=GREY, width=0.5)
    says(c, 12.9, 0.55, "computed; the ? stands for a number that we did not find")
