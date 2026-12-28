"""P8, Chapter 11, fig:dlv-where-charge-comes-from. Three ways in which the skin of a grain gets a charge"""

from _p8_11 import BACK, BLUE, GRAIN, ORANGE, RED, WATER, arrow, ion, page, sign, tint, words

from chb.figlib import figure


@figure("p8-11-where-charge-comes-from", size=(5.3, 2.5), kind="drawing",
     alt="Three pieces of surface in water. At the left a hydrogen ion leaves a group on the surface, and a minus stays. In the middle ions from the water sit down on the surface. At the right a crystal holds an aluminium in the place of a silicon, and a minus is left over.")
def where_charge_comes_from(c):
    page(c, 5.3, 2.5)
    TOP = 2.9
    for k, t in enumerate(("an ion leaves", "ions sit down", "a wrong ion inside")):
        x = 0.2 + 4.5 * k
        c.polygon([(x, 0.9), (x + 4.05, 0.9), (x + 4.05, TOP), (x, TOP)], fill=tint(GRAIN, 0.65), color=None, width=0, layer=BACK)
        c.polygon([(x, TOP), (x + 4.05, TOP), (x + 4.05, 5.9), (x, 5.9)], fill=tint(WATER, 0.9), color=None, width=0, layer=BACK)
        c.segment((x, TOP), (x + 4.05, TOP), color=GRAIN, width=1.6)
        words(c, x + 2.02, 0.45, t, size="small")
    for j in range(4):
        x = 0.8 + 0.95 * j
        c.segment((x, TOP), (x, TOP + 0.45), width=1.2)
        c.text((x, TOP + 0.45), "O$^-$" if j in (1, 3) else "OH", pos="above", size="small", gap=0.02, color=BLUE if j in (1, 3) else "ink")
    arrow(c, (1.95, 3.95), (2.35, 4.75), RED)
    c.text((2.5, 4.75), "H$^+$", pos="above", size="small", gap=0, color=RED)
    for j in range(5):
        ion(c, 5.15 + 0.78 * j, TOP + 0.2, 1, 0.17)
    ion(c, 6.4, 4.7, 1, 0.17)
    arrow(c, (6.4, 4.45), (6.4, 3.45), RED)
    ion(c, 7.6, 5.1, 1, 0.17)
    for a in range(5):
        for b in range(2):
            x, y = 9.65 + 0.78 * a, 1.45 + 0.78 * b
            odd = (a, b) == (2, 1)
            c.circle((x, y), 0.32, fill=tint(ORANGE, 0.6) if odd else "white", color=ORANGE if odd else GRAIN, width=0.9)
            c.text((x, y), "Al" if odd else "Si", size="small", gap=0)
    sign(c, 11.21, 2.72, -1, 0.17, width=1.6)
    for x, y in ((10.6, 3.35), (11.8, 3.6), (11.1, 4.6)):
        ion(c, x, y, 1, 0.17)
