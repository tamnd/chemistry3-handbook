"""P3, Chapter 6, fig:gib-check-foot-of-the-tangent. A curve U(S), one tangent and two points to read."""

import math

from _p3_06 import HEAT, dot, page, ph, say

from chb.figlib import WIDE, figure

H = 3.0
C, T0 = 0.030, 250                                                   # kJ/K, and the temperature where the entropy is zero
U = lambda s: C * T0 * math.exp(s / 1000 / C)
S = lambda t: 1000 * C * math.log(t / T0)
FOOT = C * 400 - 400 * S(400) / 1000
assert (round(S(400), 1), round(FOOT, 2), round(S(300), 2)) == (14.1, 6.36, 5.47) and abs(U(S(400)) - 12) < 1e-9


@figure("p3-06-check-foot-of-the-tangent", size=(WIDE, H), kind="graph",
        alt="A curve of the energy against the entropy on a grid. Point P lies at 5.5 joules per kelvin and 9 kilojoules, point Q at 14.1 and 12. The tangent at Q meets the energy axis at 6.4 kilojoules.")
def read_it(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 20), (5, 15), box=(1.0, 0.85, 9.5, 6.75))
    f.axes("S", "U", "J/K", "kJ", xticks=(0, 5, 10, 15, 20), yticks=(5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15), over=0.25)
    f.curve(U, 0, 19.6, color="ink")
    f.curve(lambda s: FOOT + 0.4 * s, 0, 20, color=HEAT)
    dot(c, f(S(300), 9), "ink", 0.1)
    dot(c, f(S(400), 12), HEAT, 0.11)
    say(c, *f(S(300), 9), "P", pos="above left", gap=4)
    say(c, *f(S(400), 12), "Q", HEAT, "above left", gap=4)
