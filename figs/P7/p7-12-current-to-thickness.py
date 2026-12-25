"""P7, Chapter 12, fig:pou-current-to-thickness. From a microampere to the width of a hair."""

from _p7 import METAL, STRUT, page, plate, tint
from _p7_12 import OXIDIZED, thickness
from _p7_06 import F

from chb.figlib import FULL, figure

ATOMS = 1e-6 / (2 * F) * 6.02214076e23
DAY = thickness(1) / 365.25 * 1000
assert round(ATOMS / 1e12, 1) == 3.1 and round(DAY) == 32
K = 3.5 / 70                                               # cm of the page for 1 micrometre


@figure("p7-12-current-to-thickness", size=(FULL, 2.4), kind="drawing",
        alt="Left: one microampere on one square centimetre takes 3.1 million million atoms in a second and 32 nanometres in a day. Right, to scale: a piece of iron that has lost a layer of "
            "11.6 micrometres in a year, and beside it a round hair of 70 micrometres.")
def thick(c):
    page(c, FULL, 2.4)
    for y, a, b in ((4.4, "in a second", r"$3.1\times10^{12}$ atoms"), (3.2, "in a day", "a layer of 32 nm"), (2.0, "in a year", "a layer of 11.6 µm")):
        c.text((0.4, y), STRUT + a, pos="right", gap=0)
        c.arrow((2.5, y), (3.2, y), width=0.9)
        c.text((3.4, y), STRUT + b, pos="right", gap=0)
    c.text((0.4, 5.6), STRUT + "Iron, with 1 µA/cm²", pos="right", gap=0)
    y0, top = 1.2, 4.9
    d = thickness(1) * K
    plate(c, 7.6, y0, 9.9, top - d, METAL)
    c.path([(7.6, top - d), (9.9, top - d), (9.9, top), (7.6, top)], closed=True, width=0.8, dash="dashed", color=OXIDIZED, fill=tint(OXIDIZED, 0.8))
    c.text((8.75, top), STRUT + "gone, 11.6 µm", pos="above", gap=2)
    c.text((8.75, 2.6), "iron", color="white")
    c.circle((11.7, y0 + 35 * K), 35 * K, width=1.0, fill=tint("#78350F", 0.55))
    c.text((11.7, y0 + 35 * K), STRUT + "a hair, 70 µm")
    c.text((10.2, 0.6), STRUT + "the same scale for both")
