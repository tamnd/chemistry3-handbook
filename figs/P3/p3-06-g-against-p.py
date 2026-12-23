"""P3, Chapter 6, fig:gib-g-against-p. The climb of G with the pressure for a gas and for liquid water."""

import math

from _p3_06 import FREE, GREY, HEAT, T25, WORK, R, dot, page, ph, say

from chb.figlib import FULL, figure

H = 3.0
gas = lambda p: R * T25 * math.log(p) / 1000
water = lambda p: 18.03e-6 * (p - 1) * 1e5 / 1000
assert round(gas(100), 1) == 11.4 and round(water(100), 3) == 0.178 or round(water(100), 3) == 0.179
assert round(R * T25 / 1e5 * 1000, 1) == 24.8 and round(R * T25 / 1e7 * 1000, 2) == 0.25


@figure("p3-06-g-against-p", size=(FULL, H), kind="graph",
        alt="The growth of the Gibbs energy from 1 to 100 bar. The curve of the gas climbs steeply at first, reaches 5.7 kilojoules at 10 bar and 11.4 at 100 bar. The line of liquid water stays close to the axis and "
            "ends at 0.18 kilojoules. Beside the curves are the volumes: 24.8 litres for the gas at 1 bar, 0.25 litres at 100 bar, 0.018 litres for the water.")
def climb(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 105), (0, 12.5), box=(1.0, 0.7, 9.3, 6.7))
    f.axes("p", r"\Delta G", "bar", "kJ", xticks=(1, 10, 20, 40, 60, 80, 100), xticklabels=("1", "10", "20", "40", "60", "80", "100"), yticks=(0, 2, 4, 6, 8, 10, 12), over=0.25, grid=False)
    f.curve(gas, 1, 100, color=HEAT)
    f.curve(water, 1, 100, color=WORK)
    dot(c, f(100, gas(100)), HEAT)
    dot(c, f(100, water(100)), WORK)
    say(c, *f(100, gas(100)), "11.4 kJ", HEAT, "below", gap=6)
    say(c, *f(100, water(100)), "0.18 kJ", WORK, "above", gap=5)
    say(c, *f(48, gas(48)), "ideal gas", HEAT, "above left", gap=4)
    say(c, *f(48, water(48)), "liquid water", WORK, "above", gap=5)
    x = 10.3
    say(c, x, 6.3, "the slope is $V$", FREE, "right", gap=0)
    for y, a, b, col in ((5.3, "gas, 1 bar", "24.8 L", HEAT), (4.5, "gas, 100 bar", "0.25 L", HEAT), (3.7, "water", "0.018 L", WORK)):
        say(c, x, y, a, col, "right", gap=0, size="footnotesize")
        say(c, 13.4, y, b, col, "left", gap=0, size="footnotesize")
    c.segment((x, 5.85), (13.4, 5.85), color=GREY, width=0.6)
