"""I2, Chapter 4, fig:cfs-check-sort. Four charges that stand between the axes x and y: the axes were laid in another way."""

from _i2_04 import GREY, H, cloud, d, page

from chb.figlib import FULL, figure

TURNED = ((H, H, 0), (-H, H, 0), (-H, -H, 0), (H, -H, 0))


@figure("i2-04-check-sort-two", size=(FULL, 2.2), aspect="auto", kind="orbital",
        alt="Two clover leaves from above with four charges. The charges stand on the two diagonals between the axes x and y. The left leaf "
            "has its lobes on the axes, the right one has its lobes on the diagonals.")
def check_sort_two(c):
    page(c, FULL, 2.2)
    for x, name in ((3.4, "x2-y2"), (10.0, "xy")):
        cloud(c, (x, 3.2), name, 1.4, turn=-90, tilt=90, hue=GREY, charges=TURNED, reach=1.28, axes=1.25, letters=True, r=0.24)
        c.text((x, 0.5), r"\strut " + d(name), gap=0)
