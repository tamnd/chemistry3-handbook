"""F1, Chapter 6, fig:var-lab-map. Where the readings of the two columns lie on the map, and where the bottle goes."""

from _f1_06 import CLOSED, HOLD_P, HOLD_T, HOLD_V
from _f1_06e import PRESS, TS

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-06-lab-map", size=(WIDE, 2.75), kind="graph",
        alt="A map with the temperature from 25 to 65 degrees across and the pressure from 0 to 400 bar upwards. Violet points lie along the "
            "lower edge at 1 bar, and green points along the left edge from 1 to 101 bar at 25 degrees. A red-brown curve starts in the "
            "corner and climbs to 394 bar at 65 degrees, far from both rows of points.")
def lab_map(c):
    f = ph.Frame(c, (20, 70), (0, 420), box=(0, 0, 11.4, 5.4))
    f.axes("", "", "", "", xticks=(25, 35, 45, 55, 65), yticks=(0, 100, 200, 300, 400))
    c.path(f.pts(TS, [CLOSED[t] for t in TS]), color=HOLD_V, width=1.8)
    c.arrow(f(63.4, 372), f(65, CLOSED[65]), color=HOLD_V, width=1.8)
    for t in TS[1:]:
        f.point(t, 1, color=HOLD_P, r=2.6)
    for q in sorted(PRESS)[1:]:
        f.point(25, q, color=HOLD_T, r=1.7)
    f.point(25, 1, r=3.0)
    c.text(f(25, 101), "second table", pos="above", color=HOLD_T, halo=True, gap=5)
    c.text(f(50, 1), "first table", pos="above", color=HOLD_P, halo=True, gap=5)
    c.text(f(50, CLOSED[50]), "the full bottle", pos="above left", color=HOLD_V, halo=True)
    c.text((0.1, 6.0), "pressure (bar)", pos="right", gap=0)
    c.text((11.4, -1.15), "temperature (°C)", pos="left", gap=0)
