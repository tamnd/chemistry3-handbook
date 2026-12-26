"""T1, Chapter 9, Section 1. Two roads from methane and air to the smoke at 200 degrees, with the same sum."""

from _t1_09 import FULL, WATER, figure, level, page, scale, words

H = 2.75


@figure("t1-09-cold-road-hot-road", size=(FULL, H), kind="energy-profile",
        alt="A diagram of enthalpy in kilojoules for one mole of methane with 20 percent excess air. The start, methane and air at 25 degrees Celsius, stands at 0. The hot road goes level to smoke of 1796 degrees, still at 0, and then falls by 734.9. The cold road falls at once by 802.3 to smoke of 25 degrees and climbs by 67.4. Both end at the smoke of 200 degrees, at minus 734.9.")
def way(c):
    page(c, FULL, H)
    y = scale(1.0, 5.7, -802.3, 0)
    c.arrow((1.25, 0.6), (1.25, 6.4), width=1.0)
    words(c, 0.2, 6.7, "enthalpy, kJ for one mole of methane", pos="right", colour="mutedtext")
    for v, t in ((0, "0"), (-734.9, "−734.9"), (-802.3, "−802.3")):
        c.segment((1.17, y(v)), (1.33, y(v)), width=0.9)
        words(c, 1.12, y(v) + (0.08 if v == -734.9 else -0.08 if v else 0), t, pos="left", gap=1)
    HOTS = "#C2255C"
    level(c, 1.7, 4.4, y(0))
    words(c, 3.05, y(0) - 0.32, "methane and air, 25 °C")
    level(c, 7.6, 10.4, y(0), colour=HOTS)
    words(c, 9.0, y(0) + 0.32, "smoke, 1796 °C", colour=HOTS)
    c.arrow((4.55, y(0)), (7.45, y(0)), color=HOTS, width=1.4)
    words(c, 6.0, y(0) + 0.32, "keeps its heat", colour=HOTS)
    level(c, 10.3, 13.0, y(-734.9))
    words(c, 11.65, y(-734.9) + 0.32, "smoke, 200 °C")
    c.arrow((10.6, y(0) - 0.05), (11.55, y(-734.9) + 0.65), color=HOTS, width=1.4)
    words(c, 10.85, y(-380), ["cools and gives", "−734.9"], pos="left", colour=HOTS)
    level(c, 4.3, 7.0, y(-802.3), colour=WATER)
    words(c, 5.65, y(-802.3) - 0.32, "smoke, 25 °C", colour=WATER)
    c.arrow((3.05, y(0) - 0.65), (4.6, y(-802.3) + 0.08), color=WATER, width=1.4, dash="dashed")
    words(c, 3.55, y(-430), ["reacts at 25 °C", "−802.3"], pos="right", gap=12, colour=WATER)
    c.arrow((7.1, y(-802.3)), (10.2, y(-734.9)), color=WATER, width=1.4, dash="dashed")
    words(c, 8.75, y(-802.3) - 0.2, "is warmed: +67.4", colour=WATER)
    words(c, 6.2, y(-90), "hot road", colour=HOTS, size="large")
    words(c, 7.2, y(-640), "cold road", colour=WATER, size="large")
