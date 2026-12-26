"""A3, Chapter 7, fig:ift-sum-and-spectrum. One light with three lines: its sum above, its spectrum below."""

from _a3_07 import (
    ANALYTE,
    curve,
    foothold,
    frame,
    line,
    model,
    page,
    say,
    seen,
    total,
    under,
)
from chb.figlib import FULL, figure


@figure("a3-07-sum-and-spectrum", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Above, a restless curve that is high at the start and swells again several times. Below, the spectrum made from it: three narrow hills at 900, 1000 and 1125 per centimetre with the heights 1, 0.6 and 0.8.")
def sum_and_spectrum(c):
    page(c, FULL, 3.3)
    lines = [(900, 1.0), (1000, 0.6), (1125, 0.8)]
    model(c, 13.3, 8.1)
    say(c, 1.0, 8.1, "written by the detector", pos="right", hue="muted")
    g = frame(c, (0, 500), (-2.4, 2.4), (1.0, 5.3, 13.0, 7.7))
    line(c, g, 0, 0, 500, 0)
    curve(c, g, lambda t: total(lines, 1e-4 * t), "ink", 0.9, n=2400)
    foothold(c, g, (0, 100, 200, 300, 400, 500), drop=0.32)
    say(c, 7.0, 4.5, "path difference in micrometres", small=True, hue="muted")
    h = frame(c, (850, 1200), (0, 1.1), (1.0, 1.2, 13.0, 3.6))
    under(c, h, lambda v: seen(lines, 0.05, v), ANALYTE, 0.8, n=700, width=1.5)
    foothold(c, h, (900, 1000, 1100, 1200), drop=0.32)
    say(c, 7.0, 0.35, "waves in one centimetre", small=True, hue="muted")
    say(c, 13.0, 3.7, "computed from it", pos="left", hue="muted")
