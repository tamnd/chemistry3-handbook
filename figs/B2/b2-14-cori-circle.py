"""B2, Chapter 14, cori circle."""

from _b2_14 import BLOOD, GREY, LIVER_INK, MUSCLE_INK, atp, icon, page, panel, sugar, words

from chb.figlib import FULL, figure

H = 2.8


@figure("b2-14-cori-circle", size=(FULL, H), kind="mechanism",
        alt="A circle through two boxes. In the muscle, right, glucose becomes two lactate and 2 ATP are won. The blood carries the lactate to the liver, left. There glucose is built from it, and 6 phosphates are paid. The blood carries it back.")
def f(c):
    page(c, FULL, H)
    panel(c, 0.2, 0.9, 4.6, 6.3, LIVER_INK)
    panel(c, 8.9, 0.9, 13.3, 6.3, MUSCLE_INK)
    words(c, 2.4, 5.9, "liver", LIVER_INK)
    words(c, 11.1, 5.9, "muscle or red blood cell", MUSCLE_INK)
    for x in (2.4, 11.1):
        sugar(c, x, 4.95, 0.28)
        for s in (-0.4, 0.4):
            icon(c, "lactate", x + s, 1.6)
    c.arrow((11.1, 4.45), (11.1, 2.1), width=2.0)
    c.arrow((2.4, 2.1), (2.4, 4.45), width=2.0)
    c.arrow((3.0, 4.95), (10.5, 4.95), color=BLOOD, width=2.4)
    c.arrow((10.1, 1.6), (3.4, 1.6), color=BLOOD, width=2.4)
    words(c, 6.75, 5.3, "glucose", BLOOD)
    words(c, 6.75, 4.55, "6 carbon atoms", GREY)
    words(c, 6.75, 1.95, "2 lactate", BLOOD)
    words(c, 6.75, 1.2, "2 times 3 carbon atoms", GREY)
    words(c, 6.75, 3.3, "through the blood", BLOOD)
    for k in range(2):
        atp(c, 11.8 + 0.6 * k, 3.35, 0.24, "")
    words(c, 12.1, 2.7, "wins 2")
    for k in range(6):
        atp(c, 0.65 + 0.55 * (k % 3), 3.75 - 0.6 * (k // 3), 0.2, "")
    words(c, 1.2, 2.55, "pays 6")
    words(c, 6.75, 0.4, "each round costs the body 4")
