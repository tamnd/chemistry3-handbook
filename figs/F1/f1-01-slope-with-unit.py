"""F1, Chapter 1, fig:uni-slope-with-unit. Rise and run of D between 20 and 40 °C, each with its unit."""

from _f1_01 import DIFFUSION, NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

RISE = DIFFUSION[40] - DIFFUSION[20]
assert round(RISE, 3) == 1.218 and round(RISE / 20, 4) == 0.0609


@figure("f1-01-slope-with-unit", size=(FULL, 2.9), kind="graph",
        alt="A part of the graph of D, from 10 to 50 degrees Celsius. A straight line joins the points at 20 and 40 degrees. Below it runs a "
            "triangle: the run is 20 kelvins, and the rise is 1.218 times ten to the minus 9 square metres per second. Beside it stands the "
            "slope, 6.09 times ten to the minus 11 square metres per second and kelvin.")
def slope_with_unit(c):
    c.fixed = 1.0
    f = ph.Frame(c, (10, 50), (1, 4), box=(0, 0, 7.4, 5.2))
    f.axes("", "", xticks=range(10, 51, 10), yticks=range(1, 5))
    c.text((7.75, 0), r"$t/\text{°C}$", pos="right", gap=0)
    c.text((0.15, 5.65), r"$D/(10^{-9}\,\mathrm{m^2/s})$", pos="right", gap=0)
    a, b, d = f(20, DIFFUSION[20]), f(40, DIFFUSION[20]), f(40, DIFFUSION[40])
    c.path([a, b, d], color=UNIT, width=1.6)
    f.curve(lambda t: DIFFUSION[20] + RISE / 20 * (t - 20), 13, 47, color=WHOLE)
    for t, y in DIFFUSION.items():
        if 10 <= t <= 50:
            c.circle(f(t, y), 0.11, fill=NUMBER, color="none")
    c.text(((a[0] + b[0]) / 2, a[1]), "20 K", pos="below", gap=4, color=UNIT)
    c.text((b[0], (b[1] + d[1]) / 2), r"$1.218\times10^{-9}\,\mathrm{m^2/s}$", pos="right", gap=5, color=UNIT)
    c.text((8.6, 4.4), "slope", pos="right", gap=0, color=WHOLE)
    c.text((8.6, 3.8), r"$6.09\times10^{-11}\,\mathrm{m^2/(s\,K)}$", pos="right", gap=0, color=WHOLE)
