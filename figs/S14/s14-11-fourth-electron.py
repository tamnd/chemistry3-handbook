"""S14, Chapter 11, fig:gia-fourth-electron. The four outer electrons of a carbon atom in diamond and in graphite."""

import math

from _s14_11 import CARBON, FILL, LINE, LONE, MARK, STRUT, page, step, tint

from chb.figlib import FULL, figure

CLOUD = "#7C3AED"


def shared(c, p, q, colour=MARK, near=True):
    """A line with the electron of the atom at p on it, and the electron of the neighbour as a ring."""
    c.segment(p, q, color=LINE, width=2.0)
    for t, own in ((0.43, True), (0.6, False)):
        m = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
        c.circle(m, 0.1, n=36, fill=colour if own else "white", color=colour, width=1.1)


@figure("s14-11-fourth-electron", size=(FULL, 2.25), kind="particles",
        alt="Left, diamond: a dark atom with four neighbours, and an electron of its own in each of the four bonds. "
            "Right, graphite: a layer seen at an angle. The dark atom has three neighbours and an electron in each of the three bonds. Its fourth electron is in a pale cloud above and below the whole layer.")
def fourth_electron(c):
    page(c, FULL, 2.25)
    q = (2.75, 3.1)
    ends = [step(q, a, r) for a, r in ((90, 1.65), (200, 1.75), (335, 1.75), (262, 1.35))]
    for e in ends:
        shared(c, q, e)
        c.circle(e, 0.22, n=36, fill=tint(CARBON, 0.45), color="white", width=0.6)
    c.circle(q, 0.26, n=36, fill=CARBON, color="white", width=0.6)
    c.text((2.75, 0.45), STRUT + "diamond: all four in bonds")
    # the layer, seen at an angle: x to the right, y into the paper
    mid = (9.5, 3.0)

    def at(x, y, z=0.0):
        return mid[0] + x + 0.35 * y, mid[1] + 0.27 * y + z

    b, w = 1.35, 1.35 * 3 ** 0.5
    for z in (-0.92, 0.92):
        ring = [at(3.05 * math.cos(t) * (1 - 0.04 * math.cos(4 * t)), 1.95 * math.sin(t), z) for t in (2 * math.pi * k / 90 for k in range(90))]
        c.polygon(ring, fill=tint(CLOUD, 0.8), color=CLOUD, width=0.7, layer=FILL)
    own = at(0, 0)
    near = [(0.0, b), (w / 2, -b / 2), (-w / 2, -b / 2)]
    for x, y in near:
        for dx, dy in ((w / 2, b / 2), (-w / 2, b / 2), (0, -b)) if (x, y) != (0.0, b) else ((w / 2, b / 2), (-w / 2, b / 2)):
            f = (x + dx, y + dy)
            if abs(f[0]) + abs(f[1]) > 0.01:
                c.segment(at(x, y), at(x + 0.55 * dx, y + 0.55 * dy), color=LINE, width=2.0)
    for x, y in near:
        shared(c, own, at(x, y))
        c.circle(at(x, y), 0.22, n=36, fill=tint(CARBON, 0.45), color="white", width=0.6)
    c.circle(own, 0.26, n=36, fill=CARBON, color="white", width=0.6)
    e = at(0.9, 0.6, 0.92)
    c.circle(e, 0.1, n=36, fill=LONE, color=LONE, width=1.1)
    c.segment((e[0] + 0.08, e[1] + 0.12), (11.4, 5.0), color=LONE, width=0.7)
    c.text((11.4, 5.25), STRUT + "the fourth electron", color=LONE)
    c.text((9.5, 0.45), STRUT + "graphite: three in bonds, one in the cloud")
