"""P2, Chapter 12, fig:cor-where-the-metal-goes. The iron under the drop at the start and at the end."""

from _p2_12 import IRON, crumbs

from chb.figlib import WIDE, figure, tint


@figure("p2-12-where-the-metal-goes", size=(WIDE, 1.75), kind="drawing",
        alt="A section through the iron after the drop has gone, with the depth drawn much too large. In the middle there "
            "is a pit below the old surface. On both sides of the pit a heap of rust stands on iron that is still whole. "
            "Farther out, at the old rim of the drop, the surface is as it was.")
def where(c):
    n, w, d = 40, 1.7, 0.75
    pit = [(-w + 2 * w * i / n, -d * (1 - (2 * i / n - 1) ** 2)) for i in range(n + 1)]
    c.path([(-5.5, 0), *pit, (5.5, 0), (5.5, -1.7), (-5.5, -1.7)], closed=True, width=0.8, fill=tint(IRON, 0.5))
    c.segment((-5.5, 0), (5.5, 0), color="ink", width=0.8, dash="dashed")
    for s in (-1, 1):
        crumbs(c, 2.5 * s - 0.85, 2.5 * s + 0.85, 0, 0.6, n=110, seed=8 + s)
        c.text((4.5 * s, 0.35), "rim")
        c.text((2.5 * s, 1.1), "rust")
    c.text((0, 0.35), "pit")
    c.text((0, -1.25), "iron")
