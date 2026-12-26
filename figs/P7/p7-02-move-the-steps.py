"""P7, Chapter 2, fig:sit-move-the-steps. What a meter cannot see, and what it can."""

from _p7 import STRUT, page
from _p7_02 import STAIRS, phases, stairs

from chb.figlib import FULL, figure

COLOURS = "real"
OTHER = (0.0, 0.20, 0.62, 1.10)
CHANGE = 0.030
assert OTHER[0] == STAIRS[0] and OTHER[-1] == STAIRS[-1]


@figure("p7-02-move-the-steps", size=(FULL, 2.7), kind="graph",
        alt="Two panels with the potential through a cell. Left: a solid and a dashed staircase have different steps inside and the "
            "same two ends. Right: the last step of the dashed staircase is lower, so its end lies lower by 30 millivolts, and the "
            "meter sees it.")
def steps(c):
    page(c, FULL, 2.7)
    base, k = 1.5, 3.3
    names = ("wire", "zinc", "water", "copper")
    for x0, levels in ((0.55, OTHER), (7.1, (*STAIRS[:3], STAIRS[3] - 5 * CHANGE))):
        x = [x0 + t for t in (0, 1.2, 2.6, 4.2, 5.5)]
        phases(c, x, 1.05, 5.7, names=names)
        stairs(c, x, base, k)
        stairs(c, x, base - 0.03, k, levels, colour="ink", width=1.3, dash="dashed")
        c.arrow((x0, 1.05), (x0, 6.0), width=0.5)
        c.label((x0 - 0.02, 5.85), r"\varphi", pos="left")
    c.text((3.3, 6.3), STRUT + "same ends: no meter sees it")
    c.text((9.85, 6.3), STRUT + "one step changed: the meter sees it")
    xr = 12.72
    hi, lo = base + k * STAIRS[3], base - 0.03 + k * (STAIRS[3] - 5 * CHANGE)
    c.segment((12.6, hi), (12.85, hi), color="muted", width=0.5)
    c.segment((12.6, lo), (12.85, lo), color="muted", width=0.5)
    c.text((xr - 0.1, (hi + lo) / 2 - 0.02), "30 mV", pos="right", gap=1, size="footnotesize")
