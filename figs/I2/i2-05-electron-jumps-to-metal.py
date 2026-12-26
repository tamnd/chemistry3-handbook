"""I2, Chapter 5, fig:hue-jump. A jump inside the d shelves, and a jump from the ligands to the metal."""

from _i2_05 import page, panel, shelves
from chb.figlib import FULL, boxes, figure

COLOURS = "real"
LIGAND = "#C2410C"


@figure("i2-05-electron-jumps-to-metal", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="Two boxes. Left, inside the metal: one electron goes from the lower d shelf to the upper d shelf by a short arrow. Right, from ligand to metal: the full shelf of the ligands lies "
            "lower, both d shelves are empty, and a long arrow goes from the ligand shelf to the lower d shelf.")
def electron_jumps_to_metal(c):
    page(c, FULL, 2.6)
    panel(c, 0.1, 0.1, 6.6, 6.5, "inside the metal")
    panel(c, 6.8, 0.1, 13.35, 6.5, "from ligand to metal")
    for x, n in ((3.3, 1), (11.3, 0)):
        shelves(c, x, 3.4, 1.75, n, names=x < 5)
    c.arrow((3.3 - 0.76 + 0.2, 3.65), (3.3 - 0.4 + 0.1, 5.05), color="ink", width=1.6)
    for k in range(3):
        a = 7.35 + 0.76 * k
        c.segment((a, 1.3), (a + 0.62, 1.3), color=LIGAND, width=2.2)
        boxes.spin(c, a + 0.31, 1.55, "ud", height=0.62)
    c.arrow((9.05, 1.85), (10.35, 3.3), color="ink", width=1.6)
    c.text((8.75, 0.75), r"\strut electrons of the ligands", gap=0, color=LIGAND)
    c.text((3.3, 1.65), r"\strut the electron stays", gap=0)
    c.text((3.3, 1.15), r"\strut at the metal", gap=0)
    c.text((3.3, 0.6), r"\strut weak: strength up to some hundred", gap=0, color="muted")
    c.text((11.6, 2.2), r"\strut it changes place", gap=0)
    c.text((11.6, 1.7), r"\strut strong: 1000 and more", gap=0, color="muted", size="footnotesize")
