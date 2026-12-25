"""A3, Chapter 7, fig:ift-wait. Water in 9 seconds, formic acid in 11: how much of the signal is back."""

from _a3_07 import (
    ANALYTE,
    BACK_AGAIN,
    THREE,
    back,
    curve,
    foothold,
    frame,
    line,
    page,
    say,
)
from chb.figlib import FULL, figure


@figure("a3-07-wait-long-enough", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two curves that rise from 0 toward 100 percent over 60 seconds. Water is ahead of formic acid all the way. After 10 seconds they stand at 67 and 60 percent, after 55 seconds both above 99.")
def wait_long_enough(c):
    page(c, FULL, 2.8)
    g = frame(c, (0, 60), (0, 1), (1.6, 1.5, 13.0, 6.2))
    for v in (0, 0.25, 0.5, 0.75, 1):
        line(c, g, 0, v, 60, v)
        say(c, 1.4, g(0, v)[1], rf"{100 * v:.0f}\,\%", pos="left", small=True, hue="muted")
    for name, hue, y in (("water", ANALYTE, 6.65), ("formic acid", THREE, 4.0)):
        curve(c, g, lambda t, s=BACK_AGAIN[name]: back(t, s), hue, 1.8)
    c.segment((g(10, 0)[0], 1.5), (g(10, 0)[0], g(0, 0.671)[1]), color="muted", width=0.9, dash="dashed")
    for name, hue in (("water", ANALYTE), ("formic acid", THREE)):
        c.circle(tuple(g(10, float(back(10, BACK_AGAIN[name])))), 0.1, fill=hue, color=hue)
    say(c, g(9.3, 0)[0], g(0, 0.72)[1], r"water 67\,\%", pos="left", small=True, hue=ANALYTE)
    say(c, g(10.8, 0)[0], g(0, 0.55)[1], r"formic acid 60\,\%", pos="right", small=True, hue=THREE)
    c.segment((g(55, 0)[0], 1.5), (g(55, 0)[0], g(0, 0.98)[1]), color="muted", width=0.9, dash="dashed")
    say(c, g(54, 0)[0], g(0, 0.62)[1], "five times 11 seconds:", pos="left", small=True)
    say(c, g(54, 0)[0], g(0, 0.52)[1], r"both above 99\,\%", pos="left", small=True)
    foothold(c, g, (0, 10, 20, 30, 40, 50, 60), drop=0.32)
    say(c, 7.3, 0.55, "seconds after the push", small=True, hue="muted")
