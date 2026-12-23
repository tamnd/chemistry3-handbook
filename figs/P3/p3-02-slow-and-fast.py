"""P3, Chapter 2, fig:acc-slow-and-fast. One mole of nitrogen from 8.31 L to 24.9 L, in a bath and without heat."""

import numpy as np
from _p3 import STRUT, tint
from _p3_02 import COOL, HOT, R, litres, slow_work

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

V1, V2, GAMMA = litres(300, 3), litres(300, 1), 1.4
END = 300 * (V1 / V2) ** (GAMMA - 1)
BATH, WRAPPED = slow_work(300, 3, 1) / 1000, 2.5 * R * (300 - END) / 1000
assert (round(END), round(BATH, 2), round(WRAPPED, 2)) == (193, 2.74, 2.22)


@figure("p3-02-slow-and-fast", size=(FULL, 2.9), kind="graph", aspect="auto",
        alt="Pressure against volume. Both curves start at 8.3 litres and 3 bar. The upper one, in a bath of 300 kelvin, ends at 24.9 litres and 1 bar, and the area below it is 2.74 kilojoules. The lower one, without heat, ends at "
            "0.64 bar and 193 kelvin, and the area below it is 2.22 kilojoules.")
def slow_fast(c):
    ph.plot_frame(c, 4, 29, 0, 3.4, x="V", xunit="L", y="p", yunit="bar", xticks=(5, 10, 15, 20, 25), yticks=(0, 1, 2, 3))
    v = np.linspace(V1, V2, 90)
    bath, wrapped = [(a, 3 * V1 / a) for a in v], [(a, 3 * (V1 / a) ** GAMMA) for a in v]
    c.polygon([(V1, 0), *wrapped, (V2, 0)], fill=tint(COOL, 0.8), color=None)
    c.polygon([*wrapped, *bath[::-1]], fill=tint(HOT, 0.85), color=None)
    c.path(bath, color=HOT, width=2.0)
    c.path(wrapped, color=COOL, width=2.0)
    for q in (bath[0], bath[-1], wrapped[-1]):
        c.point(q, color="ink", r=3.2)
    c.text((13.2, 2.35), STRUT + "slowly in a bath: 2.74 kJ", pos="right", gap=0, color=HOT)
    c.text((13.6, 0.55), STRUT + "without heat: 2.22 kJ", color=COOL)
    c.text((25.3, 1.05), STRUT + "300 K", pos="right", gap=0, color=HOT)
    c.text((25.3, 0.62), STRUT + f"{END:.0f} K", pos="right", gap=0, color=COOL)
    c.text((8.0, 3.02), STRUT + "300 K", pos="left", gap=0)
