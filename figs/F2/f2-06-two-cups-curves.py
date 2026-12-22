"""F2, Chapter 6, fig:bat-two-cups-curves. A guess for lab:bat-two-cups: the shape of the curves, before a person has measured them. So the time has no numbers."""

import math

from _f2_06 import COLD, HOT, frame

from chb.figlib import FULL, figure


@figure("f2-06-two-cups-curves", size=(FULL * 0.86, 2.5), kind="graph",
        alt="A guess for three curves of temperature against time. All begin at 45 °C. The stirred glass gets cold first. In the still glass the thermometer at the top falls slowly, and the one at the ground falls faster than the one at the top. The time has no numbers.")
def cups(c):
    q = frame(c, (0, 6), (0, 50), (), (0, 45), "time", "°C", size=(13.6, 6.4), at=(1.2, 1.0))
    for k, start, colour, words, p in ((0.62, 0.0, "#0F6868", "stirred", (1.0, 12)), (0.30, 0.0, COLD, "still, at the ground", (3.0, 22.3)), (0.13, 0.35, HOT, "still, at the top", (2.7, 38.5))):
        line = [(t / 20, 45 * math.exp(-k * max(0.0, t / 20 - start * (1 - math.exp(-t / 20))))) for t in range(121)]
        c.path([q(t, v) for t, v in line], color=colour, width=2.0)
        c.text(q(*p), words, gap=0, size="small", color=colour, pos="right" if p[0] > 2 else "center")
