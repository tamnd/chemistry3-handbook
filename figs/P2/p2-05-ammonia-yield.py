"""P2, Chapter 5, fig:far-ammonia-yield. The percent of ammonia at rest as a map over temperature and pressure."""

import math

from _p2_05 import SHAPE, part_ammonia, root_k

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as pl

LEVELS = (0.2, 0.5, 1, 2, 5, 10, 20, 30, 40, 50, 60, 70, 80, 90)


def pressure(t, y):
    """The pressure in bar that gives the part y of ammonia at t °C."""
    return y / (1 - y) ** 2 / SHAPE / root_k(t)


assert all(abs(part_ammonia(root_k(t), pressure(t, y / 100)) - y / 100) < 1e-9 for t in (300, 450, 600) for y in LEVELS)
assert f"{100 * part_ammonia(root_k(450), 200):.0f}" == "25"


@figure("p2-05-ammonia-yield", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="A map with lines of equal percent of ammonia. The temperature goes from 300 to 600 degrees Celsius to the right, the "
            "pressure from 1 to 300 bar up on a log scale. The lines rise to the right. The highest values, above 60 percent, are at "
            "the upper left, the lowest, below 0.2 percent, at the lower right. A bar at 200 bar from 500 to "
            "600 degrees lies between 17 and 8 percent.")
def ammonia_yield(c):
    top = math.log10(300)
    pl.plot_frame(c, 300, 600, 0, top, x="", y="", xticks=(300, 350, 400, 450, 500, 550, 600), yticks=())
    c.text((614, 0), "°C", pos="below", gap=5)
    c.text((300, top), "bar", pos="above left", gap=5)
    for p in (1, 2, 5, 10, 20, 50, 100, 200):
        c.tick((300, math.log10(p)), (1, 0), 4)
        c.text((300, math.log10(p)), f"{p}", pos="left", gap=5)
    for y in LEVELS:
        pts = [(300 + i, math.log10(pressure(300 + i, y / 100))) for i in range(301)]
        pts = [q for q in pts if 0 <= q[1] <= top]
        if len(pts) < 12:
            continue
        c.curve(pts, color="accent", width=0.8 + 0.012 * y)
        x, v = pts[len(pts) // 2]
        c.text((x, v), f"{y:g}", pos="center", gap=0, color="accent", halo=True)
    c.segment((500, math.log10(200)), (600, math.log10(200)), color="#C2681C", width=4)
