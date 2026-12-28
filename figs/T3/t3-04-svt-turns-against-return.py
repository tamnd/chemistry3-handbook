"""T3, Chapter 4, fig:svt-turns-against-return. How often one kilogram works against the share that comes back."""

from _t3 import ROUND, page, says
from _t3_04 import Paper, beside, dot, turns

from chb.figlib import figure


@figure("t3-04-svt-turns-against-return", size=(5.3, 3.2), kind="graph", aspect="auto",
     alt="A curve of the number of turns against the share that comes back, from 50 to 99 percent. It runs low for a long way and shoots up at the end. Marks: 2 turns at 50 percent, 5 at 80, 10 at 90, 20 at 95 and 100 at 99.")
def curve(c):
    page(c, 5.3, 3.2)
    p = Paper(c, (1.4, 12.6), (1.5, 7.0), (50, 100), (0, 100))
    p.left(range(0, 101, 20), "turns of one kilogram", grid=True)
    p.bottom(range(50, 101, 10), "share that comes back, in percent", grid=True)
    c.path([p.at(r / 10, turns(r / 1000)) for r in range(500, 991)], color=ROUND, width=1.8)
    for r, side in ((50, "above"), (80, "above"), (90, "left"), (95, "left"), (99, "left")):
        q = p.at(r, turns(r / 100))
        dot(c, q, "dot", ROUND, 0.1)
        n = round(turns(r / 100))
        beside(c, (q[0] + (0.85 if r == 50 else 0), q[1] + (0.12 if side == "left" and r < 99 else 0)), f"{n} at {r}\\%", side, 0.22)
    says(c, 13.2, 7.6, "computed as 1/(1 − r)")
