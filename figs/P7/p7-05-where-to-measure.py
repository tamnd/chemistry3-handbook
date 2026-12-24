"""P7, Chapter 5, fig:nst-where-to-measure. Two errors of a standard potential from one cell."""

import math

from _p7 import page
from _p7_05 import G, constants, graph, powers, say

from chb.figlib import FULL, figure

A, B = constants()
TRACE, SPREAD = 2e-6, 0.1


def dirt(m):
    return 2 * G * TRACE / m


def size(m):
    s = math.sqrt(m)
    return G * A * s * (1 / (1 + B * 0.4 * s) - 1 / (1 + B * 0.6 * s))


assert round(dirt(5e-4), 2) == 0.21
BEST = next(m / 1e6 for m in range(1000, 5000) if size(m / 1e6) > dirt(m / 1e6))
assert 0.0022 < BEST < 0.0026


@figure("p7-05-where-to-measure", size=(FULL, 2.7), kind="graph",
        alt="Two errors in millivolts against the molality from 0.0002 to 0.1, in powers of ten. The error of a trace of acid falls from 0.5 to nearly zero. The error of an unknown size "
            "rises from nearly zero to 0.6. They cross near 0.002, at 0.04 millivolts.")
def errors(c):
    page(c, FULL, 2.7)
    ks = (-3, -2, -1)
    f = graph(c, (math.log10(0.0002), -1), (0, 0.6), (1.5, 1.3, 11.8, 6.0), ks, (0, 0.2, 0.4, 0.6), "molality, mol/kg", "error, mV", xl=powers(ks))
    f.curve(lambda x: dirt(10**x), color="ink", dash="dashed", width=1.7)
    top = next(k / 1000 for k in range(-3000, 0) if size(10 ** (k / 1000)) > 0.6) if size(0.1) > 0.6 else -1
    f.curve(lambda x: size(10**x), math.log10(0.0002), top, color="accent", width=1.7)
    c.segment(f(math.log10(BEST), 0), f(math.log10(BEST), 0.33), width=0.8, dash="dotted")
    say(c, f(math.log10(BEST), 0.33), "the best place", pos="above", gap=1)
    say(c, f(-3.45, 0.33), "a trace of acid", gap=2)
    say(c, f(-1.6, 0.36), "a size not known", pos="left", gap=2, color="accent")
