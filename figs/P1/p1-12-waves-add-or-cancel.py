"""P1, Chapter 12, fig:mag-waves-add-or-cancel. The sum and the difference of two 1s waves at three distances."""

import numpy as np
from _p1_12 import D, DOWN, UP, overlap, wave

from chb.figlib import FULL, figure, tint

WIDE = 4.25                     # cm from one column to the next


@figure("p1-12-waves-add-or-cancel", size=(FULL, 2.9), kind="orbital",
        alt="Six small graphs. In three columns two nuclei come nearer, 300, 200 and 106 pm. In the upper row two waves of "
            "the same sign add, and the cloud fills the place between the nuclei more and more. In the lower row one "
            "wave is turned over, and in the middle between the nuclei the cloud is zero at each distance.")
def waves_add_or_cancel(c):
    c.fixed = 1.0
    s = 0.0078
    xs = np.linspace(-250, 250, 501)
    for i, d in enumerate((300, 200, D)):
        x0 = WIDE * i
        c.text((x0, 1.95), f"{d:.0f} pm apart", pos="center")
        for sign, y0, col in ((1, 0.0, DOWN), (-1, -2.75, UP)):
            a, b = wave(xs, -d / 2), sign * wave(xs, d / 2)
            k = 1 / np.sqrt(2 * (1 + sign * overlap(d)))            # one electron in all
            both = k * (a + b)
            cloud = 1.55 * both ** 2
            pts = [(x0 + s * u, y0 + v) for u, v in zip(xs, cloud, strict=True)]
            c.polygon([(x0 + s * xs[0], y0), *pts, (x0 + s * xs[-1], y0)], fill=tint(col, 0.7), color=None)
            for one in (a, b):
                c.path([(x0 + s * u, y0 + 1.0 * v) for u, v in zip(xs, one, strict=True)], color="muted", width=0.6,
                       dash="dashed")
            c.path([(x0 + s * u, y0 + 1.0 * v) for u, v in zip(xs, both, strict=True)], color=col, width=1.5)
            c.segment((x0 - 1.95, y0), (x0 + 1.95, y0), color="ink", width=0.6)
            for q in (-1, 1):
                c.point((x0 + q * s * d / 2, y0), r=1.8)
            if sign < 0:
                assert abs(float(both[250])) < 1e-12
    c.text((-2.0, 1.3), "sum", pos="right", gap=0, color=DOWN)
    c.text((-2.0, -1.45), "difference", pos="right", gap=0, color=UP)
