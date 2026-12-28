"""T4, Chapter 10, fig:ole-lost-milligrams. The cost of the lost rhodium for one tonne of product, at the prices of 2021 and 2024."""

from _t4_10 import ENERGY, FULL, METAL, dot, figure, graph, math, page, says, words

H = 3.4
OUNCE = 31.1035
PRICE = {"2021": 20254.1 / OUNCE, "2024": 4600 / OUNCE}                                       # usgsplatinum2025
assert round(PRICE["2024"]) == 148 and round(PRICE["2021"]) == 651


@figure("t4-10-lost-milligrams", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two parallel rising lines on scales in steps of ten. The loss goes from one part in a thousand million to one in a million. At one in a million the "
            "price of 2024 gives 148 dollars for a tonne, the price of 2021 gives 651. At one in a thousand million it is 0.15 and 0.65 dollars.")
def views(c):
    page(c, FULL, H)
    names = {-9: "1 in a\nthousand million", -8: "1 in a\nhundred million", -7: "1 in ten\nmillion", -6: "1 in a\nmillion"}
    g = graph(c, (1.7, 1.75, 11.4, 7.5), (-9, -6), (-1, 3), [], [], "", "dollars for one tonne of product")
    for v in range(-1, 4):
        c.path([g(-9, v), g(-6, v)], color="#D4D4D8", width=0.6, layer=1)
        words(c, g(-9, v)[0] - 0.15, g(-9, v)[1], ["0.1", "1", "10", "100", "1000"][v + 1], pos="left")
    for v, name in names.items():
        c.path([g(v, -1), g(v, 3)], color="#D4D4D8", width=0.6, layer=1)
        words(c, g(v, -1)[0], g(v, -1)[1] - 0.6, name.split("\n"))
    for year, ink in (("2021", ENERGY), ("2024", METAL)):
        line = lambda v, p=PRICE[year]: math.log10(p * 1e6 * 10**v)                              # noqa: E731
        c.path([g(-9, line(-9)), g(-6, line(-6))], color=ink, width=2.0)
        dot(c, *g(-6, line(-6)), colour=ink)
        words(c, g(-6, 0)[0] + 0.2, g(-6, line(-6))[1], f"{PRICE[year]:.0f} in {year}", pos="right", colour=ink)
    words(c, (1.7 + 11.4) / 2, 0.35, "part of the product that is rhodium")
    says(c, 13.2, 0.35, "computed")
