"""F7, Chapter 9, fig:see-how-large. Two allowed products of bells, a large one and a tiny one."""

import math

from _f7 import page
from _f7_09 import MORE, tint

from chb.figlib import FULL, figure


def bell(x, at):
    return math.exp(-((x - at) ** 2))


def share(gap):
    """The integral of the product of two bells at this distance, against the same bells on one place."""
    n = 4000
    add = sum(bell(-8 + 16 * k / n, -gap / 2) * bell(-8 + 16 * k / n, gap / 2) for k in range(n)) * 16 / n
    return add / math.sqrt(math.pi / 2)


@figure("f7-09-zero-but-how-large", size=(FULL, 2.2), kind="graph",
        alt="Two graphs, each with two bells. On the left the bells lie almost on each other, and the filled product under them is nearly as large as a bell. On the right they stand far apart, and the filled product between them is hardly to be seen.")
def bells(c):
    page(c, FULL, 2.2)
    for x0, gap in ((3.4, 0.5), (10.1, 3.4)):
        y0, xs = 1.6, [-3.6 + 7.2 * k / 160 for k in range(161)]
        sx, sy = 0.78, 2.7
        c.path([(x0 + sx * xs[0], y0)] + [(x0 + sx * x, y0 + sy * bell(x, -gap / 2) * bell(x, gap / 2)) for x in xs] + [(x0 + sx * xs[-1], y0)], closed=True,
               color=None, fill=tint(MORE, 0.45))
        for s, dash in ((-1, "solid"), (1, "dashed")):
            c.path([(x0 + sx * x, y0 + sy * bell(x, s * gap / 2)) for x in xs], width=1.8, dash=dash)
        c.segment((x0 - 2.95, y0), (x0 + 2.95, y0), width=1.0)
        v = share(gap)
        assert abs(v - math.exp(-gap * gap / 2)) < 1e-6
        c.text((x0, 5.2), "both are allowed by symmetry", size="small", color="mutedtext")
        c.text((x0, 1.0), "area under the product:", size="small")
        c.text((x0, 0.45), f"{v:.2f}" if v > 0.1 else f"{v:.3f}")
