"""P3, Chapter 6, fig:gib-problem-tangent-to-table. The curve U(S) of a block of metal with three tangents, on a grid to read from."""

import math

from _p3_06 import FREE, HEAT, STOCK, dot, page, ph, say

from chb.figlib import BACK, FULL, figure

H = 3.55
C = 25.0                                                              # J/K, the entropy is counted from 200 K
point = lambda t: (C * math.log(t / 200), C * t / 1000)
foot = lambda t: point(t)[1] - t * point(t)[0] / 1000
assert [round(foot(t), 3) for t in (250, 300, 400)] == [4.855, 4.459, 3.069]


@figure("p3-06-problem-tangent-to-table", size=(FULL, H), kind="graph",
        alt="A curve of the energy against the entropy on a fine grid. It climbs from 5 kilojoules at zero to 10.6 at 19 joules per kelvin and gets steeper. Three tangents touch it at 5.6, 10.1 and 17.3 joules per "
            "kelvin. They meet the energy axis at 4.86, 4.46 and 3.07 kilojoules.")
def read_me(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 20), (2.5, 11), box=(1.1, 0.7, 11.6, 7.95))
    for k in range(21):
        c.segment(f(k, 2.5), f(k, 11), color="light", width=0.8 if k % 5 == 0 else 0.35, layer=BACK)
    for k in range(43):
        c.segment(f(0, 2.5 + 0.2 * k), f(20, 2.5 + 0.2 * k), color="light", width=0.35, layer=BACK)
    for k in range(3, 12):
        c.segment(f(0, k), f(20, k), color="light", width=0.8, layer=BACK)
    f.axes("S", "U", "J/K", "kJ", xticks=(0, 5, 10, 15, 20), yticks=range(3, 12), over=0.25, grid=False)
    f.curve(lambda s: C * 200 * math.exp(s / C) / 1000, 0, 19.4, color=STOCK, width=1.8)
    for k, t in enumerate((250, 300, 400)):
        s, u = point(t)
        f.curve(lambda x, t=t: foot(t) + t * x / 1000, 0, 20 if t < 400 else 19.6, color=HEAT, width=0.9)
        dot(c, f(s, u), HEAT, 0.09)
        dot(c, f(0, foot(t)), FREE, 0.09)
        say(c, *f(s, u), "abc"[k], HEAT, "above left", gap=3)
