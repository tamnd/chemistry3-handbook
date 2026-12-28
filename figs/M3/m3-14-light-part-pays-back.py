"""M3, Chapter 14, fig:las-pay-back. Steel and aluminium in a car: energy of making and of petrol against the distance (ex:las-pay-back)."""

from _m3_14 import FULL, METAL, PULL, SCRAP, curve, figure, page, plot, says, words

FUEL = 0.35 / 100 * 34.2                                  # MJ for one kilogram on 100 km
STEEL, ALU = 10.0, 5.9
NEW_, HALF = ALU * 134.6, ALU * 70.05
Q1, Q2 = STEEL * FUEL * 10, ALU * FUEL * 10                 # MJ for 1000 km
CROSS, EARLY = (NEW_ - 292) / (Q1 - Q2), (HALF - 292) / (Q1 - Q2)
assert round(CROSS) == 102 and round(EARLY) == 25


@figure("m3-14-light-part-pays-back", size=(FULL, 3.2), kind="graph",
        alt="Energy in megajoules against distance in thousands of kilometres. The steel part starts at 292 and climbs steeply. The part of new aluminium starts at 794 and climbs more slowly; the lines cross at 102. With half recycled metal it starts at 413 and they cross at 25.")
def pays(c):
    page(c, FULL, 3.2)
    at = plot(c, (1.7, 1.4, 11.0, 7.0), (0, 200), (0, 3000), (0, 50, 100, 150, 200), (0, 1000, 2000, 3000), "distance in 1000 km", "energy of making and of petrol, in MJ", grid=True)
    curve(c, at, lambda d: 292 + Q1 * d, 0, 200, colour=METAL, width=2.2)
    curve(c, at, lambda d: NEW_ + Q2 * d, 0, 200, colour=PULL, width=2.2)
    curve(c, at, lambda d: HALF + Q2 * d, 0, 200, colour=SCRAP, width=1.8, dash="dashed")
    for d, ink, y in ((CROSS, PULL, 0.65), (EARLY, SCRAP, 0.65)):
        p = at(d, 292 + Q1 * d)
        c.circle(p, 0.13, color=ink, width=1.6, fill="white")
        c.segment((p[0], p[1] - 0.13), (p[0], 1.4), color=ink, width=1.0, dash="dotted")
    p = at(CROSS, 292 + Q1 * CROSS)
    words(c, p[0] - 0.2, p[1] + 0.55, ["paid after", "102,000 km"], pos="left", gap=0, colour=PULL)
    words(c, at(EARLY, 0)[0] + 0.12, 1.75, "25,000 km", pos="right", gap=0, colour=SCRAP)
    for f, ink, lines, dy in ((292 + Q1 * 200, METAL, ["steel,", "10 kg"], 0.15), (NEW_ + Q2 * 200, PULL, ["new aluminium,", "5.9 kg"], 0.15), (HALF + Q2 * 200, SCRAP, ["half recycled"], -0.12)):
        words(c, 11.15, at(200, f)[1] + dy, lines, pos="right", gap=0, colour=ink)
    says(c, 13.2, 0.2, "computed with 0.35 L for each 100 kg and 100 km")
