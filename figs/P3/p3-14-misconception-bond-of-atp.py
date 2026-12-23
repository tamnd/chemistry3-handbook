"""P3, Chapter 14, fig:cou-misconception-bond-of-atp. One bond is opened, and the new bonds give back more."""

from _p3_14 import FULL, GIBBS, PAY, UP, figure, level, page, step, words

W, H = 0.9 * FULL, 2.6


@figure("p3-14-misconception-bond-of-atp", size=(W, H), kind="energy-profile",
        alt="Three levels. From ATP and water a brown arrow goes up to a level where one bond is broken. A longer blue arrow goes down from there to ADP and free phosphate, with the words new bonds and water around the ions. The last level lies 31 kilojoules per mole below the first.")
def bond(c):
    page(c, W, H)
    c.arrow((0.35, 0.3), (0.35, 6.2), width=0.9)
    c.text((0.5, 6.2), r"$G$", pos="right")
    level(c, 0.9, 3.9, 2.9)
    words(c, (2.3, 2.55), "ATP and water")
    level(c, 3.7, 7.4, 5.3)
    words(c, (5.55, 5.65), "one bond broken")
    level(c, 7.2, 11.6, 1.5)
    words(c, (9.4, 1.1), "ADP and phosphate, in water")
    level(c, 3.9, 10.9, 2.9, dash="dotted", colour="muted")
    step(c, 3.8, 2.9, 5.3, UP)
    step(c, 7.3, 5.3, 1.5, PAY)
    step(c, 10.4, 2.9, 1.5, GIBBS, 1.8)
    words(c, (3.65, 4.3), ["to break", "costs"], pos="left", colour=UP)
    words(c, (7.45, 4.3), ["new bonds, and water around", "the ions, give back more"], pos="right", colour=PAY)
    words(c, (10.3, 2.2), "$-31$ kJ/mol", pos="left", colour=GIBBS)
