"""I2, Chapter 8, fig:mlo-problem-square. A square of four ligands with p clouds beside the bond, and the five clouds of the metal."""

from _i2_08 import FLAT, beside, page, scene, sums
from chb.figlib import FULL, figure


@figure("i2-08-problem-square-pi", size=(FULL, 2.7), aspect="auto", kind="orbital",
        alt="Two drawings of a square complex. Left from above: the clover leaf x squared minus y squared with four round clouds, plus on x and minus on y. Right from above: the clover leaf xy with four p clouds beside the bond.")
def problem_square_pi(c):
    page(c, FULL, 2.7)
    scene(c, (3.3, 3.75), 1.25, "x2-y2", sums()["x2-y2"][:4], reach=1.45, r=0.4, axes=2.1, letters=True, **FLAT)
    scene(c, (10.1, 3.75), 1.4, "xy", None, pis=beside("xy"), reach=1.45, r=0.42, **FLAT)
    c.text((3.3, 0.35), r"\strut along the bond", gap=0)
    c.text((10.1, 0.35), r"\strut beside the bond", gap=0)
