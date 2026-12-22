"""P1, Chapter 6, fig:orb-p-orbitals. The three p orbitals of the level 2 on their axes."""

from chb.figlib import FULL, figure, models


@figure("p1-06-p-orbitals", size=(FULL, 1.75), kind="orbital",
        alt="Three clouds of dots, each with two halves in two colours and a gap between them at the nucleus. The halves of "
            "the first lie along the x axis, which comes out of the page, those of the second along the y axis, to the left "
            "and right, and those of the third along the z axis, above and below.")
def three_p(c):
    for m, x, name in ((1, 0.0, "x"), (-1, 4.4, "y"), (0, 8.8, "z")):
        models.cloud(c, 2, 1, m, turn=35, tilt=20, scale=0.13, at=(x, 0), count=700, axes=1.5)
        c.label((x + 1.15, -1.45), f"2\\mathrm{{p}}_{name}", pos="center", gap=0)
