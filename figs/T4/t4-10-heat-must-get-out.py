"""T4, Chapter 10, fig:ole-heat-must-get-out. Three ways to take the heat out of a growing plastic."""

from _t4_10 import ENERGY, FULL, GOOD, GREY, METAL, arrow, bead, figure, math, page, tint, words

H = 3.2


@figure("t4-10-heat-must-get-out", size=(FULL, H), kind="drawing",
        alt="Three panels with red wavy arrows for the heat. Left a long thin tube that goes to and fro, with the heat leaving through its wall. Middle a vessel with a bed of "
            "grains, gas blown in from below and a cooler outside. Right a vessel in which grains swim in a liquid, with the heat leaving through the wall.")
def views(c):
    page(c, FULL, H)
    for k, name in enumerate(("1. through a wall", "2. with the gas", "3. with a liquid")):
        x = 0.2 + 4.45 * k
        c.rounded_rect(x, 0.35, x + 4.15, 7.1, 0.12, color=GREY, width=0.8)
        words(c, x + 2.07, 7.6, name)
    # the tube
    way = []
    for j in range(5):
        y = 5.75 - 0.95 * j
        a, b = (0.95, 3.35) if j % 2 == 0 else (3.35, 0.95)
        way += [(a, y), (b, y)]
        if j < 4:
            s = 1 if j % 2 == 0 else -1
            way += [(b + s * 0.475 * math.sin(math.pi * i / 12), y - 0.475 + 0.475 * math.cos(math.pi * i / 12)) for i in range(1, 12)]
    c.path(way, color="ink", width=8.5)
    c.path(way, color=tint(GOOD, 0.6), width=6)
    for x, y, s in ((1.5, 5.95, 1), (2.7, 5.95, 1), (1.5, 1.75, -1), (2.7, 1.75, -1)):
        arrow(c, [(x, y), (x, y + 0.75 * s)], "energy")
    words(c, 2.27, 0.68, "cold liquid outside")
    # the bed
    x = 6.2
    c.path([(x - 0.8, 1.7), (x - 0.8, 4.9), (x - 1.1, 5.6), (x - 1.1, 6.3), (x + 1.1, 6.3), (x + 1.1, 5.6), (x + 0.8, 4.9), (x + 0.8, 1.7), (x - 0.8, 1.7)], color="ink", width=1.4)
    c.segment((x - 0.8, 2.05), (x + 0.8, 2.05), color="ink", width=1.0, dash="dashed")
    for i in range(34):
        bead(c, x - 0.56 + 0.28 * (i % 5) + 0.09 * math.sin(i * 2.3), 2.3 + 0.36 * (i // 5) + 0.1 * math.cos(i * 1.7), 0.11, GOOD, 0.4)
    for dx in (-0.45, 0.0, 0.45):
        arrow(c, [(x + dx, 5.05), (x + dx, 5.75)], colour=METAL)
    c.path([(x + 1.1, 5.95), (7.85, 5.95), (7.85, 4.5)], color=METAL, width=1.6)
    c.rounded_rect(7.5, 3.3, 8.2, 4.5, 0.1, fill=tint(METAL, 0.85), color="ink", width=1.1)
    arrow(c, [(7.85, 3.3), (7.85, 1.35), (x, 1.35), (x, 1.68)], colour=METAL, width=1.6)
    arrow(c, [(8.22, 3.9), (8.74, 3.9)], "energy")
    words(c, 7.4, 4.8, "hot", colour=METAL)
    words(c, 7.36, 2.7, "cold", colour=METAL)
    words(c, 6.72, 0.75, "the gas goes round")
    # the liquid
    x = 11.17
    c.polygon([(x - 1.0, 1.5), (x + 1.0, 1.5), (x + 1.0, 5.3), (x - 1.0, 5.3)], fill=tint(METAL, 0.85), color=tint(METAL, 0.85), width=0.4)
    c.path([(x - 1.0, 6.2), (x - 1.0, 1.5), (x + 1.0, 1.5), (x + 1.0, 6.2)], color="ink", width=1.4)
    for i in range(20):
        bead(c, x - 0.7 + 0.47 * (i % 4) + 0.12 * math.sin(i * 2.9), 1.9 + 0.66 * (i // 4) + 0.15 * math.cos(i * 1.3), 0.12, GOOD, 0.4)
    c.segment((x, 6.6), (x, 2.4), color="ink", width=1.4)
    c.segment((x - 0.45, 2.4), (x + 0.45, 2.4), color="ink", width=2.4)
    for y in (2.4, 3.6, 4.8):
        for s in (-1, 1):
            arrow(c, [(x + 1.05 * s, y), (x + 1.8 * s, y)], "energy")
    words(c, x, 0.85, "grains in a liquid")
