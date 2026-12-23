"""E1, Chapter 8, fig:lau-lab-graph. The magnesium that is left in one cup of the lab, against the soda solution that went in."""

from _e1_08 import JOBS

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

MG = 0.500 / 246.5 * 1000                                   # mmol in one cup
DRY, CRYSTAL = 20 / 106.0, 20 / 286.1                       # mmol in one mL of a solution with 2.00 g in 100 mL
ENDS = (MG / DRY, MG / CRYSTAL)
assert (round(MG, 2), round(ENDS[0], 1), round(ENDS[1])) == (2.03, 10.8, 29)


@figure("e1-08-lab-cloud-graph", size=(FULL, 2.3), kind="graph",
        alt="Two straight lines that fall from 100 percent. For the dry powder the line reaches zero at 10.8 mL, so cup 5 has 53 percent of its magnesium left, cup 10 has 7 "
            "percent, and cups 15 and 20 none. For the crystals it reaches zero at 29 mL, and all four cups have some left.")
def graph(c):
    f = ph.Frame(c, (0, 31), (0, 108), box=(0, 0, 11.6, 4.4))
    f.axes(None, None, xticks=[0, 5, 10, 15, 20, 25, 30], yticks=[0, 50, 100])
    for v in (5, 10, 15, 20):
        c.segment(f(v, 0), f(v, 100), color="muted", width=0.7, dash="dotted")
    for end, colour, dash in ((ENDS[0], JOBS[2][1], "solid"), (ENDS[1], JOBS[5][1], "dashed")):
        c.path([f(0, 100), f(end, 0), f(31, 0)], color=colour, width=1.8, dash=dash)
        c.points([f(v, max(0, 100 * (1 - v / end))) for v in (5, 10, 15, 20)], color=colour, r=2.8)
    c.text(f(6.9, 41), "dry powder", pos="right", gap=2, halo=True)
    c.text(f(17.6, 52), "crystals", pos="right", gap=2, halo=True)
    c.text((5.8, -0.9), "soda solution in one cup, in mL")
    c.text((0.1, 4.7), "magnesium left in the water, in \\%", pos="right", gap=0)
    c.view(-0.9, 12.55, -1.1, 4.95)
