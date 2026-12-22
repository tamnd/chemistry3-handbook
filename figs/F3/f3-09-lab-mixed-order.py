"""F3, Chapter 9, fig:fit-lab-mixed-order. The same drift in ten fills from 1 to 10 mL and in ten fills in a mixed order."""

from _f3_09 import dots, fit, frame, near, straight
from _f3_09_lab import MARKS, TURN

from chb.figlib import FULL, figure

DRIFT = 0.02                                     # g from one fill to the next, with a true syringe and no scatter
IN_ORDER = [round(DRIFT * k, 2) for k in range(1, 11)]
MIXED = [round(DRIFT * (TURN.index(k) + 1), 2) for k in MARKS]
A, B = fit(MARKS, IN_ORDER), fit(MARKS, MIXED)
assert near(A.b, 0.020, 3) and near(B.b, 0, 3) and near(B.a, 0.11, 2)


@figure("f3-09-lab-mixed-order", size=(FULL, 2.3), panels=2, cols=2, kind="graph",
        alt="Two graphs of the error of ten fills against the mark, both with an error that grows by 0.02 grams from fill to fill. "
            "Left, the marks are taken from 1 to 10: the points lie on a line that climbs from 0.02 to 0.20 grams. Right, the marks are "
            "taken in the order 7, 2, 10, 5, 1, 8, 4, 9, 3, 6: the points are scattered, and their line is level at 0.11 grams.")
def mixed_order(a, b):
    for c, ys, line, name in ((a, IN_ORDER, A, "from 1 to 10"), (b, MIXED, B, "in a mixed order")):
        f = frame(c, (0, 10.6), (0, 0.24), (0, 0, 5.6, 3.4), x="x", y=r"\mathrm{error}", xunit="mL", yunit="g", xticks=(0, 2, 4, 6, 8, 10),
                  yticks=(0, 0.1, 0.2), xat=0)
        straight(f, line.a, line.b, 0, 10.4)
        dots(f, MARKS, ys, r=2.2)
        c.caption = name
