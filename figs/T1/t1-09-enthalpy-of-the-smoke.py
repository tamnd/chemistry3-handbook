"""T1, Chapter 9, Section 4. The heat in the smoke against its temperature, and the heat of the reaction as a level line."""

from _t1_09 import ENERGY, FULL, GREY, LOW, SMOKE, curve, dot, figure, flame_at, page, plot, poly, smoke_heat, words

H = 2.9


@figure("t1-09-enthalpy-of-the-smoke", size=(FULL, H), kind="graph",
        alt="A graph of the heat in the smoke of one mole of methane, with exactly enough air, against its temperature from 0 to 2500 degrees Celsius. The curve bends a little upwards and passes 162 kilojoules at 500 degrees, 354 at 1000, 562 at 1500 and 779 at 2000. A level red line at 802 kilojoules is the heat of the reaction. They cross at 2053 degrees. A thin line shows 401 kilojoules and 1115 degrees.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.1, 12.4, 6.1), (0, 2500), (0, 1000), (0, 500, 1000, 1500, 2000, 2500), (0, 200, 400, 600, 800, 1000), "temperature of the smoke, °C", "heat in the smoke, kJ", grid=True)
    curve(c, at, lambda t: smoke_heat(0, t), 25, 2450, SMOKE, 2.0)
    c.segment(at(0, LOW), at(2500, LOW), color=ENERGY, width=1.6)
    words(c, at(60, 0)[0], at(0, LOW)[1] + 0.3, "what the reaction gives: 802 kJ", pos="right", colour=ENERGY)
    t = flame_at(0)
    c.segment(at(t, 0), at(t, LOW), color=ENERGY, width=0.9, dash="dashed")
    dot(c, at(t, LOW), ENERGY)
    words(c, at(t, 0)[0] - 0.12, at(0, 80)[1], "2053 °C", pos="left", colour=ENERGY)
    for v in (500, 1000, 1500, 2000):
        dot(c, at(v, smoke_heat(0, v)), SMOKE, 0.07)
    half = 1115
    assert abs(smoke_heat(0, half) - LOW / 2) < 1
    poly(c, at, ((0, LOW / 2), (half, LOW / 2), (half, 0)), GREY, 0.9, "dashed")
    words(c, at(60, 0)[0], at(0, LOW / 2)[1] + 0.3, "half of it: 401 kJ", pos="right", colour=GREY)
    words(c, at(half, 0)[0] + 0.12, at(0, 80)[1], "1115 °C", pos="right", colour=GREY)
