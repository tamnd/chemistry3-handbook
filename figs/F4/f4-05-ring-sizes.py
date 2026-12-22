"""F4, Chapter 5, fig:ske-ring-sizes. Rings of three to eight carbons as regular polygons."""

import math

from _f4_skel import COUNT, page, ray

from chb.figlib import FULL, figure

B = 0.82
ROOTS = {3: "cyclopropane", 4: "cyclobutane", 5: "cyclopentane", 6: "cyclohexane", 7: "cycloheptane", 8: "cyclooctane"}


def polygon(p, n, bond=B):
    """The corners of a ring of n equal sides, with a corner at the top, or a side at the top if n is even and not 6."""
    r = bond / (2 * math.sin(math.pi / n))
    first = 90 + (180 / n if n in (4, 8) else 0)
    return [ray(p, first + 360 * k / n, r) for k in range(n)]


@figure("f4-05-ring-sizes", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Six rings with equal sides: a triangle, a square, and rings of five, six, seven and eight corners. Below each stand its name, "
            "its formula from C3H6 to C8H16, and the angle at a corner of the drawing: 60, 90, 108, 120, about 129 and 135 degrees.")
def ring_sizes(c):
    page(c, FULL, 1.6)
    for (n, name), x in zip(ROOTS.items(), (1.05, 3.05, 5.2, 7.45, 9.85, 12.35), strict=True):
        c.path(polygon((x, 2.85), n), closed=True, width=1.0)
        angle = 180 - 360 / n
        c.text((x, 1.35), r"\strut\small " + name)
        c.label((x, 0.85), rf"\mathrm{{C_{n}H_{{{2 * n}}}}}", pos="center", color="mutedtext")
        c.text((x, 0.35), rf"\strut {angle:.0f}°", color=COUNT)
