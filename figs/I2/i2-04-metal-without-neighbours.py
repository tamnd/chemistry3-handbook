"""I2, Chapter 4, fig:cfs-free. Five orbitals of a free ion with one energy."""

from _i2_04 import FIVE, GREY, cloud, d, page

from chb.figlib import FULL, figure


@figure("i2-04-metal-without-neighbours", size=(FULL, 1.75), aspect="auto", kind="energy-profile",
        alt="Five short lines at one height, each with the small picture of its cloud above it. An arrow at the left says energy. All five have the same energy.")
def metal_without_neighbours(c):
    page(c, FULL, 1.75)
    c.arrow((0.7, 0.5), (0.7, 4.1), width=1.0)
    c.text((0.35, 4.3), "energy", pos="right", gap=0)
    for k, name in enumerate(FIVE):
        x = 2.7 + 2.35 * k
        cloud(c, (x, 2.75), name, 0.78, hue=GREY, axes=0)
        c.segment((x - 0.75, 1.35), (x + 0.75, 1.35), color=GREY, width=2.2)
        c.text((x, 0.75), r"\strut " + d(name), gap=0)
