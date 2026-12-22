"""F2, Chapter 3, fig:eha-lab-hoods-two. The paper lab: hoods G to J."""

from _f2_03 import AIR, GOOD, LIQUID, SKIN, air, head, place, spline, vapour
from _f2_03_hoods import scene

from chb.figlib import FULL, figure, tint


@figure("f2-03-lab-hoods-two", size=(FULL, 3.35), kind="drawing",
        alt="Four hoods from the side. G: a second person walks past behind the first one, with an arrow, and vapour comes out at the opening. H: a strip of tissue hangs straight "
            "down from the edge of the sash, and vapour is in the opening. I: the arm comes out fast, with a long arrow, and dots of vapour follow the hand. J: nobody is there, "
            "the sash is down, and an open dish stands inside; its vapour goes up the duct.")
def two(c):
    c.view(0, 13.4, 0, 8.47)
    s = 0.72
    g, h, i, j = (3.0, 4.75), (9.7, 4.75), (3.0, 0.3), (9.7, 0.3)
    # G: somebody walks past
    x = 0.62
    head(c, (x, g[1] + 2.0), 0.36)
    c.polygon([(x - 0.42, g[1] - 0.1), (x + 0.36, g[1] - 0.1), (x + 0.34, g[1] + 1.3), (x + 0.16, g[1] + 1.55), (x - 0.24, g[1] + 1.55), (x - 0.42, g[1] + 1.25)], fill=tint(SKIN, 0.75), width=0.9)
    c.segment((x - 0.4, g[1] + 2.9), (x + 1.6, g[1] + 2.9), width=1.6, arrow="->")
    scene(c, g, s, "", work=1.2, out=True)
    c.text((0.05, g[1] + 3.35), "G", pos="right", gap=0)
    # H: the strip hangs
    scene(c, h, s, "H", work=1.2, out=True)
    c.path(place(spline([(0.09, 1.66), (0.11, 1.3), (0.07, 0.85)], 8), h, s), color=GOOD, width=3.0)
    # I: a fast arm
    scene(c, i, s, "I", work=1.75)
    vapour(c, i, [(0.95, 0.62), (0.7, 0.5), (0.4, 0.42), (0.1, 0.55), (-0.2, 0.38), (-0.5, 0.55), (-0.35, 0.8)], r=0.05)
    air(c, i, s, [(1.0, 0.5), (0.55, 0.32), (0.1, 0.55), (-0.45, 0.35), (-0.7, 0.62)], colour=LIQUID, width=1.0)
    c.segment((i[0] + 1.75 * s, i[1] + 1.45 * s), (i[0] + 0.25 * s, i[1] + 1.45 * s), color=LIQUID, width=1.7, arrow="->")
    # J: the dish that is left
    scene(c, j, s, "J", sash=0.22, who=False, liquid=False)
    c.polygon(place([(0.9, 0.05), (1.9, 0.05), (1.98, 0.3), (0.82, 0.3)], j, s), fill=tint(LIQUID, 0.55), width=0.9)
    vapour(c, (j[0] + 1.4 * s, j[1] + 0.3 * s), [(-0.2, 0.12), (0.1, 0.2), (0.3, 0.1), (0.45, 0.4), (0.2, 0.55), (0.65, 0.3)], r=0.05)
    air(c, j, s, [(2.3, 0.6), (2.75, 0.3), (2.92, 1.2), (2.9, 2.6), (2.7, 4.2), (2.55, 4.85)], colour=AIR)
