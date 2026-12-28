"""T4, Chapter 3, Section 3. The equilibrium constant of the shift against the temperature."""

import math

from _t4_03 import FULL, GREY, SHIFT, constant, curve, figure, mark, page, plot, says, words

H = 3.0


@figure("t4-03-shift-equilibrium", size=(FULL, H), kind="graph",
        alt="A graph of the equilibrium constant of the shift on a logarithmic scale against the temperature from 150 to 900 degrees Celsius. The curve falls from about 780 at 150 degrees through 231 at 200 degrees, 38 at 300, 11 at 400 and 4 at 500 degrees to below 1 above 750 degrees.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.2, 12.4, 6.6), (150, 900), (-1, 3), (200, 300, 400, 500, 600, 700, 800, 900), (-1, 0, 1, 2, 3), "temperature, °C", "K of the shift, each step ten times", grid=True, ytick=lambda v: {-1: "0.1", 0: "1", 1: "10", 2: "100", 3: "1000"}[v])
    c.segment(at(150, 0), at(900, 0), color=GREY, width=1.0)
    curve(c, at, lambda t: math.log10(constant("shift", t)), 150, 900, SHIFT, width=2.0)
    for t in (200, 400, 850):
        k = constant("shift", t)
        p = at(t, math.log10(k))
        mark(c, *p, SHIFT)
        words(c, p[0] + 0.15, p[1] + (0.32 if t < 800 else -0.3), f"{k:.2g}" if k < 100 else f"{k:.0f}", pos="right" if t < 800 else "left", colour=SHIFT)
    says(c, 13.3, 7.2, "computed from the table at 25 °C")
