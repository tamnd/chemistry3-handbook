"""I2, Chapter 4, fig:cfs-paper-clouds. The two paper clouds and the sheet with four charges of the paper lab."""

from _i2_04 import GREY, RING, charge, cloud, page, panel

from chb.figlib import FULL, figure


@figure("i2-04-paper-clouds", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Three pieces of paper. First a clover leaf with four lobes. Second a cloud with a long lobe up and one down and a short bar across the middle. Third a "
            "sheet with two lines that cross at right angles and four charges on them at the same distance from the middle.")
def paper_clouds(c):
    page(c, FULL, 2.2)
    for k, title in enumerate(("cloud 1: the clover leaf", "cloud 2: two lobes and a ring", "sheet 1: the octahedron")):
        panel(c, 0.1 + 4.45 * k, 0.1, 4.4 + 4.45 * k, 5.45, title)
    cloud(c, (2.25, 2.55), "x2-y2", 1.6, turn=-90, tilt=90, hue=GREY, axes=0, metal=0.05)
    cloud(c, (6.7, 2.55), "z2", 1.6, turn=0, tilt=0, hue=GREY, axes=0, metal=0.05)
    o = (11.15, 2.55)
    for u, v in ((1, 0), (0, 1)):
        c.segment((o[0] - 1.95 * u, o[1] - 1.95 * v), (o[0] + 1.95 * u, o[1] + 1.95 * v), color="muted", width=0.8)
    c.circle(o, 0.07, fill="ink", color="ink", width=0.5)
    for p in RING:
        charge(c, (o[0] + 1.75 * p[0], o[1] + 1.75 * p[1]), 0.24)
