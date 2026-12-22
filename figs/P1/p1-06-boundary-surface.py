"""P1, Chapter 6, fig:orb-boundary-surface. The dots of 1s inside and outside a ball of 141 pm, and the ball as books draw it."""

import math

from _p1_06 import SHADE, page, speckle
from _p1_06b import BROWN
from _p1_06c import WALL, inside, one_s

from chb.figlib import BACK, WIDE, figure

R = 140.8
RUN = one_s(4000)[2000:]
OUT = [p for p in RUN if math.dist(p, (0, 0, 0)) > R]
assert abs(len(OUT) / len(RUN) - (1 - inside(R))) < 0.015, len(OUT)


@figure("p1-06-boundary-surface", size=(WIDE, 2.35), kind="orbital",
        alt="On the left a cloud of 2000 dots with a circle for a ball of 141 picometres. The dots of the electron outside the "
            "ball, one in ten, are brown. A few of them seem to lie inside the circle because they are in front of the ball "
            "or behind it. On the right the same ball with a smooth skin, as books draw it, and no dots.")
def boundary(c):
    page(c, 10.7, 5.6)
    s, a, b = 2.35 / 260, (2.9, 3.0), (8.2, 3.0)
    keep = [p for p in RUN if math.hypot(p[0], p[1]) < 285 and abs(p[1]) < 270]
    speckle(c, ((a[0] + s * p[0], a[1] + s * p[1]) for p in keep if math.dist(p, (0, 0, 0)) <= R), size=0.9)
    speckle(c, ((a[0] + s * p[0], a[1] + s * p[1]) for p in keep if math.dist(p, (0, 0, 0)) > R), colour=BROWN, size=1.3, layer=3)
    c.circle(a, s * R, color="ink", width=0.9)
    c.circle(a, 0.04, color=None, fill=WALL)
    for k in range(12):
        q = k / 12
        c.circle((b[0] - 0.35 * q * s * R, b[1] + 0.35 * q * s * R), s * R * (1 - 0.9 * q),
                 color=None, fill=f"#{int(120 + 100 * q):02X}{int(158 + 78 * q):02X}{int(205 + 42 * q):02X}", layer=BACK)
    c.circle(b, s * R, color=SHADE, width=0.7)
    c.text((a[0], 0.25), "the dots, one in ten is outside", pos="center", gap=0, size="footnotesize")
    c.text((b[0], 0.25), "the ball that holds 90 percent", pos="center", gap=0, size="footnotesize")
    c.arrow(b, (b[0] + s * R, b[1]), color="ink", width=0.8)
    c.text((b[0] + s * R / 2, b[1]), "141 pm", pos="above", gap=2, size="footnotesize")
