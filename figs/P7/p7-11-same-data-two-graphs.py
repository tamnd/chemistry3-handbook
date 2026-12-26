"""P7, Chapter 11, fig:imp-same-data-two-graphs. The arc, and length and angle against the frequency."""

import cmath
import math

from _p7 import OXIDIZED, page
from _p7_05 import graph
from _p7_11 import computed, impedance, plane, say, sweep, top, trace

from chb.figlib import FULL, MARK, figure


def angle(nu):
    return -math.degrees(cmath.phase(impedance(nu)))


NINE = [top() * 10 ** (k / 2) for k in range(-4, 5)]
PEAK = max(sweep(3000, 200, 4000), key=angle)
assert round(PEAK, -1) == 770 and abs(PEAK - 768) < 1 and round(top()) == 310


@figure("p7-11-same-data-two-graphs", size=(FULL, 2.9), kind="graph",
        alt="Left: nine points on a half circle, with the top at 310 hertz. Right, above: the length of the same nine arrows against the frequency, a step from 30.7 down to 5. "
            "Right, below: their angle, a hill with its top at 768 hertz, to the right of 310 hertz.")
def two(c):
    page(c, FULL, 2.9)
    f = plane(c, 1.2, 2.2, 0.155, (0, 34), (0, 17), (0, 10, 20, 30), (0, 10))
    trace(c, f, [impedance(nu) for nu in sweep(1e6, 0.03)], width=1.3)
    for nu in NINE:
        computed(c, f, impedance(nu))
    z = impedance(top())
    say(c, f(z.real, -z.imag), "310 Hz", pos="above", gap=5)
    xt, words = (0, 1, 2, 3, 4, 5), ["1", "10", "100", "1000", r"$10^4$", r"$10^5$"]
    g = graph(c, (0.2, 4.8), (0, 34), (8.2, 4.35, 13.0, 6.4), xt[1:-1], (0, 15, 30), "", "length, ohm cm²", xl=words[1:-1])
    h = graph(c, (0.2, 4.8), (0, 50), (8.2, 1.2, 13.0, 3.25), xt[1:-1], (0, 20, 40), "frequency, Hz", "angle, degrees", xl=words[1:-1])
    logs = [0.2 + 4.6 * k / 200 for k in range(201)]
    c.curve([g(x, abs(impedance(10**x))) for x in logs], width=1.3)
    c.curve([h(x, angle(10**x)) for x in logs], width=1.3)
    for frame, fun in ((g, lambda nu: abs(impedance(nu))), (h, angle)):
        c.segment(frame(math.log10(top()), 0), frame(math.log10(top()), 34 if frame is g else 50), color="muted", width=0.6, dash="dashed")
        for nu in NINE:
            c.circle(frame(math.log10(nu), fun(nu)), 0.07, color="accent", width=0.9, fill="white", layer=MARK)
    c.arrow(h(math.log10(PEAK), 4), h(math.log10(PEAK), angle(PEAK) - 3), color=OXIDIZED, width=1.1)
    say(c, h(math.log10(PEAK), 12), "768", color=OXIDIZED, gap=3)
