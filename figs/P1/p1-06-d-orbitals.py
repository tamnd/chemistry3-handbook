"""P1, Chapter 6, fig:orb-d-orbitals. The five d orbitals of the level 3."""

from chb.figlib import FULL, figure, models


@figure("p1-06-d-orbitals", size=(FULL, 3.0), kind="orbital",
        alt="Five clouds of dots in two colours. Three have four lobes between two of the axes. A fourth has four lobes on "
            "the x and y axes. The fifth has two lobes along the z axis and a ring around its middle.")
def five_d(c):
    for m, x, y, name in ((2, 0.0, 3.7, "x^2-y^2"), (-2, 4.4, 3.7, "xy"), (0, 8.8, 3.7, "z^2"),
                          (1, 2.2, 0.0, "xz"), (-1, 6.6, 0.0, "yz")):
        models.cloud(c, 3, 2, m, turn=22, tilt=28, scale=0.078, at=(x, y), count=700, axes=1.5)
        c.label((x + 1.2, y - 1.4), f"3\\mathrm{{d}}_{{{name}}}", pos="center", gap=0)
