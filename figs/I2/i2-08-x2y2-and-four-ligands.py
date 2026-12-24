"""I2, Chapter 8, fig:mlo-x2y2. Four ligand clouds that fit the clover leaf on the axes, and four that do not."""

from _i2_08 import FLAT, cross, hook, page, scene, sums
from chb.figlib import FULL, figure


@figure("i2-08-x2y2-and-four-ligands", size=(FULL, 2.35), aspect="auto", kind="orbital",
        alt="The clover leaf x squared minus y squared from above, with four round clouds at the ends of its lobes. Left: the clouds on x are plus, those on "
            "y are minus, each meets its own sign, the four overlaps add. Right: all four clouds are plus, two overlaps are plus and two are minus, the sum is zero.")
def x2y2_and_four_ligands(c):
    page(c, FULL, 2.35)
    for x, signs, mark, words in ((3.5, sums()["x2-y2"], hook, r"$+1+1+1+1$: they add"), (10.0, [0.41] * 4, cross, r"$+1+1-1-1$: nothing left")):
        scene(c, (x, 3.25), 1.2, "x2-y2", signs, reach=1.45, r=0.42, axes=2.05, letters=True, **FLAT)
        mark(c, x - 2.5, 5.3)
        c.text((x, 0.35), r"\strut " + words, gap=0)
