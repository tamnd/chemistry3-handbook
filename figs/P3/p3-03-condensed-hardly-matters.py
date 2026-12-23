"""P3, Chapter 3, fig:tab-condensed. The room of one mole as a cube, and p times this room."""

from _p3_03 import HEAT, STOCK, STRUT, WATER, grey, page, tint, words

from chb.figlib import FULL, figure

W = 0.95 * FULL
ROWS = (("water", 18.07, "18 mL", WATER), ("calcite, a stone", 36.93, "37 mL", "#D9CDA9"), ("any gas", 24790.0, r"24{,}790 mL", tint(HEAT, 0.88)))
TENTH = 0.1                                              # the cubes are drawn at one tenth of their size


@figure("p3-03-condensed-hardly-matters", size=(W, 2.45), aspect="auto", kind="drawing",
        alt="Three cubes at one tenth of their size, each with the room of one mole. Water has 18 mL and p V is 1.8 J. Calcite has 37 mL and 3.7 J. A gas has "
            "24,790 mL and 2479 J, and its cube is much larger.")
def cubes(c):
    page(c, W, 2.45)
    x, y = 1.0, 1.85
    for name, v, room, fill in ROWS:
        s = v ** (1 / 3) * TENTH
        d = 0.35 * s
        gas = v > 1000
        at = 8.6 if gas else x + 0.9
        a = at - s / 2
        c.path([(a, y), (a + s, y), (a + s, y + s), (a, y + s)], closed=True, fill=fill, color="ink", width=0.8)
        c.path([(a, y + s), (a + d, y + s + d), (a + s + d, y + s + d), (a + s, y + s)], closed=True, fill=tint("#FFFFFF" if gas else fill, 0.4), color="ink", width=0.8)
        c.path([(a + s, y), (a + s + d, y + d), (a + s + d, y + s + d), (a + s, y + s)], closed=True, fill=tint(STOCK, 0.75), color="ink", width=0.8)
        words(c, at, 1.4, name)
        c.text((at, 0.85), STRUT + room, gap=0, color="mutedtext")
        c.text((at, 0.3), STRUT + rf"$pV = {v * 0.1:.1f}$ J" if not gas else STRUT + rf"$pV = {v * 0.1:.0f}$ J", gap=0, color=HEAT)
        x += 2.9
    grey(c, 0.2, 5.2, r"one mole at 25 °C and 1 bar", pos="right")
    grey(c, 0.2, 4.7, "drawn at one tenth", pos="right")
