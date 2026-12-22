"""F2, Chapter 3, fig:eha-find-five. Five things that break the wall of air: for the first question of the section."""

import math

from _f2_03 import AIR, LIQUID, STEEL, beaker, bottle, hood, person, vapour

from chb.figlib import FULL, figure, tint


@figure("f2-03-find-five-in-the-hood", size=(FULL, 3.0), kind="drawing",
        alt="A hood from the side. The glass of the sash is pushed right up. A person has the head inside the hood. A beaker with a liquid stands at the front edge. Boxes and "
            "bottles stand at the back in front of the lower slot. On a small table behind the person a table fan blows towards the opening.")
def five(c):
    c.view(0, 13.4, 0, 7.58)
    s = 1.35
    at = (7.6, 0.6)
    hood(c, at, s, sash=2.75, duct=0.4)
    c.polygon([(at[0] + 2.2, at[1]), (at[0] + 3.4, at[1]), (at[0] + 3.4, at[1] + 1.2), (at[0] + 2.2, at[1] + 1.2)], fill=tint(STEEL, 0.6), width=1.0)
    c.segment((at[0] + 2.2, at[1] + 0.95), (at[0] + 3.4, at[1] + 0.95), width=0.7)
    for x, y, h, colour in ((2.5, 1.2, 0.95, "#3E7D4F"), (3.05, 1.2, 0.8, STEEL), (1.9, 0, 0.9, "#3E7D4F"), (1.42, 0, 1.05, STEEL)):
        bottle(c, (at[0] + x, at[1] + y), 0.42, h, colour)
    person(c, (at[0] - 0.3, at[1] + 1.7), s, lean=1.0)
    beaker(c, at[0] + 0.48, at[1], 0.62, 0.72)
    vapour(c, (at[0] + 0.48, at[1] + 0.8), [(0, 0.05), (-0.18, 0.2), (0.2, 0.25), (-0.4, 0.3), (0.05, 0.45), (0.3, 0.6), (-0.1, 0.72)], r=0.055)
    # the table fan
    fx, fy = 2.2, 2.75
    c.polygon([(1.1, 0.95), (3.3, 0.95), (3.3, 1.15), (1.1, 1.15)], fill=tint(STEEL, 0.45), width=0.8)
    for x in (1.4, 3.0):
        c.segment((x, 0.0), (x, 0.95), width=1.2)
    c.polygon([(fx - 0.45, 1.15), (fx + 0.45, 1.15), (fx + 0.3, 1.32), (fx - 0.3, 1.32)], fill=tint(STEEL, 0.2), width=0.8)
    c.segment((fx, 1.32), (fx, fy - 0.2), width=2.2)
    c.rounded_rect(fx - 0.55, fy - 0.25, fx + 0.1, fy + 0.25, 0.12, fill=tint(STEEL, 0.3), width=0.9)
    c.polygon([(fx + 0.28 + 0.2 * math.cos(2 * math.pi * k / 30), fy + 1.0 * math.sin(2 * math.pi * k / 30)) for k in range(30)], fill=tint(STEEL, 0.75), width=1.1)
    for side in (1, -1):
        c.polygon([(fx + 0.28 + 0.09 * math.cos(2 * math.pi * k / 20), fy + side * 0.48 + 0.4 * math.sin(2 * math.pi * k / 20)) for k in range(20)], fill=tint(AIR, 0.4), color=AIR, width=0.6)
    for y in (0.65, 0.1, -0.45):
        c.segment((fx + 0.75, fy + y), (fx + 2.6, fy + y), color=LIQUID, width=1.2, arrow="->")
