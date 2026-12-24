"""P7, Chapter 5, fig:nst-gamma-with-warmth. The activity coefficient of hydrochloric acid from 0 to 90 degrees Celsius."""

import math

from _p7 import measured, page
from _p7_05 import PAGE, WARMTH, ZERO, graph, heat, ln_gamma, say

from chb.figlib import FULL, figure

GAMMA = {t: 10 * math.exp((ZERO[t] - PAGE[0.1, t]) / (2000 * heat(t))) for t in WARMTH}
assert [round(GAMMA[t], 3) for t in (0, 25, 90)] == [0.807, 0.797, 0.765]


@figure("p7-05-gamma-with-warmth", size=(FULL, 2.6), kind="graph",
        alt="The activity coefficient at 0.1 moles in a kilogram of water against the temperature. Eleven dots fall from 0.807 at 0 degrees Celsius to 0.765 at 90. A line for the law "
            "with a size falls beside them a little lower.")
def warmth(c):
    page(c, FULL, 2.6)
    f = graph(c, (0, 95), (0.74, 0.82), (1.6, 1.25, 10.6, 5.7), (0, 20, 40, 60, 80), (0.74, 0.76, 0.78, 0.8, 0.82), "temperature, °C", "activity coefficient",
              yl=["0.74", "0.76", "0.78", "0.80", "0.82"])
    f.curve(lambda t: math.exp(ln_gamma(0.1, t)), 0, 95, width=1.5)
    measured(c, [f(t, GAMMA[t]) for t in WARMTH], r=0.08)
    say(c, f(56, 0.795), "from the voltages", gap=0)
    say(c, f(95, math.exp(ln_gamma(0.1, 95))), "size 0.50 nm", gap=3, color="accent")
