"""T3, Chapter 10, fig:lca-check-factor. Flows and factors for a check question."""

from _t3 import GONE, GREY, MASS, page, says, tint, words
from _t3_10 import UK

from chb.figlib import figure


@figure("t3-10-check-which-factor", size=(5.3, 3.0), kind="drawing",
        alt="On the left five flows: 3 kilowatt hours of electricity, 200 kilometres by car, 0.5 kilograms of new paper, 2 grams of a cooling gas that leaks, 40 tonne kilometres by lorry. On the right four factors without names: 0.167 for a kilometre, 1300 for a kilogram, 1.35 for a kilogram, 0.177 for a kilowatt hour.")
def fig(c):
    page(c, 5.3, 3.0)
    words(c, 3.0, 7.1, "flows")
    words(c, 10.3, 7.1, "factors, kg CO$_2$e")
    for k, t in enumerate(("a  3 kWh of electricity", "b  200 km by car", "c  0.5 kg of new paper", "d  2 g of HFC-134a, a leak", "e  1 t over 40 km by lorry")):
        y = 6.1 - 1.05 * k
        c.rounded_rect(0.4, y - 0.38, 5.8, y + 0.38, 0.08, fill=tint(MASS, 0.9), color=MASS, width=0.8)
        words(c, 0.6, y, t, pos="right")
    for k, t in enumerate(("0.167 for 1 km", "1300 for 1 kg", "1.35 for 1 kg", "0.177 for 1 kWh")):
        y = 5.8 - 1.2 * k
        c.rounded_rect(8.3, y - 0.42, 12.5, y + 0.42, 0.08, fill=tint(GONE, 0.85), color=GONE, width=0.8)
        words(c, 10.4, y, t)
    words(c, 7.05, 3.9, "?", size="large")
    says(c, 13.2, 0.45, "our flows, factors of 2025")
