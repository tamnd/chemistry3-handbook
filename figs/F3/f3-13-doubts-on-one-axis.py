"""F3, Chapter 13, fig:con-doubts-on-one-axis. Relative uncertainties of constants and of the things in a laboratory."""

import math

from _f3_13 import CONST, FIXED, G_U, READ, tint
from _f3_13c import COPPER

from chb.figlib import BACK, FULL, figure


def rel(name):
    return float(CONST[name]["uncertainty"]) / float(CONST[name]["value"])


LITHIUM = (6.997 - 6.938) / 2 / math.sqrt(3) / 6.94                         # the interval of the standard atomic weight as a flat range
TABLE = [("mass of the electron", rel("m_e")), ("molar mass of carbon-12", rel("M_u")), ("constant of gravitation", rel("G")),
         ("molar mass of copper", COPPER["molar mass of copper"] * 1e-6), ("molar mass of lithium", LITHIUM)]
LAB = [("good balance, 0.1 mg in 1 g", 1e-4), ("good pipette", 1e-3), ("kitchen scale, 1 g in 100 g", 1e-2)]
assert [f"{v:.1e}" for _, v in TABLE] == ["3.1e-10", "3.1e-10", "2.2e-05", "2.7e-05", "2.5e-03"] and G_U > 0


@figure("f3-13-doubts-on-one-axis", size=(FULL, 2.75), kind="graph",
        alt="A scale of relative uncertainty from one in ten thousand million to one in ten. The mass of the electron and the molar mass of carbon-12 have 3 in ten "
            "thousand million. The constant of gravitation and the molar mass of copper have 2 to 3 in a hundred thousand. The molar mass of lithium has 0.25 percent. "
            "A good balance has 0.01 percent, a good pipette 0.1 percent and a kitchen scale 1 percent.")
def doubts_on_one_axis(c):
    x0, u, top = 5.2, 0.83, 6.25                                            # x0 is 1e-10
    for t in range(0, 10, 2):
        c.path([(x0 + u * t, 0.35), (x0 + u * t, top)], color="light", width=0.4, layer=BACK)
        c.label((x0 + u * t, 0.35), f"10^{{{t - 10}}}", pos="below", size="footnotesize", tick=True)
    c.segment((x0 - 0.2, 0.35), (x0 + 9.2 * u, 0.35), width=0.7)
    for i, (name, value) in enumerate(TABLE + LAB):
        y, colour = 5.95 - 0.68 * i - (0.25 if i >= len(TABLE) else 0), READ if i < len(TABLE) else FIXED
        x = x0 + u * (math.log10(value) + 10)
        c.text((0, y), name, pos="right", gap=0)
        c.path([(x0, y), (x, y)], color=tint(colour, 0.4), width=0.8)
        c.circle((x, y), 0.14, fill=colour, color=colour, width=0.8)
    c.text((x0 + 4.5 * u, -0.45), "relative uncertainty", pos="center")
