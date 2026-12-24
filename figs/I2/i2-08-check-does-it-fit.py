"""I2, Chapter 8, fig:mlo-check-fit. Four pairs of a metal cloud and ligand clouds for the check question."""

from _i2_08 import page, panel, scene
from chb.figlib import FULL, figure


@figure("i2-08-check-does-it-fit", size=(FULL, 2.1), aspect="auto", kind="orbital",
        alt="Four drawings. A: a p cloud along z, plus above and minus below, with a plus cloud above and a minus cloud below. B: the same p cloud with a plus cloud above and a plus cloud below. C: "
            "z squared with minus clouds above and below. D: the clover leaf in the plane x z with a plus cloud above and a plus cloud below.")
def check_does_it_fit(c):
    page(c, FULL, 2.1)
    for k, (name, a, b) in enumerate((("pz", 1, -1), ("pz", 1, 1), ("z2", -1, -1), ("xz", 1, 1))):
        x = 1.75 + 3.33 * k
        panel(c, x - 1.55, 0.1, x + 1.55, 5.2)
        scene(c, (x, 2.55), 1.0, name, [0, 0, 0, 0, 0.41 * a, 0.41 * b], turn=-90, tilt=0, reach=1.6, r=0.36)
        c.text((x - 1.25, 4.8), rf"\strut \textbf{{{'ABCD'[k]}}}", gap=0)
