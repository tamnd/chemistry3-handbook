"""P7, Chapter 11, fig:imp-capacitor-spectrum. The large capacitor, and its farads."""

import math

from _p7 import page
from _p7_05 import graph
from _p7_11 import CAPACITOR, dots, plane, say

from chb.figlib import FULL, MARK, figure

SHOWN = [p for p in CAPACITOR if p[2] > -0.0005]
FARADS = [(nu, 1000 / (2 * math.pi * nu * b)) for nu, _, b in SHOWN if nu < 20]
assert round(SHOWN[0][0]) == 37 and [round(v) for _, v in FARADS][::4] == [723, 900, 1654, 2515, 2705] and round(FARADS[-1][1]) == 2705


@figure("p7-11-capacitor-spectrum", size=(FULL, 2.9), kind="graph",
        alt="Left: the spectrum of the capacitor with the same scale on both axes. It starts on the axis at 0.142 thousandths of an ohm at 37 hertz, climbs as a slope to 0.20 and 0.08 at 1 hertz, and then almost upright to 0.216 and 0.59 at 0.1 hertz. "
            "Right: the capacitance against the frequency, from 723 farads at 19 hertz up to 2705 at 0.1 hertz, below a broken line at 3400.")
def capacitor(c):
    page(c, FULL, 2.9)
    f = plane(c, 1.6, 1.25, 8.3, (0, 0.3), (0, 0.62), (0, 0.1, 0.2, 0.3), (0, 0.2, 0.4, 0.6), of="mohm")
    dots(c, f, SHOWN)
    for near, pos in ((37.3, "above left"), (1.0, "right"), (0.268, "left"), (0.1, "left")):
        p = min(SHOWN, key=lambda q: abs(q[0] - near))
        say(c, f(p[1], p[2]), f"{near if near < 30 else 37:g} Hz", pos=pos, gap=5)
    g = graph(c, (-1.1, 1.5), (0, 3700), (6.7, 1.25, 13.0, 6.4), (-1, 0, 1), (0, 1000, 2000, 3000), "frequency, Hz", "capacitance, F", xl=["0.1", "1", "10"], yl=["0", "1000", "2000", "3000"])
    c.segment(g(-1.1, 3400), g(1.5, 3400), color="muted", width=0.9, dash="dashed")
    say(c, g(0.75, 3400), "on the label", pos="below", gap=3)
    for nu, v in FARADS:
        c.circle(g(math.log10(nu), v), 0.065, fill="ink", width=0.4, layer=MARK)
