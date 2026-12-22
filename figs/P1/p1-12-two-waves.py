"""P1, Chapter 12, fig:mag-two-waves. One cloud and the two waves that it can have behind it."""

import numpy as np
from _p1_12 import DOWN, UP, wave

from chb.figlib import FULL, figure, tint


@figure("p1-12-two-waves", size=(FULL, 1.75), kind="orbital",
        alt="Two curves on the left. One is a hill with a sharp top at the nucleus, marked plus. The other is the same hill "
            "turned down, marked minus. An arrow, the square, leads from both to one and the same hill on the right, the "
            "cloud.")
def two_waves(c):
    c.fixed = 1.0
    xs = np.linspace(-230, 230, 231)
    s = 0.0095
    for y, sign, col, name in ((1.55, 1, DOWN, "+"), (-1.0, -1, UP, "-")):
        h = sign * 1.25 * wave(xs, 0)
        base = y if sign > 0 else y + 0.9
        c.polygon([(s * a, base + b) for a, b in zip(xs, h, strict=True)], fill=tint(col, 0.75), color=None)
        c.path([(s * a, base + b) for a, b in zip(xs, h, strict=True)], color=col, width=1.4)
        c.segment((-2.4, base), (2.4, base), color="muted", width=0.6)
        c.point((0, base), r=1.8)
        c.label((0.75, base + sign * 0.72), name, color=col, size="Large")
        c.arrow((2.75, base + sign * 0.35), (4.5, 0.72 + sign * 0.3), color="ink", width=1.0)
    c.text((-2.45, 2.2), "the wave", pos="right", gap=0)
    c.text((3.6, 0.72), "square", pos="center")
    h = 1.6 * wave(xs, 0) ** 2
    c.polygon([(7.1 + s * a, 0.0 + b) for a, b in zip(xs, h, strict=True)], fill=tint("ink", 0.8), color=None)
    c.path([(7.1 + s * a, 0.0 + b) for a, b in zip(xs, h, strict=True)], color="ink", width=1.4)
    c.segment((4.7, 0), (9.5, 0), color="muted", width=0.6)
    c.point((7.1, 0), r=1.8)
    c.text((4.9, 2.2), "the cloud, the same for both", pos="right", gap=0)
    c.text((7.1, -0.12), "nucleus", pos="below", gap=3)
