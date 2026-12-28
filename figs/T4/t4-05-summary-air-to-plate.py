"""T4, Chapter 5: the whole chapter on one line"""

from _t4_05 import arrow, bag, chem, cow, figure, FULL, GONE, ground, NITROGEN, page, plants, plate, RIGHT, says, SOIL, words, works

H = 2.8


@figure("t4-05-summary-air-to-plate", size=(FULL, H), kind="story",
        alt="A works, a bag, a field, and a plate in one line, with a cow below. Of a hundred atoms 45 are in the harvest and 34 arrive as bread, or 1 to 8 through an animal. Ammonia and nitrous oxide go up, nitrate goes down.")
def f(c):
    page(c, FULL, H)
    works(c, 0.3, 3.3, 0.95)
    words(c, 1.2, 2.9, "works")
    arrow(c, [(2.3, 3.9), (3.2, 3.9)])
    words(c, 2.75, 4.3, "100", colour=NITROGEN)
    bag(c, 3.95, 3.3, 1.1, 1.5, ["N-P-K"])
    words(c, 3.95, 2.9, "bag")
    arrow(c, [(4.7, 3.9), (5.6, 3.9)])
    ground(c, 5.7, 8.3, 3.3, ink=SOIL)
    plants(c, 5.9, 8.1, 3.3, high=1.1)
    words(c, 7.0, 2.7, "field")
    arrow(c, [(8.4, 3.9), (11.2, 3.9)])
    words(c, 8.95, 4.3, "45", colour=NITROGEN)
    words(c, 10.85, 4.3, "34", colour=RIGHT)
    plate(c, 12.3, 3.6)
    words(c, 12.3, 2.9, "plate")
    arrow(c, [(9.4, 3.8), (9.4, 2.35)])
    cow(c, 9.55, 1.1, 0.95)
    arrow(c, [(10.7, 1.6), (12.3, 1.6), (12.3, 2.5)])
    words(c, 11.4, 1.95, "1 to 8", colour=RIGHT)
    arrow(c, [(6.3, 4.8), (6.3, 6.0)], "gone")
    words(c, 6.1, 6.35, chem("NH3"), colour=GONE)
    arrow(c, [(7.7, 4.8), (7.7, 6.0)], "gone")
    words(c, 7.9, 6.35, chem("N2O"), colour=GONE)
    arrow(c, [(6.0, 3.0), (6.0, 1.5)], "gone")
    words(c, 6.0, 1.1, r"$\mathrm{NO_3^-}$", colour=GONE)
    arrow(c, [(1.6, 5.3), (1.6, 6.0)], "gone")
    words(c, 1.6, 6.35, chem("N2O"), colour=GONE)
    says(c, 13.4, 0.4, "measured shares, with our round number for the kitchen")
