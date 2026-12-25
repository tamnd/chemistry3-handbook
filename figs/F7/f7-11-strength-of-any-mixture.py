"""F7, Chapter 11, fig:oct-any-mixture. The strength of cos(phi) z^2 + sin(phi) (x^2 - y^2): three waves and a flat sum."""

import math

from _f7_11 import AXIS, d_cloud, page, paint, value
from _f7_10 import d_zz

from chb.figlib import FULL, figure

PAIR = {"z": (0, 0, 1), "x": (1, 0, 0), "y": (0, 1, 0)}
SHAPE = {0: ("ring", (0, 0, 1), 1), 30: ("z2-y2", 1), 60: ("ring", (0, 1, 0), -1), 90: ("x2", 1), 120: ("ring", (1, 0, 0), 1), 150: ("z2-x2", -1), 180: ("ring", (0, 0, 1), -1)}


def mixture(t, p):
    return math.cos(t) * value("z2", p) + math.sin(t) * value("x2", p)


@figure("f7-11-strength-of-any-mixture", size=(FULL, 3.2), kind="graph",
        alt="A graph over the angle of mixing from 0 to 180 degrees. Three waves show the shares of the ligand pairs on z, x and y. Each goes from 0 to 2 and back, one after the other. The sum of the three is a flat line at 3. Below the axis small pictures show the cloud at each 30 degrees: rings along z, y and x and clover leaves between them.")
def graph(c):
    page(c, FULL, 3.2)
    left, low, w, h = 1.5, 2.6, 10.5, 1.5

    def at(deg, s):
        return (left + w * deg / 180, low + h * s)

    c.segment(at(0, 0), at(180, 0), width=0.9)
    c.segment(at(0, 0), at(0, 3.3), width=0.9)
    for s in range(4):
        c.segment(at(0, s), at(180, s), color="#E2E8F0", width=0.7)
        c.text((left - 0.3, low + h * s), str(s), size="small")
    c.text((left + 0.1, 7.85), "strength", size="small", pos="right", gap=0)
    for deg, (kind, *how) in SHAPE.items():
        x = at(deg, 0)[0]
        c.segment((x, low - 0.08), (x, low), width=0.8)
        c.text((x, low - 0.35), f"{deg}°", size="small")
        v = (28, 20, 0.6, (x, 1.1))
        paint(d_zz(c, v, (0, 0, 0), 1.0, how[1], way=how[0], size=None) if kind == "ring" else d_cloud(c, v, kind, 1.0, how[0], size=None))
    for n, p in PAIR.items():
        pts = [at(d, 2 * mixture(math.radians(d), p) ** 2) for d in range(0, 181, 3)]
        c.path(pts, color=AXIS[n], width=1.6)
        c.label((at(180, 0)[0] + 0.75, at(0, 2 * mixture(math.pi, p) ** 2)[1] + {"z": 0, "x": 0.22, "y": -0.22}[n]), rf"{n},\,-{n}", pos="center", size="small", color=AXIS[n])
    total = [sum(2 * mixture(math.radians(d), p) ** 2 for p in PAIR.values()) for d in range(0, 181, 3)]
    assert all(abs(s - 3) < 1e-9 for s in total)
    c.segment(at(0, 3), at(180, 3), width=2.2)
    c.text((at(180, 0)[0] + 0.75, at(0, 3)[1]), "sum", size="small")
