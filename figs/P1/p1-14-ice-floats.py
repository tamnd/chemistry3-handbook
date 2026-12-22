"""P1, Chapter 14, fig:sti-ice-floats. A mole of ice and a mole of water as cubes to one scale, and a cube of ice in water."""

from _p1_14 import COLD, COLD_WATER, ICE, ICE_MOLE, WATER_MOLE

from chb.figlib import FULL, figure, tint

SIDES = [v ** (1 / 3) for v in (ICE_MOLE, WATER_MOLE)]
assert [round(s, 2) for s in SIDES] == [2.70, 2.62]


def cube(c, x, y, s, fill, top):
    d = 0.36 * s
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=fill, width=1.0)
    c.polygon([(x, y + s), (x + s, y + s), (x + s + d, y + s + d), (x + d, y + s + d)], fill=top, width=1.0)
    c.polygon([(x + s, y), (x + s + d, y + d), (x + s + d, y + s + d), (x + s, y + s)], fill=fill, width=1.0)


@figure("p1-14-ice-floats", size=(FULL, 2.2), kind="drawing",
        alt="Two cubes to one scale: a mole of ice fills 19.65 cubic centimetres and a mole of water 18.02. Beside them a cube "
            "of ice floats in water. 92 percent of it is below the surface.")
def ice_floats(c):
    c.fixed = 1.0                                       # one unit is 1 cm
    for x, s, k, name, v in ((0.2, SIDES[0], 0.88, "ice", ICE_MOLE), (4.5, SIDES[1], 0.62, "water", WATER_MOLE)):
        cube(c, x, 0.8, s, tint(COLD, k), tint(COLD, 0.5 * k + 0.5))
        c.text((x + s / 2, 0.8), f"{name}, {v:.2f} cm³", pos="below", gap=5)
    x0, x1, y0, level, s = 9.0, 12.9, 0.8, 3.6, 2.0
    c.polygon([(x0, y0), (x1, y0), (x1, level), (x0, level)], fill=tint(COLD, 0.62), color=None)
    x, y = (x0 + x1 - s) / 2, level - s * ICE / COLD_WATER
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=tint(COLD, 0.88), width=1.0)
    c.path([(x0, level), (x, level)], width=1.0)
    c.path([(x + s, level), (x1, level)], width=1.0)
    c.path([(x0, 4.3), (x0, y0), (x1, y0), (x1, 4.3)], width=1.4)
    c.text((x + s / 2, level - s / 2), "92 \\% below", pos="center")
    c.text(((x0 + x1) / 2, 0.8), "ice in water", pos="below", gap=5)
    c.view(0, 13.0, 0.1, 4.9)
