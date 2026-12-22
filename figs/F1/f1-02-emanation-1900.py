"""F1, Chapter 2, fig:lgs-emanation-1900. The eight currents of 1900 on two papers, with a first guess for the half-life. The moving
figure with the same name starts with this picture."""

import math

from _f1_02 import RED, emanation, lg, log_lines

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

GUESS = 50.0                                           # s


@figure("f1-02-emanation-1900", size=(FULL, 2.7), kind="graph",
        alt="The same eight points on two graphs against the time from 0 to 400 seconds. On the left the current falls from 1 to near zero in a "
            "curve. On the right the current has an axis of powers of ten, and the points lie near a straight line. A curve for a half-life of 50 "
            "seconds passes below the last points.")
def emanation_1900(c):
    ts, cs = emanation()
    height = math.exp(sum(math.log(y) + math.log(2) * t / GUESS for t, y in zip(ts, cs, strict=True)) / len(ts))
    f = ph.Frame(c, (0, 400), (0, 1.4), box=(0, 0, 8.4, 7.2))
    f.axes("t", "", r"\mathrm{s}", "", xticks=(0, 100, 200, 300, 400), yticks=(0, 0.25, 0.5, 0.75, 1), over=0.3)
    g = ph.Frame(c, (0, 400), (-2.4, lg(1.4)), box=(11.6, 0, 20.0, 7.2))
    log_lines(c, g, -2, 0)
    g.axes("t", "", r"\mathrm{s}", "", xticks=(0, 100, 200, 300, 400), yticks=(-2, -1, 0), yticklabels=("0.01", "0.1", "1"), over=0.3)
    for fr, y in ((f, lambda v: v), (g, lg)):
        c.curve(fr.fn(lambda t, y=y: y(height * 0.5 ** (t / GUESS)), 0, 370, n=200), color=RED, width=1.3)
        c.points([fr(t, y(v)) for t, v in zip(ts, cs, strict=True)], color="ink", r=2.6)
        c.text((0.3 if fr is f else 11.9, 7.9), "current", pos="right", gap=0)
    c.text(f(90, 0.62), "a guess of 50 s", pos="right", gap=0, color=RED)
