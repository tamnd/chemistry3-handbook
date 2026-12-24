"""P7, Chapter 4, fig:lay-push-and-pull. One slice of the haze, and the two forces on it."""

from _p7 import ANION, STRUT, WATER, ion, page, tint
from _p7_04 import metal, plus

from chb.figlib import FULL, figure

IONS = ((2.35, 1.3), (2.35, 2.1), (2.35, 2.9), (2.35, 3.7), (2.35, 4.4), (2.9, 1.7), (2.95, 2.75), (2.9, 3.3), (2.95, 4.1), (3.55, 1.35), (3.6, 1.95),
        (3.55, 3.05), (3.6, 3.95), (4.7, 1.9), (4.75, 3.0), (4.7, 4.2), (5.6, 2.5), (5.7, 3.7), (6.7, 1.6), (6.9, 3.4), (8.1, 2.4), (8.4, 4.0))


@figure("p7-04-push-and-pull", size=(FULL, 2.4), kind="drawing",
        alt="A plus wall at the left. In front of it minus ions, dense near the wall and thin farther away. A narrow slice is marked. A thick arrow to "
            "the right is the push of the pressure. A thick arrow to the left is the pull of the field. They have the same length.")
def slice_of_haze(c):
    page(c, FULL, 2.4)
    c.path([(1.9, 0.9), (9.2, 0.9), (9.2, 4.9), (1.9, 4.9)], closed=True, color=None, fill=tint(WATER, 0.9))
    metal(c, 0.7, 0.9, 1.9, 4.9)
    for k in range(5):
        plus(c, 1.7, 1.3 + 0.8 * k)
    for x, y in IONS:
        ion(c, x, y, -1, 0.13)
    c.path([(4.25, 0.75), (5.15, 0.75), (5.15, 5.05), (4.25, 5.05)], closed=True, width=1.3, dash="dashed")
    c.arrow((5.2, 3.35), (6.5, 3.35), width=2.4)
    c.arrow((4.2, 2.35), (2.9, 2.35), width=2.4, color="accent")
    c.text((4.7, 5.25), STRUT + "one slice", pos="above", gap=0)
    c.text((9.45, 3.6), STRUT + "to the right: the push", pos="right", gap=0)
    c.text((9.45, 3.15), STRUT + "of the denser crowd", pos="right", gap=0)
    c.text((9.45, 2.4), STRUT + "to the left: the pull", color="accent", pos="right", gap=0)
    c.text((9.45, 1.95), STRUT + "of the field", color="accent", pos="right", gap=0)
    c.text((3.1, 0.4), STRUT + "dense", color=ANION)
    c.text((7.9, 0.4), STRUT + "thin", color=ANION)
