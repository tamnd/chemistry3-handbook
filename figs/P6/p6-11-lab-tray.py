"""P6, Chapter 11, fig:rdf-lab-tray. The bead way of the lab, from above and from the side."""

from _p6_11 import BACK, FILL, FULL, GREY, SMALL, STORE, TRAYS, WAY, page, random, rect, tint, tray, words

from chb.figlib import figure


@figure("p6-11-lab-tray", size=(FULL, 2.8), kind="apparatus",
        alt="Left: a square tray with an edge, seen from above, with one layer of beads on a cloth. Right: the same tray from "
            "the side, flat on the cloth on a table. Beads lie in it in one layer. A hand-held camera is straight over it, "
            "and a dashed line leads from the camera to the middle of the tray.")
def fig(c):
    page(c, FULL, 2.8)
    rect(c, 0.5, 1.0, 6.3, 6.6, color=GREY, width=0.8, fill=STORE, k=0.88, layer=BACK)
    rect(c, 0.95, 1.35, 5.85, 6.25, width=1.4, fill="white", k=0, layer=BACK)
    rect(c, 1.07, 1.47, 5.73, 6.13, width=0.8, layer=BACK)
    tray(c, 1.07, 1.47, 4.66 / 120, TRAYS["walls-3"], (0, 0, 120, 120), edge=False, light=0.6)
    words(c, 3.4, 0.5, "from above")
    c.segment((7.3, 1.5), (13.1, 1.5), width=1.6)
    rect(c, 7.7, 1.5, 12.7, 1.62, color=GREY, width=0.8, fill=STORE, k=0.7)
    c.path([(8.1, 2.45), (8.1, 1.66), (12.3, 1.66), (12.3, 2.45)], width=1.8)
    rnd, x = random.Random(4), 8.27
    while x < 12.15:
        c.circle((x, 1.8), 0.1, color=WAY, width=0.7, fill=tint(WAY, 0.6), layer=FILL)
        x += 0.2 + rnd.expovariate(7)
    c.segment((10.2, 2.1), (10.2, 5.2), color=GREY, width=1.0, dash="dashed")
    rect(c, 9.5, 5.3, 10.9, 5.8, width=1.4, fill=STORE, k=0.7)
    c.path([(9.95, 5.3), (9.95, 5.12), (10.45, 5.12), (10.45, 5.3)], width=1.4)
    words(c, 11.1, 5.55, "camera", pos="right")
    words(c, 12.45, 2.15, "edge,", pos="right", size=SMALL)
    words(c, 12.45, 1.85, "2 cm", pos="right", size=SMALL)
    words(c, 10.3, 3.7, "straight down", pos="right", size=SMALL)
    words(c, 10.2, 1.15, "cloth on a level table", size=SMALL)
    words(c, 10.2, 0.5, "from the side")
