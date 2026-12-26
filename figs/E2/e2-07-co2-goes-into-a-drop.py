"""E2, Chapter 7: carbon dioxide dives into a drop, and a few of its molecules give a proton to the water."""

from _e2_07 import AIR, BACK, BLUE, FINE, FULL, GREY, INK, IONS, STUFF, WATER, figure, gas, math, page, tint, words

H = 2.75


@figure("e2-07-co2-goes-into-a-drop", size=(FULL, H), kind="particles",
        alt="The edge of a large drop under the air. At the left, 1, molecules of carbon dioxide in the air, one with an arrow into the water and one with an arrow out of it. In the middle, 2, four molecules of carbon dioxide swim in the water. At the right, 3, one carbon dioxide and two water molecules stand before a double arrow, and behind it a hydrogencarbonate ion and an H3O plus ion.")
def draw(c):
    page(c, FULL, H)
    edge = [(0.1 + 13.26 * k / 60, 4.3 + 0.55 * math.sin(math.pi * k / 60)) for k in range(61)]
    c.polygon(edge + [(13.36, 0.1), (0.1, 0.1)], fill=tint(BLUE, 0.62), color=None, layer=BACK)
    c.path(edge, color=WATER, width=1.6)
    words(c, 12.9, 6.6, "air", AIR, pos="left")
    words(c, 12.9, 3.95, "water", WATER, pos="left")
    for x, y, a in ((1.1, 5.7, 20), (3.2, 5.95, -40), (5.2, 5.75, 65), (7.6, 6.1, 10), (10.1, 5.8, -25)):
        gas(c, x, y, r=0.21, turn=a)
    c.arrow((1.45, 5.35), (1.95, 3.75), color=STUFF, width=1.8)
    c.arrow((3.55, 3.7), (3.35, 5.45), color=GREY, width=1.8)
    for x, y, a in ((2.0, 3.3, 30), (3.7, 2.95, -20), (1.35, 2.05, 80), (3.35, 1.65, 10)):
        gas(c, x, y, r=0.21, turn=a)
    c.segment((4.95, 0.75), (4.95, 4.1), color="muted", width=0.7, dash="dashed")
    gas(c, 5.95, 3.0, r=0.23, turn=25)
    gas(c, 5.75, 1.75, "H2O", r=0.23, turn=-15)
    gas(c, 6.95, 2.05, "H2O", r=0.23, turn=30)
    c.arrow((7.75, 2.55), (8.85, 2.55), width=1.6)
    c.arrow((8.85, 2.25), (7.75, 2.25), width=1.6)
    gas(c, 10.0, 2.65, "HCO3-", r=0.25)
    gas(c, 12.1, 2.5, "H3O+", r=0.25)
    words(c, 10.0, 1.6, "HCO₃⁻", IONS["HCO3"][1])
    words(c, 12.1, 1.6, "H₃O⁺", IONS["H"][1])
    for x, y, k, t in ((2.0, 6.75, 1, "dives in or goes out"), (0.5, 0.55, 2, "most stay as they are"), (5.6, 0.55, 3, "one in seven gives a proton to the water")):
        c.circle((x, y), 0.24, color=INK, fill="white", width=1.0)
        words(c, x, y, str(k), size=FINE)
        words(c, x + 0.36, y, t, pos="right")
