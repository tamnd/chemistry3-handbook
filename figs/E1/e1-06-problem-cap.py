"""E1, Chapter 6, fig:pan-problem-cap. A drop as a piece of a ball, with the lines that lead from its width and its height to its angle."""

import math

from _e1 import WATER, page
from _e1_06 import CHROME, STEEL, polar, quad, tint

from chb.figlib import FILL, MARK, figure

THETA, R = 55, 3.1
WIDE = 4.5                                       # inches, 0.85 of the text


@figure("e1-06-problem-cap", size=(WIDE, 2.35), kind="drawing",
        alt="A flat drop from the side as a piece of a circle. The middle of the circle M lies below the floor. Lines of the length r go from M to the top of the drop and to its right edge. "
            "The height of the drop is h, and half of its width is w over 2. The angle at the edge between the floor and the drop is theta.")
def cap(c):
    page(c, WIDE, 2.35)
    x, t = 5.0, math.radians(THETA)
    y = 3.55                                                              # the floor
    m = (x, y - R * math.cos(t))
    e, top = (x + R * math.sin(t), y), (x, m[1] + R)
    quad(c, 0.6, y - 0.12, 9.6, y, color=None, fill=tint(STEEL, 0.5), layer=FILL)
    pts = [(m[0] + R * math.sin(t * k / 40), m[1] + R * math.cos(t * k / 40)) for k in range(-40, 41)]
    c.path(pts, closed=True, color=WATER, width=1.2, fill=tint(WATER, 0.78), layer=FILL)
    ring = [(m[0] + R * math.sin(a), m[1] + R * math.cos(a)) for a in [t + (2 * math.pi - 2 * t) * k / 80 for k in range(81)]]
    c.path([p for p in ring if p[1] > 0.7 and p[0] > x], color="mutedtext", width=0.6, dash="dotted")
    c.path([p for p in ring if p[1] > 0.7 and p[0] < x], color="mutedtext", width=0.6, dash="dotted")
    c.segment(m, top, color="ink", width=0.9, layer=MARK)
    c.segment(m, e, color="ink", width=0.9, layer=MARK)
    c.segment((x, y), e, color="ink", width=1.4, layer=MARK)
    c.segment(e, polar(e, 180 - THETA, 1.9), color=CHROME, width=1.2, layer=MARK)
    c.path([polar(e, 180 - THETA + THETA * k / 30, 0.7) for k in range(31)], color=CHROME, width=1.3, layer=MARK)
    c.circle(m, 0.05, fill="ink", color="ink", width=0.4)
    c.label((m[0] - 0.25, m[1]), "M", pos="center", math=True)
    c.label((x - 0.22, y + (top[1] - y) / 2), "h", pos="center", math=True)
    c.label((x + 0.85, y + 0.26), "w/2", pos="center", math=True)
    c.label((x + 1.55, m[1] + 0.75), "r", pos="center", math=True)
    c.label((e[0] - 0.95, y + 0.4), r"\theta", pos="center", math=True)
