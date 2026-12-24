"""T1, Chapter 9, Section 1. Half of the methane reacts, and half of the heat comes out. The still picture of a moving one."""

from _t1_09 import ENERGY, FULL, GREY, SMOKE, arrow, dot, figure, level, page, plot, poly, scale, words

H = 2.5


@figure("t1-09-reaction-turned-by-hand", size=(FULL, H), kind="energy-profile",
        alt="Left: levels of enthalpy flow for one mole of methane in each second at 25 degrees Celsius. What comes in stands at 0, what leaves when half of it reacts stands at minus 401 kilowatts, and at minus 802 when all reacts. Right: a straight line of the heat against the share that reacts, from 0 to 802 kilowatts, with a point at one half.")
def way(c):
    page(c, FULL, H)
    y = scale(0.8, 4.9, -802.3, 0)
    c.arrow((1.2, 0.5), (1.2, 5.5), width=1.0)
    words(c, 0.2, 5.9, "enthalpy in each second, kW", pos="right", colour="mutedtext")
    for v, t in ((0, "0"), (-401.15, "−401"), (-802.3, "−802")):
        c.segment((1.12, y(v)), (1.2, y(v)), width=0.9)
        words(c, 1.1, y(v), t, pos="left", gap=1.5)
    level(c, 1.5, 3.3, y(0))
    words(c, 2.4, y(0) + 0.3, "comes in")
    level(c, 4.1, 6.2, y(-401.15), colour=SMOKE)
    words(c, 5.15, y(-401.15) - 0.32, "leaves", colour=SMOKE)
    level(c, 4.1, 6.2, y(-802.3), colour=GREY, width=1.2, dash="dashed")
    words(c, 5.15, y(-802.3) + 0.3, "if all reacts", colour=GREY)
    c.segment((3.35, y(0)), (6.2, y(0)), color=GREY, width=0.6, dash="dashed")
    arrow(c, [(5.7, y(0)), (5.7, y(-401.15) + 0.03)], "energy", width=1.8)
    words(c, 5.5, y(-200), "401 kW out", pos="left", colour=ENERGY)
    at = plot(c, (8.7, 1.35, 12.8, 4.9), (0, 1), (0, 850), (0, 0.5, 1), (0, 401, 802), "share of the methane that reacts", "heat that comes out, kW")
    poly(c, at, ((0, 0), (1, 802.3)), ENERGY)
    poly(c, at, ((0.5, 0), (0.5, 401.15), (0, 401.15)), GREY, width=0.8, dash="dashed")
    dot(c, at(0.5, 401.15), ENERGY)
