"""I2, Chapter 8, fig:mlo-fit. A round cloud that meets one sign, and a round cloud that meets two."""

from _i2_08 import cross, hook, page, scene
from chb.figlib import FULL, figure


@figure("i2-08-fit-or-no-fit", size=(FULL, 2.3), aspect="auto", kind="orbital",
        alt="Three drawings of a ligand cloud with plus above a cloud of the metal. First: z squared, plus meets plus, it fits. Second: the clover leaf in "
            "the plane x z, the round cloud lies between a plus lobe and a minus lobe, the two shares cancel, it does not fit. Third: z squared with a ligand on the side, "
            "plus meets the minus of the ring, it fits with the other sign, and weakly.")
def fit_or_no_fit(c):
    page(c, FULL, 2.3)
    scene(c, (2.1, 2.6), 1.15, "z2", [0, 0, 0, 0, 0.41, 0], turn=0, tilt=10, reach=1.32, r=0.42)
    scene(c, (6.7, 2.6), 1.15, "xz", [0, 0, 0, 0, 0.41, 0], turn=-90, tilt=10, reach=1.32, r=0.42, axes=1.1)
    scene(c, (10.7, 2.6), 1.15, "z2", [0, 0, 0.41, 0, 0, 0], turn=0, tilt=10, reach=1.05, r=0.42)
    hook(c, 0.6, 4.9)
    cross(c, 5.0, 4.9)
    hook(c, 9.3, 4.9)
    for x, one, two in ((2.1, "plus meets plus", "large overlap"), (6.7, "half plus, half minus", "overlap zero"), (11.1, "plus meets the ring", "small, with a minus")):
        c.text((x, 0.9), r"\strut " + one, gap=0)
        c.text((x, 0.4), r"\strut " + two, gap=0, color="muted")
