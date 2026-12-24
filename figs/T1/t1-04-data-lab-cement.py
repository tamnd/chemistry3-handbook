"""T1, Chapter 4, Section 7. fig:rxb-data-lab-cement. The empty paper of the data lab."""

from _t1 import page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 3.6


@figure("t1-04-data-lab-cement", size=(FULL, H), kind="graph",
        alt="Empty graph paper. To the right the share of clinker in the cement, from 0 to 1. Upwards the carbon dioxide from the stone in tonnes for one tonne of cement, from 0 to 0.7.")
def way(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 1.0), (0, 0.7), box=(1.5, 1.2, 11.5, 8.2))
    for k in range(1, 20):
        c.segment(f(k / 20, 0), f(k / 20, 0.7), color="light", width=0.3)
    for k in range(1, 14):
        c.segment(f(0, k / 20), f(1, k / 20), color="light", width=0.3)
    f.axes(r"\text{share of clinker}", r"\text{carbon dioxide for one tonne of cement}", "", r"\mathrm{t}", xticks=[k / 5 for k in range(6)],
           yticks=[k / 10 for k in range(8)])
