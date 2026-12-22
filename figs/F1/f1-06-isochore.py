"""F1, Chapter 6, fig:var-isochore. The pressure of water whose volume cannot change, and the straight line from 25 degrees."""

from _f1_06 import CLOSED, HOLD_V, RATIO, TILE

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

START = CLOSED[25]
assert round(START + 10 * RATIO) == 58 and round(START + 40 * RATIO) == 229 and round(CLOSED[65]) == 394


@figure("f1-06-isochore", size=(WIDE, 2.8), kind="graph",
        alt="The pressure of water in a closed volume against the temperature from 25 to 65 degrees Celsius. The points climb from 1 bar "
            "to 70 bar at 35, 212 at 50 and 394 bar at 65 degrees, on a curve that gets steeper. A straight line with the slope at 25 "
            "degrees, 5.7 bar per kelvin, lies below them and reaches 229 bar at 65 degrees.")
def isochore(c):
    f = ph.Frame(c, (25, 65), (0, 400), box=(0, 0, 8.4, 5.0))
    f.axes("t", "p", "°C", "bar", xticks=(25, 35, 45, 55, 65), yticks=(0, 100, 200, 300, 400))
    ts = sorted(CLOSED)
    c.path(f.pts(ts, [CLOSED[t] for t in ts]), color=HOLD_V, width=1.6)
    for t in ts:
        f.point(t, CLOSED[t], color=HOLD_V, r=2.4)
    c.segment(f(25, START), f(65, START + 40 * RATIO), color=TILE, width=1.4, dash="dashed")
    c.text(f(35, CLOSED[35]), "70 bar", pos="above left", color=HOLD_V, halo=True)
    c.text(f(50.5, 225), "table", pos="above left", color=HOLD_V, halo=True)
    c.text(f(55, START + 30 * RATIO), "5.7 bar/K all the way", pos="below right", color=TILE, halo=True)
