"""T1, Chapter 9, the summary. Three cards: the cold road, the chimney, the flame."""

from _t1_09 import (
    ENERGY, FULL, GREY, LOW, METAL, SMOKE, WATER, arrow, boiler, curve, dot, figure, flame_at, level, page, panel, plot, rect, smoke_heat,
    tint, words,
)

H = 2.75


@figure("t1-09-summary-energy-with-reaction", size=(FULL, H), kind="drawing",
        alt="Three cards. The cold road: from gas and air down to smoke at 25 degrees Celsius and a little up to the warm smoke, and the difference is the heat. The chimney: a boiler with two readings in its smoke, oxygen and temperature, which give the loss. The flame: the curve of the heat in the smoke meets the level of the reaction, and the crossing is the temperature.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 6.85, "The cold road")
    level(c, 0.45, 1.9, 5.4)
    words(c, 1.2, 5.7, "gas and air")
    level(c, 1.3, 2.75, 2.0, colour=WATER)
    words(c, 2.0, 1.68, "smoke, 25 °C", colour=WATER)
    level(c, 2.85, 4.1, 2.75, colour=SMOKE)
    words(c, 3.35, 3.07, "smoke, hot", colour=SMOKE)
    c.arrow((1.0, 5.3), (1.75, 2.1), color=WATER, width=1.4, dash="dashed")
    c.arrow((2.55, 2.08), (3.1, 2.68), color=SMOKE, width=1.4)
    arrow(c, [(3.75, 5.4), (3.75, 3.4)], "energy", width=1.8)
    c.segment((1.95, 5.4), (4.1, 5.4), color=GREY, width=0.6, dash="dashed")
    words(c, 3.6, 4.5, "heat", pos="left", colour=ENERGY)
    words(c, 2.25, 0.75, ["React at 25 °C,", "then warm."])

    panel(c, 4.55, 0.1, 8.95, 6.85, "The chimney")
    p = boiler(c, 5.0, 1.55, 1.7, 2.1)
    x = p["top"][0]
    rect(c, x - 0.17, p["top"][1], x + 0.17, 5.1, fill=tint(METAL, 0.5))
    arrow(c, [(x, 5.15), (x, 6.0)], "gone")
    for y, name in ((4.75, "oxygen"), (4.15, "temperature")):
        c.segment((x, y), (x + 0.85, y), color=ENERGY, width=1.0)
        dot(c, (x, y), ENERGY, 0.07)
        words(c, x + 0.85, y, name, pos="right", colour=ENERGY)
    words(c, 6.75, 0.75, ["Two readings", "give the loss."])

    panel(c, 9.1, 0.1, 13.35, 6.85, "The flame")
    at = plot(c, (9.75, 2.0, 12.8, 5.1), (0, 2500), (0, 1000), (), (), "temperature", "heat in the smoke", drop=0.35)
    curve(c, at, lambda t: smoke_heat(0, t), 25, 2400, SMOKE, 1.8)
    c.segment(at(0, LOW), at(2500, LOW), color=ENERGY, width=1.4)
    t = flame_at(0)
    c.segment(at(t, 0), at(t, LOW), color=ENERGY, width=0.8, dash="dashed")
    dot(c, at(t, LOW), ENERGY)
    words(c, 11.22, 0.75, ["All heat stays in", "the gas: 2053 °C."])
