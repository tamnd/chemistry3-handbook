"""M2, Chapter 14, fig:flp-stopped. A crack in a ceramic with grains that change at its tip and stay changed along its sides. A drawing, not a measured picture."""

import random

from _m2_14 import (
    BAD,
    COLD,
    FULL,
    HOT,
    MAIN,
    MARK,
    arrow,
    figure,
    math,
    page,
    say,
    tint,
)

R = 0.36                                                                 # size of a grain in centimetres
W, H, X0, Y0 = 8.2, 4.6, 0.25, 1.35
TIP = (5.35, Y0 + H / 2)


def grains():
    """Six-sided grains with shaken corners, cut to the plate: (middle, corners)."""
    r, corner, out = random.Random(7), {}, []
    for j in range(-1, 11):
        for i in range(-1, 15):
            m = (X0 + math.sqrt(3) * R * (i + 0.5 * (j % 2)), Y0 + 1.5 * R * j)
            pts = []
            for k in range(6):
                a = math.radians(60 * k + 30)
                p = (m[0] + R * math.cos(a), m[1] + R * math.sin(a))
                key = (round(p[0], 2), round(p[1], 2))
                corner.setdefault(key, (p[0] + r.uniform(-0.09, 0.09), p[1] + r.uniform(-0.09, 0.09)))
                q = corner[key]
                pts.append((min(max(q[0], X0), X0 + W), min(max(q[1], Y0), Y0 + H)))
            if X0 - 0.1 < m[0] < X0 + W + 0.1 and Y0 - 0.1 < m[1] < Y0 + H + 0.1:
                out.append((m, pts))
    return out


def near(m):
    """Is this grain close to the crack or to its tip?"""
    x, y = m
    return math.hypot(x - TIP[0] - 0.1, y - TIP[1]) < 1.15 or (x < TIP[0] and abs(y - TIP[1]) < 1.0)


@figure("m2-14-crack-that-is-stopped", size=(FULL, 2.9), kind="drawing",
        alt="A plate of many grains. A crack comes in from the left and ends in the middle. The grains around its tip and along both its sides have another colour, and arrows show that they press on the crack from above and below. "
            "At the right one grain before and after the change: it has grown and pushes at its neighbours.")
def stopped(c):
    page(c, FULL, 2.9)
    for m, pts in grains():
        c.polygon(pts, color="ink", width=0.6, fill=tint(COLD, 0.45) if near(m) else tint(HOT, 0.78), layer=MAIN)
    x0, y0 = X0, TIP[1]
    way = [(x0, 0.0), (1.0, 0.1), (1.7, -0.08), (2.5, 0.07), (3.2, -0.05), (4.0, 0.06), (4.7, -0.02), (TIP[0], 0.0)]
    up = [(x, y0 + dy + 0.13 * (1 - (x - x0) / (TIP[0] - x0))) for x, dy in way]
    down = [(x, y0 + dy - 0.13 * (1 - (x - x0) / (TIP[0] - x0))) for x, dy in way]
    c.polygon(up + down[::-1], color="ink", width=1.0, fill="ink", layer=MARK)
    for x in (1.35, 2.85, 4.35):
        arrow(c, (x, y0 + 0.95), (x, y0 + 0.28), "ink", 1.6)
        arrow(c, (x, y0 - 0.95), (x, y0 - 0.28), "ink", 1.6)
    say(c, 2.3, 0.85, "changed, and larger", color=COLD)
    say(c, 6.9, 0.85, "waiting", color=HOT)
    say(c, 4.35, 6.35, "the crack ends here")
    c.segment((4.95, 6.12), (TIP[0], y0 + 0.12), color="ink", width=0.8, layer=MARK)
    for y, r, ink, name in ((4.9, 0.62, HOT, "before"), (2.45, 0.7, COLD, "after")):
        x = 10.35
        ring = [(x + r * math.cos(math.radians(60 * k + 30)), y + r * math.sin(math.radians(60 * k + 30))) for k in range(6)]
        c.polygon(ring, color="ink", width=1.0, fill=tint(ink, 0.6))
        say(c, 11.75, y, name, pos="right", color=ink)
        if ink == COLD:
            for k in range(6):
                a = math.radians(60 * k)
                arrow(c, (x + 0.68 * math.cos(a), y + 0.68 * math.sin(a)), (x + 1.08 * math.cos(a), y + 1.08 * math.sin(a)), BAD, 1.4)
    say(c, 10.9, 0.85, "one grain", "(growth drawn too large)")
