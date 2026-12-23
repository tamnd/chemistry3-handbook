"""P3, Chapter 2, fig:acc-pump. The air of a pump from 1 to 3 bar: without heat, and in a bath of 20 °C."""

import numpy as np
from _p3 import STRUT, tint
from _p3_02 import COOL, HOT, litres, slow_work

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T1, G = 293.0, 1.40
V1, V3 = litres(T1, 1), litres(T1, 3)
HOT_T = T1 * 3 ** ((G - 1) / G)
HOT_V = litres(HOT_T, 3)
assert round(HOT_T) == 401 and round(HOT_V / V1, 3) == 0.456 and round(-slow_work(T1, 1, 3) / 1000, 2) == 2.68


@figure("p3-02-bicycle-pump", size=(FULL, 2.75), kind="graph", aspect="auto",
        alt="Pressure against volume for one mole of air. From 24.4 litres at 1 bar and 293 kelvin two curves go up to the left to 3 bar. Without heat the air ends at 11.1 litres and 401 kelvin. In a bath of 20 degrees Celsius it ends at "
            "8.1 litres and 293 kelvin.")
def pump(c):
    ph.plot_frame(c, 4, 28, 0, 3.5, x="V", xunit="L", y="p", yunit="bar", xticks=(5, 10, 15, 20, 25), yticks=(0, 1, 2, 3))
    bath = [(v, V1 / v) for v in np.linspace(V3, V1, 90)]
    pump_ = [(v, (V1 / v) ** G) for v in np.linspace(HOT_V, V1, 90)]
    c.polygon([*pump_, *reversed(bath)], fill=tint(HOT, 0.85), color=None)
    c.path(bath, color=COOL, width=2.2)
    c.path(pump_, color=HOT, width=2.2)
    c.segment((V3, 3), (HOT_V, 3), color="muted", width=0.8, dash="dashed")
    for q in ((V1, 1), (V3, 3), (HOT_V, 3)):
        c.point(q, color="ink", r=3.2)
    c.text((V1, 1), STRUT + "293 K, 1 bar", pos="above right", gap=2)
    c.text((V3, 3), STRUT + "293 K", pos="left", gap=5, color=COOL)
    c.text((HOT_V, 3), STRUT + "401 K", pos="right", gap=6, color=HOT)
    c.text((15.6, 2.2), STRUT + "no heat passes", color=HOT, pos="right", gap=0)
    c.text((7.0, 1.55), STRUT + "bath, 20 °C", color=COOL, pos="right", gap=0)
