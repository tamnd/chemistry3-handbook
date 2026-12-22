"""F1, Chapter 7, fig:req-rutherford-points. Six readings of 1905 and the curve of the chain for 11 hours and 55 minutes."""

from _f1_07 import B, FIELD
from _f1_07_rod import FAST, READINGS, SLOW, share

from chb.figlib import figure
from chb.figlib import physics as ph


@figure("f1-07-rutherford-points", size=(4.55, 2.75), kind="graph",
        alt="Six points that rise from 0.23 at 15 minutes to 1.00 at 220 minutes and are at 0.96 at 305 minutes. The curve of the chain starts at zero and passes close to all of them.")
def rutherford_points(c):
    f = ph.Frame(c, (0, 360), (0, 1.1), box=(0, 0, 12.4, 7.4))
    f.axes("t", "activity", "min", "", xticks=(0, 60, 120, 180, 240, 300, 360), yticks=(0, 0.25, 0.5, 0.75, 1), yticklabels=("0", "0.25", "0.5", "0.75", "1"), over=0.3)
    c.curve(f.fn(lambda t: share(t, SLOW, FAST)), color=FIELD, width=1.5)
    c.points([f(t, y) for t, y in READINGS], color=B, r=3.4)
    c.text(f(75, 0.44), "curve of the chain", pos="right", gap=0, color=FIELD)
    c.text(f(75, 0.33), "reading of 1905", pos="right", gap=6, color=B)
    c.points([f(75, 0.33)], color=B, r=3.4)
