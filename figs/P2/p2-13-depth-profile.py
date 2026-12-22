"""P2, Chapter 13, fig:sea-depth-profile. The saturation of aragonite from the surface to the bottom north of Hawaii (cruise 348)."""

from _p2_13 import ACID, CARB, deep, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as pl

Z = deep()
assert [round(z[3], 1) for z in Z] == [3.4, 3.3, 3.3, 3.3, 2.7, 2.5, 1.9, 1.4, 0.8, 0.6, 0.6, 0.6, 0.6, 0.6, 0.5]
UP, DOWN = Z[7], Z[8]
CROSS = UP[0] + (UP[3] - 1) / (UP[3] - DOWN[3]) * (DOWN[0] - UP[0])
assert round(CROSS, -1) == 460


@figure("p2-13-depth-profile", size=(FULL, 3.4), kind="graph", aspect="auto",
        alt="Two panels with the depth downward. Left, the first 1000 metres: saturation 3.4 down to 100 metres, then a steep "
            "fall through 1 near 460 metres to 0.6 at 600 metres. Right, all of the 4500 metres: from 600 metres down it "
            "stays between 0.6 and 0.5.")
def depth_profile(c):
    for box, deepest, step in (((1.0, 0.4, 6.0, 6.2), 1100, 200), ((7.9, 0.4, 12.4, 6.2), 4700, 1000)):
        f = pl.Frame(c, (0, 4), (-deepest, 0), box=box)
        a, b = f(0, -deepest), f(1, 0)
        c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=None, fill=tint(ACID, 0.85), layer=BACK)
        for y in range(0, deepest, step):
            c.segment(f(0, -y), f(4, -y), color="muted", width=0.15)
            c.text((box[0] - 0.12, f(0, -y)[1]), f"{y:,}", pos="left", gap=0)
        for x in range(5):
            c.text((f(x, 0)[0], box[3] + 0.22), str(x), pos="center")
        c.segment(f(0, 0), f(4, 0), width=0.8)
        c.segment(f(0, 0), f(0, -deepest), width=0.8)
        c.segment(f(1, 0), f(1, -deepest), color=ACID, width=0.9, dash="dashed")
        pts = [f(z[3], -z[0]) for z in Z if z[0] < deepest]
        c.path(pts, color=CARB, width=1.2)
        c.points(pts, color=CARB, r=2.4)
        c.label((box[2] + 0.25, box[3] + 0.22), "\\Omega", pos="center")
        if deepest == 1100:
            c.text(f(1.25, -CROSS - 5), "1 at about 460 m", pos="right", gap=0, halo=True)
        c.text((box[0], box[3] + 0.7), "depth (m), " + ("the first 1,000" if deepest == 1100 else "to the bottom"), pos="right", gap=0)
