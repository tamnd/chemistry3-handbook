"""P3, Chapter 7, fig:pot-mixing-lowers-g. The Gibbs energy of mixing of two ideal gases."""

import math

from _p3_07 import GIBBS, RT, minus

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"


def mix(x):
    return RT * sum(v * math.log(v) for v in (x, 1 - x) if v > 0)


assert round(mix(0.5), 2) == -1.72 and round(mix(0.21), 2) == -1.27


@figure("p3-07-mixing-lowers-g", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A curve that hangs between two zeros at the mole fractions 0 and 1. It falls steeply at both ends and is lowest in "
            "the middle, at minus 1.72 kJ/mol. A dot at 0.21, for air, lies at minus 1.27.")
def lowers(c):
    ph.plot_frame(c, 0, 1, -2, 0, x=r"x_\mathrm{B}", y=r"\Delta_\mathrm{mix}G", yunit="kJ/mol", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1],
                  yticks=[-2, -1.5, -1, -0.5, 0])
    c.function(mix, 0, 1, color=GIBBS, width=1.7, n=800)
    c.point((0.21, mix(0.21)), r=2.6)
    c.text((0.23, mix(0.21) + 0.05), f"air, {minus(mix(0.21), 2)}", pos="right", gap=4)
    c.point((0.5, mix(0.5)), r=2.0)
    c.text((0.5, mix(0.5)), f"half and half, {minus(mix(0.5), 2)}", pos="below", gap=4)
    c.text((0.5, -0.35), "every mixture lies under its parts", color="mutedtext")
