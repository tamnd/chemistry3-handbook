"""T1, Chapter 8, Section 3. One kilogram from ice of 0 to steam of 100 degrees Celsius, against kilojoules and not minutes."""

from _t1 import ENERGY, page, words
from _t1_08 import GREY, HOT, ICE, plot
from _t1_numbers import STEAM

from chb.figlib import FULL, figure

H = 2.5
MELT, WARM, BOIL = 333.5, STEAM[100][1], STEAM[100][2]
ALL = MELT + WARM + BOIL
assert (WARM, BOIL) == (419.1, 2256.5) and 0.74 < BOIL / ALL < 0.76


@figure("t1-08-heating-curve-in-kilojoules", size=(FULL, H), kind="graph",
        alt="Temperature against the heat that one kilogram of water has taken up. The line is level at 0 degrees Celsius for 333.5 kilojoules while the ice melts, climbs to 100 degrees over 419 kilojoules, and is level again for 2257 kilojoules while the water boils. The last part is three quarters of the whole way.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.35, 1.7, 12.7, 4.7), (0, 3010), (-12, 112), (0, 500, 1000, 1500, 2000, 2500, 3000), (0, 50, 100), "Heat taken up by one kilogram, kJ", "Temperature, °C",
              tick=lambda v: f"{v}")
    a, b, d = MELT, MELT + WARM, ALL
    c.path([at(0, 0), at(a, 0), at(b, 100), at(d, 100)], color=ENERGY, width=2.2)
    for v, t in ((a, 0), (b, 100)):
        c.segment(at(v, -12), at(v, t), color=GREY, width=0.8, dash="dashed")
    words(c, (at(0, 0)[0] + at(a, 0)[0]) / 2, at(0, 0)[1] + 0.65, ["melting", "333.5"], colour=ICE)
    words(c, at(b, 40)[0] + 0.15, at(0, 32)[1], ["warming the water", "419"], pos="right", colour=HOT)
    words(c, (at(b, 0)[0] + at(d, 0)[0]) / 2, at(0, 100)[1] - 0.6, ["boiling at 100 °C", "2257, three quarters of the whole way"], colour=ENERGY)
