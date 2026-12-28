"""T4, Chapter 13: a steam net with one giver, one boiler and three takers"""

from _t4_13 import arrow, ENERGY, figure, firm, FULL, GREY, MASS, page, says, tint, words, works

H = 2.6


@figure("t4-13-problem-three-plants", size=(FULL, H), kind="drawing",
        alt="A steam net, all numbers in tonnes of steam in an hour. The acid plant gives 120, and a boiler that burns natural gas gives an unknown amount. The paper mill takes 90, the urea works 60 and the ammonia plant 40. The ammonia plant also gives ammonia to the urea works.")
def f(c):
    page(c, FULL, H)
    net = 3.55
    c.segment((1.2, net), (12.4, net), color=tint(ENERGY, 0.45), width=9)
    words(c, 6.8, net + 0.45, "steam net", colour=ENERGY)
    for x, name, n, ink in ((2.8, "acid plant", "120", MASS), (10.8, ["boiler that burns", "natural gas"], "?", GREY)):
        firm(c, x, 5.7, name, ink, 3.2, 1.0)
        arrow(c, [(x, 5.15), (x, net + 0.2)], colour=ENERGY, width=1.8)
        words(c, x + 0.2, 4.55, n, pos="right", colour=ENERGY)
    for x, name, n in ((2.3, "paper mill", "90"), (6.8, "urea works", "60"), (11.3, "ammonia plant", "40")):
        firm(c, x, 1.4, name, MASS, 2.8, 0.9)
        arrow(c, [(x, net - 0.2), (x, 1.9)], colour=ENERGY, width=1.8)
        words(c, x + 0.2, 2.65, n, pos="right", colour=ENERGY)
    arrow(c, [(9.85, 1.4), (8.25, 1.4)])
    words(c, 9.05, 1.75, "ammonia", colour=MASS)
    says(c, 13.2, 0.35, "invented, tonnes of steam in an hour")
