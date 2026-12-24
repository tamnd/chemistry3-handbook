"""I2, Chapter 8, fig:mlo-z2. The six ligand clouds that fit z2: two large ones and four small ones with the other sign."""

from _i2_08 import INSIDE, page, scene, sums
from chb.figlib import FULL, figure


@figure("i2-08-z2-and-six-ligands", size=(FULL, 2.55), aspect="auto", kind="orbital",
        alt="Left the cloud z squared: plus lobes up and down and a minus ring. Right the same cloud with six round ligand clouds. Those above and below are "
            "plus and large, the four on the ring are minus and half as strong. Words: weights 2, 2, and minus 1 four times.")
def z2_and_six_ligands(c):
    page(c, FULL, 2.55)
    scene(c, (2.6, 3.35), 1.35, "z2", None, turn=25, tilt=20)
    c.text((2.6, 0.4), r"\strut the cloud of the metal", gap=0, color="muted")
    c.arrow((4.6, 3.35), (5.8, 3.35), color="muted", width=1.2)
    scene(c, (8.6, 3.35), 1.35, "z2", sums()["z2"], turn=25, tilt=20, reach=1.42, r=0.4, axes=1.5)
    c.label((9.5, 5.55), "+2", pos="right", gap=0, color=INSIDE)
    c.label((9.5, 1.15), "+2", pos="right", gap=0, color=INSIDE)
    c.label((11.25, 3.0), r"-1\text{, four times}", pos="right", gap=0, color=INSIDE)
    c.text((8.6, 0.25), r"\strut six ligand clouds that fit it", gap=0, color="muted")
