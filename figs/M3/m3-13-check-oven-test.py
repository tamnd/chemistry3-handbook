"""M3, Chapter 13. What one day in the oven is worth at 25 degrees, for two activation energies."""

import math

from _m3 import MARK, curve, page, plot, says, words
from _m3_13 import A_WAY, B_WAY

from chb.figlib import FULL, figure


@figure("m3-13-check-oven-test", size=(FULL, 3.3), kind="graph",
        alt="Graph with the temperature of the oven from 25 to 70 degrees Celsius to the right and the days at 25 degrees that one "
            "day in the oven is worth upwards. Both curves begin at 1. The curve for 80 kilojoules per mole rises to 69 days at 70 "
            "degrees, the curve for 50 kilojoules per mole to 14 days. Two points mark the values at 60 degrees.")
def views(c):
    page(c, FULL, 3.3)
    R = 8.314462618
    f = lambda E: lambda T: math.exp(1000 * E / R * (1 / 298.15 - 1 / (T + 273.15)))
    assert (round(f(80)(60), 1), round(f(50)(60), 1), round(f(80)(70)), round(f(50)(70))) == (29.7, 8.3, 69, 14)
    at = plot(c, (1.5, 1.6, 12.6, 7.1), (25, 72), (0, 70), range(30, 71, 10), range(0, 71, 10), "temperature of the oven in °C", "days at 25 °C for one day in the oven", grid=True)
    for E, col, p in ((80, A_WAY, (55, 44)), (50, B_WAY, (66.5, 7))):
        curve(c, at, f(E), 25, 70, colour=col, width=2.2)
        c.circle(at(60, f(E)(60)), 0.12, fill=col, color="#ffffff", width=0.8, layer=MARK)
        words(c, *at(*p), f"{E} kJ/mol", colour=col)
    says(c, 13.2, 0.25, "computed")
