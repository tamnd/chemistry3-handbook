"""F2, Chapter 3, fig:eha-lab-hoods-two. The paper lab: hoods G to J."""

from _f2_03 import GOOD, LIQUID, STEEL, head, place, spline, vapour
from _f2_03_hoods import VAPOUR, scene

from chb.figlib import FULL, figure, tint


@figure("f2-03-lab-hoods-two", size=(FULL, 3.35), kind="drawing",
        alt="Four hoods from the side. G: a second person walks past behind the first one, with an arrow. H: a strip of tissue hangs straight "
            "down from the edge of the sash. I: the arm comes out fast, with a long arrow. J: nobody is there, "
            "the sash is down, and an open dish stands inside.")
def two(c):
    c.view(0, 13.4, 0, 8.47)
    s = 0.72
    g, h, i, j = (3.0, 4.75), (9.7, 4.75), (3.0, 0.3), (9.7, 0.3)
    # G: somebody walks past
    x = 0.62
    head(c, (x, g[1] + 2.0), 0.36)
    c.polygon([(x - 0.42, g[1] - 0.1), (x + 0.36, g[1] - 0.1), (x + 0.34, g[1] + 1.3), (x + 0.16, g[1] + 1.55), (x - 0.24, g[1] + 1.55), (x - 0.42, g[1] + 1.25)], fill=tint(STEEL, 0.6), width=0.9)
    c.segment((x - 0.4, g[1] + 2.9), (x + 1.6, g[1] + 2.9), width=1.6, arrow="->")
    scene(c, g, s, "", work=1.2)
    c.text((0.05, g[1] + 3.35), "G", pos="right", gap=0)
    # H: the strip hangs
    scene(c, h, s, "H", work=1.2)
    c.path(place(spline([(0.09, 1.66), (0.11, 1.3), (0.07, 0.85)], 8), h, s), color=GOOD, width=3.0)
    # I: a fast arm
    scene(c, i, s, "I", work=1.75)
    c.segment((i[0] + 1.75 * s, i[1] + 1.45 * s), (i[0] + 0.25 * s, i[1] + 1.45 * s), width=1.7, arrow="->")
    # J: the dish that is left
    scene(c, j, s, "J", sash=0.22, who=False, liquid=False)
    c.polygon(place([(0.9, 0.05), (1.9, 0.05), (1.98, 0.3), (0.82, 0.3)], j, s), fill=tint(LIQUID, 0.55), width=0.9)
    vapour(c, (j[0] + 1.4 * s, j[1] + 0.34 * s), [(u * s, v * s) for u, v in VAPOUR], r=0.05)
