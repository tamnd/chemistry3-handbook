"""P7, Chapter 2, fig:sit-how-long-a-junction-lasts. The layer gets wider, and the voltage stays."""

import math

from _p7 import STRUT, page
from _p7_numbers import diffusion, heat, mobility

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

D = 2 * diffusion("H+") * diffusion("Cl-") / (diffusion("H+") + diffusion("Cl-"))         # the acid as one thing
SHARE = mobility("H+") / (mobility("H+") + mobility("Cl-"))
TIMES = ((60, "one minute", "dotted"), (3600, "one hour", "dashed"), (86400, "one day", "solid"))
assert round(D * 1e9, 1) == 3.3 and round(SHARE, 3) == 0.823


def strength(mm, seconds):
    """mol/L at the place mm to the right of the border: 0.1 far left, 0.01 far right."""
    return 0.055 - 0.045 * math.erf(mm / 1000 / math.sqrt(4 * D * seconds))


def volt(mm, seconds):
    """mV above the far left side."""
    return (1 - 2 * SHARE) * 1000 * heat() * math.log(strength(mm, seconds) / 0.1)


assert round(volt(400, 86400), 1) == 38.2


@figure("p7-02-how-long-a-junction-lasts", size=(FULL, 3.6), kind="graph",
        alt="Two graphs over the distance from the border, from -60 to 60 millimetres. Above, the acid falls from 0.1 to 0.01 moles in a "
            "litre: as a sharp step after one minute, over some 20 millimetres after one hour, over about 100 millimetres after "
            "one day. Below, the potential rises from 0 to 38 millivolts in the same three widths.")
def lasts(c):
    page(c, FULL, 3.6)
    f = ph.Frame(c, (-60, 60), (0, 0.1), box=(1.5, 5.5, 10.6, 8.3))
    f.axes("", "", "", "", xticks=(-60, -40, -20, 0, 20, 40, 60), yticks=(0, 0.05, 0.1), over=0.15)
    g = ph.Frame(c, (-60, 60), (0, 40), box=(1.5, 1.2, 10.6, 4.1))
    g.axes("", "", "", "", xticks=(-60, -40, -20, 0, 20, 40, 60), yticks=(0, 10, 20, 30, 40), over=0.15)
    xs = [-60 + 0.1 * k for k in range(1201)]
    for seconds, _, dash in TIMES:
        f.curve((xs, [strength(x, seconds) for x in xs]), dash=dash, width=1.4)
        g.curve((xs, [volt(x, seconds) for x in xs]), dash=dash, width=1.4)
    c.text((1.4, 8.6), STRUT + "acid, mol/L", pos="above right", gap=0)
    c.text((1.4, 4.35), STRUT + "potential, mV", pos="above right", gap=0)
    c.text((6.05, 0.45), STRUT + "distance from the border, mm")
    for k, (_, words, dash) in enumerate(TIMES):
        y = 7.9 - 0.55 * k
        c.segment((10.95, y), (11.7, y), color="accent", width=1.4, dash=dash)
        c.text((11.75, y), STRUT + words, pos="right", gap=1)
    c.text((10.75, g(0, 38.2)[1]), "38 mV", pos="right", gap=1)
