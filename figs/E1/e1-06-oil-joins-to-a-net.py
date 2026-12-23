"""E1, Chapter 6, fig:pan-net. Three chains of an oil that sets: before oxygen came, and tied together by three sorts of bridges.

Each piece has 12 carbon atoms and, before, two double bonds with one CH2 between them, as in linoleic acid. After the first bridge the
two double bonds stand side by side; where a chain carries three bridges, one double bond is left.
"""

from _e1 import page
from _e1_06 import MARK, OXYGEN, oxygen, polar

from chb.figlib import FILL, FULL, figure

INK, L = "ink", 0.46


def carbon(c, pts, double=()):
    """The zigzag, with a second line inside at each bond of `double` (the number of its first corner)."""
    c.path(pts, color=INK, width=1.3, layer=FILL)
    for i in double:
        a, b = pts[i], pts[i + 1]
        before, after = pts[i - 1], pts[i + 2]
        mid = ((before[0] + after[0]) / 2 - (a[0] + b[0]) / 2, (before[1] + after[1]) / 2 - (a[1] + b[1]) / 2)
        n = (-(b[1] - a[1]) / L, (b[0] - a[0]) / L)
        s = 0.09 if mid[0] * n[0] + mid[1] * n[1] > 0 else -0.09
        t = 0.13
        c.segment((a[0] + t * (b[0] - a[0]) + s * n[0], a[1] + t * (b[1] - a[1]) + s * n[1]),
                  (b[0] - t * (b[0] - a[0]) + s * n[0], b[1] - t * (b[1] - a[1]) + s * n[1]), color=INK, width=1.3, layer=FILL)


def walk(p, angles):
    pts = [p]
    for a in angles:
        pts.append(polar(pts[-1], a, L))
    return pts


def bridge(c, p, q, atoms):
    """A bond from p to q with `atoms` oxygen atoms on it, set a little to the left and to the right."""
    pts = [p]
    for k in range(atoms):
        f = (k + 1) / (atoms + 1)
        pts.append((p[0] + f * (q[0] - p[0]) + (0.13 if k % 2 == 0 else -0.13), p[1] + f * (q[1] - p[1])))
    pts.append(q)
    c.path(pts, color=OXYGEN if atoms else "#B45309", width=1.9, layer=FILL)
    for o in pts[1:-1]:
        c.circle(o, 0.1, fill=OXYGEN, color=OXYGEN, width=0.3, layer=MARK)


@figure("e1-06-oil-joins-to-a-net", size=(FULL, 2.3), kind="particles",
        alt="Left three separate bent chains of carbon, each with two double bonds. Three molecules of oxygen, each a pair of red balls, come between them. "
            "Right the three chains are stretched and tied to each other: the upper two by a bridge of two oxygen atoms and by a bridge of one, the lower "
            "two by a bond from carbon to carbon. A dashed line leads from the upper chain to a further one.")
def net(c):
    page(c, FULL, 2.3)
    cis = [30, -30, 30, -30, -90, -30, 30, 90, 30, -30, 30]
    for x, y in ((0.3, 4.7), (0.75, 3.35), (0.3, 2.0)):
        carbon(c, walk((x, y), cis), (3, 6))
    for p, a in (((2.85, 5.15), 20), ((4.75, 3.55), 65), ((0.6, 2.75), 110)):
        oxygen(c, p, a, 0.13)
    c.text((3.35, 5.15), "oxygen from the air", pos="right", gap=0)
    c.arrow((5.6, 3.0), (6.5, 3.0), color="mutedtext", width=1.1)
    up, down, dx, x0 = [30, -30] * 6, [-30, 30] * 6, 0.866 * L, 7.6
    # corners 3, 4 and 7 of the upper two chains carry bridges; a corner that points to the neighbour carries it
    top = walk((x0, 4.6), down[:11])
    mid = walk((x0, 3.35), up[:11])
    carbon(c, top, (5,))
    carbon(c, mid, (5,))
    bridge(c, mid[3], top[3], 2)
    bridge(c, mid[7], top[7], 1)
    low = walk((mid[4][0] - 3 * dx, mid[4][1] - 0.62 - 0.5 * L), up[:11])
    carbon(c, low, (4, 6))
    bridge(c, low[3], mid[4], 0)
    c.segment(top[4], (top[4][0], top[4][1] + 0.7), color="mutedtext", width=1.1, dash="densely dashed")
    c.text((top[4][0] + 0.15, top[4][1] + 0.62), "to the next chain", pos="right", gap=0)
    for x, y, atoms, words in ((6.75, 1.35, 2, "two oxygen atoms"), (10.35, 1.35, 1, "one oxygen atom"), (6.75, 0.85, 0, "a bond from carbon to carbon")):
        c.segment((x, y), (x + 0.6, y), color=OXYGEN if atoms else "#B45309", width=1.9, layer=FILL)
        for k in range(atoms):
            c.circle((x + 0.6 * (k + 1) / (atoms + 1), y), 0.1, fill=OXYGEN, color=OXYGEN, width=0.3, layer=MARK)
        c.text((x + 0.75, y), words, pos="right", gap=0)
    c.text((2.6, 0.25), "an oil: each chain can leave", pos="center")
    c.text((9.9, 0.25), "a net: no chain can leave", pos="center")
