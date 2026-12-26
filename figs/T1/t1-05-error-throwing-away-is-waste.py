"""T1, Chapter 5, Section 9. The gas before the reactor over three days, in a plant with a purge and in one without."""

from _t1 import BACK, GONE, MASS, page, tint, words
from _t1_02 import card
from _t1_05 import plot

from chb.figlib import FULL, figure

H = 3.0
A = 1 / 40
good = {True: 450, False: 495}


def argon(day, purge):
    n = 1440 * day                                                       # one round in a minute, 1 mol of argon in each
    return 40 * (1 - (1 - A) ** n) if purge else n


assert round(argon(3, True), 6) == 40 and argon(1, False) == 1440 and round(100 * 1440 / 1935) == 74


@figure("t1-05-error-throwing-away-is-waste", size=(FULL, H), kind="graph",
        alt="Two graphs of the gas before the reactor over three days. With a purge: 450 mol of nitrogen and hydrogen and 40 mol of argon, a flat band that stays the same, 45 mol of ammonia in each round. Without a purge: 495 mol of nitrogen and hydrogen, which would give 49.5 mol of ammonia, and on top of it argon that grows to 4320 mol after three days.")
def way(c):
    page(c, FULL, H)
    for k, purge in enumerate((True, False)):
        x0 = 0.1 + 6.7 * k
        card(c, x0, 0.15, x0 + 6.55, 7.5, "with a purge" if purge else "without a purge")
        at = plot(c, (x0 + 1.35, 1.35, x0 + 5.95, 5.8), (0, 3), (0, 5000), range(4), (0, 1000, 2000, 3000, 4000, 5000), "days")
        words(c, x0 + 0.35, 6.45, "mol before the reactor", pos="right", gap=0, colour="mutedtext")
        ts = [3 * (j / 200) ** 2 for j in range(201)]
        g = good[purge]
        c.path([at(0, 0), at(3, 0), at(3, g), at(0, g)], closed=True, color=MASS, width=0.8, fill=tint(MASS, 0.5), layer=BACK)
        c.path([at(0, g), *[at(t, g + argon(t, purge)) for t in ts], at(3, g)], closed=True, color=GONE, width=0.8, fill=tint(GONE, 0.4), layer=BACK)
        if purge:
            words(c, at(1.5, 0)[0], at(0, 1050)[1], "argon: 40 mol, and it stays so", colour=GONE)
            words(c, at(1.5, 0)[0], at(0, 1950)[1], ["good gas: 450 mol", "ammonia: 45 mol a round"], colour=MASS)
        else:
            words(c, at(2.25, 0)[0], at(0, 1500)[1], "argon", size="large")
            words(c, at(0.1, 0)[0], at(0, 4000)[1], ["good gas: 495 mol", "ammonia: 49.5 mol,", "for as long as it runs"], pos="right", gap=0, colour=MASS)
