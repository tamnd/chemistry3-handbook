"""P7, Chapter 6, fig:ent-ions-order-water. Molecules of a gas, and the same as ions that hold water."""

import math

from _p7 import ANION, CATION, STRUT, ion, liquid, page, tint
from _p7_04 import water
from _p7_06 import table

from chb.figlib import FULL, MARK, figure

GAS, IONS = table("HCl(g)", "S"), table("Cl-(aq)", "S") + table("H+(aq)", "S")
assert (round(GAS), round(IONS)) == (187, 56)


@figure("p7-06-ions-order-water", size=(FULL, 2.9), kind="particles",
        alt="Left: three molecules of hydrogen chloride far apart in an empty box, in three directions, 187 joules for each kelvin and mole. Right: a positive and a negative ion in water. Six water molecules around "
            "the positive ion turn their oxygen to it, and six around the negative ion turn a hydrogen to it. 56 joules for each kelvin and mole.")
def order(c):
    page(c, FULL, 2.9)
    c.rounded_rect(0.4, 1.4, 5.6, 6.7, 0.1, width=1.0)
    for x, y, a in ((1.5, 5.6, 40), (4.4, 4.7, 200), (2.3, 2.6, 110)):
        t = math.radians(a)
        c.circle((x, y), 0.34, width=0.7, fill=tint(ANION, 0.45), layer=MARK)
        c.circle((x + 0.42 * math.cos(t), y + 0.42 * math.sin(t)), 0.19, width=0.7, fill="#FFFFFF", layer=MARK)
        c.arrow((x - 0.5 * math.cos(t), y - 0.5 * math.sin(t)), (x - 1.0 * math.cos(t), y - 1.0 * math.sin(t)), width=0.8, color="muted")
    liquid(c, 6.4, 1.4, 13.1, 6.7, 0.93)
    for x, y, sign in ((8.15, 4.1, 1), (11.4, 4.0, -1)):
        ion(c, x, y, sign, 0.3)
        c.circle((x, y), 1.4, width=0.7, dash="dashed", color=CATION if sign > 0 else ANION)
        for k in range(6):
            a = 60 * k + 15
            t = math.radians(a)
            water(c, x + 0.95 * math.cos(t), y + 0.95 * math.sin(t), a if sign > 0 else a + 180 - 52.2, 0.42)
    for x, y, a in ((6.9, 6.2, 20), (9.75, 6.1, 250), (12.6, 6.2, 130), (9.8, 2.1, 80), (12.7, 1.9, 300), (6.9, 1.9, 170)):
        water(c, x, y, a, 0.42)
    c.text((3.0, 0.95), STRUT + "HCl as a gas")
    c.text((3.0, 0.45), STRUT + "187 J/(K mol)")
    c.text((9.75, 0.95), STRUT + "the same mole as ions in water")
    c.text((9.75, 0.45), STRUT + "56 J/(K mol)")
