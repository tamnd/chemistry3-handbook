"""I2, Chapter 4, fig:cfs-z-squared. The cloud z2 made of two clover leaves that aim at charges."""

import numpy as np
from _i2_04 import AIMS, AMPLITUDE, GREY, page
from _i2_04 import _hull, cloud, seen, tint

from chb.figlib import FULL, figure


def leaf(c, o, s, plane):
    """A clover leaf with its lobes on two axes: z and x, or z and y."""
    for way in ((0, 0, 1), (0, 0, -1), plane, tuple(-u for u in plane)):
        w = np.array(way, float)
        u = np.array((plane[1], plane[0], 0.0))
        v = np.cross(w, u)
        pts = [(0.0, 0.0)]
        for t in np.radians(np.linspace(0, 45, 20)):
            for f in np.linspace(0, 2 * np.pi, 40, endpoint=False):
                q = w * np.cos(t) + np.sin(t) * (u * np.cos(f) + v * np.sin(f))
                g = abs(q[2] ** 2 - float(q @ np.array(plane, float)) ** 2)
                pts.append(seen(q * g, 28, 20)[:2])
        yield seen(way, 28, 20)[2], [(o[0] + s * x, o[1] + s * y) for x, y in _hull(pts)]


@figure("i2-04-why-z-squared-counts-too", size=(FULL, 1.9), aspect="auto", kind="orbital",
        alt="A sum in pictures. A clover leaf with its lobes on the axes z and x, plus a clover leaf with its lobes on z and y, gives the cloud "
            "with two long lobes on z and a ring in the plane of x and y.")
def why_z_squared_counts_too(c):
    page(c, FULL, 1.9)
    # the two leaves add up to the fifth function, once its size is set
    rng = np.random.default_rng(1)
    for q in rng.normal(size=(20, 3)):
        x, y, z = q / np.linalg.norm(q)
        assert abs((z * z - x * x) + (z * z - y * y) - 2 * AMPLITUDE["z2"](x, y, z)) < 1e-12
    for x, plane, words in ((2.1, (1, 0, 0), "z^2-x^2"), (6.4, (0, 1, 0), "z^2-y^2")):
        for _, pts in sorted(leaf(c, (x, 2.8), 1.2, plane), key=lambda p: p[0]):
            c.polygon(pts, fill=tint(GREY, 0.58), color=GREY, width=1.0)
        c.label((x, 0.6), words, pos="center", gap=0)
    cloud(c, (11.0, 2.8), "z2", 1.35, axes=0)
    c.label((11.0, 0.6), "2z^2-x^2-y^2", pos="center", gap=0, color=AIMS)
    c.label((4.25, 2.8), "+", pos="center", gap=0)
    c.label((8.7, 2.8), "=", pos="center", gap=0)
