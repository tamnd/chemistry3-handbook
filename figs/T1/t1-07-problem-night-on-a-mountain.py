"""T1, Chapter 7, problem. Three full cartridges and the air at two heights."""

from _t1 import page, words
from _t1_07 import BUT, GREY, ISO, P_BUTANE, P_ISO, P_PROPANE, PASS, PROP, SEA, plot, pure

from chb.figlib import FULL, figure

H = 3.3
MIX = {"A": ((0, 0, 1), BUT), "B": ((0.25, 0, 0.75), PROP), "C": ((0.25, 0.75, 0), ISO)}


def push(x, t):
    return sum(a * pure(tab, t) for a, tab in zip(x, (P_PROPANE, P_ISO, P_BUTANE)))


@figure("t1-07-problem-night-on-a-mountain", size=(FULL, H), kind="graph",
        alt="Pressure in bar against the temperature from minus 35 to 10 degrees Celsius, for three cartridges. The line A is the lowest and reaches 1.01 bar just below 0 degrees and 0.70 bar near minus 10. The line B reaches 1.01 bar between minus 20 and minus 15 and 0.70 bar between minus 30 and minus 25. The line C, the highest, reaches 1.01 bar between minus 25 and minus 20 and 0.70 bar between minus 35 and minus 30. Two dashed lines stand at 1.01 bar, the air at the sea, and at 0.70 bar, the air at 3000 metres.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.35, 11.0, 7.1), (-35, 10), (0, 3), (-30, -20, -10, 0, 10), (0, 0.5, 1, 1.5, 2, 2.5, 3), "Temperature, °C", "Pressure, bar", tick=lambda v: f"{v}".replace("-", "−"), ytick=lambda v: f"{v:g}")
    for k in range(-35, 11, 5):
        c.segment(at(k, 0), at(k, 3), color="light", width=0.6)
    for name, (x, colour) in MIX.items():
        pts = [(k / 2, push(x, k / 2)) for k in range(-70, 21)]
        pts = [at(t, p) for t, p in pts if p <= 3]
        c.path(pts, color=colour, width=2.0)
        words(c, pts[-1][0] + (0.25 if name == "A" else 0.05), pts[-1][1] + (0 if name == "A" else 0.28), name, colour=colour)
    for p, name in ((SEA, "sea, 1.01"), (PASS, "3000 m, 0.70")):
        c.segment(at(-35, p), at(10, p), color=GREY, width=1.1, dash="dashed")
        words(c, at(10, 0)[0] + 0.15, at(0, p)[1], name, pos="right", colour=GREY)
