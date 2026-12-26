"""E2, Chapter 7: a drop on its way from the cloud to the sea."""

from _e2_07 import AIR, BACK, BLUE, FILL, FINE, FULL, INK, LIFE, SOIL, STONE, WATER, bead, cloud, figure, gas, page, plant, rain, tint, words

H = 2.9


@figure("e2-07-look-here-first", size=(FULL, H), kind="drawing",
        alt="A landscape cut open. At the left it rains from a cloud with carbon dioxide molecules in the air. The drop goes into brown soil with roots and carbon dioxide, then into light rock, where it takes up calcium and sodium. A spring feeds a river that runs to the right into the sea, where a mussel lies on the ground. Five numbers mark the places: 1 the cloud, 2 the soil, 3 the rock, 4 the river, 5 the sea.")
def draw(c):
    page(c, FULL, H)
    land = [(0.1, 3.9), (2.2, 4.0), (4.4, 3.75), (6.1, 3.1), (7.3, 2.55), (9.4, 2.35), (9.9, 1.75), (11.2, 0.75), (13.36, 0.6)]
    low = [(0.1, 2.75), (2.2, 2.85), (4.4, 2.7), (6.1, 2.35), (7.3, 1.9), (9.4, 1.75), (9.9, 1.35), (11.2, 0.45), (13.36, 0.35)]
    c.polygon(low + [(13.36, 0.1), (0.1, 0.1)], fill=STONE, color=None, layer=BACK)
    c.polygon(land + low[::-1], fill=tint(SOIL, 0.6), color=None, layer=BACK)
    c.path(low, color=SOIL, width=0.8)
    c.path(land, color=SOIL, width=1.3)
    c.polygon([(9.3, 2.2), (13.36, 2.2), (13.36, 0.62), (11.2, 0.78), (9.9, 1.75)], fill=tint(BLUE, 0.45), color=None, layer=FILL)
    c.segment((9.45, 2.2), (13.36, 2.2), color=WATER, width=1.2)
    c.path([(6.2, 3.02), (7.3, 2.6), (8.4, 2.5), (9.5, 2.25)], color=BLUE, width=5.0, smooth=True)
    cloud(c, 1.9, 6.35, 1.0)
    rain(c, 1.0, 2.9, 4.2, 5.75, 9)
    for x, y, a in ((3.65, 5.5, 20), (4.6, 6.2, -30), (3.75, 4.55, 70)):
        gas(c, x, y, r=0.14, turn=a)
    words(c, 4.15, 5.2, "CO₂ of the air", AIR, pos="right", size=FINE)
    plant(c, 0.6, 3.92, 0.55)
    for a, b, d in ((0.6, 3.9, -0.2), (0.62, 3.9, 0.25), (0.6, 3.9, 0.02)):
        c.path([(a, b), (a + 0.6 * d, b - 0.45), (a + d, b - 0.85)], color=LIFE, width=1.0, smooth=True)
    for x, y, a in ((1.5, 3.4, 10), (2.9, 3.35, -20), (4.1, 3.2, 35)):
        gas(c, x, y, r=0.13, turn=a)
    c.path([(2.2, 4.0), (2.3, 3.1), (2.75, 2.1), (4.0, 1.55), (5.4, 2.0), (6.15, 2.95)], color=WATER, width=1.8, smooth=True, arrow="->")
    bead(c, 3.2, 1.05, "Ca")
    bead(c, 4.35, 0.95, "Na")
    gas(c, 5.5, 1.25, "HCO3-", r=0.15)
    bead(c, 11.2, 1.55, "Cl")
    bead(c, 12.0, 1.75, "Na")
    shell = [(12.55, 0.68), (12.6, 0.95), (12.85, 1.13), (13.1, 0.95), (13.15, 0.68)]
    c.polygon(shell, fill="white", color=INK, width=1.0)
    for x in (12.68, 12.85, 13.02):
        c.segment((12.85, 0.7), (x, 1.03), color=INK, width=0.6)
    for k, (x, y, t) in enumerate(((3.15, 6.8, "the cloud and the air"), (4.75, 3.95, "the soil"), (0.45, 1.4, "the rock"), (7.6, 3.1, "the river"), (10.6, 2.65, "the sea")), 1):
        c.circle((x, y), 0.24, color=INK, fill="white", width=1.0)
        words(c, x, y, str(k), size=FINE)
        words(c, x + 0.36, y, t, pos="right")
