"""S15, Chapter 5, fig:pct-lab-soda-curve. An invented run of the lab with washing soda, and an empty frame."""

from _s15 import MARK, page
from _s15_05 import WALL, axes, molar

from chb.figlib import FULL, figure

RUN = (10.00, 8.55, 7.05, 5.80, 4.95, 4.50, 4.36, 4.35)      # invented: the mass of the crystals in g on the days 0 to 7
SODA = {"Na": 2, "C": 1, "O": 3}
WATER = 2 * WALL["H"] + WALL["O"]
WHOLE = molar(SODA) + 10 * WATER
assert (f"{10 * (molar(SODA) + WATER) / WHOLE:.2f}", f"{10 * molar(SODA) / WHOLE:.2f}") == ("4.33", "3.70")
assert abs(RUN[-1] - RUN[-2]) <= 0.02 and round((10 - RUN[-1]) / WATER / (10 / WHOLE), 1) == 9.0


@figure("s15-05-lab-soda-curve", size=(FULL, 2.6), kind="graph",
        alt="Two frames with the days 0 to 7 to the right and the mass in g from 0 to 10 up. Left, an invented run: the points fall from 10.00 g, fast at first and then slowly, to 4.35 g. "
            "Dashed lines stand at 4.33 g and 3.70 g. The right frame is empty.")
def f(c):
    page(c, FULL, 2.6)
    for x0, name in ((1.0, "an invented run"), (8.0, "your own run")):
        X, Y = (lambda v, x0=x0: x0 + 0.66 * v), lambda m: 1.2 + 0.43 * m
        axes(c, X, Y, list(range(8)), [0, 2, 4, 6, 8, 10], "day", "mass of the crystals, g")
        c.text((X(3.6), Y(10) - 0.28), name, pos="right", gap=0, halo=True)
        if x0 > 5:
            continue
        for m in (4.33, 3.70):
            c.segment((X(0), Y(m)), (X(7), Y(m)), color=MARK, width=1.0, dash="dashed")
        c.text((X(0.15), Y(4.33) + 0.05), "4.33 g", pos="above right", gap=0, color=MARK, halo=True)
        c.text((X(0.15), Y(3.70) - 0.05), "3.70 g", pos="below right", gap=0, color=MARK, halo=True)
        c.path([(X(d), Y(m)) for d, m in enumerate(RUN)], width=0.9, color="muted")
        for d, m in enumerate(RUN):
            c.circle((X(d), Y(m)), 0.08, fill="ink", width=0.4)
