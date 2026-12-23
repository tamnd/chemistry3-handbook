"""S13, Chapter 1, fig:ray-shadow. The cross in the tube, seen from the side, and its shadow on the glass, seen from the end."""

import math

from _s13_01 import ELECTRON, FILL, GLOW, IRON, WIDE, cathode, figure, page, tint, tube


def cross(c, x, y, r, w, colour, layer=None):
    pts = [(-w, r), (w, r), (w, w), (r, w), (r, -w), (w, -w), (w, -r), (-w, -r), (-w, -w), (-r, -w), (-r, w), (-w, w)]
    kw = {"layer": layer} if layer else {}
    c.path([(x + p, y + q) for p, q in pts], closed=True, color=colour, width=0.6, fill=colour, **kw)


@figure("s13-01-shadow-of-a-cross", size=(WIDE, 1.75), kind="apparatus",
        alt="Left: a wide tube from the side. Straight blue lines start at the minus plate. Those in the middle stop at a cross, and "
            "the others reach the glass end, which glows green above and below. Right: the round end of the tube from the front, green "
            "with a dark cross in its middle that is larger than the real cross.")
def shadow(c):
    page(c, WIDE, 1.75)
    y = 2.35
    x0, xc = 1.35, 3.9
    end = tube(c, 0.9, y, long=6.3, neck=1.1, belly=1.45, glow=False)
    cathode(c, x0 - 0.11, y, h=0.4)
    mid, r = end - 1.45, 1.45
    for s in (-0.28, -0.23, -0.18, 0.18, 0.23, 0.28, -0.12, -0.04, 0.04, 0.12):
        if abs(s) < 0.15:
            c.segment((x0, y), (xc, y + s * (xc - x0)), color=ELECTRON, width=0.9)
            continue
        t = [q / 200 for q in range(200, 1400) if math.hypot(x0 + q / 200 - mid, s * q / 200) < r - 0.07 or x0 + q / 200 < mid]
        x = max(t)
        c.segment((x0, y), (x0 + x, y + s * x), color=ELECTRON, width=0.9)
    for a0, a1 in ((40, 70), (-70, -40)):
        c.path([(mid + (r - 0.07) * math.cos(math.radians(a)), y + (r - 0.07) * math.sin(math.radians(a))) for a in range(a0, a1 + 1, 3)], color=GLOW, width=3.2)
    c.segment((xc, y - 0.4), (xc, y + 0.4), color="ink", width=2.6)
    c.segment((xc, y - 0.4), (xc, y - 1.1), color="muted", width=0.8)
    c.text((xc, 1.2), "cross", pos="below", gap=2)
    c.circle((8.9, y), 1.45, color="muted", width=1.0, fill=tint(GLOW, 0.45), layer=FILL)
    cross(c, 8.9, y, 0.87, 0.22, tint(IRON, 0.1))
    c.text((3.6, 0.62), "from the side", pos="below", gap=2)
    c.text((8.9, 0.62), "the end, from the front", pos="below", gap=2)
