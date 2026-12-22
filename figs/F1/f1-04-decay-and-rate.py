"""F1, Chapter 4, fig:slo-decay-and-rate. One nanogram of technetium-99m for a day: how many are left, and how many go."""

import math

from _f1_04 import AIR, HALF, K_TC, N_TC, PER_S, SLOPE

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-04-decay-and-rate", size=(WIDE, 3.4), kind="graph",
        alt="Two graphs over one day, one above the other. Above, the number of nuclei falls from 6.09 to 0.38 million million, "
            "and it halves each 6 hours. Below, the number of nuclei that drop in a second falls from 195 to 12 million, and it "
            "halves at the same times.")
def decay_and_rate(c):
    ts = [0.2 * i for i in range(121)]
    for y0, scale, top, ticks, colour, name, unit, at in (
            (5.4, N_TC / 1e12, 7, (0, 2, 4, 6), AIR, "nuclei that are left", r"10^{12}", (2.8, 1.75)),
            (0.0, PER_S / 1e6, 230, (0, 50, 100, 150, 200), SLOPE, "nuclei that drop in a second", r"10^{6}", (2.97, 2.12))):
        f = ph.Frame(c, (0, 24), (0, top), box=(0, y0, 11.5, y0 + 3.9))
        f.axes("t" if y0 == 0 else "", "", "h" if y0 == 0 else "", "", xticks=(0, 6, 12, 18, 24), yticks=ticks, over=0.4)
        c.curve([f(t, scale * math.exp(-K_TC * t)) for t in ts], color=colour, width=1.5)
        for j in range(5):
            t = j * HALF if j < 4 else 24
            c.point(f(t, scale * math.exp(-K_TC * t)), color=colour, r=2.2)
        c.text((11.5, y0 + at[0]), name, pos="left", color=colour, gap=0)
        c.label((11.5, y0 + at[1]), rf"\text{{in }}{unit}", pos="left", color=colour, gap=0)
