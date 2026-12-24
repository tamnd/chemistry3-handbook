"""I2, Chapter 4, fig:cfs-five-clouds. The five d orbitals in space, all seen from the same side."""

from _i2_04 import FIVE, GREY, cloud, d, page

from chb.figlib import FULL, figure


@figure("i2-04-five-clouds-in-space", size=(FULL, 1.65), aspect="auto", kind="orbital",
        alt="Five clouds in a row, each on three axes x, y and z. The first has a long lobe up, one down and a ring round the middle. The other "
            "four are clover leaves of four lobes: one with its lobes on the axes x and y, and three with their lobes between two axes.")
def five_clouds_in_space(c):
    page(c, FULL, 1.65)
    for k, name in enumerate(FIVE):
        o = (1.42 + 2.65 * k, 2.4)
        cloud(c, o, name, 0.95, hue=GREY, axes=1.45, letters=True)
        c.text((o[0], 0.55), r"\strut " + d(name), gap=0)
