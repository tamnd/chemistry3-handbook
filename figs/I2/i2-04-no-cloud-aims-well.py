"""I2, Chapter 4, fig:cfs-angles. The angle between a lobe and the nearest corner of the cube, for one cloud of each kind."""

import math

from _i2_04 import AIMS, BETWEEN, H, INSIDE, S, cloud, d, page

from chb.figlib import FULL, figure


@figure("i2-04-no-cloud-aims-well", size=(FULL, 2.35), aspect="auto", kind="orbital",
        alt="Two cuts through a tetrahedral complex, in the plane of two charges and the upright axis. On the left a lobe of xy lies flat, and the "
            "line to the nearest charge is 35.3 degrees away from it. On the right a lobe of z squared stands upright, and the nearest charge is 54.7 degrees away.")
def no_cloud_aims_well(c):
    page(c, FULL, 2.35)
    corner = (S, S, S)
    flat = math.degrees(math.acos(sum(a * b for a, b in zip(corner, (H, H, 0), strict=True))))
    up = math.degrees(math.acos(corner[2]))
    assert abs(flat - 35.26) < 0.01 and abs(up - 54.74) < 0.01
    # seen along the diagonal (1, -1, 0): the direction (1, 1, 0) goes to the right and z up. For z2 one looks in the same way
    s = 1.55
    for x, name, angle, hue, words in ((3.3, "xy", flat, AIMS, "aims a little closer"), (10.1, "z2", up, BETWEEN, "aims further away")):
        o = (x, 3.25)
        cloud(c, o, name, s, turn=-45, tilt=0, hue=hue, axes=0)
        for a, b in (((S, S, S), 1), ((-S, -S, S), 0.35)):
            to = (o[0] + 1.75 * s * (a[0] + a[1]) * H, o[1] + 1.75 * s * a[2])
            c.segment(o, to, color=INSIDE if b == 1 else "light", width=1.2 if b == 1 else 0.8, dash="dashed")
            c.circle(to, 0.22, fill="#D3DEF8", color=INSIDE, width=1.0)
            c.segment((to[0] - 0.12, to[1]), (to[0] + 0.12, to[1]), color=INSIDE, width=1.6)
        ray, first = math.degrees(math.atan2(S, 2 * S * H)), 0 if name == "xy" else 90
        assert abs(ray - flat) < 1e-9
        r = 1.95
        c.arc(o, r, min(ray, first), max(ray, first), color="ink", width=1.0)
        if name == "z2":
            c.segment(o, (o[0], o[1] + r + 0.2), color="muted", width=0.8)
        else:
            c.segment(o, (o[0] + r + 0.2, o[1]), color="muted", width=0.8)
        mid = math.radians((ray + first) / 2)
        c.text((o[0] + (r + 0.12) * math.cos(mid), o[1] + (r + 0.12) * math.sin(mid)), rf"{angle:.1f}°", pos="right" if name == "xy" else "above right", gap=0)
        c.text((x, 0.95), r"\strut " + d(name), gap=0)
        c.text((x, 0.4), r"\strut " + words, gap=0, color=hue)
