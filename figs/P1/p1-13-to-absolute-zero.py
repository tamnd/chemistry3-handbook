"""P1, Chapter 13, fig:gas-to-absolute-zero. Three amounts of air that are cooled on paper until nothing is left."""

from _p1_13 import AIR, MARK
from _p1_13_law import STRETCH

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

START = (50, 100, 150)                                  # mL at 0 degrees Celsius
ZERO = -100 / STRETCH["air"]
assert round(ZERO, 1) == -272.4


@figure("p1-13-to-absolute-zero", size=(FULL, 2.7), kind="graph",
        alt="A graph of the volume against the temperature for three amounts of air. Each has two points, at 0 and at "
            "100 degrees Celsius. The three straight lines through the points are drawn on, dashed, to lower "
            "temperatures. They all reach the volume zero at one place, 272 degrees below zero.")
def to_absolute_zero(c):
    f = ph.Frame(c, (-300, 125), (0, 220), box=(0, 0, 26, 12))
    f.axes("", "V", "", "mL", xticks=[-300, -200, -100, 0, 100], yticks=[0, 50, 100, 150, 200], over=(0.4, 0.8))
    for v in START:
        line = lambda t, v=v: v * (1 + STRETCH["air"] * t / 100)
        f.curve(line, ZERO, 0, color=MARK, width=0.9, dash="dashed")
        f.curve(line, 0, 112, color=MARK, width=1.3)
        c.points(list(f.pts([0, 100], [line(0), line(100)])), color=AIR, r=2.4)
    x, y = f(ZERO, 0)
    c.arrow((x + 0.9, y + 4.6), (x + 0.07, y + 0.35), color="ink", width=1.0)
    c.text((x + 0.9, y + 5.2), r"$-272.4\,^\circ\mathrm{C}$", pos="center")
    a, b = f(0, 0), f(0, 210)
    c.segment(a, b, color="muted", width=0.5, dash="dotted")
    c.text((f(-8, 190)[0], f(0, 190)[1]), "melting ice", pos="left")
    c.text((f(100, 212)[0], f(0, 226)[1]), "boiling water", pos="center")
    c.label((13, -2.4), r"t\ (^\circ\mathrm{C})", pos="center")
