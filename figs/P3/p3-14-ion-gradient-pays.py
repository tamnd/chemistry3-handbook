"""P3, Chapter 14, fig:cou-ion-gradient-pays. Sodium comes in through a gate and takes a sugar along."""

from _p3_14 import FULL, GIBBS, GREY, PAY, UP, figure, math, page, tint, words

W, H = 0.9 * FULL, 3.2


def sodium(c, p):
    c.circle(p, 0.25, color=PAY, fill=tint(PAY, 0.65), width=0.8)
    c.text(p, r"$\mathrm{Na^+}$", size="footnotesize")


def sugar(c, p):
    ring = [(p[0] + 0.27 * math.cos(math.radians(60 * k)), p[1] + 0.27 * math.sin(math.radians(60 * k))) for k in range(6)]
    c.path(ring, closed=True, color=UP, fill=tint(UP, 0.6), width=0.9)


@figure("p3-14-ion-gradient-pays", size=(W, H), kind="drawing",
        alt="The wall of a cell with a gate. Outside, above, there are many sodium ions and few sugars; inside, below, few sodium ions and many sugars, and the inside is at minus 70 millivolts. A blue arrow for sodium and a brown arrow for sugar go through the gate together. Sodium gives 13.7 "
            "kilojoules per mole, the sugar costs 11.9, and the sum is minus 1.8.")
def gate(c):
    page(c, W, H)
    c.path([(0.1, 3.7), (8.0, 3.7), (8.0, 4.5), (0.1, 4.5)], closed=True, color=None, fill=tint("#A16207", 0.7))
    for y in (3.7, 4.5):
        c.segment((0.1, y), (8.0, y), color="#A16207", width=1.2)
    c.rounded_rect(3.1, 3.4, 5.1, 4.8, 0.3, color=GIBBS, fill=tint(GIBBS, 0.75), width=1.3)
    for p in ((0.6, 7.2), (1.5, 6.5), (2.4, 7.3), (3.2, 6.6), (4.9, 7.2), (5.6, 6.4), (6.5, 7.2), (7.4, 6.7), (0.7, 5.6), (6.7, 5.7), (2.2, 5.5)):
        sodium(c, p)
    for p in ((4.1, 7.0),):
        sugar(c, p)
    for p in ((1.6, 1.5),):
        sodium(c, p)
    for p in ((0.7, 2.6), (0.6, 0.9), (1.7, 2.4), (2.6, 0.8), (3.1, 1.9), (4.3, 0.7), (5.4, 1.7), (6.2, 0.8), (6.6, 2.4), (7.4, 1.4), (5.9, 2.7)):
        sugar(c, p)
    c.arrow((3.75, 5.6), (3.75, 2.6), color=PAY, width=2.4)
    c.arrow((4.45, 5.6), (4.45, 2.6), color=UP, width=2.4)
    words(c, (8.2, 7.2), "outside", pos="right", colour=GREY)
    words(c, (8.2, 6.7), ["$150$ mM $\\mathrm{Na^+}$"], pos="right")
    words(c, (8.2, 1.4), "inside, $-70$ mV", pos="right", colour=GREY)
    words(c, (8.2, 0.9), ["$10$ mM $\\mathrm{Na^+}$"], pos="right")
    words(c, (8.2, 5.4), "sodium $-13.7$ kJ/mol", pos="right", colour=PAY)
    words(c, (8.2, 4.9), "sugar $+11.9$ kJ/mol", pos="right", colour=UP)
    c.segment((8.2, 4.55), (11.6, 4.55), width=0.8)
    words(c, (8.2, 4.2), "together $-1.8$ kJ/mol", pos="right", colour=GIBBS)
