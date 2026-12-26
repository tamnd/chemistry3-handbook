"""P7, Chapter 4, fig:lay-hard-layer. The border to scale: water at the metal, the first ions, the haze."""

from _p7 import STRUT, page
from _p7_04 import flat_haze, metal, plus, thick, water, wet_ion

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CM, WALL = 2.7, 1.55                                                        # cm for one nm, and the place of the skin
GAP, CORE, COAT = 0.3, 0.1, 0.4                                             # nm: from the metal to the ion, and the ion without and with its water
LAM = thick(0.1)
assert round(LAM, 2) == 0.96 and round(GAP + CORE, 2) == COAT
IONS = ((0.4, 1.75, -1), (0.4, 4.35, -1), (1.25, 3.15, -1), (1.75, 5.0, 1), (2.15, 1.7, -1), (2.9, 3.8, -1), (3.3, 1.9, 1))


@figure("p7-04-hard-layer", size=(FULL, 2.95), kind="drawing",
        alt="A metal at the left with plus signs at its skin. Beside it stands one column of water molecules, 0.3 nanometres thick. Behind the column stand "
            "two minus ions, each in a disc of water with a radius of 0.4 nanometres. Behind them a haze of minus charge grows thinner to the right; "
            "the Debye length, 0.96 nanometres, is marked. More ions stand in the haze.")
def border(c):
    page(c, FULL, 2.95)
    y0, y1 = 0.95, 5.95
    edge = WALL + GAP * CM
    flat_haze(c, edge, y0, y1, LAM * CM, out=3.3, dark=0.55)
    metal(c, 0.3, y0, WALL, y1, "metal")
    for x, y, s in IONS:
        wet_ion(c, WALL + x * CM, y, s, r=CORE * CM, coat=COAT * CM)
    for k in range(6):
        water(c, WALL + 0.36, 1.38 + 0.83 * k, (10, -20, 20, -10, 15, -15)[k], 0.52)
        plus(c, WALL - 0.22, 1.38 + 0.83 * k)
    c.segment((edge, y0 - 0.1), (edge, y1 + 0.25), width=0.8, dash="dashed")
    ph.dimension(c, (WALL, 0.72), (edge, 0.72), "", color="ink", ext=False)
    c.label((WALL + 0.4, 0.62), r"0.3\ \mathrm{nm}", pos="below", gap=1)
    ph.dimension(c, (edge, 0.72), (edge + LAM * CM, 0.72), "", color="ink", ext=False)
    c.label((edge + LAM * CM / 2, 0.62), r"\lambda_\mathrm{D} = 0.96\ \mathrm{nm}", pos="below", gap=1)
    c.text((edge - 0.1, 6.25), STRUT + "hard layer", pos="above", gap=0)
    c.text((edge + 2.6, 6.25), STRUT + "the cloud begins", pos="above right", gap=0)
