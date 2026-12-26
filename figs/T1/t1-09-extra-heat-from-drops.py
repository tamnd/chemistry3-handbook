"""T1, Chapter 9, Section 3. What the water of a boiler gets, in percent of the lower heating value, against the temperature of the smoke."""

from _t1_09 import FULL, GREY, SMOKE, WATER, curve, dew_point, dot, figure, gain, page, plot, words

H = 2.8


@figure("t1-09-extra-heat-from-drops", size=(FULL, H), kind="graph",
        alt="A graph of the heat that the water gets, in percent of the lower heating value, against the temperature of the smoke from 25 to 150 degrees Celsius, with 20 percent excess air. From 150 degrees down to the dew point at 55.7 the line rises gently from 94 to 98.6 percent. Below the dew point it climbs steeply, passes 100, and reaches 105.8 at 40 degrees and 109 at 25.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.1, 12.6, 5.9), (20, 150), (92, 112), (25, 50, 75, 100, 125, 150), (92, 96, 100, 104, 108, 112), "temperature of the smoke, °C", "heat for the water, percent of the lower value", grid=True)
    td = dew_point(0.2)
    curve(c, at, lambda t: gain(0.2, t), 25, td, WATER, 2.0)
    curve(c, at, lambda t: gain(0.2, t), td, 150, SMOKE, 2.0)
    c.segment(at(20, 100), at(150, 100), width=1.0, dash="dashed")
    c.segment(at(td, 92), at(td, gain(0.2, td)), color=GREY, width=0.8, dash="dashed")
    dot(c, at(td, gain(0.2, td)))
    dot(c, at(40, gain(0.2, 40)), WATER)
    words(c, at(40, 0)[0] + 0.2, at(20, gain(0.2, 40))[1] + 0.2, "40 °C: 105.8", pos="right", colour=WATER)
    words(c, at(52, 0)[0], at(20, 102.5)[1], "drops form and give their heat", pos="right", colour=WATER)
    words(c, at(td, 0)[0] + 0.12, at(20, 93)[1], "dew point, 55.7 °C", pos="right", colour=GREY)
    words(c, at(150, 0)[0], at(20, 97.6)[1], "no drops, the water stays a vapour", pos="left", colour=SMOKE)
