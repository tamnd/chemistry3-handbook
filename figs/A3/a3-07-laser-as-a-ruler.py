"""A3, Chapter 7, fig:ift-laser-ruler. Red laser light sets the marks at which the other light is read."""

from _a3_07 import ANALYTE, MARK, RED, bright, curve, foothold, frame, page, say
from chb.figlib import FULL, figure


@figure("a3-07-laser-as-a-ruler", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Above, one slow wave of infrared light with 15 dots on it. Below, the fast wave of a red laser over the same way, one top under each dot. The way is 10 micrometres long.")
def laser_as_a_ruler(c):
    page(c, FULL, 2.8)
    g = frame(c, (0, 10), (0, 1), (0.6, 4.1, 13.0, 6.2))
    h = frame(c, (0, 10), (0, 1), (0.6, 1.6, 13.0, 3.0))
    marks = [k * MARK / 1000 for k in range(16)]
    for t in marks:
        c.segment(tuple(h(t, 1)), tuple(g(t, float(bright(1000, 1e-4 * t)))), color="light", width=0.8)
    curve(c, g, lambda t: bright(1000, 1e-4 * t), "ink", 1.3)
    curve(c, h, lambda t: bright(1e7 / MARK, 1e-4 * t), RED, 1.3, n=900)
    for t in marks:
        c.circle(tuple(g(t, float(bright(1000, 1e-4 * t)))), 0.1, fill=ANALYTE, color=ANALYTE)
    say(c, 0.6, 6.65, "infrared light, read at the marks", pos="right")
    say(c, 0.6, 0.55, "red laser light: one mark for each wave", pos="right", hue=RED)
    foothold(c, h, range(0, 11, 2), drop=0.32)
    say(c, 13.0, 0.55, "path difference in micrometres", pos="left", small=True, hue="muted")
