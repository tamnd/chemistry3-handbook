"""A3, Chapter 10: time and mass."""

from _a3_10 import ANALYTE, METAL, Graph, ion, page, words
from _a3_10_model import flight
from chb.figlib import FULL, figure


@figure("a3-10-time-and-mass", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The time of a flight against mass over charge from 0 to 400, for one metre and 20,000 volts. The curve rises steeply "
            "at first and then less. Points mark 4.23 microseconds at 69, 5.98 at 138 and 7.11 at 195.")
def time_and_mass(c):
    page(c, FULL, 2.8)
    g = Graph(c, (0, 420), (0, 11), (1.2, 1.35, 11.4, 4.8), range(0, 401, 100), [0, 2, 4, 6, 8, 10], "$m/z$", "time, µs")
    c.path([g(m, flight(m) * 1e6 if m else 0) for m in (k * k / 200 for k in range(290))], color=ANALYTE, width=1.8)
    for m in (69.0447, 138.0662, 195.0877):
        t = flight(m) * 1e6
        x, y = g(m, t)
        c.path([g(m, 0), (x, y), g(0, t)], color=METAL, width=0.8, dash="dashed")
        ion(c, x, y, 0.11)
        words(c, x + 0.2, y - 0.3, f"{t:.2f} µs", pos="right")
        words(c, x + 0.1, 1.6, f"{m:.0f}", ANALYTE, "right")
