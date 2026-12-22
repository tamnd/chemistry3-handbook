"""P2, Chapter 2, fig:sol-exr-lamp. For a problem: the charge that can still move, while magnesium sulfate runs into
barium hydroxide. Computed for solids that take all they can."""

from _p2_02 import MARK
from _p2_02_prob import free_plus

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


@figure("p2-02-problem-lamp", size=(FULL, 2.1), kind="graph",
        alt="A graph like the letter V. The charge of the free positive ions is 2.0 mmol at the start, falls on a straight "
            "line to zero at 20 mL, and rises again to 1.0 mmol at 30 mL. Three points at 10, 20 and 30 mL have the "
            "letters P, Q and R.")
def lamp(c):
    f = pl.Frame(c, (0, 36), (0, 2.3), box=(0, 0, 15.0, 5.0))
    f.axes("\\text{magnesium sulfate}", "\\text{free plus charge}", xunit="mL", yunit="mmol", xticks=[0, 10, 20, 30],
           yticks=[0, 1, 2], xticklabels=["0", "10", "20", "30"], yticklabels=["0", "1", "2"])
    c.path([f(v, free_plus(v)) for v in (0, 20, 34)], color=MARK, width=1.5)
    for v, tag, d in ((10, "P", (0.6, 0.35)), (20, "Q", (0.0, 0.75)), (30, "R", (-0.6, 0.35))):
        p = f(v, free_plus(v))
        c.circle(p, 0.16, color="ink", width=0.6, fill="white")
        c.text((p[0] + d[0], p[1] + d[1]), tag)
