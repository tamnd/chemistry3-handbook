"""F3, Chapter 1, fig:val-room-temperature. The densities that "at room temperature" allows, from 18 to 25 degrees Celsius."""

from _f3_01 import MEAN, READ, WATER, tint

from chb.figlib import BACK, WIDE, figure
from chb.figlib import physics as ph

LOW, HIGH = WATER[25], WATER[18]
assert f"{HIGH - LOW:.2f}" == "1.55" and f"{100 * (HIGH - LOW) / WATER[20]:.2f}" == "0.16"


@figure("f3-01-room-temperature", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="The density of water from 14 to 30 degrees Celsius. The part of the curve from 18 to 25 degrees is thick, and a band leads "
            "from it to the axis of the density, from 997.05 to 998.60 kilograms per cubic metre.")
def room_temperature(c):
    f = ph.Frame(c, (14, 30), (995.5, 999.5))
    f.axes("", "", xticks=(14, 18, 22, 26, 30), yticks=(996, 997, 998, 999), over=(0, 0))
    c.polygon([f(14, LOW), f(25, LOW), f(18, HIGH), f(14, HIGH)], color=None, fill=tint(MEAN, 0.8), layer=BACK)
    c.path(f.pts(range(14, 31), [WATER[t] for t in range(14, 31)]), color=READ, width=1.2)
    c.path(f.pts(range(18, 26), [WATER[t] for t in range(18, 26)]), color=MEAN, width=2.4)
    for t in (18, 25):
        c.segment(f(t, 995.5), f(t, WATER[t]), color=MEAN, width=0.8, dash="dashed")
    c.text(f(14.3, HIGH + 0.17), f"{HIGH:.2f}", pos="right", gap=0, color=MEAN)
    c.text(f(14.3, LOW + 0.17), f"{LOW:.2f}", pos="right", gap=0, color=MEAN)
    c.text(f(21.5, 995.8), "room temperature", pos="center", color=MEAN)
    c.text(f(14, 999.75), "Density (kg/m³)", pos="right", gap=0)
    c.text(f(22, 994.75), "Temperature (°C)", pos="center")
