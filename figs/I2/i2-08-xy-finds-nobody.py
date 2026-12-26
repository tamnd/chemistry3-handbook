"""I2, Chapter 8, fig:mlo-xy-nobody. The clover leaf between the axes and a round cloud on an axis: the two halves cancel."""

from _i2_08 import FLAT, page, scene
from chb.figlib import FULL, figure


@figure("i2-08-xy-finds-nobody", size=(FULL, 2.35), aspect="auto", kind="orbital",
        alt="The clover leaf xy from above. Left: one round cloud on the axis x lies between a plus lobe and a minus lobe, its upper half meets plus and its "
            "lower half meets minus. Right: with four clouds on the axes it is the same four times. The sum is zero whatever signs they have.")
def xy_finds_nobody(c):
    page(c, FULL, 2.35)
    scene(c, (3.0, 3.25), 1.35, "xy", [0.41, 0, 0, 0], reach=0.95, r=0.46, axes=1.6, letters=True, **FLAT)
    c.text((5.25, 4.5), "meets plus", pos="right", gap=0, color="muted")
    c.text((5.25, 2.0), "meets minus", pos="right", gap=0, color="muted")
    c.arrow((5.2, 4.4), (4.5, 3.6), color="muted", width=0.9)
    c.arrow((5.2, 2.1), (4.5, 2.9), color="muted", width=0.9)
    scene(c, (10.6, 3.25), 1.35, "xy", [0.41, 0.41, 0.41, 0.41], reach=0.95, r=0.46, axes=1.6, letters=True, **FLAT)
    c.text((3.0, 0.35), r"\strut one ligand: $+\frac{1}{2}-\frac{1}{2}=0$", gap=0)
    c.text((10.6, 0.35), r"\strut four ligands: four times 0", gap=0)
