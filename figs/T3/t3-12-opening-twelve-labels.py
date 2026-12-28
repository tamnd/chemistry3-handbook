"""T3, Chapter 12, fig:gwr-opening-twelve-labels. A shelf with twelve packs of invented firms. Six of the labels say something, and six do not."""

from _t3 import GONE, GREY, MASS, ROUND, WATER, page
from _t3_12 import pack

from chb.figlib import FULL, figure

SHELF = [
    ("bottle", MASS, "Eco-friendly"),
    ("bottle", WATER, ["Bottle: half", "used plastic", "Cap: all new"]),
    ("jar", GONE, ["One litre for", "40 buckets"]),
    ("box", ROUND, ["Climate", "neutral"]),
    ("can", GREY, ["Free of", "CFCs"]),
    ("bottle", MASS, ["14 g of plastic", "In 2020: 20 g"]),
    ("bag", GONE, "Natural"),
    ("jar", ROUND, ["Free of", "perfume"]),
    ("bag", MASS, ["Gone in a home", "compost within a", "year. Report 17", "on our page"]),
    ("box", GREY, "Biodegradable"),
    ("bottle", WATER, ["GREEN LEAF", "our own seal"]),
    ("box", GONE, ["1.2 kg CO$_2$e", "from cradle to", "shop. Report 5", "on our page"]),
]


@figure("t3-12-opening-twelve-labels", size=(FULL, 3.6), kind="drawing",
        alt="Three shelves with four packs each. 1 Eco-friendly. 2 Bottle half used plastic, cap all new. 3 One litre for 40 "
            "buckets. 4 Climate neutral. 5 Free of CFCs. 6 14 g of plastic, in 2020 it was 20 g. 7 Natural. 8 Free of perfume. 9 "
            "Gone in a home compost within a year, test report 17 on our page. 10 Biodegradable. 11 A seal of the seller with the "
            "words Green Leaf, our own. 12 1.2 kg of CO2e from cradle to shop, report 5 on our page.")
def views(c):
    page(c, FULL, 3.6)
    for i, (kind, ink, lines) in enumerate(SHELF):
        x, y = 1.85 + 3.25 * (i % 4), 6.3 - 3.0 * (i // 4)
        pack(c, x, y, 2.75, 1.95, lines, kind, ink, str(i + 1))
    for y in (6.3, 3.3, 0.3):
        c.segment((0.15, y - 0.04), (13.3, y - 0.04), color=GREY, width=2.4)
