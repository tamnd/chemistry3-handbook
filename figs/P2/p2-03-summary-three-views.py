"""P2, Chapter 3, fig:hea-summary-three-views. The answer to the question of the opening, in three views."""

import math

from _p2_03 import DH_COLD, DH_HOT, HEAT_IN, HEAT_OUT, T_COLD, T_HOT, bag, step, thermometer

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


def ion(c, p, plus, r=0.72):
    c.circle(p, r, width=0.6, fill="white" if plus else "#B9C7D6")
    c.segment((p[0] - 0.3, p[1]), (p[0] + 0.3, p[1]), width=1.0)
    if plus:
        c.segment((p[0], p[1] - 0.3), (p[0], p[1] + 0.3), width=1.0)


@figure("p2-03-summary-three-views", size=(FULL, 2.9), panels=3, kind="three-views",
        alt="Three views of the two packs. What you see: one pack at 12.3 degrees and one at 37.5 degrees, both from 20 degrees. "
            "What the particles do: ions that touch are pulled apart, which costs, and water turns to each ion, which pays. What "
            "the symbols say: two ladders to scale, up by 25.7 for the cold pack and down by 81.4 kilojoules per mole for the hot "
            "one.")
def summary_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=11.0)
    for y, value, name in ((6.4, T_COLD, "cold pack"), (0.9, T_HOT, "hot pack")):
        bag(see, 0.5, y, 4.9, 3.2)
        see.text((2.95, y + 1.6), name)
        at = thermometer(see, 6.5, y, 3.4, 0, 40, value)
        see.label((6.75, at(value)), rf"{value:.1f}\,\mathrm{{^\circ C}}", pos="right", gap=1, size="footnotesize")

    ion(do, (1.4, 9.0), True)
    ion(do, (2.9, 9.0), False)
    do.arrow((4.2, 9.0), (5.8, 9.0), color=HEAT_IN, width=1.8)
    do.text((5.0, 9.6), "costs", color=HEAT_IN)
    ion(do, (6.9, 9.0), True)
    ion(do, (9.0, 9.0), False)
    do.segment((0, 6.6), (10, 6.6), color="light", width=0.6)
    ion(do, (1.6, 3.6), True)
    do.arrow((3.0, 3.6), (4.6, 3.6), color=HEAT_OUT, width=1.8)
    do.text((3.8, 4.2), "pays", color=HEAT_OUT)
    ion(do, (7.2, 3.6), True)
    for a in range(18, 378, 72):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        ch.molecule(do, (7.2 + 1.55 * u[0], 3.6 + 1.55 * u[1]), "H2O", r=0.42, turn=a + 90, show="mark")

    unit = 13.0          # kJ/mol for one unit of the drawing
    s, top = symbols, 7.4
    step(s, 0.6, 3.2, top)
    step(s, 2.2, 4.8, top + DH_COLD / unit)
    s.arrow((2.7, top), (2.7, top + DH_COLD / unit), color=HEAT_IN, width=1.8)
    s.label((2.5, top + DH_COLD / unit / 2), f"+{DH_COLD:.1f}", pos="left", color=HEAT_IN, gap=1)
    step(s, 5.4, 8.2, top)
    step(s, 7.0, 9.8, top + DH_HOT / unit)
    s.arrow((7.6, top), (7.6, top + DH_HOT / unit), color=HEAT_OUT, width=1.8)
    s.label((7.4, top + DH_HOT / unit / 2), f"{DH_HOT:.1f}", pos="left", color=HEAT_OUT, gap=1)
    s.text((2.0, top - 0.7), "salt, water", size="footnotesize")
    s.text((3.5, top + DH_COLD / unit + 0.7), "solution", size="footnotesize")
    s.text((7.4, top + 0.7), "salt, water", size="footnotesize")
    s.text((8.0, top + DH_HOT / unit - 0.7), "solution", size="footnotesize")
    s.label((2.6, 2.6), r"\Delta H\ \mathrm{in\ kJ/mol}", pos="center", size="footnotesize")
