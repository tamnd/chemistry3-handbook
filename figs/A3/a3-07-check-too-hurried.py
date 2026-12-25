"""A3, Chapter 7, fig:ift-check-hurried. A new push each 10 seconds for two lines with different ways back."""

from _a3_07 import (
    ONE,
    THREE,
    WRONG,
    back,
    curve,
    foothold,
    frame,
    line,
    model,
    page,
    say,
)
from chb.figlib import FULL, figure


@figure("a3-07-check-too-hurried", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="A saw of rising curves over 30 seconds, with a push at 0, 10 and 20 seconds. Line P is back at nearly the full height long before the next push. Line Q reaches only 63 percent each time.")
def check_too_hurried(c):
    page(c, FULL, 2.4)
    model(c, 13.3, 5.75)
    g = frame(c, (0, 30), (0, 1), (1.6, 1.4, 12.4, 5.2))
    for v in (0, 0.5, 1):
        line(c, g, 0, v, 30, v)
        say(c, 1.4, g(0, v)[1], rf"{100 * v:.0f}\,\%", pos="left", small=True, hue="muted")
    for k in range(3):
        for slow, hue in ((2, ONE), (10, THREE)):
            curve(c, g, lambda t, s=slow, a=10 * k: back(t - a, s), hue, 1.7, n=80, lo=10 * k, hi=10 * k + 9.999)
            c.segment(tuple(g(10 * k + 10, float(back(10, slow)))), tuple(g(10 * k + 10, 0)), color=hue, width=0.8, dash="dashed")
        c.arrow((g(10 * k, 0)[0], 5.75), (g(10 * k, 0)[0], 5.3), color=WRONG, width=1.4)
    say(c, 1.8, 5.75, "push", pos="right", small=True, hue=WRONG)
    say(c, 12.6, g(0, 0.97)[1], "P", bold=True, hue=ONE)
    say(c, 12.6, g(0, 0.63)[1], "Q", bold=True, hue=THREE)
    foothold(c, g, (0, 10, 20, 30), drop=0.32)
    say(c, 7.0, 0.5, "time in seconds", small=True, hue="muted")
