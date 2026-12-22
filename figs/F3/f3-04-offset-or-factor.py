"""F3, Chapter 4, fig:tru-offset-or-factor. A wrong zero and a wrong factor, and one test that cannot tell them apart."""

from _f3_04 import LATER, MEAN, READ

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

OFFSET, FACTOR = 2.0, 1.02
assert abs((FACTOR - 1) * 100 - OFFSET) < 1e-9


@figure("f3-04-offset-or-factor", size=(WIDE, 2.3), aspect="auto", kind="graph",
        alt="A graph of the display minus the true mass against the true mass from 0 to 200 grams. One line is level at 2 "
            "grams. The other rises from zero at 0 grams to 4 grams at 200 grams. The two cross at 100 grams, where a "
            "ring stands round the crossing.")
def offset_or_factor(c):
    f = ph.Frame(c, (0, 210), (0, 4.6))
    f.axes("", "", xticks=[0, 50, 100, 150, 200], yticks=[0, 1, 2, 3, 4], over=(4, 0.15))
    c.text(f(0, 5.2), "display minus true mass, g", pos="right", gap=0)
    c.text(f(105, -0.95), "true mass, g", pos="center")
    c.path([f(0, OFFSET), f(205, OFFSET)], color=READ, width=1.5)
    c.path([f(0, 0), f(205, (FACTOR - 1) * 205)], color=MEAN, width=1.5)
    for m in (0, 50, 100, 150, 200):
        c.point(f(m, OFFSET), color=READ, r=2.3)
        c.point(f(m, (FACTOR - 1) * m), color=MEAN, r=2.3)
    c.text(f(5, 2.35), "wrong zero", pos="right", gap=0, color=READ)
    c.text(f(128, 3.55), "wrong factor", pos="left", gap=0, color=MEAN)
    c.arrow(f(118, 0.95), f(102, 1.82), color=LATER, width=0.9)
    c.text(f(119, 0.8), "at 100 g the two", pos="right", gap=0, color=LATER)
    c.text(f(119, 0.35), "look the same", pos="right", gap=0, color=LATER)
