"""F3, Chapter 1, fig:val-how-sharp. The density line from 19 to 21 degrees Celsius, read backwards: a doubt of the density becomes a strip of temperature."""

from _f3_01 import MEAN, READ, SPREAD, WATER, tint

from chb.figlib import BACK, WIDE, figure
from chb.figlib import physics as ph

DOUBT = 0.05                                           # kg/m3, what the example allows
FALL = (WATER[19] - WATER[21]) / 2                     # for one degree
STRIP = DOUBT / FALL
assert (f"{WATER[19]:.2f}", f"{WATER[21]:.2f}", f"{STRIP:.2f}") == ("998.41", "998.00", "0.24")


@figure("f3-01-how-sharp", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="The density of water falls from 998.41 kilograms per cubic metre at 19 degrees to 998.00 at 21 degrees. A narrow band of 0.05 goes "
            "from the upright axis to the line near 20 degrees, turns there, and comes down to the lower axis as a strip of 0.24 degrees.")
def how_sharp(c):
    f = ph.Frame(c, (19, 21), (997.9, 998.45))
    f.axes("", "", xticks=(19, 19.5, 20, 20.5, 21), xticklabels=("19.0", "19.5", "20.0", "20.5", "21.0"), yticks=(998.0, 998.1, 998.2, 998.3, 998.4),
           yticklabels=("998.0", "998.1", "998.2", "998.3", "998.4"), over=(0, 0))

    def line(t):
        return WATER[20] - FALL * (t - 20)

    assert all(abs(line(t) - WATER[t]) < 0.006 for t in (19, 20, 21))
    a, b = 20.0, 20.0 + STRIP
    c.polygon([f(19, line(a)), f(a, line(a)), f(b, line(b)), f(19, line(b))], color=None, fill=tint(SPREAD, 0.72), layer=BACK)
    c.polygon([f(a, 997.9), f(b, 997.9), f(b, line(b)), f(a, line(a))], color=None, fill=tint(MEAN, 0.72), layer=BACK)
    c.path(f.pts((19, 20, 21), [WATER[t] for t in (19, 20, 21)]), color=READ, width=1.4)
    c.text(f(19.05, line(b) - 0.035), f"doubt of the density: {DOUBT:.2f} kg/m³", pos="right", gap=0, color=SPREAD)
    c.text(f(b + 0.04, 997.95), f"{STRIP:.2f} of a degree", pos="right", gap=0, color=MEAN)
    c.text(f(19, 998.49), "Density (kg/m³)", pos="right", gap=0)
    c.text(f(20, 997.8), "Temperature (°C)", pos="center")
