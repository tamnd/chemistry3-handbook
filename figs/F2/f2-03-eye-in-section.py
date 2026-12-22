"""F2, Chapter 3, fig:eha-eye-in-section. The front of an eye in section. A drawing of the order of the parts, not to scale."""

import math

from _f2_03 import GLASS, LIQUID, SKIN, drop, spline

from chb.figlib import WIDE, figure, tint


def arc(x, y, rx, ry, a0, a1, n=40):
    return [(x + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), y + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


@figure("f2-03-eye-in-section", size=(WIDE, 2.9), kind="drawing",
        alt="The front of an eye in section, seen from the side. From the outside to the inside: a drop that comes from the left, a thin film of tears, the clear "
            "cornea, a space with water, the iris with its opening, and the lens. The two lids stand above and below, and they are open.")
def eye(c):
    c.view(0, 10.6, 0, 7.2)
    x, y = 6.4, 3.6
    # the white of the eye and the inside
    c.polygon([*arc(x + 0.9, y, 3.1, 3.05, 130, 180), *arc(x + 0.9, y, 3.1, 3.05, 180, 230), (x + 2.6, y - 2.55), (x + 2.6, y + 2.55)], fill="white", color=None)
    c.path(arc(x + 0.9, y, 3.1, 3.05, 58, 142), width=3.0, color="muted")
    c.path(arc(x + 0.9, y, 3.1, 3.05, 218, 302), width=3.0, color="muted")
    # cornea and tears
    top = (x + 0.9 + 3.1 * math.cos(math.radians(142)), y + 3.05 * math.sin(math.radians(142)))
    r = top[1] - y
    front = [(top[0] - 1.35 * math.cos(math.asin(t)), y + r * t) for t in [1 - i / 20 for i in range(41)]]
    back = [(top[0] - 0.98 * math.cos(math.asin(t)), y + r * t) for t in [-0.94 + 0.047 * i for i in range(41)]]
    c.polygon(front + back, fill=tint(GLASS, 0.6), color=GLASS, width=0.9)
    c.path([(p[0] - 0.14, p[1]) for p in front], color=GLASS, width=1.6)
    # iris and lens
    for s in (1, -1):
        c.polygon([(top[0] + 0.05, y + s * 1.72), (top[0] + 0.2, y + s * 0.62), (top[0] + 0.42, y + s * 0.62), (top[0] + 0.4, y + s * 1.8)], fill=tint(SKIN, 0.2), color=SKIN, width=0.8)
    c.polygon([(top[0] + 1.0 + 0.5 * math.cos(math.radians(a)), y + 1.2 * math.sin(math.radians(a))) for a in range(0, 360, 8)], fill=tint(GLASS, 0.85), width=0.8)
    # lids
    lid = [(1.6, 7.1), (1.9, 6.1), (2.45, 5.35), (2.95, 5.2), (3.3, 5.45), (3.7, 6.1), (4.4, 6.8), (4.6, 7.1)]
    for s in (1, -1):
        pts = [(px + 0.85, y + s * (py - y)) for px, py in spline(lid, 6)]
        c.polygon(pts, fill=tint(SKIN, 0.7), color=SKIN, width=0.9)
        c.path([(3.35, y + s * 1.72), (2.8, y + s * 1.62), (2.35, y + s * 1.85)], width=1.0)
    drop(c, (1.0, y), 0.17, angle=90)
    c.path([(1.35, y), (2.0, y)], color=LIQUID, width=1.1, arrow="->")
    for p, q, words, pos in (((3.44, 4.1), (1.6, 4.85), "tears", "left"), ((3.74, 3.0), (1.6, 2.35), "cornea", "left"), ((4.5, 4.35), (6.7, 5.3), "water", "right"),
                             ((5.02, 2.4), (6.7, 1.9), "iris", "right"), ((6.05, 3.6), (7.1, 3.6), "lens", "right")):
        c.path([p, q], color="muted", width=0.6)
        c.text(q, words, pos=pos, gap=2)
    c.text((3.5, 6.35), "lid", gap=0)
