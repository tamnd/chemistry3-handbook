"""B2, Chapter 14, opening spoon of sugar."""

from _b2_14 import day, page, panel, spoon, words

from chb.figlib import FULL, figure

H = 2.7


@figure("b2-14-opening-spoon-of-sugar", size=(FULL, H), kind="photograph",
        alt="Left, one large spoon with a small heap of white sugar, 4.5 g: all the glucose of the blood. Right, 24 small spoons in four rows, one for each hour of a day: 120 g for the brain.")
def f(c):
    page(c, FULL, H)
    panel(c, 0.15, 0.2, 5.7, 6.65, "#B91C1C")
    panel(c, 5.95, 0.2, 13.3, 6.65, "#7C3AED")
    words(c, 2.92, 6.2, "in the blood, at any time")
    spoon(c, 2.0, 3.6, 1.65)
    words(c, 2.92, 1.55, "4.5 g")
    words(c, 2.92, 0.95, "all of its glucose")
    words(c, 9.62, 6.2, "for the brain, in one day")
    for j in range(4):
        for k in range(6):
            spoon(c, 6.45 + 1.16 * k, 5.2 - 0.98 * j, 0.42)
    words(c, 9.62, 1.55, "120 g")
    words(c, 9.62, 0.95, "one spoon of 5 g for each hour")
