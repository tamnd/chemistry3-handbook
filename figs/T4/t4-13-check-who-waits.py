"""T4, Chapter 13: a check question about an invented town"""

from _t4_13 import arrow, ENERGY, figure, firm, FULL, GONE, MASS, page, says, words, works

H = 2.35


@figure("t4-13-check-who-waits", size=(FULL, H), kind="drawing",
        alt="An invented town. A glass works gives hot water to a brewery and warm water to a swimming pool. The brewery gives carbon dioxide to greenhouses and used grain to a farm. A sawmill gives chips to a school.")
def f(c):
    page(c, FULL, H)
    at = {"glass works": (1.6, 3.6), "sawmill": (1.6, 0.9), "brewery": (6.6, 3.6), "swimming pool": (6.6, 5.4), "school": (6.6, 0.9), "greenhouses": (11.8, 4.5), "farm": (11.8, 2.7)}
    for name, (x, y) in at.items():
        firm(c, x, y, name, MASS, 2.6, 0.85)
    arrow(c, [(2.9, 3.6), (5.3, 3.6)], "energy")
    words(c, 4.1, 4.0, "hot water", colour=ENERGY)
    arrow(c, [(1.6, 4.05), (1.6, 5.4), (5.3, 5.4)], "energy")
    words(c, 3.5, 5.8, "warm water", colour=ENERGY)
    arrow(c, [(2.9, 0.9), (5.3, 0.9)])
    words(c, 4.1, 1.2, "chips")
    arrow(c, [(7.9, 3.85), (9.2, 3.85), (9.2, 4.5), (10.5, 4.5)], colour=GONE)
    words(c, 9.1, 4.85, "carbon dioxide", colour=GONE)
    arrow(c, [(7.9, 3.35), (9.2, 3.35), (9.2, 2.7), (10.5, 2.7)])
    words(c, 9.1, 2.35, "used grain")
    says(c, 13.3, 0.3, "invented")
