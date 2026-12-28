"""T3, Chapter 11, fig:fpr-larger. Bread and a warm pool, made in two ways, each inside one line."""

from _t3 import ENERGY, arrow, box, dotted_box, page, says, words

from chb.figlib import figure


@figure("t3-11-larger-line", size=(5.3, 3.3), kind="drawing",
        alt="Two rows, each inside a dotted line. Upper row: bakery one, 300 kilograms, gives bread and sends 200 kilowatt hours of heat to the pool; sum 300 kilograms. Lower row: bakery two, 280 kilograms, gives the same bread; a gas boiler, 40 kilograms, warms the pool; sum 320 kilograms. Below: with a heat pump and wind 5 in place of 40 kilograms, sum 285.")
def fig(c):
    page(c, 5.3, 3.3)
    for y, name, kg, total in ((6.7, "bakery 1", "300 kg", "300 kg"), (3.9, "bakery 2", "280 kg", "320 kg")):
        dotted_box(c, 0.3, y - 1.25, 10.7, y + 1.25)
        box(c, 1.9, y, 2.2, 1.3, [name, kg], strong=True)
        words(c, 11.0, y, ["bread and pool", total], pos="right")
        arrow(c, [(3.1, y + 0.45), (4.3, y + 0.45)])
        words(c, 4.45, y + 0.45, "bread", pos="right")
        box(c, 9.2, y - 0.35, 2.3, 0.9, "warm pool")
    arrow(c, [(3.1, 6.35), (7.95, 6.35)], "energy")
    words(c, 5.5, 5.87, "200 kWh of waste heat", colour=ENERGY)
    box(c, 5.6, 3.35, 2.6, 1.0, ["gas boiler", "40 kg"])
    arrow(c, [(6.95, 3.55), (8.0, 3.55)], "energy")
    words(c, 0.3, 1.8, "With a heat pump and wind: 5 kg in place of 40, together 285 kg.", pos="right")
    says(c, 13.2, 0.55, "invented numbers, in kg CO$_2$e for one day")
