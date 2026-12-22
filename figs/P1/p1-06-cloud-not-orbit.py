"""P1, Chapter 6, fig:orb-cloud-not-orbit. Bohr's circle and the cloud of 1s on one scale."""

import math

from _p1_06 import A0, NEG, page, speckle
from _p1_06c import WALL, one_s

from chb.figlib import WIDE, figure

RUN = one_s(3000)


@figure("p1-06-cloud-not-orbit", size=(WIDE, 2.2), kind="orbital",
        alt="On the left the picture of Bohr: a nucleus, one circle of 53 picometres and the electron as a ball on it. On the "
            "right the cloud on the same scale, with the same circle dashed in it. Dots lie inside the circle and far "
            "outside it.")
def cloud_not_orbit(c):
    page(c, 10.7, 5.3)
    s, a, b = 2.3 / 230, (2.7, 2.9), (7.9, 2.9)
    c.circle(a, s * A0, color="ink", width=1.0)
    c.circle((a[0] + s * A0 * math.cos(0.7), a[1] + s * A0 * math.sin(0.7)), 0.09, color=None, fill=NEG)
    speckle(c, ((b[0] + s * x, b[1] + s * y) for x, y, _ in RUN if math.hypot(x, y) < 236), size=0.8)
    c.circle(b, s * A0, color="ink", width=1.4, dash="dashed", layer=3)
    for o in (a, b):
        c.circle(o, 0.055, color=None, fill=WALL, layer=3)
    c.text((a[0], a[1] - s * A0), "always 53 pm", pos="below", gap=5, size="footnotesize")
    c.text((a[0], 0.2), "the orbit of 1913", pos="center", gap=0)
    c.text((b[0], 0.2), "the cloud of 1s", pos="center", gap=0)
