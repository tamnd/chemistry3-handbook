"""F3, Chapter 1, fig:val-density-of-which-water. The density of pure water from 1 to 40 degrees Celsius."""

from _f3_01 import MEAN, READ, WATER

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

assert max(WATER, key=WATER.get) == 4


@figure("f3-01-density-of-which-water", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="A curve of the density of water against the temperature. It is flat with its top near 4 degrees Celsius and then falls "
            "faster and faster. Three points are marked: 0.99970 grams per millilitre at 10 degrees, 0.99821 at 20 and 0.99565 at 30.")
def density_of_which_water(c):
    f = ph.Frame(c, (0, 40), (0.992, 1.0))
    f.axes("", "", xticks=(0, 10, 20, 30, 40), yticks=(0.992, 0.994, 0.996, 0.998, 1.0), over=(0, 0),
           yticklabels=("0.992", "0.994", "0.996", "0.998", "1.000"))
    c.text(f(0, 1.00065), "Density (g/mL)", pos="right", gap=0)
    c.text(f(20, 0.99055), "Temperature (°C)", pos="center")
    c.path(f.pts(list(WATER), [d / 1000 for d in WATER.values()]), color=READ, width=1.4)
    for t in (10, 20, 30):
        d = WATER[t] / 1000
        c.point(f(t, d), color=MEAN, r=2.9)
        c.text(f(t - 0.8, d - 0.00055), f"{d:.5f}", pos="left", gap=0, color=MEAN)
