"""T4, Chapter 13: why the drinks had no bubbles"""

from _t4_13 import arrow, ENERGY, figure, firm, FULL, GONE, GREY, MASS, page, WRONG

H = 2.8


@figure("t4-13-bubbles-of-2018", size=(FULL, H), kind="drawing",
        alt="A chart of causes. Repairs in summer, breakdowns and dear natural gas lead to little ammonia, and this to little carbon dioxide to buy. Hot weather and a World Cup lead to much thirst. A store lasts less than four weeks. All three lead to drinks without bubbles.")
def f(c):
    page(c, FULL, H)
    a = firm(c, 2.0, 6.5, ["summer: farmers buy", "little, plants are mended"], MASS, 3.7, 1.05)
    b = firm(c, 2.0, 5.0, "breakdowns on top", MASS, 3.7, 0.75)
    d = firm(c, 2.0, 3.65, ["dear natural gas: no", "reason to hurry back"], MASS, 3.7, 1.05)
    e = firm(c, 2.0, 1.55, ["hot weather and a", "football World Cup"], ENERGY, 3.7, 1.05)
    n = firm(c, 6.25, 5.0, ["little", "ammonia"], MASS, 1.9, 1.05)
    g = firm(c, 9.0, 5.0, ["little carbon", "dioxide to buy"], GONE, 2.4, 1.05)
    t = firm(c, 9.0, 1.55, "much thirst", ENERGY, 2.4, 0.75)
    k = firm(c, 9.0, 3.3, ["a store lasts less", "than four weeks"], GREY, 2.7, 1.05)
    z = firm(c, 12.2, 3.3, ["no", "bubbles"], WRONG, 1.6, 1.15)
    arrow(c, [(3.85, 6.5), (6.25, 6.5), (6.25, 5.53)])
    arrow(c, [(3.85, 5.0), (5.3, 5.0)])
    arrow(c, [(3.85, 3.65), (6.25, 3.65), (6.25, 4.47)])
    arrow(c, [(7.2, 5.0), (7.8, 5.0)])
    arrow(c, [(3.85, 1.55), (7.8, 1.55)], colour=ENERGY)
    arrow(c, [(10.2, 5.0), (12.2, 5.0), (12.2, 3.88)], colour=GONE)
    arrow(c, [(10.35, 3.3), (11.4, 3.3)], colour=GREY)
    arrow(c, [(10.2, 1.55), (12.2, 1.55), (12.2, 2.72)], colour=ENERGY)
