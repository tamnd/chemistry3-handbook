"""I2, Chapter 4, fig:cfs-sorted. The five clouds with six charges on two shelves."""

from _i2_04 import AIMS, BETWEEN, SIX, cloud, d, page

from chb.figlib import FULL, figure


@figure("i2-04-sorted-two-and-three", size=(FULL, 3.6), aspect="auto", kind="orbital",
        alt="Two shelves. On the upper one stand two clouds, z squared and x squared minus y squared, whose lobes point at some of the six charges round "
            "them. On the lower one stand the three clouds xy, xz and yz, whose lobes point between the charges.")
def sorted_two_and_three(c):
    page(c, FULL, 3.6)
    for y, names, hue, words, sign in ((6.75, ("z2", "x2-y2"), AIMS, "aim at charges", r"\mathrm{e_g}"),
                                       (2.35, ("xy", "xz", "yz"), BETWEEN, "aim between", r"\mathrm{t_{2g}}")):
        first = 7.4 - 1.85 * (len(names) - 1)
        for k, name in enumerate(names):
            o = (first + 3.7 * k, y)
            cloud(c, o, name, 1.1, charges=SIX, axes=0, r=0.18, reach=1.32)
            c.text((o[0] + 1.35, y - 1.2), r"\strut " + d(name), gap=0)
        c.segment((1.9, y - 1.85), (13.2, y - 1.85), color=hue, width=2.2)
        c.label((0.25, y - 1.5), sign, pos="right", gap=0, color=hue)
        c.text((0.25, y - 2.12), r"\strut " + words, pos="right", gap=0, color=hue)
