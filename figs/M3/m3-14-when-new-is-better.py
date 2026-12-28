"""M3, Chapter 14, fig:las-when-new-is-better. Two invented old fridges against a new one: energy spent from today on."""

from _m3_14 import FULL, METAL, PULL, SCRAP, curve, figure, page, plot, says, words

MAKE, NEW_, A, B = 5400, 1350, 3600, 1800                  # MJ, and MJ a year with 9 MJ for a kilowatt hour
assert (MAKE / (A - NEW_), MAKE / (B - NEW_)) == (2.4, 12)


@figure("m3-14-when-new-is-better", size=(FULL, 3.2), kind="graph",
        alt="Energy from today on, in gigajoules, against years. The new fridge starts at 5.4 and climbs by 1.35 a year. The old fridge A starts at zero, climbs by 3.6 a year and crosses the new one after 2.4 years. The old fridge B climbs by 1.8 a year and crosses it after 12 years.")
def fridges(c):
    page(c, FULL, 3.2)
    at = plot(c, (1.7, 1.4, 11.2, 7.0), (0, 15), (0, 30), (0, 3, 6, 9, 12, 15), (0, 10, 20, 30), "years from today", "energy from today on, in 1000 MJ", grid=True)
    curve(c, at, lambda t: A * t / 1000, 0, 30 / 3.6, colour=PULL, width=2.2)
    curve(c, at, lambda t: B * t / 1000, 0, 15, colour=SCRAP, width=2.2)
    curve(c, at, lambda t: (MAKE + NEW_ * t) / 1000, 0, 15, colour=METAL, width=2.2)
    for t, use, ink, word, dx, dy, pos in ((2.4, A, PULL, "2.4 years", -0.15, 0.35, "left"), (12, B, SCRAP, "12 years", -0.1, 0.4, "left")):
        p = at(t, use * t / 1000)
        c.circle(p, 0.13, color=ink, width=1.6, fill="white")
        c.segment((p[0], p[1] - 0.13), (p[0], 1.4), color=ink, width=1.0, dash="dotted")
        words(c, p[0] + dx, p[1] + dy, word, pos=pos, gap=0, colour=ink)
    words(c, at(30 / 3.6, 0)[0] + 0.2, 6.85, "old fridge A stays", pos="right", gap=0, colour=PULL)
    words(c, 11.35, at(15, 27.0)[1] + 0.12, ["old B", "stays"], pos="right", gap=0, colour=SCRAP)
    words(c, 11.35, at(15, 24.0)[1] - 0.3, "new one", pos="right", gap=0, colour=METAL)
    says(c, 13.2, 0.2, "model with invented numbers")
