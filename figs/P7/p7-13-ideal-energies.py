"""P7, Chapter 13, fig:pwr-ideal-energies. Four pairs on paper: charge along the bottom, voltage up the side."""

import math

from _p7_13 import graph, page, say

from chb.figlib import FULL, MARK, figure

AH = 96485.33212 / 3600
PAIRS = (("lead", 2, 642.6, 2.05, "above right"), ("zinc", 2, 239.3, 1.5, "left"), ("lithium-ion", 1, 267.8, 3.7, "above right"), ("", 2, 18.02, 1.229, "above"))
POINTS = [(n, z * AH / m, e, p) for n, z, m, e, p in PAIRS]
assert [round(1000 * q * e) for _, q, e, _ in POINTS] == [171, 336, 370, 3656]


@figure("p7-13-ideal-energies", size=(FULL, 3.0), kind="graph",
        alt="Voltage from 0 to 5 volts against charge for each gram from 0.05 to 5 ampere-hours in equal factors. Dots: lead at 0.083 and 2.05, lithium-ion at 0.10 and 3.7, zinc with manganese "
            "dioxide at 0.22 and 1.5, hydrogen with oxygen at 2.98 and 1.23. Falling curves join the places with 100, 370, 1000 and 3657 watt-hours for each kilogram; lithium-ion and zinc lie nearly on one curve.")
def ideal(c):
    page(c, FULL, 3.0)
    x0, x1 = math.log10(0.05), math.log10(5)
    ts = (0.05, 0.1, 0.2, 0.5, 1, 2, 5)
    f = graph(c, (x0, x1), (0, 5), (1.3, 1.25, 12.8, 6.7), [math.log10(t) for t in ts], range(6), "charge for each gram, Ah/g", "voltage, V", xl=[str(t) for t in ts])
    for w, words in ((100, "100 Wh/kg"), (370, "370"), (1000, "1000"), (3657, "3657")):
        lo, hi = max(x0, math.log10(w / 5000)), x1
        c.curve([f(lo + (hi - lo) * k / 120, w / 1000 / 10 ** (lo + (hi - lo) * k / 120)) for k in range(121)], color="muted", width=0.8, dash="dashed")
        say(c, f(math.log10(0.053), 0.6) if w == 100 else f(math.log10(w / 4500), 4.5), words, pos="right", gap=0 if w == 100 else 4, color="muted")
    for name, q, e, pos in POINTS:
        c.circle(f(math.log10(q), e), 0.1, color="accent", fill="accent", layer=MARK)
        if name:
            say(c, f(math.log10(q), e), name, pos=pos, gap=5)
    for u, words in ((2.0, "hydrogen"), (1.62, "with oxygen")):
        say(c, f(math.log10(3.05), u), words, gap=0)
