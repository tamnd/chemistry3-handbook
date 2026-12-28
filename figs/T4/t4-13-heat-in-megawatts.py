"""T4, Chapter 13: an acid plant, an ammonia plant and their neighbours"""

from _t4_13 import arrow, BACK, ENERGY, figure, firm, FULL, GONE, GREY, MASS, page, rect, ROUND, says, tint, WATER, words

H = 3.1


@figure("t4-13-heat-in-megawatts", size=(FULL, H), kind="drawing",
        alt="Two plants of 2000 tonnes a day, all numbers in megawatts. The acid plant gives 80 as steam, 40 to a paper mill and 40 to a turbine, and 45 as warm water to houses or a river. The ammonia plant takes 648 as natural gas, 63 go round inside, 431 are held by the ammonia, and 217 leave as warm gas and water.")
def f(c):
    page(c, FULL, H)
    s = 0.0044
    held = 2000 * 18.6e3 / 86400
    assert round(held) == 431
    ink = ENERGY

    def band(points, power, colour, k=0.5):
        c.path(points, color=tint(colour, k), width=s * power * 28.35, layer=BACK)

    acid = firm(c, 3.2, 6.3, ["acid plant", "2000 t a day"], MASS, 2.6, 1.15)
    arrow(c, [(0.4, 6.3), (1.9, 6.3)])
    words(c, 1.1, 6.6, "sulfur", colour=MASS)
    band([(4.5, 6.6), (6.3, 6.6), (7.3, 7.2), (10.3, 7.2)], 40, ink)
    band([(4.5, 6.42), (6.3, 6.42), (7.3, 6.15), (10.3, 6.15)], 40, ink)
    band([(4.5, 6.0), (6.3, 6.0), (7.3, 5.1), (10.3, 5.1)], 45, WATER, 0.45)
    words(c, 5.4, 6.95, "steam 80", colour=ink)
    words(c, 5.4, 5.6, "warm 45", colour=WATER)
    for y, text, n in ((7.2, "paper mill", 40), (6.15, "turbine", 40), (5.1, ["houses in winter,", "river in summer"], 45)):
        firm(c, 11.8, y, text, GREY, 3.0, 0.8 if y != 5.1 else 0.95)
        words(c, 9.0, y + 0.27, str(n), colour=ink if n == 40 else WATER)
    low = 0.95
    c.polygon([(0.3, low), (4.4, low), (4.4, low + s * 648), (0.3, low + s * 648)], fill=tint(GONE, 0.55), color=None, layer=BACK)
    words(c, 2.35, low + s * 324, ["natural gas", "648"], colour="ink")
    rect(c, 4.4, low - 0.1, 7.4, low + s * 648 + 0.1, colour=MASS, width=1.4, fill=tint(MASS, 0.86))
    words(c, 5.9, 3.05, ["ammonia plant", "2000 t a day"])
    c.path([(6.9, 1.35), (6.9, 1.95), (4.9, 1.95), (4.9, 1.35), (6.5, 1.35)], color=ROUND, width=2.2, arrow="->")
    words(c, 5.9, 1.65, "63 go round", colour=ROUND)
    top = low + s * 648
    c.polygon([(7.4, top - s * held), (9.6, top - s * held), (9.6, top), (7.4, top)], fill=tint(MASS, 0.55), color=None, layer=BACK)
    c.polygon([(7.4, low), (9.6, low), (9.6, top - s * held), (7.4, top - s * held)], fill=tint(WATER, 0.6), color=None, layer=BACK)
    words(c, 9.75, top - s * held / 2, ["431 are held", "by the ammonia"], pos="right", colour=MASS)
    words(c, 9.75, low + s * (648 - held) / 2, ["217 leave as warm", "gas and warm water"], pos="right", colour=WATER)
    says(c, 13.3, 0.25, "computed, in megawatts; neighbours invented")
