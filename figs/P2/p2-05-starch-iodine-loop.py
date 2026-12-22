"""P2, Chapter 5, fig:far-starch-iodine-loop. The blue against the temperature, warmed and cooled again. Simulated."""

from _p2_05 import BACKWARD
from _p2_05_home import COOLING, DOWN, GAP, SCATTER, UP, WARMING

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


@figure("p2-05-starch-iodine-loop", size=(FULL, 2.7), panels=2, aspect="auto", kind="graph",
        alt="Two graphs with simulated values. Left: the absorbance falls from 0.47 at 8 degrees Celsius to 0.20 at 40 degrees on the "
            "way up, and rises again to 0.44 at 8 degrees on the way down. The two ways lie close together. Right: down less up at "
            "five temperatures. All five lie below zero, between minus 0.01 and minus 0.05, with a mean of minus 0.026.")
def loop(a, b):
    a.caption = "the readings, simulated"
    pl.plot_frame(a, 0, 45, 0, 0.6, x="\\theta", y="A", xunit="°C", xticks=(0, 10, 20, 30, 40), yticks=(0, 0.2, 0.4, 0.6))
    back = {40: UP[40], **DOWN}
    a.curve([(t, UP[t]) for t in WARMING], color="accent", width=0.8)
    a.curve([(t, back[t]) for t in (40, *COOLING)], color=BACKWARD, width=0.8, dash="dashed")
    for t in WARMING:
        a.point((t, UP[t]), r=2.6, color="accent")
    for t in COOLING:
        a.point((t, DOWN[t]), r=2.6, color=BACKWARD)
    a.text((20, UP[20]), "warming", pos="above right", gap=5, color="accent")
    a.text((14, DOWN[14]), "cooling", pos="below left", gap=5, color=BACKWARD)
    b.caption = "down less up, simulated"
    pl.plot_frame(b, 0, 45, -0.08, 0.04, x="\\theta", y="", xunit="°C", xticks=(0, 10, 20, 30, 40), yticks=(-0.08, -0.04, 0, 0.04))
    b.segment((0, 0), (45, 0), color="ink", width=0.8)
    b.segment((0, GAP), (45, GAP), color=BACKWARD, width=0.8, dash="dashed")
    err = SCATTER * 2 ** 0.5
    pl.errorbars(b, COOLING, [DOWN[t] - UP[t] for t in COOLING], yerr=[err] * len(COOLING), color=BACKWARD, r=2.4)
