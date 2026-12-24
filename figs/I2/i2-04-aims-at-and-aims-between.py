"""I2, Chapter 4, fig:cfs-aims. One cloud of each kind in the plane of four charges, seen from above."""

from _i2_04 import AIMS, BETWEEN, RING, cloud, d, page

from chb.figlib import FULL, figure


@figure("i2-04-aims-at-and-aims-between", size=(FULL, 2.35), aspect="auto", kind="orbital",
        alt="Two clover leaves from above, each with four minus charges on the axes x and y. On the left the four lobes point straight at the "
            "charges. On the right the leaf is turned by 45 degrees and its lobes point into the gaps between the charges.")
def aims_at_and_aims_between(c):
    page(c, FULL, 2.35)
    for x, name, hue, words in ((3.4, "x2-y2", AIMS, "aims at the charges"), (10.0, "xy", BETWEEN, "aims between them")):
        cloud(c, (x, 3.45), name, 1.45, turn=-90, tilt=90, charges=RING, reach=1.28, letters=False, axes=1.15, r=0.24)
        c.text((x, 0.95), r"\strut " + d(name), gap=0)
        c.text((x, 0.4), r"\strut " + words, gap=0, color=hue)
