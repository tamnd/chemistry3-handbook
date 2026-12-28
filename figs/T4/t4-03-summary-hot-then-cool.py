"""T4, Chapter 3, summary. Hot for reforming, cool for the shift, and what the hydrogen costs."""

from _t4_03 import FULL, GONE, REFORM, SHIFT, arrow, figure, flame, page, panel, words

H = 2.6


@figure("t4-03-summary-hot-then-cool", size=(FULL, H), kind="drawing",
        alt="Three cards in a row. Reforming takes heat and makes more gas, so it is hot: methane and water to carbon monoxide and three hydrogen. The shift gives heat, so it ends cool: carbon monoxide and water to carbon dioxide and hydrogen. The bill for one tonne of hydrogen: 5.5 tonnes of carbon dioxide from the equation and 1.1 from the fire.")
def way(c):
    page(c, FULL, H)
    cards = (("reforming: hot", REFORM, "CH₄ + H₂O", "CO + 3 H₂", ["takes heat, more gas", "goes above 690 °C"]),
             ("shift: cool at the end", SHIFT, "CO + H₂O", "CO₂ + H₂", ["gives heat, same gas", "goes below 700 °C"]),
             ("the bill for one tonne", GONE, "5.5 t of CO₂", "+ 1.1 t of CO₂", ["from the equation", "and from the fire"]))
    for k, (title, colour, first, second, end) in enumerate(cards):
        x = 0.1 + 4.5 * k
        panel(c, x, 0.1, x + 4.25, 6.4, title, colour=colour)
        words(c, x + 2.12, 4.9, first)
        if k < 2:
            c.arrow((x + 2.12, 4.5), (x + 2.12, 3.6), width=1.2)
        words(c, x + 2.12, 3.2 if k < 2 else 4.2, second)
        words(c, x + 2.12, 1.1, end, colour=colour)
        if k == 0:
            arrow(c, [(x + 0.4, 4.05), (x + 1.75, 4.05)], "energy")
        elif k == 1:
            arrow(c, [(x + 2.5, 4.05), (x + 3.85, 4.05)], "energy")
        else:
            flame(c, x + 2.12, 2.0, 1.0)
