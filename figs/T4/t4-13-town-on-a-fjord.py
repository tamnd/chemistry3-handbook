"""T4, Chapter 13: who gave what to whom in Kalundborg"""

from _t4_13 import arrow, ENERGY, figure, firm, FULL, GONE, GREY, MASS, page, RIGHT, says, WATER, words

H = 3.5


@figure("t4-13-town-on-a-fjord", size=(FULL, H), kind="drawing",
        alt="A power station in the middle and nine partners around it: a lake, an oil refinery, a maker of wallboard, an acid maker, homes, a maker of medicines, farms, a fish farm and cement makers. Thirteen arrows with years from 1961 to 1993 carry water, steam, gas, ash, gypsum, sulfur and sludge.")
def f(c):
    page(c, FULL, H)
    SOLID = "#8A5A2B"
    lake = firm(c, 1.5, 8.2, "a lake", WATER, 2.2, 0.9)
    oil = firm(c, 1.5, 4.6, ["oil", "refinery"], MASS, 2.2, 2.0)
    power = firm(c, 7.6, 4.6, ["power", "station"], ENERGY, 2.6, 2.0)
    homes = firm(c, 8.3, 8.2, "3500 homes", GREY, 2.2, 0.9)
    farms = firm(c, 12.1, 8.2, "farms", RIGHT, 2.2, 0.9)
    drugs = firm(c, 12.1, 5.6, ["maker of", "medicines"], MASS, 2.2, 1.1)
    fish = firm(c, 12.1, 3.95, "fish farm", WATER, 2.2, 0.9)
    cement = firm(c, 12.1, 1.05, ["cement", "makers"], SOLID, 2.2, 1.0)
    board = firm(c, 5.1, 1.05, ["maker of", "wallboard"], SOLID, 2.4, 1.0)
    acid = firm(c, 1.05, 1.05, ["acid", "maker"], SOLID, 1.7, 1.0)

    def link(points, text, x, y, pos, ink):
        arrow(c, points, colour=ink, width=1.7)
        words(c, x, y, text, pos=pos, colour=ink)

    link([(1.5, 7.75), (1.5, 5.6)], "water 1961", 1.6, 6.7, "right", WATER)
    link([(2.6, 8.2), (6.7, 8.2), (6.7, 5.6)], "water 1973", 4.6, 8.45, "center", WATER)
    link([(6.3, 5.3), (2.6, 5.3)], "steam 1982", 4.45, 5.55, "center", ENERGY)
    link([(2.6, 4.5), (6.3, 4.5)], "cooling water 1987", 4.45, 4.75, "center", WATER)
    link([(2.6, 3.8), (6.3, 3.8)], "gas 1992", 4.45, 4.05, "center", GONE)
    link([(2.35, 3.6), (2.35, 1.05), (3.9, 1.05)], "gas 1972", 2.45, 2.4, "right", GONE)
    link([(0.75, 3.6), (0.75, 1.55)], ["sulfur", "1990"], 0.85, 2.4, "right", SOLID)
    link([(7.2, 3.6), (7.2, 1.05), (6.3, 1.05)], "gypsum 1993", 7.1, 2.4, "left", SOLID)
    link([(8.4, 3.6), (8.4, 1.05), (11.0, 1.05)], "ash 1979", 9.7, 1.3, "center", SOLID)
    link([(8.3, 5.6), (8.3, 7.75)], "heat 1981", 8.4, 6.7, "right", ENERGY)
    link([(8.9, 5.3), (11.0, 5.3)], "steam 1982", 9.95, 5.05, "center", ENERGY)
    link([(8.9, 3.95), (11.0, 3.95)], "warm water", 9.95, 4.2, "center", WATER)
    words(c, 9.95, 3.7, "1989", colour=WATER)
    link([(12.1, 6.15), (12.1, 7.75)], "sludge 1976", 12.0, 6.95, "left", SOLID)
    says(c, 13.3, 0.2, "drawn from a list of the links up to 1993")
