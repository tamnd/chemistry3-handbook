"""P2, Chapter 3, fig:hea-problem-hand-warmer. The power of an iron hand warmer over eight hours, made up for the problem."""

from _p2_03 import HEAT_OUT, hf

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph

POWER = [(0, 0), (0.5, 2.0), (5, 2.0), (8, 0.5)]         # h and W, invented for the problem
AREA = sum((b[0] - a[0]) * (a[1] + b[1]) / 2 for a, b in zip(POWER, POWER[1:], strict=False))     # W h
HEAT = 3.6 * AREA                                      # kJ
IRON = HEAT / (-hf("Fe2O3(cr)") / 2)                   # mol
assert (round(AREA, 2), round(HEAT, 1), round(IRON * 55.845, 1)) == (13.25, 47.7, 6.5)


@figure("p2-03-problem-hand-warmer", size=(WIDE, 2.3), aspect="auto", kind="graph",
        alt="The power of a hand warmer against the time. It rises from 0 to 2.0 watts in the first half hour, stays there until "
            "5 hours, and falls on a line to 0.5 watts at 8 hours. The area below the line is shaded.")
def hand_warmer(c):
    ph.plot_frame(c, 0, 8, 0, 2.5, x="t", y=r"\mathrm{power}", xunit="h", yunit="W", xticks=range(0, 9), yticks=(0, 0.5, 1, 1.5, 2, 2.5))
    c.polygon([*POWER, (8, 0)], fill=tint(HEAT_OUT, 0.8), color=None)
    c.path(POWER, color=HEAT_OUT, width=1.5)
