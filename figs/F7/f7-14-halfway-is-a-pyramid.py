"""F7, Chapter 14, fig:flx-halfway. The shape halfway from the side and from above, with the axis of its four-fold turn."""

from _f7_14 import RING, TURN, berry, five, mark, page, spot3, upright

from chb.figlib import FULL, figure


@figure("f7-14-halfway-is-a-pyramid", size=(FULL, 2.9), kind="molecule-3d",
        alt="The shape halfway, twice. From the side: atom 3 stands at the top of a pyramid on a square of 1, 4, 2 and 5, and the phosphorus atom is a little above the square. An axis with a filled square runs through the top. Each of the four bonds makes an angle of 105 degrees with the bond at the top. From above: the four atoms are the corners of a square, and the turn by 90 degrees carries each to the next one.")
def pyramid(c):
    page(c, FULL, 2.9)
    shape = upright(berry(0.5))
    v = (24, 16, 1.25, (3.2, 3.55))
    line = []
    for lo, hi in ((-2.0, -0.4), (0.4, RING - 0.3), (RING + 0.3, 2.1)):
        for k in range(8):
            (p, z), (q, w) = (spot3((0, 0, lo + (hi - lo) * n / 8), v) for n in (k, k + 1))
            line.append(((z + w) / 2, lambda p=p, q=q: c.segment(p, q, color=TURN, width=1.3)))
    p, z = spot3((0, 0, 2.25), v)
    line.append((z, lambda p=p: mark(c, p, 4)))
    five(c, v, places=shape, pivot=True, r=0.31, more=line)
    five(c, (0, 90, 1.25, (10.1, 3.75)), places=shape, r=0.31)
    corner = [(10.1 + 1.25 * p[1], 3.75 - 1.25 * p[0]) for p in (shape[k] for k in (0, 4, 1, 3))]
    c.path(corner, closed=True, color="muted", width=0.8, dash="dashed", layer=0)
    c.label((4.35, 4.7), r"105^\circ", pos="center", size="small")
    c.text((3.2, 0.6), "from the side", size="small")
    c.text((10.1, 0.6), "from above", size="small")
    mark(c, (12.7, 6.2), 4, r=0.22)
    c.label((12.7, 5.65), "C_4", pos="center", size="small", color=TURN)
