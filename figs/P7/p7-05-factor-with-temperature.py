"""P7, Chapter 5, fig:nst-factor-with-temperature. The factor of ten out of the table of 1954."""

import math

from _p7 import measured, page
from _p7_05 import PAGE, WARMTH, graph, heat, ln_gamma, say

from chb.figlib import FULL, MARK, figure

L = math.log(10)
RAW = {t: (PAGE[0.001, t] - PAGE[0.01, t]) / 2 for t in WARMTH}
TRUE = {t: RAW[t] * L / (L + ln_gamma(0.01, t) - ln_gamma(0.001, t)) for t in WARMTH}
LAW = {t: 1000 * heat(t) * L for t in WARMTH}
assert [round(v[25], 2) for v in (RAW, TRUE, LAW)] == [57.49, 59.17, 59.16] and max(abs(TRUE[t] - LAW[t]) for t in WARMTH) < 0.07


@figure("p7-05-factor-with-temperature", size=(FULL, 2.9), kind="graph",
        alt="The factor of ten in millivolts against the temperature from 0 to 90 degrees Celsius. A straight line goes from 54.2 to 72.1. Eleven full dots lie on it. Eleven open "
            "circles lie below it, by 1.5 at the left end and by 2.3 at the right end.")
def factor(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 95), (50, 75), (1.5, 1.3, 12.2, 6.5), (0, 20, 40, 60, 80), (50, 55, 60, 65, 70, 75), "temperature, °C", "millivolts for a factor of ten")
    f.curve(([0, 95], [1000 * heat(0) * L, 1000 * heat(95) * L]), width=1.4)
    for t in WARMTH:
        c.circle(f(t, RAW[t]), 0.08, width=1.0, fill="white", layer=MARK)
    measured(c, [f(t, TRUE[t]) for t in WARMTH], r=0.08)
    say(c, f(47, 66.3), "the cloud taken out", pos="left", gap=0)
    say(c, f(57, 61.2), "half of the difference", pos="right", gap=0)
    say(c, f(68, 71.4), r"$\frac{RT}{F}\ln 10$", pos="left", gap=0, color="accent")
