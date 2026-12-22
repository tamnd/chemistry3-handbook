"""F1, Chapter 4, fig:slo-hill-or-road. A road over a hill, and the graph of a ride on it: the steep places do not agree."""

from _f1_04 import AIR, OTHER, SLOPE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

PARTS = ((100, 5.0), (100, 2.5), (100, 10.0), (100, 5.0))      # metres of each part of the road, and metres per second


@figure("f1-04-hill-or-road", size=(FULL, 2.35), kind="drawing",
        alt="(a) A road from the side: level from A to B, up to C, down to D, level to E. (b) The distance on this road "
            "against the time of a rider. The graph never goes down. From B to C, on the way up, it is flattest, and from C "
            "to D, on the way down, it is steepest.")
def hill_or_road(c):
    road = [(0, 0.6), (1.4, 0.6), (2.8, 2.4), (4.2, 0.6), (5.6, 0.6)]
    c.path(road, color="ink", width=1.6)
    c.path([road[1], road[2]], color=OTHER, width=2.2)
    c.path([road[2], road[3]], color=SLOPE, width=2.2)
    for p, name, pos in zip(road, "ABCDE", ("above", "above", "above", "above", "above"), strict=True):
        c.point(p, name, pos=pos, r=2)
    c.text((-0.1, 4.05), "(a) the road from the side", pos="right", gap=0)
    c.text((2.05, 1.5), "slow", pos="above left", color=OTHER)
    c.text((3.55, 1.5), "fast", pos="above right", color=SLOPE)
    times, places = [0.0], [0.0]
    for length, speed in PARTS:
        times.append(times[-1] + length / speed)
        places.append(places[-1] + length)
    assert times == [0, 20, 60, 70, 90] and places[-1] == 400
    f = ph.Frame(c, (0, 90), (0, 400), box=(7.6, 0, 12.3, 3.5))
    f.axes("t", "", "s", "", xticks=(0, 20, 60, 70, 90), xticklabels=("0", "20", "60", "70", "90"),
           yticks=(100, 200, 300, 400))
    pts = f.pts(times, places)
    c.path(pts, color=AIR, width=1.4)
    c.path(pts[1:3], color=OTHER, width=2.2)
    c.path(pts[2:4], color=SLOPE, width=2.2)
    for p, name, pos in zip(pts, "ABCDE", ("left", "above left", "above left", "above left", "above left"), strict=True):
        c.point(p, name, pos=pos, r=2)
    c.text((7.7, 4.05), "(b) the distance on the road (m)", pos="right", gap=0)
