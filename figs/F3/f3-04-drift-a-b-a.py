"""F3, Chapter 4, fig:tru-drift-a-b-a. Ball A, ball B and ball A again on a balance whose zero walks up."""

from _f3_04 import LATER, MEAN, READ

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

A, B, ZERO, STEP = 20.00, 20.10, 0.04, 0.03
SHOWN = [A + ZERO, B + ZERO + STEP, A + ZERO + 2 * STEP]
assert [round(v, 2) for v in SHOWN] == [20.04, 20.17, 20.10]
MIDDLE = (SHOWN[0] + SHOWN[2]) / 2
assert abs(SHOWN[1] - MIDDLE - (B - A)) < 1e-9


@figure("f3-04-drift-a-b-a", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="Three points in the order of the weighings: ball A 20.04 grams, ball B 20.17, ball A again 20.10. A line through the "
            "two points of A passes 20.07 at the second weighing. From there to the point of B it is 0.10 grams.")
def drift_a_b_a(c):
    f = ph.Frame(c, (0.5, 3.5), (20.0, 20.2))
    f.axes("", "", xticks=(1, 2, 3), yticks=(20.0, 20.05, 20.1, 20.15, 20.2), over=(0, 0))
    c.text(f(0.5, 20.217), "display, in g", pos="right", gap=0)
    c.path([f(1, SHOWN[0]), f(3, SHOWN[2])], color=READ, width=1.0, dash="dashed")
    c.arrow(f(2, MIDDLE + 0.004), f(2, SHOWN[1] - 0.005), color=MEAN, width=1.3)
    c.text(f(2.05, 20.125), "0.10 g", pos="right", gap=0, color=MEAN)
    c.point(f(2, MIDDLE), color=READ, r=2.9, hollow=True)
    c.text(f(2, 19.972), "weighing", pos="center")
    c.text(f(2.08, 20.055), "A at this moment: 20.07", pos="right", gap=0, color=READ)
    for x, v, name, colour in ((1, SHOWN[0], "A 20.04", READ), (2, SHOWN[1], "B 20.17", LATER), (3, SHOWN[2], "A 20.10", READ)):
        c.point(f(x, v), color=colour, r=2.9)
        c.text(f(x - 0.13 if x == 1 else x, v + 0.014), name, pos="center", color=colour)
