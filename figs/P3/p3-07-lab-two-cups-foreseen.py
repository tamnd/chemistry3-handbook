"""P3, Chapter 7, fig:pot-lab-two-cups-foreseen. What the theory foresees for the two cups, a sketch."""

from _p3 import page
from _p3_07 import WATER, words

from chb.figlib import FULL, figure

COLOURS = "real"
BRINE = "#0F766E"


def gain(t):
    return 1.75 * t / (1 + 0.16 * t)


@figure("p3-07-lab-two-cups-foreseen", size=(FULL, 2.6), kind="graph",
        alt="Two sketches of the change of mass against the time, with no numbers. In a tight box the salt cup rises and the water cup "
            "falls by the same, and their sum stays at zero. In a leaking box both lines lie lower, and the sum falls.")
def sketch(c):
    page(c, FULL, 2.6)
    for x0, leak, name in ((0.9, 0.0, "a tight box"), (7.6, 0.42, "a box that leaks")):
        y0, k = 3.55, 0.44
        c.arrow((x0, 0.9), (x0, 6.1), width=0.9)
        c.arrow((x0, y0), (x0 + 5.3, y0), width=0.9)
        words(c, (x0 + 0.1, 6.05), "change of mass", pos="right", size="footnotesize")
        c.text((x0 + 5.25, y0), STRUT_TIME, pos="above", size="footnotesize", gap=3)
        ts = [4.6 * i / 60 for i in range(61)]
        for sign, colour, t in ((1, BRINE, "salt cup"), (-1, WATER, "water cup")):
            pts = [(x0 + s, y0 + k * (sign * gain(s) - leak * s)) for s in ts]
            c.path(pts, color=colour, width=1.8)
            c.text((x0 + 2.5, y0 + k * (sign * gain(2.5) - leak * 2.5) + 0.12 * sign), t, pos="above left" if sign > 0 else "below left", color=colour, gap=3)
        c.path([(x0 + s, y0 - 2 * k * leak * s) for s in ts], color="muted", width=1.1, dash="dashed")
        c.text((x0 + 4.6, y0 - 2 * k * leak * 4.6), "the sum", pos="below" if leak == 0 else "right", color="mutedtext", gap=3, size="footnotesize")
        words(c, (x0 + 2.6, 0.35), name)


STRUT_TIME = "time"
