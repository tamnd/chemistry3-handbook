"""P6, Chapter 13, fig:nei-two-arms. The densities on both sides of the boiling line of carbon dioxide."""

from _p6_13 import CRITICAL, DARK, FULL, LINE, MIDDLE, graph, measured, page, words
from chb.figlib import figure


@figure("p6-13-two-arms-that-meet", size=(FULL, 3.0), kind="graph",
        alt="Temperature from -25 to 35 °C, density from 0 to 1.1 g/cm³. The arm of the liquid falls from 1.05, the arm of the "
            "vapour rises from 0.05. They meet at 31 °C and 0.47 g/cm³ with an upright end.")
def f(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.5, 1.3, 12.6, 6.7), (-25, 36), (0, 1.12), [-20, -10, 0, 10, 20, 30], [0, 0.2, 0.4, 0.6, 0.8, 1.0], "temperature in °C",
              "density in g/cm³")
    rows = [(t - 273.15, a, b) for t, a, b in LINE if t >= 250]
    top = (CRITICAL - 273.15, MIDDLE)
    c.path([g(t, a) for t, a, b in rows] + [g(*top)], color=DARK, width=2.0)
    c.path([g(t, b) for t, a, b in rows] + [g(*top)], color=DARK, width=2.0)
    measured(c, [g(*top)], r=0.1)
    words(c, *g(-3, 1.01), "liquid", color=DARK)
    words(c, *g(-3, 0.17), "vapour", color=DARK)
    words(c, *g(29, 0.47), "the top: 31 °C, 0.47", pos="left")
