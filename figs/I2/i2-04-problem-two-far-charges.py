"""I2, Chapter 4, fig:cfs-two-charges. Two charges on one axis and the five clouds to sort."""

from _i2_04 import AXIAL, FIVE, GREY, cloud, d, page

from chb.figlib import FULL, figure


@figure("i2-04-problem-two-far-charges", size=(FULL, 1.75), aspect="auto", kind="orbital",
        alt="The five d orbitals in a row, all grey. Each one stands between two negative charges, one above it and one below it on the z axis.")
def problem_two_far_charges(c):
    page(c, FULL, 1.75)
    for k, name in enumerate(FIVE):
        o = (1.42 + 2.65 * k, 2.55)
        cloud(c, o, name, 0.98, hue=GREY, charges=AXIAL, reach=1.4, r=0.18, axes=0)
        c.text((o[0], 0.4), r"\strut " + d(name), gap=0)
