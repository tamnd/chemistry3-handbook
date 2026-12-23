"""E1, Chapter 7, fig:bak-net-of-gluten. Chains of protein with joints, at rest and stretched to one and a half times, as a scheme."""

import math
from itertools import pairwise

from _e1_07 import CRUST, page

from chb.figlib import BACK, FULL, figure, tint

H = 2.6
LONG, JOINT = "#1D4ED8", "#B45309"
CHAINS, MESHES = 5, 3


def length(wave, height, n=2000):
    """The length of one wave of a chain."""
    pts = [(wave * i / n, height * math.cos(2 * math.pi * i / n)) for i in range(n + 1)]
    return sum(math.dist(p, q) for p, q in pairwise(pts))


REST, TALL = 1.25, 0.46
FAR = 1.5 * REST
low, top = 0.0, TALL
for _ in range(50):
    mid = (low + top) / 2
    low, top = (mid, top) if length(FAR, mid) < length(REST, TALL) else (low, mid)
FLAT = (low + top) / 2
assert abs(length(FAR, FLAT) - length(REST, TALL)) < 1e-6 and FLAT < TALL     # the same chain, only opened


def net(c, wave, height, x0, y0):
    span = MESHES * wave
    for k in range(CHAINS):
        y, side = y0 + (k - (CHAINS - 1) / 2) * 2 * height, (-1) ** k
        c.path([(x0 - span / 2 + span * i / 180, y + side * height * math.cos(2 * math.pi * MESHES * i / 180)) for i in range(181)], color=LONG, width=1.5)
        if k:
            for j in range(MESHES if side > 0 else MESHES + 1):
                x = x0 - span / 2 + wave * (j + (0.5 if side > 0 else 0))
                c.circle((x, y - height), 0.09, n=24, color=JOINT, fill=JOINT, width=0.5)
        if k < CHAINS - 1:
            for j in range(MESHES - (0 if side > 0 else 1)):
                at = (x0 - span / 2 + wave * (j + (0.5 if side > 0 else 1.0)), y + height)
                c.circle(at, 0.16, n=30, color=CRUST, fill=tint(CRUST, 0.6), width=0.7, layer=BACK)


@figure("e1-07-net-of-gluten", size=(FULL, H), panels=2, kind="particles",
        alt="Two nets of five blue chains with orange joints and small brown balls in the holes. At rest the chains lie in high loops. In the stretched net the loops are "
            "flat, the net is one and a half times as wide, and all joints still hold.")
def net_of_gluten(a, b):
    for c, wave, height, words in ((a, REST, TALL, "at rest"), (b, FAR, FLAT, "stretched")):
        page(c, FULL / 2 - 0.1, H)
        net(c, wave, height, 3.2, 3.6)
        c.text((3.2, 6.3), words)
    b.path([(2.6, 1.3), (0.6, 1.3)], color="ink", width=1.0, arrow="->")
    b.path([(3.8, 1.3), (5.8, 1.3)], color="ink", width=1.0, arrow="->")
    b.text((3.2, 1.3), "pull")
    a.point((0.5, 0.5), color=JOINT, r=2.4)
    a.text((0.5, 0.5), "joint: two sulfur atoms", pos="right", gap=4)
    b.circle((0.42, 0.5), 0.16, n=30, color=CRUST, fill=tint(CRUST, 0.6), width=0.7)
    b.text((0.5, 0.5), "small round protein", pos="right", gap=4)
