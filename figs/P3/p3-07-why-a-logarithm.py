"""P3, Chapter 7, fig:pot-why-a-logarithm. Equal areas under the volume of a gas for each doubling of the pressure."""

import math

import numpy as np
from _p3_07 import GIBBS, RT, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
RTL = RT * 1000 / 100                                         # RT in L bar/mol: 1 L bar is 100 J


def vol(p):
    return RTL / p


AREA = RT * math.log(2)                                       # kJ/mol
for _a, _b in ((1, 2), (2, 4)):                               # the area once more, as a sum of strips
    _p = np.linspace(_a, _b, 20001)
    _m = (_p[1:] + _p[:-1]) / 2
    assert abs(float((vol(_m) * np.diff(_p)).sum()) / 10 - AREA) < 1e-6
assert round(AREA, 2) == 1.72 and round(vol(1), 1) == 24.8


@figure("p3-07-why-a-logarithm", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The volume of one mole of an ideal gas against the pressure, a falling curve from 25 litres at 1 bar to 5 at 5 "
            "bar. The area from 1 to 2 bar and the area from 2 to 4 bar are shaded; each is 1.72 kJ/mol.")
def why(c):
    ph.plot_frame(c, 0, 5, 0, 30, x="p", xunit="bar", y=r"V_\mathrm{m}", yunit="L/mol", xticks=[0, 1, 2, 3, 4, 5],
                  yticks=[0, 10, 20, 30])
    for a, b, k in ((1, 2, 0.6), (2, 4, 0.8)):
        xs = [a + (b - a) * i / 60 for i in range(61)]
        c.path([(a, 0), *((x, vol(x)) for x in xs), (b, 0)], closed=True, color=None, fill=tint(GIBBS, k), layer=BACK)
        c.segment((a, 0), (a, vol(a)), color=GIBBS, width=0.8)
        c.segment((b, 0), (b, vol(b)), color=GIBBS, width=0.8)
    c.function(vol, 0.85, 5, color="ink", width=1.6)
    c.text((1.47, 7), "1.72 kJ/mol")
    c.text((2.9, 3.6), "1.72 kJ/mol")
    c.text((2.5, 17), "each doubling costs the same", pos="right", color="mutedtext")
