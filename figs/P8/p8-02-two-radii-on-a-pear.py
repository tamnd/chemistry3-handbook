"""A pear as a body of revolution about the z axis, seen from the front and a little from above, with the two circles that fit
one point of its flank. The radii of the circles come from the outline: 1/r1 = curve along the outline, r2 = R/sin of the slope."""

import math

from _p8 import ATTRACT, GREY, REPEL, STRUT, page, smooth, tint

from chb.figlib import BACK, FILL, FULL, MARK, figure

COLOURS = "real"
PEAR = "#7A8F2A"
TILT = math.radians(22)
TURN = math.radians(-20)


def radius(z):
    """Distance of the skin from the axis at the height z, for z from 0 (foot) to 4.2 (stalk)."""
    u = z / 4.2
    return 1.62 * math.sqrt(max(0.0, 1 - (2 * u - 1) ** 2)) * (1.0 - 0.62 * u + 0.30 * math.exp(-((u - 0.3) / 0.22) ** 2) * 0.35)


def look(x, y, z):
    """Parallel light: the eye stands in front, above by TILT. Gives the place on the page and the depth to the eye."""
    a, b = x * math.cos(TURN) - y * math.sin(TURN), x * math.sin(TURN) + y * math.cos(TURN)
    return a, z * math.cos(TILT) + b * math.sin(TILT), -b * math.cos(TILT) + z * math.sin(TILT)


H = 1e-3
Z0 = 1.25
D1 = (radius(Z0 + H) - radius(Z0 - H)) / (2 * H)
D2 = (radius(Z0 + H) - 2 * radius(Z0) + radius(Z0 - H)) / H ** 2
R1 = -((1 + D1 * D1) ** 1.5) / D2
R2 = radius(Z0) * math.sqrt(1 + D1 * D1)
assert R1 > 0
NORM = (1 / math.sqrt(1 + D1 * D1), -D1 / math.sqrt(1 + D1 * D1))  # outwards: along the radius, along z


@figure("p8-02-two-radii-on-a-pear", size=(FULL, 3.1), kind="drawing",
        alt="A pear in space with thin lines around it and along it. One point on its flank is marked. A blue circle goes around "
            "the pear through the point, an orange one stands upright through the point and follows the outline. From the point a "
            "short arrow leads out of the skin.")
def pear(c):
    page(c, FULL, 3.1)
    s, x0, y0 = 1.42, 4.2, 0.75
    q = lambda p: (x0 + s * p[0], y0 + s * p[1])  # noqa: E731
    # the outline seen by the eye: the hull of all rings
    left, right = [], []
    rings = [k * 4.2 / 160 for k in range(161)]
    pts = []
    for z in rings:
        for a in range(0, 360, 6):
            pts.append(q(look(radius(z) * math.cos(math.radians(a)), radius(z) * math.sin(math.radians(a)), z)[:2]))
    low, high = min(p[1] for p in pts), max(p[1] for p in pts)
    for k in range(70):
        lo, hi = low + (high - low) * k / 70, low + (high - low) * (k + 1) / 70
        band = [p for p in pts if lo <= p[1] <= hi]
        if band:
            left.append(min(band))
            right.append(max(band))
    edge = smooth([*left[::4], left[-1], right[-1], *reversed(right[::4])], 6)
    c.path(edge, closed=True, color="#4D5B17", width=1.4, fill=tint(PEAR, 0.62), layer=BACK)
    for n in range(1, 8):  # rings around
        z = 4.2 * n / 8
        run = [look(radius(z) * math.cos(a), radius(z) * math.sin(a), z) for a in [math.radians(3 * k) for k in range(121)]]
        near = [q(p[:2]) for p in run if p[2] > z * math.sin(TILT) - 0.05]
        near.sort()
        c.path(near, color=PEAR, width=0.6, layer=FILL)
    for m in range(-3, 4):  # lines along
        a = -math.pi / 2 - TURN + math.radians(24 * m)
        c.path([q(look(radius(z) * math.cos(a), radius(z) * math.sin(a), z)[:2]) for z in rings[2:-2]], color=PEAR, width=0.6, layer=FILL)
    c.path(smooth([q(look(0, 0, 4.15)[:2]), q((0.08, 4.35)), q((0.3, 4.75))]), color="#5B4A2A", width=3.0)
    # the point and its two circles
    ang = -math.pi / 2 - TURN + math.radians(24)
    er = (math.cos(ang), math.sin(ang))
    et = (-er[1], er[0])
    point = (radius(Z0) * er[0], radius(Z0) * er[1], Z0)
    n = (NORM[0] * er[0], NORM[0] * er[1], NORM[1])
    up = (-NORM[1] * er[0], -NORM[1] * er[1], NORM[0])
    for r, along, ink in ((R2, (*et, 0.0), ATTRACT), (R1, up, REPEL)):
        mid = [point[i] - r * n[i] for i in range(3)]
        run = [[mid[i] + r * (math.cos(a) * n[i] + math.sin(a) * along[i]) for i in range(3)] for a in [math.radians(3 * k) for k in range(121)]]
        ends = [q(look(*p)[:2]) for p in run]
        c.path(ends, color=ink, width=1.1, dash="dashed", layer=MARK)
        c.path([q(look(*[mid[i] + r * (math.cos(a) * n[i] + math.sin(a) * along[i]) for i in range(3)])[:2])
                for a in [math.radians(k) for k in range(-55, 56, 5)]], color=ink, width=2.4, layer=MARK)
    p = q(look(*point)[:2])
    out = q(look(*[point[i] + 0.75 * n[i] for i in range(3)])[:2])
    c.arrow(p, out, color="ink", width=1.4, layer=MARK)
    c.circle(p, 0.09, color="ink", fill="ink", width=0.5, layer=MARK + 1)
    for y, ink, a, b in ((5.6, REPEL, "along the pear:", r"radius $r_1$"), (3.6, ATTRACT, "around the pear:", r"radius $r_2$")):
        c.segment((8.4, y), (9.1, y), color=ink, width=2.4)
        c.text((9.2, y), STRUT + a, pos="right", gap=3)
        c.text((9.2, y - 0.5), STRUT + b, pos="right", gap=3)
    c.text((8.4, 1.7), STRUT + r"$\Delta p = \gamma\left(\dfrac1{r_1}+\dfrac1{r_2}\right)$", pos="right", gap=0)
    c.text((4.2, 0.3), STRUT + "the arrow points out of the skin", color=GREY)
