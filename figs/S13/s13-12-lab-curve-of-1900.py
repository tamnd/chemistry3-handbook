"""S13, Chapter 12, fig:dec-lab-curve-of-1900. The eight readings of Rutherford, as points on squared paper, with no curve."""

from _s13 import page
from _s13_12 import ALPHA

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

RUN = ph.read_table("data/F1/rutherford-1900/extract/run.csv")
assert list(RUN["t_s"]) == [0, 28, 62, 118, 155, 210, 272, 360] and list(RUN["current"]) == [1, 0.69, 0.51, 0.23, 0.14, 0.067, 0.041, 0.018]


@figure("s13-12-lab-curve-of-1900", size=(FULL, 3.0), kind="graph",
        alt="Eight points on squared paper: the current against the time in seconds. The points fall from 1 at the start to 0.51 at "
            "62 seconds, 0.23 at 118 seconds and 0.018 at 360 seconds. No curve is drawn.")
def points(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 380), (0, 1.1), box=(1.3, 1.3, 12.6, 6.5))
    for k in range(20):
        c.segment(f(20 * k, 0), f(20 * k, 1.1), color="light", width=0.4)
    for k in range(12):
        c.segment(f(0, 0.1 * k), f(380, 0.1 * k), color="light", width=0.4)
    f.axes("", r"\text{Current (the first reading is 1)}", "", "", xticks=range(0, 361, 60), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), grid=False)
    c.text((6.95, 0.45), "Time (s)")
    for t, i in zip(RUN["t_s"], RUN["current"], strict=True):
        c.point(f(t, i), color=ALPHA, r=2.8)
