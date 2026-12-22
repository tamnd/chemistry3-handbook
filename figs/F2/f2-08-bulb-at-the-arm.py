"""F2, Chapter 8, fig:dis-bulb-at-the-arm. Three places for the bulb of the thermometer in the still head."""

import math

from _f2_08 import PUSH, STEEL, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

VAPOUR = tint(PUSH, 0.78)
PLACES = (("too high", 7.6, "in the air", "reads too low"), ("right", 4.4, "in the vapour that leaves", "reads the distillate"), ("too low", 0.3, "in the spray of the flask", "reads the flask"))


@figure("f2-08-bulb-at-the-arm", size=(FULL, 2.7), panels=3, kind="apparatus",
        alt="Three still heads with vapour up to the side arm. In the first the bulb of the thermometer is far above the arm, in air, and it reads too low. "
            "In the second it is level with the arm, in the vapour that leaves. In the third it hangs far below the arm, in the spray of the boiling liquid.")
def bulb(*cs):
    a = math.radians(18)
    d, n = (math.cos(a), -math.sin(a)), (math.sin(a), math.cos(a))
    for c, (name, z, where, reads) in zip(cs, PLACES, strict=True):
        c.view(-4.6, 7.6, -3.4, 13.6)
        c.caption = name
        turn = (0.0, 4.4)
        c.path([(-0.75, -0.6), (0.75, -0.6), (0.75, 5.0), (-0.75, 5.0)], closed=True, color=None, fill=VAPOUR)
        up, low = [(turn[0] + 0.5 * s * n[0], turn[1] + 0.5 * s * n[1]) for s in (1, -1)]
        far = 5.6
        c.path([up, (up[0] + far * d[0], up[1] + far * d[1]), (low[0] + far * d[0], low[1] + far * d[1]), low], closed=True, color=None, fill=VAPOUR)
        cut_up, cut_low = [turn[1] + (0.5 * s) / math.cos(a) - 0.75 * math.tan(a) for s in (1, -1)]
        c.path([(-0.75, -0.6), (-0.75, 8.8)], width=1.0)
        c.path([(0.75, -0.6), (0.75, cut_low), (low[0] + far * d[0], low[1] + far * d[1])], width=1.0)
        c.path([(0.75, 8.8), (0.75, cut_up), (up[0] + far * d[0], up[1] + far * d[1])], width=1.0)
        c.path([(-0.75, 8.4), (0.75, 8.4), (0.95, 9.5), (-0.95, 9.5)], closed=True, fill=STEEL, width=0.6)
        if name == "too low":
            for p in ((-0.45, -0.2), (0.4, 0.9), (-0.4, 1.5), (0.5, -0.4), (0.45, 1.9)):
                c.circle(p, 0.13, fill=PUSH, color=None)
        ch.glass.thermometer(c, (0, z), length=12.6 - z, reading=(0.35 if name == "too high" else 0.55 if name == "right" else 0.68))
        c.arrow((2.0, 4.4 - 2.0 * math.tan(a)), (4.6, 4.4 - 4.6 * math.tan(a)), color=PUSH)
        c.text((1.5, -1.5), where, size="small", gap=0)
        c.text((1.5, -2.8), reads, size="small", gap=0, color=PUSH if name != "right" else "#0F6868")
