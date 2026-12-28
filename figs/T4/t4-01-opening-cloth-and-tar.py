"""T4, Chapter 1, opening. A barrel of tar and a silk cloth, and the ring that is in both."""

from _t4_01 import FULL, GREY, MAUVE, TAR, barrel, cloth, figure, page, ring, words

COLOURS = "real"
H = 2.75


@figure("t4-01-opening-cloth-and-tar", size=(FULL, H), kind="drawing",
        alt="On the left a wooden barrel, black tar runs over its rim. On the right a violet silk cloth hangs in folds from a rod. Between them stands a benzene ring, and a thin line leads from the ring to each of the two.")
def way(c):
    page(c, FULL, H)
    barrel(c, 2.3, 1.45, 4.0)
    words(c, 2.3, 0.75, ["coal tar", "a great nuisance"])
    cloth(c, 9.3, 1.6, 3.5, 4.4)
    words(c, 11.05, 0.75, ["mauve on silk, 1859", "a fever"])
    c.path([(3.0, 4.4), (5.7, 3.9)], color=TAR, width=1.0, dash="dashed")
    c.path([(9.6, 4.3), (7.35, 3.9)], color=MAUVE, width=1.0, dash="dashed")
    c.circle((3.0, 4.4), 0.12, color="#ffffff", width=1.2)
    c.circle((9.6, 4.3), 0.12, color="#ffffff", width=1.2)
    ring(c, 6.52, 3.9, 0.72, width=1.5)
    words(c, 6.52, 2.35, ["the same ring", "of six carbon atoms"], colour=GREY)
