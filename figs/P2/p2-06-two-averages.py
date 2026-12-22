"""P2, Chapter 6, fig:fas-two-averages. The average rate of run 26 in two intervals: early it is six times the late one."""

import numpy as np
from _p2_06 import LEFT26, MARK, N2O5, T26, left26

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl


def average(t1, t2):
    """The two readings and the average rate between them (mmHg/min)."""
    p1, p2 = (float(LEFT26[list(T26).index(t)]) for t in (t1, t2))
    return p1, p2, (p1 - p2) / (t2 - t1)


@figure("p2-06-two-averages", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="A graph of the pressure of N2O5 against time. The points fall fast at first and then slowly. A straight "
            "line joins the readings at 3 and 9 minutes, with the slope 18.3 mmHg per minute. A second line joins the "
            "readings at 22 and 30 minutes, with the slope 2.9 mmHg per minute.")
def two_averages(c):
    pl.plot_frame(c, 0, 40, 0, 300, x="t", y="p", xunit="min", yunit="mmHg", xticks=range(0, 41, 10),
                  yticks=range(0, 301, 100))
    t = np.linspace(2.4, 39.5, 200)
    c.curve([(x, left26(x)) for x in t], color=N2O5, width=0.8)
    c.points(list(zip(T26, LEFT26, strict=True)), color=N2O5)
    for t1, t2, want, at in ((3, 9, 18.3, "right"), (22, 30, 2.9, "above right")):
        p1, p2, rate = average(t1, t2)
        assert round(rate, 1) == want
        c.segment((t1, p1), (t2, p2), color=MARK, width=1.4)
        c.path([(t1, p1), (t1, p2), (t2, p2)], color="muted", width=0.5, dash="dashed")
        c.label(((t1 + t2) / 2, (p1 + p2) / 2), rf"{rate:.1f}\,\mathrm{{mmHg/min}}", pos=at, color=MARK, gap=5)
    c.text((14.6, 93), r"N$_2$O$_5$ that is left", pos="above right", color=N2O5)
